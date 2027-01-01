# CivicSense Access — Fire-Burning Page Transition Engine

## 1. Purpose

The signature transition makes major screen changes feel like a sheet of warm MynU ceramic paper physically catching fire, charring along an irregular perimeter, releasing glowing embers and rising smoke, and burning away cleanly to reveal the real incoming view underneath.

**Emergency (`tel:112`) strictly bypasses this engine** and opens immediately without animation.

## 2. Web Implementation (`backend/app/static/js/fire-engine.js`)

### Layer 1 — WebGL GLSL Fragment Shader (`#pageBurnWebgl`)
- Fullscreen quad rendered at `0.85×` DPR for smooth 60 FPS performance.
- **5-octave rotated FBM noise** (`fbm()`) drives organic burn irregularity, secondary fine jaggedness, and upward turbulent flame warp (`uTime`).
- **6 ignition origins (`uOrigin`):**
  - `0` (`right`): diagonal top-right → bottom-left sweep
  - `1` (`left`): left → right sweep
  - `2` (`top`): top → bottom sweep
  - `3` (`bottom`): bottom → top sweep
  - `4` (`radial`): center outward expansion
  - `5` (`corner`): bottom-right → top-left corner sweep
- **Theme-aware outgoing paper color (`uPaperColor`):** Reads live `data-theme` and `data-appearance` (`#F6F0E8` cream, `#FBF3E8` kids, `#FBF8F1` wonderland, or espresso dark equivalents) plus subtle ceramic fiber grain.
- **Multi-zone thermal gradient:**
  1. Heat-scorch darkening ahead of the flame front (`delta ∈ [0.025, 0.22]`).
  2. Carbonized brown-black char crust (`delta ∈ [-0.028, 0.068]`).
  3. Flickering flame tongues: deep crimson → molten orange → golden amber → white-hot core.
  4. Sparse glowing pinholes burning inside the char band.
  5. Soft heat halo glow along the advancing front.
- **True alpha cutout:** `paperAlpha = smoothstep(-0.018, 0.018, delta)` discards burnt pixels so the real DOM screen swapped at `p >= 0.24` shines cleanly underneath.

### Layer 2 — Synchronized Canvas2D Particle Emitter (`#pageBurnEmbers`)
- `sampleEdgePoint()` uses the exact mathematical inverse of GLSL `burnDist()` so particles spawn **directly along the glowing flame crest** for every origin.
- Three distinct particle populations scaled by motion mode (`full: 1.0`, `balanced: 0.45`):
  - **Rising smoke puffs** (soft radial dark-taupe gradients, expanding and fading).
  - **Tumbling char fragments** (rotating dark flakes drifting downward).
  - **Glowing embers & bright sparks** (radial white-gold → orange → crimson halos drifting upward with sinusoidal heat wobble).

### Fallback — Procedural Canvas2D Jagged Mask
- Automatically engages if WebGL context creation or shader compilation fails.
- Renders a dual-harmonic jagged ceramic sheet with layered char (`22px`), molten orange (`11px`), and white-gold core (`4px`) strokes alongside embers.

### QA Verification Hook
- `window.CivicFireEngine.renderFrozenFrame(progress, origin)` renders a deterministic mid-burn frame (shader + pre-populated embers/smoke/char) and returns `"webgl"` or `"canvas2d"` for automated screenshot QA.

## 3. Native Qt 6.12 / QML Implementation (`native/qml/components/PageBurnOverlay.qml`)

- Uses native QML `Canvas` with `renderTarget: Canvas.FramebufferObject` for hardware-friendly Android `arm64-v8a` rendering (no WebView, no heavy multi-pass GLSL shader crashes on older mobile GPUs).
- Multi-layer procedural fire sweep driven by `burnProgress` (`0 → 1`):
  - Outgoing ceramic sheet (`#F6F0E8` / `#1B1714`) with harmonic irregular perimeter.
  - Heat scorch tint, carbonized crust, crimson/orange/white-gold flame strokes.
  - 8 rising smoke puffs and 28 glowing rising embers in `full` mode.
  - Cleanly swaps the active screen behind the front and bypasses instantly under `reduced` / `off` modes.

## 4. Accessibility & Timing

| Mode | Duration | Particle Density | Behavior |
|---|---|---|---|
| `full` | `1180ms` | `1.0×` | WebGL FBM shader + embers + sparks + smoke + char |
| `balanced` | `760ms` | `0.45×` | WebGL FBM shader + lighter particles |
| `reduced` | Instant swap + fade | `0×` | Gentle `.page-enter-fade` opacity settle |
| `off` | `0ms` | `0×` | Immediate swap |

OS `prefers-reduced-motion: reduce`, AccessCore `reduced_motion: true`, and `document.visibilitychange` (`hidden`) automatically downgrade/pause effects.
