from __future__ import annotations

import re
import uuid
from typing import Any

from fastapi import APIRouter, Cookie, Depends, Header, HTTPException, Query, Request, Response, status
from pydantic import BaseModel, Field

from app.api.v1.v5_routes import get_repo
from app.core.auth_security import (
    auth_rate_limiter,
    create_access_token,
    future_iso_days,
    future_iso_minutes,
    generate_opaque_token,
    hash_password,
    hash_token,
    is_expired,
    verify_access_token,
    verify_password,
)
from app.core.config import get_settings
from app.core.email_provider import get_email_provider
from app.core.security import utc_now_iso
from app.repositories.v5_repo import V5Repository

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

_EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
_REFRESH_COOKIE = "civicsense_refresh"
_ACCESS_COOKIE = "civicsense_access"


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
    settings = get_settings()
    access_token, expires_in = create_access_token(user_id, email)
    refresh_raw = generate_opaque_token(32)
    refresh_hash = hash_token(refresh_raw)
    ttl_days = settings.refresh_token_ttl_days if remember_device else 1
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
    secure_cookie = settings.effective_cookie_secure
    response.set_cookie(
        key=_ACCESS_COOKIE,
        value=access_token,
        httponly=True,
        samesite="lax",
        secure=secure_cookie,
        max_age=expires_in,
        path="/",
    )
    response.set_cookie(
        key=_REFRESH_COOKIE,
        value=refresh_raw,
        httponly=True,
        samesite="lax",
        secure=secure_cookie,
        max_age=ttl_days * 86400,
        path="/",
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": expires_in,
        "refresh_token": refresh_raw,
        "remember_device": remember_device,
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
    email_provider = get_email_provider()
    verify_raw: str | None = None

    with repo.db.transaction() as conn:
        existing = conn.execute("SELECT id FROM users WHERE LOWER(email) = ?", (email,)).fetchone()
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
            """
            INSERT INTO profiles (id, display_name, is_child_profile, created_at, updated_at)
            VALUES (?, ?, 0, ?, ?)
            ON CONFLICT (id) DO NOTHING
            """,
            (user_id, body.display_name.strip(), now, now),
        )
        conn.execute(
            """
            INSERT INTO preferences (profile_id, updated_at)
            VALUES (?, ?)
            ON CONFLICT (profile_id) DO NOTHING
            """,
            (user_id, now),
        )
        if email_provider.enabled:
            verify_raw = generate_opaque_token(24)
            conn.execute(
                """
                INSERT INTO auth_one_time_tokens (id, user_id, purpose, token_hash, expires_at, created_at)
                VALUES (?, ?, 'email_verify', ?, ?, ?)
                """,
                (f"ott-{uuid.uuid4().hex[:10]}", user_id, hash_token(verify_raw), future_iso_minutes(60 * 24), now),
            )
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

    delivery_status = "unavailable"
    message = "Account created. Email verification is unavailable because no email provider is configured."
    if email_provider.enabled and verify_raw:
        settings = get_settings()
        link = f"{settings.app_base_url.rstrip('/')}/?verify_token={verify_raw}"
        em = email_provider.send(
            email,
            "Verify your CivicSense Access email",
            f"Hello {body.display_name.strip()},\n\nVerify your email using this token or link:\n{link}\n\nThis link expires in 24 hours.",
        )
        delivery_status = em.delivery
        message = (
            "Account created. Verification email sent."
            if em.delivery == "sent"
            else "Account created, but verification email could not be delivered right now."
        )

    return {
        "user": _safe_user(row),
        "verification_required": email_provider.enabled,
        "email_delivery": delivery_status,
        "message": message,
    }


@router.post("/login")
def login(body: LoginIn, request: Request, response: Response, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    _rate_check(request, "login")
    email = body.email.strip().lower()
    with repo.db.transaction() as conn:
        row = conn.execute("SELECT * FROM users WHERE LOWER(email) = ?", (email,)).fetchone()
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
        response.delete_cookie(_ACCESS_COOKIE, path="/")
        response.delete_cookie(_REFRESH_COOKIE, path="/")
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
def resend_verification(body: EmailOnlyIn, request: Request, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    _rate_check(request, "email_resend")
    provider = get_email_provider()
    if not provider.enabled:
        return {
            "accepted": False,
            "email_delivery": "unavailable",
            "message": "Email verification delivery is unavailable because no email provider is configured.",
        }
    email = body.email.strip().lower()
    raw_tok: str | None = None
    with repo.db.transaction() as conn:
        user = conn.execute("SELECT id, display_name, email_verified FROM users WHERE LOWER(email) = ?", (email,)).fetchone()
        if user and not bool(user["email_verified"]):
            raw_tok = generate_opaque_token(24)
            conn.execute(
                "INSERT INTO auth_one_time_tokens (id, user_id, purpose, token_hash, expires_at, created_at) VALUES (?, ?, 'email_verify', ?, ?, ?)",
                (f"ott-{uuid.uuid4().hex[:10]}", user["id"], hash_token(raw_tok), future_iso_minutes(60 * 24), utc_now_iso()),
            )
    if raw_tok:
        settings = get_settings()
        provider.send(
            email,
            "Verify your CivicSense Access email",
            f"Verify your email using this link:\n{settings.app_base_url.rstrip('/')}/?verify_token={raw_tok}\nExpires in 24 hours.",
        )
    return {
        "accepted": True,
        "email_delivery": "sent",
        "message": "If an unverified account exists for this email, a verification link has been sent.",
    }


@router.post("/password-reset/request")
def password_reset_request(body: EmailOnlyIn, request: Request, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    _rate_check(request, "pw_reset")
    provider = get_email_provider()
    if not provider.enabled:
        return {
            "accepted": False,
            "email_delivery": "unavailable",
            "message": "Password reset email is unavailable because no email provider is configured in this environment.",
        }
    email = body.email.strip().lower()
    raw_tok: str | None = None
    with repo.db.transaction() as conn:
        user = conn.execute("SELECT id FROM users WHERE LOWER(email) = ?", (email,)).fetchone()
        if user:
            raw_tok = generate_opaque_token(24)
            conn.execute(
                "INSERT INTO auth_one_time_tokens (id, user_id, purpose, token_hash, expires_at, created_at) VALUES (?, ?, 'password_reset', ?, ?, ?)",
                (f"ott-{uuid.uuid4().hex[:10]}", user["id"], hash_token(raw_tok), future_iso_minutes(30), utc_now_iso()),
            )
    if raw_tok:
        settings = get_settings()
        provider.send(
            email,
            "Reset your CivicSense Access password",
            f"Use this one-time link to reset your password (expires in 30 minutes):\n{settings.app_base_url.rstrip('/')}/?reset_token={raw_tok}",
        )
    return {
        "accepted": True,
        "email_delivery": "sent",
        "message": "If an account exists for this email, password reset instructions have been sent.",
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


@router.delete("/account")
def delete_account(
    confirm: bool = Query(default=False),
    response: Response = None,  # type: ignore[assignment]
    authorization: str | None = Header(default=None),
    access_cookie: str | None = Cookie(default=None, alias=_ACCESS_COOKIE),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if not confirm:
        raise HTTPException(status_code=400, detail="Explicit confirmation required (?confirm=true).")
    token = _extract_access_token(authorization, access_cookie)
    payload = verify_access_token(token) if token else None
    if not payload or not payload.get("sub"):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required.")
    uid = str(payload["sub"])
    with repo.db.transaction() as conn:
        conn.execute("DELETE FROM users WHERE id = ?", (uid,))
        conn.execute("DELETE FROM profiles WHERE id = ?", (uid,))
    if response is not None:
        response.delete_cookie(_ACCESS_COOKIE, path="/")
        response.delete_cookie(_REFRESH_COOKIE, path="/")
    return {"deleted": True, "user_id": uid}
