# Test Report — CivicSense Access v5.0

Generated: 2026-12-28 (Linux x86_64, GCC 13.3.0, CMake 3.28.3, Python 3.12.16)

## 1. Python FastAPI Backend & Persistence (`pytest`)
Command:
```bash
PYTHONPATH=backend backend/.venv/bin/pytest backend/tests -v
```
Result: **PASSED** (`17 passed, 1 warning in 2.56s`, exit code `0`).

Verified suites:
- `test_v5_full_stack.py` (8 tests): DB health & migrations (`001_v5_relational_schema`), preferences/theme switching + `X-Profile-Id` isolation, Journeys full CRUD + step saving + `409` duplicate guard, Documents CRUD + real readiness %, Reminders transactional completion creating Notification + `unread_count` + mark-all-read, Communication session persistence respecting `store_conversations` consent flag, EvidenceLock search & issue reporting, and **restart persistence across fresh `DatabaseManager` instance**.
- `test_api_and_engines.py` (9 tests): `/healthz`, `/api/v1/status`, BhashaBridge Gujarati detection, Need2Path state machine, Allergy preflight uncertainty, duplicate guard (`201` / `409`), privacy delete confirmation & admin gate, secret redaction, theme tone adaptation + safety rule invariance, theme persistence.

## 2. C++20 Core & Theme Engine (`ctest`)
Command:
```bash
ctest --test-dir build/core-tests --output-on-failure
```
Result: **PASSED** (`2/2`, `civicsense_core_tests` + `civicsense_theme_tests`, `0.02s`, exit code `0`).

## 3. Not Run / External Requirements
- **Qt 6 / QML desktop & Android APK**: Qt 6 SDK and Android SDK/NDK are not installed in this VM.
- **iOS binary**: Requires macOS + Xcode + Qt for iOS.
- **Live Gemini API / Speech / OCR / Push Providers**: Not configured (`DemoProvider` verified and active).
- **ESP32 firmware flash**: ESP-IDF & hardware board not connected.
