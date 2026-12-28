# Authentication Architecture — CivicSense Access

Implemented in [`backend/app/core/auth_security.py`](../backend/app/core/auth_security.py) and [`backend/app/api/v1/auth_routes.py`](../backend/app/api/v1/auth_routes.py) with Migration `003_auth_tables`.

## Endpoints
- `POST /api/v1/auth/register` — Argon2id hashing (`argon2-cffi==23.1.0`), creates isolated profile & preferences, rejects duplicate email (`409`).
- `POST /api/v1/auth/login` — Rate-limited, generic `401 Invalid email or password.`, issues short-lived HMAC access token + rotated refresh token (`HttpOnly`, `SameSite=Lax` cookie).
- `POST /api/v1/auth/refresh` — Verifies hashed refresh token, revokes old session, issues new rotated pair.
- `POST /api/v1/auth/logout` — Idempotently revokes session and clears cookies.
- `GET  /api/v1/auth/me` — Returns strictly safe user fields (no password hash or tokens).
- `POST /api/v1/auth/email/verify` / `resend` — Single-use hashed token verify; truthfully reports `email_delivery: "unavailable"` when `EMAIL_PROVIDER=disabled`.
- `POST /api/v1/auth/password-reset/request` / `confirm` — Non-enumerating response; single-use hashed token revokes all active sessions.
