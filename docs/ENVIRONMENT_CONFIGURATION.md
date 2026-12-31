# Environment Configuration Reference — CivicSense Access

Copy `.env.example` to `.env` for local development. **Never commit `.env`, API keys, keystores, or database files.**

| Variable | Required in Production | Example / Default | Purpose |
|---|---|---|---|
| `APP_ENV` | Yes | `production` | Controls strict fail-closed security (`development` \| `preview` \| `production`). |
| `APP_BASE_URL` | Yes | `https://civicsense-access.vercel.app` | Public HTTPS origin used in email verification/reset links. |
| `CORS_ORIGINS` | Yes | `https://civicsense-access.vercel.app` | Comma-separated allowed browser origins. |
| `DATABASE_URL` | **Yes** | `postgresql://user:pass@host:6543/postgres?sslmode=require` | Persistent PostgreSQL connection URL (Supabase or Neon). Local dev uses `sqlite:///./civicsense_local.db`. Production **refuses** SQLite unless `ALLOW_SQLITE_IN_PRODUCTION=true`. |
| `ALLOW_SQLITE_IN_PRODUCTION` | No | `false` | Emergency override only; **never** use for durable serverless production. |
| `AUTH_SIGNING_KEY` | **Yes** | 32+ random characters | HMAC signing key for short-lived access tokens. App fails closed in production if missing or placeholder. |
| `ACCESS_TOKEN_TTL_MINUTES` | No | `15` | Lifetime of issued access tokens. |
| `REFRESH_TOKEN_TTL_DAYS` | No | `30` | Lifetime of rotated refresh sessions when "Remember this device" is checked. |
| `COOKIE_SECURE` | No | auto (`true` in production) | Forces `Secure` flag on HttpOnly auth cookies. |
| `GUEST_MODE_ENABLED` | No | `true` | Enables restricted `guest-demo` preview scope (cannot access private authenticated accounts). |
| `AI_PROVIDER` | No | `demo` | `demo` (deterministic grounded fallback) or `gemini`. |
| `GEMINI_API_KEY` | Only if `AI_PROVIDER=gemini` | — | Server-side only; never exposed to browser or Android APK. |
| `GEMINI_MODEL` | No | `gemini-2.5-flash` | Gemini model identifier. |
| `SPEECH_PROVIDER` | No | `demo` | Optional server-side speech provider status. |
| `OCR_PROVIDER` | No | `demo` | Optional OCR provider status (UI displays unavailable when `demo`). |
| `EMAIL_PROVIDER` | No | `disabled` | `disabled` \| `resend` \| `smtp`. When `disabled`, auth endpoints honestly report `email_delivery: "unavailable"`. |
| `EMAIL_FROM` | If email enabled | `CivicSense Access <no-reply@example.com>` | Sender address. |
| `RESEND_API_KEY` | If `EMAIL_PROVIDER=resend` | — | Resend API secret. |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `SMTP_USE_TLS` | If `EMAIL_PROVIDER=smtp` | `587` / `true` | SMTP relay settings. |
| `ADMIN_ACCESS_TOKEN` | No | empty (disabled) | Separate constant-time checked token for `GET /api/v1/admin/audit`. |
| `APK_DOWNLOAD_URL` | No | GitHub Release asset URL | Enables direct APK download button in **My Space → Android App**. |
| `APK_VERSION`, `APK_BUILD_TYPE`, `APK_ARCH`, `APK_SIZE_LABEL`, `APK_SHA256`, `APK_RELEASE_NOTES` | No | — | Metadata shown on the web Android download card. |

## Native Android Configuration

Pass `-DefaultApiUrl "https://your-deployment.vercel.app"` to `scripts/build_android.ps1` (sets `-DCIVICSENSE_DEFAULT_API_URL=...` at compile time). Users/testers can also override the URL at runtime inside the app under **Sign In → Configure backend URL** or **My Space → Backend API Endpoint**.
