# CivicSense Access

*One app. Six intelligent engines. One connected citizen journey.*

Inclusive, offline-first citizen-assistance platform built with:
- **Native mobile app**: C++20 / Qt 6.12 LTS / Qt Quick & QML (`native/`)
- **AI & orchestration backend**: Python 3.12 / FastAPI / Pydantic / SQLite (`backend/`)
- **Optional embedded firmware**: C / ESP-IDF scaffold (`firmware/esp32/`)
- **Build system**: CMake + CMakePresets (`CMakeLists.txt`, `CMakePresets.json`)

> **Important status note**: See [`docs/FEATURE_STATUS.md`](docs/FEATURE_STATUS.md) and [`docs/TEST_REPORT.md`](docs/TEST_REPORT.md) for the exact breakdown of **Implemented**, **Demo**, **Requires Integration**, and **Not Implemented** capabilities. No official government eligibility, clinical diagnosis, or live dispatch claims are made by this repository.

## Quick Start

### 1. Python FastAPI backend (Linux/macOS)
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp ../.env.example .env
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
API docs: `http://127.0.0.1:8000/docs`

On Windows PowerShell, use `scripts/setup_backend.ps1`.

### 2. Run Backend Tests
```bash
cd backend
pytest -v
```

### 3. Build C++ Core & Unit Tests (no Qt required)
```bash
cmake -S . -B build/core -DBUILD_QT_APP=OFF
cmake --build build/core
ctest --test-dir build/core --output-on-failure
```

### 4. Build Qt 6 / QML Desktop or Mobile App
Requires Qt 6 (reference baseline: Qt 6.12 LTS) with `Quick`, `QuickControls2`, `QuickEffects`, `Sql`, and `Network` modules:
```bash
cmake --preset desktop-qt -DCMAKE_PREFIX_PATH=/path/to/qt6
cmake --build --preset desktop-qt
```
For Android and iOS build steps, see [`docs/BUILD_ANDROID.md`](docs/BUILD_ANDROID.md) and [`docs/BUILD_IOS.md`](docs/BUILD_IOS.md).

## AI Provider Configuration
The app never stores API keys in QML, C++, or mobile config. Configure server-side only in `.env`:
- `AI_PROVIDER=demo` (default deterministic fallback when no key is set)
- `AI_PROVIDER=gemini` with `GEMINI_API_KEY=...` and `GEMINI_MODEL=gemini-2.5-flash` (optional)

## Architecture
Six coordinated engines under one deterministic workflow orchestrator:
1. **BhashaBridge** — voice/text input, EN/HI/GU language preference, transcript editing, captions
2. **Need2Path** — intent proposal, deterministic state machine, minimum questions, duplicate-submission guard
3. **EvidenceLock** — approved source registry, citations, freshness/conflict states, refuses unverified claims
4. **DocSense** — checklist, metadata, expiry, OCR suggestion boundary
5. **AccessCore** — Standard/Simple/Large Text/High Contrast/Reduced Transparency/Reduced Motion, AAC
6. **CivicPulse** — in-app notifications, quiet hours, optional haptics

## Documentation
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)
- [`docs/API_REFERENCE.md`](docs/API_REFERENCE.md)
- [`docs/DATA_MODEL.md`](docs/DATA_MODEL.md)
- [`docs/DESIGN_SYSTEM.md`](docs/DESIGN_SYSTEM.md)
- [`docs/ACCESSIBILITY.md`](docs/ACCESSIBILITY.md)
- [`docs/SECURITY.md`](docs/SECURITY.md)
- [`docs/INTEGRATIONS.md`](docs/INTEGRATIONS.md)
- [`docs/FEATURE_STATUS.md`](docs/FEATURE_STATUS.md)
- [`docs/INTERACTION_AUDIT.md`](docs/INTERACTION_AUDIT.md)
- [`docs/TEST_REPORT.md`](docs/TEST_REPORT.md)
- [`docs/BUILD_ANDROID.md`](docs/BUILD_ANDROID.md)
- [`docs/BUILD_IOS.md`](docs/BUILD_IOS.md)
- [`docs/FIRMWARE.md`](docs/FIRMWARE.md)
- [`docs/GITHUB_SETUP.md`](docs/GITHUB_SETUP.md)

## License
MIT License — see [`LICENSE`](LICENSE).
