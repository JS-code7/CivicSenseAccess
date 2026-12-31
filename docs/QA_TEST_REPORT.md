# QA Test Report — CivicSense Access

**Date:** 2026-12-31  
**Branch:** `feature/civicsense-production-launch` (based on `origin/feature/android-apk-build-qt612` / `b1d79ce`)  
**Environment:** Windows 11, Python 3.13.3 (`backend/.venv`), Node.js 22.14.0, GCC 15.1.0 (Qt MinGW), Qt 6.12.1 Android `arm64-v8a`, Android NDK `30.0.16248370`, Build-Tools `37.0.0`, Vercel CLI 55.0.0

---

## 1. Backend Automated Tests (`pytest`)

Command:
```powershell
Set-Location backend
.venv\Scripts\python.exe -m pytest -v --confcutdir=tests
```

Result: **PASSED — 25 passed, 0 failed, 1 deprecation warning (6.92s)**

### Fixes Found & Applied During Testing
- Initial run failed 1/25 (`test_postgres_url_parsing_and_prod_fail_closed`): `_translate_placeholders()` in `backend/app/db/database.py` did not escape literal `%` inside single-quoted SQL literals for `psycopg`. Fixed to escape `%` -> `%%` everywhere in PostgreSQL queries, then re-ran full suite: **25/25 passed**.
- Installed missing `argon2-cffi==23.1.0` and `psycopg[binary]>=3.2.0` into `backend/.venv`.
- Added `backend/pytest.ini` (`testpaths = tests`, `pythonpath = .`, `cache_dir = .pytest_cache`) so pytest doesn't walk into OneDrive junctions on Windows.

### Coverage Highlights
- `tests/test_api_and_engines.py` (9 passed): `/healthz`, `/api/v1/status`, Gujarati detection, Need2Path state machine, allergy preflight uncertainty, duplicate journey guard, privacy deletion confirmation, admin gate, secret redaction, theme tone adaptation + safety invariance, theme persistence.
- `tests/test_auth_v6.py` (4 passed): Argon2id register/login/me/refresh rotation/logout, unauthenticated `/me`, honest `email_delivery: "unavailable"`, single-use password reset revoking sessions, static illustration serving.
- `tests/test_security_and_postgres.py` (4 passed): **cross-user isolation across journeys/documents/reminders/health/everyday/privacy**, forged `X-Profile-Id` rejected with `403`, per-profile idempotency key isolation, cascading account deletion, `APP_ENV=production` fail-closed DB validation, `postgres://` normalization & placeholder escaping, modular web static assets & `/api/v1/release/android`.
- `tests/test_v5_full_stack.py` (8 passed): DB health & migrations `001`–`004`, authenticated profile isolation, journey pause/resume/step/complete/delete, document CRUD & readiness %, reminder completion creating notifications & archive, conversation persistence consent toggle, EvidenceLock search/report, restart persistence across fresh `DatabaseManager`.

---

## 2. C++20 Core & Theme Tests (`ctest`)

Command:
```powershell
cmake --preset core-tests "-DCMAKE_CXX_COMPILER=C:/Qt/Tools/mingw1510_64/bin/g++.exe" "-DCMAKE_C_COMPILER=C:/Qt/Tools/mingw1510_64/bin/gcc.exe"
cmake --build --preset core-tests --parallel
$env:PATH = "C:\Qt\Tools\mingw1510_64\bin;" + $env:PATH
ctest --preset core-tests
```

Result: **PASSED — 2/2 (100%) in 0.37s**
- `civicsense_core_tests`: Passed (0.33s)
- `civicsense_theme_tests`: Passed (0.03s)

*(Note: Initial `ctest` run hit `0xc0000139` because legacy `C:\MinGW\bin` shadowed Qt MinGW's `libstdc++-6.dll`; resolved by prepending `C:\Qt\Tools\mingw1510_64\bin` to `PATH`.)*

---

## 3. Frontend JavaScript Syntax & Local HTTP E2E Smoke

- `node --check backend/app/static/js/api.js` — **PASSED**
- `node --check backend/app/static/js/app.js` — **PASSED**
- Local `uvicorn` route verification: `200 OK` on `/`, `/docs`, `/healthz`, `/api/v1/status`, `/api/v1/health/db`, `/api/v1/release/android`, `/static/css/civicsense.css`, `/static/js/api.js`, `/static/js/app.js`, `/static/civic-community-illustration.webp`.
- Live HTTP E2E flow against local server (temporary `_browser_qa.db`, deleted afterward):
  - `POST /api/v1/auth/register` & `POST /api/v1/auth/login` — **PASSED**
  - `PUT /api/v1/preferences` (`kids_play`, `hi`, `font_scale=1.1`) — **PASSED**
  - `POST /api/v1/journeys` + step 0 completion — **PASSED**
  - `POST /api/v1/documents` + dashboard readiness `100%` — **PASSED**
  - `POST /api/v1/reminders` + complete -> unread notification `1` -> mark all read — **PASSED**
  - `POST /api/v1/communication/send` -> `DemoProvider` with `DEMO-GOV-001` — **PASSED**
  - `POST /api/v1/health/allergy-preflight` -> `Declared allergen found` — **PASSED**
  - `GET /api/v1/aac/phrases` -> 6 phrases — **PASSED**
  - `POST /api/v1/auth/logout` — **PASSED**

### Interactive Chrome Browser QA Status
- **BLOCKED (Not Run):** The `browser` subagent could not attach to Chrome (`DevToolsActivePort` not found — Chrome remote debugging not enabled on this machine). Visual screenshot & interactive browser DOM testing should be performed once Chrome remote debugging is enabled.

---

## 4. Supabase PostgreSQL 17.12 Verification

- Project created: `civicsense-access` (`enbrfxyvpsvfngtzinvd`, `ap-south-1`, `ACTIVE_HEALTHY`, Postgres `17.12.0.012`).
- Schema migration `civicsense_initial_schema`: **Applied cleanly (`success: true`)**.
- Verified `schema_migrations` rows: `001_v5_relational_schema`, `002_audit_events_profile_id`, `003_auth_tables`, `004_unified_profile_isolation`.
- RLS lockdown migration `enable_rls_lockdown`: **Applied cleanly (`success: true`)**.
- Security advisor (`get_advisors`): **0 errors / 0 warnings** (18 intentional `INFO` notices for RLS enabled with no public PostgREST policies).

---

## 5. Live Vercel Deployment Verification

- **URL:** https://civicsense-access.vercel.app
- **Deployment ID:** `dpl_CJUAk7pcAF6y2M5K49GrueahsLH9` (READY, Python 3.12 FastAPI auto-detected from `pyproject.toml`)
- Verified HTTP checks:
  - `200 /`
  - `200 /static/css/civicsense.css`
  - `200 /static/js/api.js`
  - `200 /static/js/app.js`
  - `200 /static/civic-community-illustration.webp`
  - `503 /healthz` (`{"status":"error","detail":"unable to open database file"}`) — **expected until `DATABASE_URL` and `AUTH_SIGNING_KEY` are configured in Vercel Environment Variables.** Production DB persistence is **NOT yet active** on Vercel.

---

## 6. Native Android APK Build & Static Verification

Command:
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\build_android.ps1 `
  -QtAndroidDir "C:\Qt\6.12.1\android_arm64_v8a" `
  -QtHostPath "C:\Qt\6.12.1\mingw_64" `
  -AndroidSdkDir "C:\Users\Jeet soni\AppData\Local\Android\Sdk" `
  -AndroidNdkDir "C:\Users\Jeet soni\AppData\Local\Android\Sdk\ndk\30.0.16248370" `
  -JdkDir "C:\Program Files\Android\Android Studio\jbr" `
  -BuildType Debug `
  -DefaultApiUrl "https://civicsense-access.vercel.app"
```

Result: **BUILD SUCCESSFUL (73/73 CMake targets + Gradle `assembleDebug` in 27s)**
- **Output Path:** `artifacts/android/CivicSenseAccess-debug-arm64-v8a.apk`
- **Architecture:** `arm64-v8a`
- **Build Type:** `Debug` (testing build, NOT signed production release)
- **File Size:** `65.69 MB`
- **SHA-256:** `1fd18c8b90333996b7fa1f45d75c5cefbd9d497bddbd9a467ede72d6e9bc40d7`
- **Signature (`apksigner verify --print-certs`):** Valid V2 debug signature (`CN=Android Debug`, cert SHA-256 `a2f281d500db36a69bff9a1e3d442628e9e56a1ebb21d154252e0ddd95bc5aad`)
- **Package (`aapt2 dump badging`):** `org.qtproject.example.civicsense_app` (`minSdkVersion=28`, `targetSdkVersion=37`, `INTERNET`, `ACCESS_NETWORK_STATE`, `WRITE_EXTERNAL_STORAGE`)
- **Device Testing (`adb devices`):** **Not device-tested** (no physical device or emulator connected).
