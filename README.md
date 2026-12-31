# 🌍 CivicSense Access

### One App. Six Intelligent Engines. Three Inclusive Experiences.

<p align="center">

  An inclusive, AI-assisted citizen-assistance platform designed to make everyday services, accessibility, communication and essential information easier to navigate.

</p>

<p align="center">

  [![Project](https://img.shields.io/badge/PROJECT-CivicSense%20Access-16345B?style=for-the-badge)](https://github.com/JS-code7/CivicSenseAccess)
  ![Version](https://img.shields.io/badge/VERSION-6.0-078A83?style=for-the-badge)
  ![Python](https://img.shields.io/badge/Python-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
  ![C++](https://img.shields.io/badge/C%2B%2B-20-00599C?style=for-the-badge&logo=cplusplus&logoColor=white)
  ![Qt](https://img.shields.io/badge/Qt-6%20%2F%20QML-41CD52?style=for-the-badge&logo=qt&logoColor=white)

</p>

> **Live Web App (Vercel):** https://civicsense-access.vercel.app *(static/web routes live; set `DATABASE_URL` & `AUTH_SIGNING_KEY` in Vercel env vars to activate live Supabase PostgreSQL 17.12 persistence — see [VERCEL_DEPLOYMENT_GUIDE.md](docs/VERCEL_DEPLOYMENT_GUIDE.md))*  
> **Android APK (Debug Testing Build):** Built locally with Qt 6.12.1 `arm64-v8a` (`65.69 MB`, SHA-256 `1fd18c8b90333996b7fa1f45d75c5cefbd9d497bddbd9a467ede72d6e9bc40d7`, pointing to `https://civicsense-access.vercel.app`). Upload to GitHub Releases & set `APK_DOWNLOAD_URL` — see [ANDROID_RELEASE_GUIDE.md](docs/ANDROID_RELEASE_GUIDE.md).

### Key Documentation (Production Launch Branch)
- [Technical Implementation Audit](docs/ANTIGRAVITY_IMPLEMENTATION_AUDIT.md)
- [Production Readiness Report](docs/PRODUCTION_READINESS_REPORT.md)
- [QA Test Report](docs/QA_TEST_REPORT.md)
- [Vercel Deployment Guide](docs/VERCEL_DEPLOYMENT_GUIDE.md)
- [Android Release Guide](docs/ANDROID_RELEASE_GUIDE.md)
- [Environment Configuration Reference](docs/ENVIRONMENT_CONFIGURATION.md)
- [Feature Status Matrix](docs/FEATURE_STATUS.md)

<p align="center">

  [Overview](#project-overview) •
  [Features](#core-features) •
  [Themes](#three-inclusive-experiences) •
  [Architecture](#system-architecture) •
  [Installation](#installation) •
  [Roadmap](#roadmap)

</p>

---

## Project Overview

**CivicSense Access** is a unified citizen-assistance platform designed to connect accessibility, communication, guided service journeys, document organization, health-care coordination and everyday assistance in one experience.

Instead of navigating disconnected interfaces, users can access coordinated capabilities through six specialized engines and a central workflow orchestrator.

### Our vision

- Make digital services easier to understand.
- Build accessibility into the entire experience.
- Simplify complex citizen-service journeys.
- Help users organize important information.
- Give users control over their preferences and actions.
- Make AI assistance transparent and responsible.

> Technology should adapt to people — not make people adapt to technology.

---

## Quick Navigation

| Section | Explore |
|---|---|
| Project overview | What CivicSense Access does |
| Core features | Six intelligent engines |
| Experience themes | Three interface experiences |
| Architecture | Technology and workflow |
| Installation | Run the application locally |
| AI configuration | Demo and optional Gemini provider |
| Testing | Backend and native tests |
| Roadmap | Development direction |
| Contributing | Participate in development |

---

## Core Features

CivicSense Access is organized around six specialized engines.

### 01. BhashaBridge — Language and Communication

The communication layer of the platform.

- Text and voice input pathways.
- Multilingual interaction.
- English, Hindi and Gujarati language preferences.
- Transcript editing.
- Caption-oriented interaction.
- Communication assistance.

### 02. Need2Path — Intent and Service Navigation

Converts user requests into structured journeys.

- Intent proposals.
- Guided questions.
- Deterministic workflow states.
- Journey tracking.
- Service navigation.
- Duplicate-submission protection.

### 03. EvidenceLock — Trusted Information

Supports evidence-aware information retrieval.

- Approved source registry.
- Citation retrieval.
- Source freshness indicators.
- Conflict awareness.
- Uncertainty handling.
- Unsupported-claim safeguards.

### 04. DocSense — Document Intelligence

Helps users organize documentation and preparation workflows.

- Document checklists.
- Document metadata.
- Expiry tracking.
- Readiness calculations.
- Document organization.
- OCR integration boundary.

### 05. AccessCore — Accessibility

Makes inclusive interaction a platform-wide capability.

- Large text.
- High contrast.
- Simple-language preferences.
- Reduced motion.
- Reduced transparency.
- Keyboard accessibility.
- AAC phrase catalog.

### 06. CivicPulse — Notifications and Assistance

Coordinates user-facing notification functionality.

- In-app notifications.
- Quiet hours.
- Optional haptics.
- Event updates.
- Reminder coordination.

---

## Three Inclusive Experiences

CivicSense Access provides three user-selectable experience themes within one application.

<table>
<tr>
<th>Theme</th>
<th>Experience</th>
</tr>
<tr>
<td>

### 🧸 Kids Play & Discover

</td>
<td>

A colourful, playful and educational experience with friendly illustrations, approachable navigation and encouraging progress indicators.

</td>
</tr>
<tr>
<td>

### 💼 Everyday Life

</td>
<td>

A professional, modern interface for daily organization, reminders, documents, service journeys and personal assistance.

</td>
</tr>
<tr>
<td>

### 🌿 Wonderland Experience

</td>
<td>

A calm, nature-inspired experience with generous spacing, readable typography, accessible controls and reassuring visual design.

</td>
</tr>
</table>

**Important:** Themes are user-selected. The application must not automatically assume a person's preferred experience based on age.

All three themes are intended to share the same underlying application functionality.

---

## System Architecture

CivicSense Access combines a native-capable C++ application architecture with a Python backend.

```mermaid
flowchart TD

    A["Citizen / User"] --> B["Accessible Input"]
    B --> C["BhashaBridge"]

    C --> D["Need2Path"]
    D --> E["EvidenceLock"]
    E --> F["DocSense"]

    F --> G["Central Workflow Orchestrator"]

    G --> H["AI Provider Adapter"]
    G --> I["Application Data"]
    G --> J["AccessCore"]

    H --> K["Demo Provider"]
    H --> L["Optional Gemini Provider"]

    J --> M["CivicPulse"]
    I --> N["User Response"]
    M --> N

    O["C++20 / Qt / QML Client"] <--> P["Python / FastAPI Backend"]
    P --> G

    Q["Optional ESP32 Firmware"] -.-> P
```

### Technology Stack

| Layer | Technology |
|---|---|
| Native application | C++20 |
| User interface | Qt 6 / Qt Quick / QML |
| Backend | Python / FastAPI |
| Data validation | Pydantic |
| Local storage | SQLite |
| AI abstraction | AIProvider adapter |
| Demo AI | DemoProvider |
| Optional AI | Gemini API |
| Build system | CMake |
| Backend testing | pytest |
| Native testing | CTest |
| Optional firmware | C / ESP-IDF |

### Workflow

```text
Citizen Input
     ↓
BhashaBridge
     ↓
Need2Path
     ↓
EvidenceLock
     ↓
DocSense
     ↓
Central Workflow Orchestrator
     ↓
AI Provider (optional assistance)
     ↓
AccessCore
     ↓
User Confirmation
     ↓
CivicPulse
```

Important state transitions remain under deterministic application logic. AI providers do not independently authorize consequential actions.

---

## Installation

### Requirements

- Windows 10 or later.
- Python 3.12 or newer.
- Git.
- VS Code (recommended).

### 1. Clone the repository

```cmd
git clone https://github.com/JS-code7/CivicSenseAccess.git

cd CivicSenseAccess
```

### 2. Create a Python virtual environment

```cmd
"C:\Program Files\Python313\python.exe" -m venv backend\.venv
```

Replace the Python executable path if your installation is located elsewhere.

### 3. Install dependencies

```cmd
backend\.venv\Scripts\python.exe -m pip install --upgrade pip

backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

### 4. Configure environment

```cmd
copy .env.example .env
```

Keep sensitive credentials in your local `.env` file.

### 5. Run the application

Execute from the repository root:

```cmd
backend\.venv\Scripts\python.exe -m uvicorn --app-dir backend app.main:app --reload --reload-dir backend --host 127.0.0.1 --port 8000
```

### 6. Open CivicSense Access

| Service | Address |
|---|---|
| Main application | http://127.0.0.1:8000 |
| Preview | http://127.0.0.1:8000/preview |
| API documentation | http://127.0.0.1:8000/docs |
| Health check | http://127.0.0.1:8000/healthz |

Keep the terminal open while using the application.

Press `Ctrl + C` to stop the server.

---

## AI Provider Configuration

CivicSense Access supports a provider abstraction for AI-assisted functionality.

### Demo Provider

The local demo configuration is:

```env
AI_PROVIDER=demo
```

This allows local development without requiring an external AI key.

### Optional Gemini Provider

Example configuration:

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=YOUR_API_KEY
GEMINI_MODEL=gemini-2.5-flash
```

Keep API keys on the backend. Never commit real credentials to GitHub.

The availability of external AI functionality depends on the configured provider and its implementation.

---

## Testing

### Backend tests

Run from the project root:

```cmd
backend\.venv\Scripts\python.exe -m pytest backend\tests -v
```

### C++ core tests

Requires CMake and a compatible C++20 compiler.

```bash
cmake -S . -B build/core -DBUILD_QT_APP=OFF -DBUILD_TESTS=ON

cmake --build build/core

ctest --test-dir build/core --output-on-failure
```

### Qt native application

Requires a configured Qt 6 development kit and compatible compiler.

```bash
cmake --preset desktop-qt -DCMAKE_PREFIX_PATH=/path/to/qt6

cmake --build --preset desktop-qt
```

Android and iOS builds require their respective development toolchains.

---

## Feature Status

CivicSense Access distinguishes existing application foundations from optional integrations and future development.

| Capability | Status |
|---|---|
| Six-engine architecture | Implemented |
| Python FastAPI backend | Implemented |
| C++20 core | Implemented |
| Demo AI provider | Implemented |
| Qt / QML application source | Available |
| Three experience theme definitions | Implemented |
| Gemini integration | Requires configuration |
| External speech integration | Requires integration |
| OCR integration | Requires integration |
| Official government integrations | Future integration |
| Health platform integrations | Future integration |
| Android device validation | Future work |
| iOS device validation | Future work |
| ESP32 hardware integration | Scaffold / future work |

Refer to the project documentation for implementation details and tested functionality.

---

## Security and Responsible AI

CivicSense Access follows these principles:

- API credentials remain server-side.
- User confirmation is required for consequential actions.
- Source-dependent information should retain its evidence context.
- Uncertain information should not be presented as verified fact.
- Demonstration data must be labelled appropriately.
- Health coordination must not be represented as medical diagnosis.
- Emergency interfaces must not falsely claim that emergency services have been contacted.
- Government assistance must not falsely claim official approval or successful submission.

---

## Project Structure

```text
CivicSenseAccess/
│
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── api/
│   │   ├── core/
│   │   ├── engines/
│   │   ├── repositories/
│   │   ├── main.py
│   │   └── web_ui.py
│   ├── tests/
│   └── requirements.txt
│
├── native/
│   ├── app/
│   ├── core/
│   ├── qml/
│   └── tests/
│
├── firmware/
│   └── esp32/
│
├── docs/
│   └── media/
│
├── scripts/
├── .env.example
├── .gitignore
├── CMakeLists.txt
├── CMakePresets.json
├── LICENSE
└── README.md
```

---

## Roadmap

### Core Platform

- [x] Six-engine architecture.
- [x] Python FastAPI backend.
- [x] C++20 application core.
- [x] Demo AI provider.
- [x] Deterministic workflow foundation.
- [x] Initial Qt / QML application source.

### Inclusive Experiences

- [x] Kids Play & Discover theme foundation.
- [x] Everyday Life theme foundation.
- [x] Wonderland Experience theme foundation.
- [x] Accessibility preferences foundation.

### Future Development

- [ ] Production speech integration.
- [ ] Production OCR integration.
- [ ] Official government information integrations.
- [ ] Health platform connectivity.
- [ ] Android device build validation.
- [ ] iOS device build validation.
- [ ] ESP32 hardware integration.
- [ ] Expanded accessibility testing.

Roadmap entries are development objectives, not claims that integrations are currently live.

---

## Contributing

Contributions, issue reports, accessibility suggestions and development feedback are welcome.

```bash
git clone https://github.com/JS-code7/CivicSenseAccess.git

cd CivicSenseAccess

git checkout -b feature/your-feature-name
```

Before submitting a pull request:

1. Test your changes.
2. Preserve existing application functionality.
3. Include relevant tests.
4. Maintain accessibility.
5. Update documentation when necessary.
6. Never commit private credentials.

---

## License

This project is distributed under the MIT License.

See the `LICENSE` file for details.

---

## Project Philosophy

> Technology should adapt to people — not make people adapt to technology.

CivicSense Access aims to create an inclusive digital environment where people can communicate, understand information, navigate essential services and organize their daily lives through an experience that respects their preferences and independence.

**One Platform. Six Intelligent Engines. Three Inclusive Experiences.**

---

<p align="center">

  **CivicSense Access**

  Building a more inclusive and accessible citizen experience.

  [GitHub Repository](https://github.com/JS-code7/CivicSenseAccess) ·
  [Report an Issue](https://github.com/JS-code7/CivicSenseAccess/issues) ·
  [Contribute](https://github.com/JS-code7/CivicSenseAccess/pulls)

</p>
