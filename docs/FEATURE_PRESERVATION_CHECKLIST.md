# CivicSense Access — Feature Preservation Checklist

Verified against actual source code on `feature/civicsense-uiux-redesign` (`8ee2364`). Every existing feature and backend API endpoint remains intact and connected after this transformation.

| Domain | Route / Feature | Backend Endpoint | Status |
|---|---|---|---|
| Entry & Overview | Public editorial Landing Page, Splash readiness check | `/`, `/healthz`, `/api/v1/status`, `/api/v1/health/db` | Preserved & Upgraded |
| Authentication | Register, Login, Remember Device, Refresh rotation, Logout, Me, Password Reset, Email Verify, Account Delete | `/api/v1/auth/*` | Preserved |
| Guest Scope | Restricted `guest-demo` preview (isolated from private users) | `resolve_identity()` | Preserved |
| Dashboard | Live KPIs, readiness donut, recent journeys, upcoming reminders, runtime status | `/api/v1/dashboard/summary` | Preserved & Upgraded |
| BhashaBridge | EN/HI/GU detection, editable transcript, voice input status, session history, consent toggle, Demo/Gemini AI | `/api/v1/communication/*`, `/api/v1/assistant` | Preserved |
| Need2Path (Multi-Step Wizard) | Service guides, journey creation, idempotency guard, **Step 1 → Step 2 → Step 3 Review & Confirm wizard**, pause/resume/complete/cancel/delete | `/api/v1/journeys*`, `/api/v1/government/services` | Preserved & Upgraded |
| EvidenceLock | Approved demo registry, search, freshness/dates, copyable source ID, issue report | `/api/v1/evidence/*`, `/api/v1/sources` | Preserved & Upgraded |
| DocSense | Document metadata CRUD, search, category filter, required/optional, expiry badges, readiness %, honest OCR status | `/api/v1/documents*` | Preserved |
| Health & Wellness | Medications, appointments, allergies, uncertainty-safe Allergy Preflight, non-diagnostic disclaimers | `/api/v1/health/*` | Preserved |
| Everyday Life | Bills, daily tasks, find-my-object notes (offline, no fake payments) | `/api/v1/everyday/*` | Preserved |
| AAC Communication | Multilingual large-tile phrase board, spotlight modal, explicit TTS confirmation | `/api/v1/aac/phrases` | Preserved |
| CivicPulse | Persistent in-app notifications (Unread/Read groups, category filter, mark read/all, archive, delete), reminders with repeat & quiet hours | `/api/v1/notifications*`, `/api/v1/reminders*` | Preserved & Upgraded |
| AccessCore & Themes | 3 distinct Experience Themes (`everyday_life`, `kids_play`, `wonderland`), Light/Dark/System, Glass/Solid/High Contrast, font scale, reduced motion/transparency, simple language, density, Cinematic Motion | `/api/v1/preferences`, `/api/v1/accessibility`, `/api/v1/experiences`, `/api/v1/theme` | Preserved & Upgraded |
| My Space & Privacy | Profile edit, emergency contact, consent, JSON data export, explicit-confirm wipe, devices status, Android APK download metadata | `/api/v1/profile`, `/api/v1/consent`, `/api/v1/privacy/*`, `/api/v1/devices`, `/api/v1/release/android` | Preserved |
| Emergency & EEG | High-clarity `tel:112` confirmation (no burn effect); EEG closed-vocabulary simulation clearly labelled | Client-confirmed `tel:112`, local simulation | Preserved |
| Native Android (Qt 6.12 / QML) | Real `QNetworkAccessManager` auth & sync, `PageBurnOverlay`, Onboarding carousel, Quick-Action sheet, Step 3 journey wizard, 3-theme preview gallery | FastAPI HTTPS (`https://civicsense-access.vercel.app`) | Preserved & Upgraded |
| Admin Audit | Constant-time token-gated audit log | `GET /api/v1/admin/audit` | Preserved |
