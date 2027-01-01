# CivicSense Access — MynU Visual & Fire Motion QA Report

**Date:** 2027-01-01  
**Branch:** `feature/civicsense-mynu-fire-motion` (branched from `feature/civicsense-mynu-visual-rebuild`; `main` untouched)  
**Live Vercel Production:** `https://civicsense-access.vercel.app` (`dpl_2WTP7n6tsfWDV5NAqzXBWYeL5ms7`, `READY`)

## Fire-Burning Motion & Floating UI QA (`feature/civicsense-mynu-fire-motion`)
1. **Engine Verification:** Headless Chrome (`--use-gl=angle --use-angle=swiftshader-webgl`) confirmed **native WebGL** (`"webgl"`) execution across light diagonal (`right`), dark `radial`, and workspace `corner` burn captures.
2. **Screenshots Inspected (`1440×900`):**
   - `qa_landing_motion_1440.png`: Seamless ceramic cream canvas, slanted Espresso→Cocoa→Honey hero backdrop, crisp serif display headline, ambient floating orbs.
   - `qa_fire_midburn_light_1440.png`: Tightened heat-scorch edge (`0.012..0.125`), irregular carbonized char crust, crimson→orange→amber→white-hot flame crest, glowing pinholes, tumbling char flakes, and rising embers revealing the live landing page underneath.
   - `qa_fire_midburn_dark_radial_1440.png`: Symmetric radial dark-mode expansion with embers aligned to the exact `h * (front / 0.78)` GLSL radius.
   - `qa_app_fab_1440.png`: Verified `#csFab` floating quick-action pill (`Ask AI` · `⌘K` · `↑`) renders `display: flex` inside the authenticated/guest workspace with `.main-content` bottom padding (`84px`).
   - `qa_fire_midburn_app_1440.png`: Diagonal corner burn across the live MynU workspace cleanly revealing the real cards underneath.
3. **Fixes Applied During Visual QA:**
   - Fixed `sampleEdgePoint()` in `fire-engine.js` to mathematically invert GLSL `burnDist()` across all 6 origins (including exact `radial` radius `h * (front / 0.78)`).
   - Tightened WebGL heat-scorch spread (`0.012..0.125`) and enriched crimson-char contrast on cream paper.
   - Set `.cs-fab-pill` `z-index: 60` (`< var(--z-burn)`) and `.app-shell .main-content { padding-bottom: 84px; }`.

## Automated Verification Results (`feature/civicsense-mynu-fire-motion`)
| Check | Result |
|---|---|
| Backend `pytest` (`--confcutdir=tests`) | **25 passed**, 1 warning (`7.23s`) |
| Web JS syntax (`node --check`) | **`ALL JS OK`** (5/5 files including `fire-engine.js`) |
| C++20 native tests (`civicsense_core_tests.exe`, `civicsense_theme_tests.exe`) | **PASSED** (`ALL 6 CIVICSENSE C++20 CORE TESTS PASSED`; `ALL CIVICSENSE v3.0 THEME ENGINE TESTS PASSED`) |
| Live Vercel Production Probe | `/` `200`, `/static/js/fire-engine.js` `200`, `/static/js/motion.js` `200`, `/static/css/motion.css` `200`, `/healthz` `503` (pending `DATABASE_URL` + `AUTH_SIGNING_KEY`) |
| Native Qt 6.12 Android APK (`PageBurnOverlay.qml` Canvas fire upgrade) | Rebuild in progress (previous verified APK from `09f46f6`: **69.63 MB**, SHA-256 `1b77e3163b070bc0809aebb594cce8fd8ac45b37edf46b7df7398e9f9564b5b9`, V2 signed) |

---

## Previous Milestone — MynU Visual Reconstruction (`feature/civicsense-mynu-visual-rebuild`)
1. **`mynu_landing_1440.png` (`893,307 B`):** Visually caught faint repeating square seams from the initial `180×180` `<feTurbulence>` SVG tile on `body` and `.landing-view`.
2. **Fix Applied:** Replaced repeating turbulence tiles with seamless full-bleed `512×512` radial ceramic glaze SVGs (`ceramic-grain.svg`, `espresso-grain.svg`) at `background-size: cover; background-repeat: no-repeat;`.
3. **`mynu_landing_clean.png` (`563,719 B`):** Zero tiling seams; crisp `#F6F0E8` cream ceramic background, warm `#27231F` Espresso Ink + `#6B432E` Cocoa serif headline, `#D49B54` Honey circular badge & active sidebar pill.

## Remaining Honest Limitations
- No physical Android device/emulator attached (`adb devices` empty); APK is compiled, signed, and statically verified.
- Vercel `/healthz` returns `503` until `DATABASE_URL` and `AUTH_SIGNING_KEY` are configured in Vercel Environment Variables.
- External `Fraunces`/`DM Sans` webfonts are intentionally omitted to keep zero external CDNs; local serif + sans + Devanagari/Gujarati fallbacks are active.
- Government packs remain `DEMO`, health non-diagnostic, allergy text-match only, notifications in-app only, email/OCR require external providers, and EEG is simulation only.
