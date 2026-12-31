from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import secrets
import time
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError

from app.core.config import get_settings

_ph = PasswordHasher()

# Stable per-process dev fallback when AUTH_SIGNING_KEY is unset outside production
_DEV_FALLBACK_KEY = secrets.token_urlsafe(48)
_TOKEN_ISSUER = "civicsense-access"


def _signing_key() -> bytes:
    settings = get_settings()
    key = (os.getenv("AUTH_SIGNING_KEY") or settings.auth_signing_key or "").strip()
    is_prod = (os.getenv("APP_ENV") or settings.app_env or "development").strip().lower() == "production"
    if key and not key.startswith("replace-with-") and len(key) >= 16:
        return key.encode("utf-8")
    if is_prod:
        raise RuntimeError(
            "AUTH_SIGNING_KEY must be configured (at least 16 random characters) when APP_ENV=production."
        )
    return _DEV_FALLBACK_KEY.encode("utf-8")


def hash_password(password: str) -> str:
    return _ph.hash(password)


def verify_password(password_hash: str, password: str) -> bool:
    try:
        return _ph.verify(password_hash, password)
    except (VerifyMismatchError, InvalidHashError, Exception):
        return False


def generate_opaque_token(nbytes: int = 32) -> str:
    return secrets.token_urlsafe(nbytes)


def hash_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def create_access_token(user_id: str, email: str, ttl_minutes: int | None = None) -> tuple[str, int]:
    settings = get_settings()
    minutes = ttl_minutes if ttl_minutes is not None else settings.access_token_ttl_minutes
    now_i = int(time.time())
    exp = now_i + minutes * 60
    payload = {
        "iss": _TOKEN_ISSUER,
        "sub": user_id,
        "email": email,
        "iat": now_i,
        "exp": exp,
        "jti": secrets.token_hex(8),
    }
    body = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":")).encode("utf-8")).rstrip(b"=")
    sig = base64.urlsafe_b64encode(hmac.new(_signing_key(), body, hashlib.sha256).digest()).rstrip(b"=")
    return f"{body.decode()}.{sig.decode()}", minutes * 60


def verify_access_token(token: str) -> dict | None:
    try:
        parts = token.split(".")
        if len(parts) != 2:
            return None
        body_b64, sig_b64 = parts
        expected = (
            base64.urlsafe_b64encode(
                hmac.new(_signing_key(), body_b64.encode("ascii"), hashlib.sha256).digest()
            )
            .rstrip(b"=")
            .decode("ascii")
        )
        if not hmac.compare_digest(sig_b64, expected):
            return None
        padded = body_b64 + "=" * (-len(body_b64) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded))
        if payload.get("iss") != _TOKEN_ISSUER:
            return None
        if int(payload.get("exp", 0)) <= int(time.time()):
            return None
        return payload
    except Exception:
        return None


def future_iso_days(days: int) -> str:
    return (datetime.now(timezone.utc) + timedelta(days=days)).isoformat()


def future_iso_minutes(minutes: int) -> str:
    return (datetime.now(timezone.utc) + timedelta(minutes=minutes)).isoformat()


def is_expired(iso_timestamp: str) -> bool:
    try:
        dt = datetime.fromisoformat(iso_timestamp)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt <= datetime.now(timezone.utc)
    except Exception:
        return True


class SlidingWindowRateLimiter:
    """In-memory per-key sliding-window rate limiter for auth endpoints.

    Note: In serverless multi-instance deployments, pair with platform-level WAF/edge rate limits.
    """

    def __init__(self, max_requests: int = 25, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        bucket = self._hits[key]
        while bucket and now - bucket[0] > self.window_seconds:
            bucket.popleft()
        if len(bucket) >= self.max_requests:
            return False
        bucket.append(now)
        return True

    def reset(self) -> None:
        self._hits.clear()


auth_rate_limiter = SlidingWindowRateLimiter(max_requests=25, window_seconds=60)
