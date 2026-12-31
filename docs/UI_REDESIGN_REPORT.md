# CivicSense Access — v7.0 UI/UX Redesign & Motion Report

**Date:** 2026-12-31  
**Branch:** `feature/civicsense-uiux-redesign` (branched from `feature/civicsense-production-launch` / `f754ab3`; `main` untouched)

## 1. Modular Design System Created
- [`backend/app/static/css/tokens.css`](../backend/app/static/css/tokens.css) — Brand anchors, surface layers, fluid typography (`clamp()`), radii, shadows, motion curves, z-index layers, ember tokens, 3 distinct experience theme overrides (`everyday_life`, `kids_play`, `wonderland`), engineered dark mode, solid/high-contrast/reduced-transparency/density overrides.
- [`backend/app/static/css/layout.css`](../backend/app/static/css/layout.css) — Collapsible editorial sidebar (`266px` ↔ `78px`), frosted sticky topbar with `Ctrl+K` quick-jump command palette, floating mobile pill bottom navigation, asymmetric bento grids, timeline tracks, horizontal snap carousels, mini wireframe theme gallery, chat split workspace, AAC tactile tiles, EEG scope visualization.
- [`backend/app/static/css/motion.css`](../backend/app/static/css/motion.css) — Signature page-burning transition CSS, scroll-triggered reveals, subtle parallax layers, ambient aurora hero drift, hover-only 3D tilt & light sweep, skeleton loaders, strict `data-motion` & `prefers-reduced-motion` enforcement.
- [`backend/app/static/js/icons.js`](../backend/app/static/js/icons.js) — Unified Lucide-inspired 24×24 SVG line icon library (`stroke-width="1.85"`, zero emoji icons).
- [`backend/app/static/js/motion.js`](../backend/app/static/js/motion.js) — Real SVG turbulence paper-dissolve + Canvas2D ember particle burst, `IntersectionObserver` reveals, clamped real-value KPI count-ups, scroll progress hairline, parallax driver, desktop pointer tilt & magnetic CTA effects.

## 2. Signature Page-Burning Transition
- **Web:** Diagonal parchment → charred umber (`#2A160B`) → molten amber (`#C95B14`) → golden ember (`#FF9F2E`) → incandescent tip (`#FFE38A`) curtain displaced by an SVG `<feTurbulence>` + `<feDisplacementMap>` filter (`#csBurnTurbulence`), paired with a 34-particle Canvas2D rising ember overlay (`640ms` total; `480ms` balanced without particles; `180ms` fade reduced; instant off).
- **Native Qt/QML:** [`native/qml/components/PageBurnOverlay.qml`](../native/qml/components/PageBurnOverlay.qml) reproduces the same diagonal ember edge sweep with 18 controlled particle dots (`NumberAnimation` + `SequentialAnimation`), registered in `native/CMakeLists.txt` and wired into `native/qml/Main.qml`.
- **Safety:** Always bypassed on Emergency (`tel:112`) and strictly obeys `Cinematic Motion` (`full` | `balanced` | `reduced` | `off`) and OS `prefers-reduced-motion`.

## 3. Screens Redesigned (Web + Native Alignment)
All 12 core views plus splash, auth, and command palette redesigned with zero broken backend integrations:
1. Splash Preloader (real startup readiness checks + animated aurora)
2. Split Editorial Authentication (Sign In / Register / Guest + 6-engine badges)
3. Home Dashboard (editorial split hero, parallax illustration, snap carousel, real KPI count-ups, readiness donut, timeline, runtime status)
4. AI Assistant — BhashaBridge (session sidebar, prompt chips, editable transcript, voice input status, citation cards)
5. Government Services — Need2Path (search, demo guides, visual step-tracker timeline)
6. EvidenceLock (trust cards, freshness metadata, search, issue report modal)
7. Health & Wellness (calm teal coordination, care tabs, allergy preflight verdict)
8. Documents — DocSense (readiness ring, expiry badges, search/category filters, edit modal)
9. Everyday Life (bills, tasks, find-my-object notes)
10. AAC Communication (large tactile multilingual tiles, speech spotlight confirmation)
11. Notifications & Reminders — CivicPulse (inbox, archive, repeat rules, quiet hours)
12. My Space & Profile (profile editor, Android APK download card, privacy export/wipe/delete, devices) + Accessibility (3-theme mini-wireframe gallery, Cinematic Motion picker, AccessCore sliders) + Emergency (high-clarity, zero burn) + EEG Research Demo (simulation scope clearly labelled).

## 4. Visual QA Fixes Applied After Inspecting Real Chrome Screenshots
- **Fixed negative KPI flash (`-3%`):** Clamped `p = Math.max(0, Math.min(...))` in `motion.js` `animateCount()`.
- **Fixed mid-fade reveal cards:** Immediately reveal elements within `1.35 * window.innerHeight` on initial render in `motion.js` while keeping scroll-triggered reveals for below-the-fold sections.
- **Fixed `/favicon.ico` 404:** Added inline SVG checkmark data-URI favicon in `backend/app/web_ui.py`.
- **Refined `.notice` accent edge:** Switched from rounded `border-left` to crisp `box-shadow: inset 4px 0 0`.
- **Hardened mobile grids:** Added `min-width: 0`, `minmax(0, 1fr)`, and `overflow-x: clip/hidden` across `.auth-shell`, `.editorial-hero`, `.main-content`, and `html`.

## 5. Verification
- `pytest` backend suite: **25 passed, 0 failed** (including new modular asset checks for `tokens.css`, `layout.css`, `motion.css`, `icons.js`, `motion.js`, `api.js`, `app.js`).
- `node --check` on all 4 JS modules: **PASSED**.
- Real headless Chrome screenshots inspected across Splash, Auth (desktop & mobile), Home Dashboard (`everyday_life`, `kids_play`, `wonderland`, `dark`), Accessibility / 3-Theme Gallery, AI Assistant, and Government Services.
- *Known limit:* Windows headless Chrome clips screenshots narrower than ~500px wide unless using DevTools device emulation; narrow 360px/390px visual confirmation should also be checked on a real phone browser alongside the Android APK device test.
