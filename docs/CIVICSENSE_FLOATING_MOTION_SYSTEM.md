# CivicSense Access — Floating UI & Ambient Motion System

## 1. Central Motion Controller (`backend/app/static/js/motion.js`)

All motion modules are coordinated through `window.CivicMotion`, persisted in `localStorage["cs_cinematic_motion"]` and synchronized to `document.documentElement.dataset.motion`.

| Module | Responsibility |
|---|---|
| `CivicFireEngine` | Real-time procedural fire-burning page transition + particle emitter |
| `FloatingElementsController` | Slow ambient ceramic `.float-orb` drift with desktop pointer parallax |
| `ScrollRevealController` | `IntersectionObserver` section reveals + clamped KPI count-ups |
| `ParallaxController` | Scroll progress hairline (`#scrollProgress`), topbar elevation, gentle depth shift |
| `CardMotionController` | Desktop pointer-tracked 3D `.tilt-card` perspective + `.magnetic` CTAs |

## 2. Ambient Floating Orbs (`.floating-ambient`)

- Three ultra-soft radial orbs rendered behind UI chrome (`pointer-events: none; z-index: 0`):
  - **Blush orb** (`#E6C9B8`)
  - **Honey orb** (`#D49B54`)
  - **Sage orb** (`#89967C`)
- On pointer-capable desktop viewports (`(hover: hover) and (pointer: fine)`) in `full` mode, mouse movement applies gentle inverted parallax via `--fx` / `--fy` CSS variables so the atmosphere feels subtly alive without distracting from text.
- Automatically paused via `html.cs-paused` when `document.hidden` is true, and disabled completely in `reduced` / `off` modes or under `prefers-reduced-motion: reduce`.

## 3. Floating Quick-Action Pill (`#csFab`)

- Compact bottom-right floating action toolbar displayed **only** inside the authenticated/guest workspace (`showView("app")`).
- Controls:
  - **Ask AI (`#fabAskBtn`)** — navigates directly to BhashaBridge AI (`navigate("ask")`).
  - **⌘K (`#fabCmdBtn`)** — opens the keyboard-first command palette (`openCommandPalette()`).
  - **↑ (`#fabTopBtn`)** — smooth scroll back to top.
- Hidden on public landing, splash, and sign-in screens to keep marketing and auth flows uncluttered.

## 4. Card & Button Micro-Interactions

- `.tilt-card`: Subtle `±2.5°` (`--rx`/`--ry`) tilt and cursor-tracked radial light highlight (`--mx`/`--my`) on desktop hover only.
- `.magnetic`: Soft button pull on desktop hover only.
- `prefers-reduced-motion: reduce` and touch devices automatically disable pointer tilt and magnetic offsets.
