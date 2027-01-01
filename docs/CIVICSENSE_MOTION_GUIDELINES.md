# CivicSense Access — Motion Guidelines (MynU Ceramic)

- **Signature Curve:** `cubic-bezier(0.2, 0.7, 0.2, 1)` (extracted directly from MynU `app/globals.css` `rise` & `drawer` animations).
- **Timings:** Fast `150ms` (hover/press), Base `240ms` (drawers/tabs), Slow `460ms` (scroll reveals), Burn `620ms` (selective major transitions).
- **Cinematic Motion Modes:** `full` (SVG turbulence + ember particles) | `balanced` (clean diagonal sweep) | `reduced` (short fade) | `off` (instant).
- **Safety Bypass:** Emergency (`tel:112`) always opens instantly without cinematic animation.
- **Reduced Motion Compliance:** Strict `prefers-reduced-motion: reduce` disables reveals, parallax, floating animations, and transitions across both Web and Native QML.
