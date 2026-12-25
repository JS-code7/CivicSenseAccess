# Test Report — CivicSense Access v2.0

Generated: 2026-12-25 (Linux x86_64, GCC 13.3.0, CMake 3.28.3, Python 3.12.16)

## 1. C++20 Core Library & Unit Tests (`ctest`)
Command:
```bash
cmake -S . -B build/core-tests -G Ninja -DBUILD_QT_APP=OFF -DBUILD_TESTS=ON
cmake --build build/core-tests
ctest --test-dir build/core-tests --output-on-failure
```
Result: **PASSED** (`1/1 Test #1: civicsense_core_tests ... Passed 0.01 sec`, exit code 0).

Covers:
- BhashaBridge Gujarati UTF-8 script detection
- Need2Path deterministic classification & state transition guard
- EvidenceLock citation retrieval (`DEMO-GOV-001`)
- DocSense checklist readiness calculation
- HealthSafetyEngine allergy uncertainty verdicts (`Declared allergen found`, `May contain`, `Unable to verify`)
- AccessCore font scale clamping & AAC phrase catalog
- Emergency confirmation requirement

## 2. Python FastAPI Backend (`pytest`)
Command:
```bash
PYTHONPATH=backend backend/.venv/bin/pytest backend/tests -v
```
Result: **PASSED** (`7 passed, 1 warning in 0.98s`, exit code 0).
(Note: Initial run caught an in-memory SQLite connection reuse bug in `LocalDomainStore(":memory:")`; fixed immediately and re-verified.)

## 3. Not Run (Toolchain / Host Limitations)
- **Qt 6 / QML desktop executable (`civicsense_app`)**: Qt 6 SDK is not installed in this VM.
- **Android APK build**: Qt for Android, Android SDK, NDK, and JDK are not installed in this VM.
- **iOS build**: Requires macOS + Xcode + Qt for iOS.
- **Live Gemini API test**: `GEMINI_API_KEY` not configured; `DemoProvider` tested and active.
- **ESP32 hardware flash/build**: ESP-IDF not installed; no hardware pinouts/board connected.
