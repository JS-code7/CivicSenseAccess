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

_ph = PasswordHasher()

# Ephemeral dev fallback signing key if AUTH_SIGNING_KEY is unset (fail-closed in production)
_DEV_FALLBACK_KEY = secrets.token_urlsafe(48)


def _signing_key() -> bytes:
    key = os.getenv("AUTH_SIGNING_KEY", "").strip()
    app_env = os.getenv("APP_ENV", "development").lower()
    if key and not key.startswith("replace-with-"):
        return key.encode("utf-8")
    if app_env == "production":
        raise RuntimeError("AUTH_SIGNING_KEY must be configured in production.")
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
    minutes = ttl_minutes or int(os.getenv("ACCESS_TOKEN_TTL_MINUTES", "10"))
    exp = int(time.time()) + minutes * 60
    payload = {"sub": user_id, "email": email, "exp": exp, "iat": int(time.time())}
    body = base64.urlsafe_b64encode(json.dumps(payload, separators=(",", ":")).encode("utf-8")).rstrip(b"=")
    sig = base64.urlsafe_b64encode(hmac.new(_signing_key(), body, hashlib.sha256).digest()).rstrip(b"=")
    return f"{body.decode()}.{sig.decode()}", minutes * 60


def verify_access_token(token: str) -> dict | None:
    try:
        parts = token.split(".")
        if len(parts) != 2:
            return None
        body_b64, sig_b64 = parts
        expected = base64.urlsafe_b64encode(
            hmac.new(_signing_key(), body_b64.encode("ascii"), hashlib.sha256).digest()
        ).rstrip(b"=").decode("ascii")
        if not hmac.compare_digest(sig_b64, expected):
            return None
        padded = body_b64 + "=" * (-len(body_b64) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded))
        if int(payload.get("exp", 0)) < int(time.time()):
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
        return datetime.fromisoformat(iso_timestamp) <= datetime.now(timezone.utc)
    except Exception:
        return True


class SlidingWindowRateLimiter:
    """Lightweight in-memory per-key rate limiter for auth endpoints."""

    def __init__(self, max_requests: int = 20, window_seconds: int = 60) -> None:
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
