# Architecture Overview

CivicSense Access is a unified native-capable mobile application backed by Python/FastAPI:

- **Native client (`native/`)**: C++20 core domain/orchestrator library (`civicsense_core`) + Qt 6 / Qt Quick / QML presentation layer (`civicsense_app`).
- **Backend (`backend/`)**: Python 3.12 / FastAPI API with domain-separated SQLite local storage (PostgreSQL-ready for production), Pydantic validation, and server-side `AIProvider` adapters.
- **Optional firmware (`firmware/esp32/`)**: C / ESP-IDF scaffold without invented pinouts or fabricated sensor data.

## Central Orchestration Flow
`Citizen Input -> BhashaBridge -> Need2Path -> EvidenceLock -> DocSense -> AIProvider (optional explanation) -> AccessCore presentation -> User Confirmation -> Optional CivicPulse -> Local Save`
