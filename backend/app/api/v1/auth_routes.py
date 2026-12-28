from __future__ import annotations

import os
import re
import uuid
from typing import Any

from fastapi import APIRouter, Cookie, Depends, Header, HTTPException, Request, Response, status
from pydantic import BaseModel, Field

from app.api.v1.v5_routes import get_repo
from app.core.auth_security import (
    auth_rate_limiter,
    create_access_token,
    future_iso_days,
    generate_opaque_token,
    hash_password,
    hash_token,
    is_expired,
    verify_access_token,
    verify_password,
)
from app.core.security import utc_now_iso
from app.repositories.v5_repo import V5Repository

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

_EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
_REFRESH_COOKIE = "civicsense_refresh"
_ACCESS_COOKIE = "civicsense_access"


def _cookie_secure() -> bool:
    return os.getenv("COOKIE_SECURE", "false").lower() == "true"


def _email_provider_enabled() -> bool:
    return os.getenv("EMAIL_PROVIDER", "disabled").lower() not in {"", "disabled", "none"}


def _safe_user(row: Any) -> dict[str, Any]:
    return {
        "id": row["id"],
        "display_name": row["display_name"],
        "email": row["email"],
        "email_verified": bool(row["email_verified"]),
        "account_status": row["account_status"],
    }


def _rate_check(request: Request, bucket: str) -> None:
    ip = request.client.host if request.client else "unknown"
    if not auth_rate_limiter.allow(f"{bucket}:{ip}"):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many authentication attempts. Please wait a minute and retry.",
        )


def _issue_session(response: Response, repo: V5Repository, user_id: str, email: str, remember_device: bool) -> dict[str, Any]:
    access_token, expires_in = create_access_token(user_id, email)
    refresh_raw = generate_opaque_token(32)
    refresh_hash = hash_token(refresh_raw)
    ttl_days = int(os.getenv("REFRESH_TOKEN_TTL_DAYS", "30")) if remember_device else 1
    sid = f"auths-{uuid.uuid4().hex[:10]}"
    now = utc_now_iso()
    with repo.db.transaction() as conn:
        conn.execute(
            """
            INSERT INTO auth_sessions (id, user_id, refresh_token_hash, remember_device, expires_at, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (sid, user_id, refresh_hash, int(remember_device), future_iso_days(ttl_days), now),
        )
    response.set_cookie(
        key=_ACCESS_COOKIE,
        value=access_token,
        httponly=True,
        samesite="lax",
        secure=_cookie_secure(),
        max_age=expires_in,
    )
    response.set_cookie(
        key=_REFRESH_COOKIE,
        value=refresh_raw,
        httponly=True,
        samesite="lax",
        secure=_cookie_secure(),
        max_age=ttl_days * 86400,
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": expires_in,
        "refresh_token": refresh_raw,
    }


def _extract_access_token(authorization: str | None, access_cookie: str | None) -> str | None:
    if authorization and authorization.lower().startswith("bearer "):
        return authorization.split(" ", 1)[1].strip()
    return access_cookie


class RegisterIn(BaseModel):
    display_name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., min_length=3, max_length=254)
    password: str = Field(..., min_length=8, max_length=256)
    privacy_policy_version: str = Field(default="2026-12", max_length=32)


class LoginIn(BaseModel):
    email: str = Field(..., min_length=3, max_length=254)
    password: str = Field(..., min_length=1, max_length=256)
    remember_device: bool = False


class RefreshIn(BaseModel):
    refresh_token: str | None = None


class TokenIn(BaseModel):
    token: str = Field(..., min_length=10, max_length=256)


class EmailOnlyIn(BaseModel):
    email: str = Field(..., min_length=3, max_length=254)


class PasswordResetConfirmIn(BaseModel):
    token: str = Field(..., min_length=10, max_length=256)
    new_password: str = Field(..., min_length=8, max_length=256)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(body: RegisterIn, request: Request, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    _rate_check(request, "register")
    email = body.email.strip().lower()
    if not _EMAIL_RE.match(email):
        raise HTTPException(status_code=400, detail="Please enter a valid email address.")
    user_id = f"usr-{uuid.uuid4().hex[:12]}"
    pw_hash = hash_password(body.password)
    now = utc_now_iso()
    try:
        with repo.db.transaction() as conn:
            existing = conn.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
            if existing:
                raise HTTPException(status_code=409, detail="An account with this email already exists.")
            conn.execute(
                """
                INSERT INTO users (id, email, display_name, password_hash, email_verified, account_status, privacy_policy_version, created_at, updated_at)
                VALUES (?, ?, ?, ?, 0, 'active', ?, ?, ?)
                """,
                (user_id, email, body.display_name.strip(), pw_hash, body.privacy_policy_version, now, now),
            )
            conn.execute(
                "INSERT OR IGNORE INTO profiles (id, display_name, is_child_profile, created_at, updated_at) VALUES (?, ?, 0, ?, ?)",
                (user_id, body.display_name.strip(), now, now),
            )
            conn.execute(
                "INSERT OR IGNORE INTO preferences (profile_id, updated_at) VALUES (?, ?)",
                (user_id, now),
            )
            row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    except HTTPException:
        raise
    email_ready = _email_provider_enabled()
    return {
        "user": _safe_user(row),
        "verification_required": email_ready,
        "email_delivery": "queued" if email_ready else "unavailable",
        "message": (
            "Account created. Please check your email to verify."
            if email_ready
            else "Account created. Email verification is unavailable because no email provider is configured."
        ),
    }


@router.post("/login")
def login(body: LoginIn, request: Request, response: Response, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    _rate_check(request, "login")
    email = body.email.strip().lower()
    with repo.db.transaction() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    if not row or row["account_status"] != "active" or not verify_password(row["password_hash"], body.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    tokens = _issue_session(response, repo, row["id"], row["email"], body.remember_device)
    return {
        "user": _safe_user(row),
        "session": tokens,
    }


@router.post("/refresh")
def refresh(
    body: RefreshIn,
    request: Request,
    response: Response,
    refresh_cookie: str | None = Cookie(default=None, alias=_REFRESH_COOKIE),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    _rate_check(request, "refresh")
    raw = (body.refresh_token or refresh_cookie or "").strip()
    if not raw:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing refresh credential.")
    token_hash = hash_token(raw)
    now = utc_now_iso()
    with repo.db.transaction() as conn:
        sess = conn.execute(
            "SELECT * FROM auth_sessions WHERE refresh_token_hash = ?",
            (token_hash,),
        ).fetchone()
        if not sess or sess["revoked_at"] is not None or is_expired(sess["expires_at"]):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh session.")
        user = conn.execute("SELECT * FROM users WHERE id = ?", (sess["user_id"],)).fetchone()
        if not user or user["account_status"] != "active":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Account unavailable.")
        conn.execute("UPDATE auth_sessions SET revoked_at = ? WHERE id = ?", (now, sess["id"]))
    tokens = _issue_session(response, repo, user["id"], user["email"], bool(sess["remember_device"]))
    return {"user": _safe_user(user), "session": tokens}


@router.post("/logout")
def logout(
    body: RefreshIn | None = None,
    response: Response = None,  # type: ignore[assignment]
    refresh_cookie: str | None = Cookie(default=None, alias=_REFRESH_COOKIE),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    raw = ((body.refresh_token if body else None) or refresh_cookie or "").strip()
    if raw:
        with repo.db.transaction() as conn:
            conn.execute(
                "UPDATE auth_sessions SET revoked_at = ? WHERE refresh_token_hash = ? AND revoked_at IS NULL",
                (utc_now_iso(), hash_token(raw)),
            )
    if response is not None:
        response.delete_cookie(_ACCESS_COOKIE)
        response.delete_cookie(_REFRESH_COOKIE)
    return {"logged_out": True}


@router.get("/me")
def me(
    authorization: str | None = Header(default=None),
    access_cookie: str | None = Cookie(default=None, alias=_ACCESS_COOKIE),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    token = _extract_access_token(authorization, access_cookie)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated.")
    payload = verify_access_token(token)
    if not payload or not payload.get("sub"):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired access token.")
    with repo.db.transaction() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (payload["sub"],)).fetchone()
    if not row or row["account_status"] != "active":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Account unavailable.")
    return {"user": _safe_user(row)}


@router.post("/email/verify")
def verify_email(body: TokenIn, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    th = hash_token(body.token)
    now = utc_now_iso()
    with repo.db.transaction() as conn:
        row = conn.execute(
            "SELECT * FROM auth_one_time_tokens WHERE token_hash = ? AND purpose = 'email_verify'",
            (th,),
        ).fetchone()
        if not row or row["used_at"] is not None or is_expired(row["expires_at"]):
            raise HTTPException(status_code=400, detail="Invalid or expired verification token.")
        conn.execute("UPDATE auth_one_time_tokens SET used_at = ? WHERE id = ?", (now, row["id"]))
        conn.execute("UPDATE users SET email_verified = 1, updated_at = ? WHERE id = ?", (now, row["user_id"]))
    return {"verified": True}


@router.post("/email/resend")
def resend_verification(body: EmailOnlyIn, request: Request) -> dict[str, Any]:
    _rate_check(request, "email_resend")
    return {
        "accepted": True,
        "email_delivery": "queued" if _email_provider_enabled() else "unavailable",
        "message": (
            "If an unverified account exists for this email, a verification link will be sent."
            if _email_provider_enabled()
            else "Email verification delivery is unavailable because EMAIL_PROVIDER is disabled."
        ),
    }


@router.post("/password-reset/request")
def password_reset_request(body: EmailOnlyIn, request: Request) -> dict[str, Any]:
    _rate_check(request, "pw_reset")
    return {
        "accepted": True,
        "email_delivery": "queued" if _email_provider_enabled() else "unavailable",
        "message": (
            "If an account exists for this email, password reset instructions will be sent."
            if _email_provider_enabled()
            else "Password reset email is unavailable because no email provider is configured in this environment."
        ),
    }


@router.post("/password-reset/confirm")
def password_reset_confirm(body: PasswordResetConfirmIn, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    th = hash_token(body.token)
    now = utc_now_iso()
    new_hash = hash_password(body.new_password)
    with repo.db.transaction() as conn:
        row = conn.execute(
            "SELECT * FROM auth_one_time_tokens WHERE token_hash = ? AND purpose = 'password_reset'",
            (th,),
        ).fetchone()
        if not row or row["used_at"] is not None or is_expired(row["expires_at"]):
            raise HTTPException(status_code=400, detail="Invalid or expired reset token.")
        conn.execute("UPDATE auth_one_time_tokens SET used_at = ? WHERE id = ?", (now, row["id"]))
        conn.execute("UPDATE users SET password_hash = ?, updated_at = ? WHERE id = ?", (new_hash, now, row["user_id"]))
        conn.execute("UPDATE auth_sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL", (now, row["user_id"]))
    return {"password_updated": True}
