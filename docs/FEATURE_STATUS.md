# Feature Status Matrix — CivicSense Access

Updated: 2026-12-31 (`feature/civicsense-production-launch`)

| Feature | Status | Notes |
| --- | --- | --- |
| Six-engine orchestrator (C++20 & Python) | **Fully implemented and tested** | BhashaBridge, Need2Path, EvidenceLock, DocSense, AccessCore, CivicPulse |
| Authentication (Argon2id + rotated refresh + logout) | **Fully implemented and tested** | Server-side token validation; `X-Profile-Id` spoofing blocked (`401`/`403`) |
| Cross-user data isolation | **Fully implemented and tested** | Verified across journeys, documents, reminders, health, everyday, privacy export/delete |
| Database adapter (SQLite dev + PostgreSQL prod) | **Implemented & schema verified** | Supabase Postgres 17.12 (`enbrfxyvpsvfngtzinvd`) migrated + RLS enabled; needs `DATABASE_URL` env var in Vercel |
| Web Application (modular zero-CDN CSS/JS) | **Implemented & deployed (Vercel)** | Live at https://civicsense-access.vercel.app; interactive Chrome DevTools check blocked (no remote debugging port) |
| Three Experience Themes | **Fully implemented and tested** | Kids Play & Discover, Everyday Life, Wonderland (persistent across web & native Qt/QML) |
| AccessCore Accessibility Controls | **Fully implemented** | Font scale, light/dark/system, high contrast, reduced motion/transparency, simple language, card density |
| DocSense Document Readiness | **Fully implemented (metadata)** | OCR honestly marked unavailable/demo; permanent binary uploads need external object storage |
| CivicPulse Reminders & Notifications | **Fully implemented (in-app)** | Persistent in-app inbox; OS push delivery not configured |
| `AIProvider` + `DemoProvider` fallback | **Fully implemented and tested** | Deterministic grounded fallback active offline/without API keys |
| `GeminiProvider` adapter | **Requires an external provider** | Needs server-side `GEMINI_API_KEY` and `AI_PROVIDER=gemini` |
| Email verification / password reset | **Requires an external provider** | `ResendEmailProvider` & `SmtpEmailProvider` ready; honestly reports `unavailable` when `EMAIL_PROVIDER=disabled` |
| Government official service packs | **Demo implementation** | Synthetic `DEMO-GOV-001` only; no official portal submission |
| Allergy preflight | **Fully implemented (text match)** | Uncertainty-safe verdicts; never guarantees food safety |
| Emergency `tel:112` flow | **Fully implemented (user-initiated)** | Requires explicit confirmation; no auto-dispatch |
| Native Qt 6.12 / QML Android app | **Implemented & built (not device-tested)** | Real `QNetworkAccessManager` HTTPS auth & sync; `CivicSenseAccess-debug-arm64-v8a.apk` (65.69 MB) built & `apksigner` verified |
| Signed Android Release APK | **Not implemented (needs keystore)** | Private release keystore required outside Git |
| HealthKit / Health Connect | **Requires an external provider** | Not connected |
| Speech / OCR providers | **Demo implementation** | Browser Web Speech API optional on web; server providers require keys |
| ESP32 firmware & EEG Research | **Demo implementation** | Scaffold / closed-vocabulary simulation only |
| GitHub Actions CI | **Implemented** | `.github/workflows/ci.yml` (pytest, C++20 CTest, JS syntax, secret hygiene) |
