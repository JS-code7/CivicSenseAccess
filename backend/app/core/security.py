from __future__ import annotations

import hashlib
import hmac
import re
from datetime import datetime, timezone
from fastapi import Header, HTTPException, status
from app.core.config import get_settings

_SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
    re.compile(r"re_[0-9A-Za-z_]{16,}"),
    re.compile(r"(?i)(api[_-]?key|token|secret|password)\s*[:=]\s*['\"]?[^\s'\"]+"),
]


def redact_sensitive(text: str) -> str:
    """Strip common API key, token, or password patterns before logging."""
    redacted = text
    for pattern in _SECRET_PATTERNS:
        redacted = pattern.sub("[REDACTED]", redacted)
    return redacted


def hash_identifier(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def require_admin_token(x_admin_token: str | None = Header(default=None)) -> None:
    """Enforce separate role-restricted access for admin routes using constant-time comparison."""
    settings = get_settings()
    if not settings.admin_access_token:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Admin console is disabled until ADMIN_ACCESS_TOKEN is configured server-side.",
        )
    if not x_admin_token or not hmac.compare_digest(x_admin_token, settings.admin_access_token):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: valid admin access token required.",
        )
