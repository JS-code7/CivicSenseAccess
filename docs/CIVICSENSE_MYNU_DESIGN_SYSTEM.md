# CivicSense Access — MynU Design System Specification

> **Source of truth:** Read-only reference audit of `mynu-b4-main/app/globals.css` (Next.js 16.5.3 / React 19.3.1 / Tailwind 4.3.3 / Capacitor 8). No files in `mynu-b4-main` were modified.

## 1. Visual Identity

CivicSense Access adopts MynU's **warm ceramic & ink-espresso** material language across both the FastAPI browser workspace and the native Qt 6.12 / QML Android application, preserving all 6 engines (`BhashaBridge`, `Need2Path`, `EvidenceLock`, `DocSense`, `AccessCore`, `CivicPulse`) and all 3 selectable experience themes (`everyday_life`, `kids_play`, `wonderland`).

## 2. Core Palette Tokens (`everyday_life` — Default)

| Token | Light Mode | Dark Mode | Role |
|---|---|---|---|
| `--bg-0` / Canvas | `#F6F0E8` (Cream) | `#1B1714` (Warm Espresso) | Base viewport & page ground |
| `--surface-1` / Card | `#FFFCF7` (Soft White) | `#241F1B` | Primary cards, panels, dialogs |
| `--surface-2` / Raised | `#F1E8DC` | `#2E2722` | Secondary tiles, table headers |
| `--surface-3` / Track | `#E8DDD0` | `#3A312A` | Inactive pills, input tracks |
| `--brand-cocoa` | `#6B432E` | `#D49B54` | Headings, primary buttons, emphasis |
| `--accent-honey` | `#D49B54` | `#E3AE68` | Active indicator, CTA highlights, embers |
| `--accent-sage` | `#89967C` (`#474D3F` AA ink) | `#9EA992` | Positive / calm accents |
| `--accent-blush` | `#E6C9B8` | `#6F5143` | Warm ambient glow & soft washes |
| `--accent-terracotta` | `#D77C6A` (`#7A3F34` AA ink) | `#E28D7B` | Alerts & critical accents |
| `--sidebar-surface` | `#27231F` (Ink Espresso) | `#14110F` | Desktop left navigation rail |
| `--bd-1` / Border | `rgba(107,67,46,0.14)` | `rgba(230,201,184,0.14)` | Hairline separation |

## 3. Experience Themes

| Theme | Light Canvas | Rail | Primary Accent | Notes |
|---|---|---|---|---|
| `everyday_life` | `#F6F0E8` | `#27231F` | `#D49B54` (Honey) | Default MynU ceramic balance |
| `kids_play` | `#FBF3E8` | `#6B432E` | `#F2BA63` / `#C46B48` | Tactile warm rims & large targets |
| `wonderland` | `#FBF8F1` | `#3B4636` | `#89967C` / `#E6C9B8` | Required `#FBF8F1` verified by `civicsense_theme_tests` |
| `high_contrast` | `#FFFFFF` / `#000000` | Solid | Pure ink | Zero shadows, zero blur, `2px` borders |

## 4. Textures & Elevation (Zero External CDNs)

- Full-bleed seamless SVG glazes (`background-size: cover; background-repeat: no-repeat;`):
  - `backend/app/static/civicsense-ui/textures/ceramic-grain.svg` (light mode)
  - `backend/app/static/civicsense-ui/textures/espresso-grain.svg` (dark mode)
- Zero repeating tile seams across desktop (`1440×900`) and mobile (`390×844`) viewports.
- Typography stacks use local serif display (`Iowan Old Style`, `Palatino Linotype`, `Georgia`, `Noto Serif`) + clean sans (`Segoe UI`, system + Devanagari/Gujarati fallbacks) with zero CDN dependencies.
- Radius ladder: `--radius: 1.25rem` (`20px`) on primary plates, softer nested radii on inputs/chips, `999px` on floating pills.
- Elevation: warm cocoa-tinted shadows (`--shadow-soft`, `--shadow-plate`) with `cubic-bezier(0.2, 0.7, 0.2, 1)`.

## 5. Honest Representation Rules

- Government service packs remain clearly labeled `DEMO`.
- Health tools are non-diagnostic; allergy checks are text-match only.
- Notifications are in-app only; email/OCR display unavailable states when unconfigured.
- EEG view is simulation only; Emergency `tel:112` requires explicit confirmation and bypasses all animations.
