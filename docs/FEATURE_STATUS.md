# Feature Status Matrix — CivicSense Access v2.0

| Feature | Status | Notes |
| --- | --- | --- |
| Six-engine orchestrator (C++20 & Python) | **Implemented** | BhashaBridge, Need2Path, EvidenceLock, DocSense, AccessCore, CivicPulse |
| C++20 unit tests (`ctest`) | **Implemented** | Builds & passes without Qt installed |
| Python FastAPI backend & `pytest` suite | **Implemented** | Typed Pydantic schemas, SQLite domain store, idempotency guard |
| `AIProvider` + `DemoProvider` fallback | **Implemented** | Works offline/without API keys |
| `GeminiProvider` adapter | **Requires Integration** | Needs server-side `GEMINI_API_KEY` in `.env` |
| Qt 6 / QML Aurora Glass UI source | **Implemented (Source)** | Requires Qt 6.5–6.12 kit to compile executable |
| Android APK build | **Requires Toolchain** | Needs Qt for Android, Android SDK, NDK, JDK |
| iOS build | **Not Built (Host Limit)** | Requires macOS + Xcode + Qt for iOS |
| Government official service packs / portals | **Demo** | Synthetic `DEMO-GOV-001` only; no portal submission |
| Allergy preflight | **Implemented (Text Match)** | Uncertainty-safe; never guarantees food safety |
| Emergency `tel:112` flow | **Implemented (User-Initiated)** | Confirmation dialog; no auto-dispatch |
| HealthKit / Health Connect | **Requires Integration** | Clear Not Connected state |
| Speech / OCR adapters | **Demo** | Requires provider keys & OS permissions |
| ESP32 firmware | **Scaffold Only** | No hardware model, pins, or sensor specs invented |
| EEG Research Demo | **Demo (Simulation)** | Closed-vocabulary simulation only; no thought decoding |
| Admin audit route | **Implemented (Gated)** | Disabled unless `ADMIN_ACCESS_TOKEN` is set server-side |
