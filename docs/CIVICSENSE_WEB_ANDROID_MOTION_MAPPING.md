# CivicSense Access — Web & Native Android Motion Mapping

## 1. Cross-Platform Parity Matrix

| Capability | Web (`backend/app/static/js/*`, `css/motion.css`) | Native Android Qt 6.12 / QML (`native/qml/*`) |
|---|---|---|
| **Motion Modes** | `full` / `balanced` / `reduced` / `off` + OS `prefers-reduced-motion` | `reducedMotion` theme flag + mode guard in `PageBurnOverlay.qml` |
| **Fire Page Transition** | WebGL 5-octave FBM GLSL shader (`#pageBurnWebgl`) + Canvas2D particles (`#pageBurnEmbers`) + Canvas2D fallback | Multi-layer `Canvas` (`FramebufferObject`) harmonic burn edge, scorch, char, flames, smoke, embers |
| **Ignition Origins** | 6 origins (`right`, `left`, `top`, `bottom`, `radial`, `corner`) cycled per route swap | Right-biased diagonal harmonic burn sweep |
| **Emergency (`tel:112`)** | Always instant (`openEmergencyModal()` bypasses `runPageBurn`) | Always instant (bypasses `PageBurnOverlay`) |
| **Ambient Atmosphere** | 3 drifting Blush/Honey/Sage `.float-orb` layers with desktop pointer parallax | Warm ceramic surface gradients + smooth theme color transitions |
| **Quick Actions** | Floating `#csFab` pill (`Ask AI`, `⌘K`, `↑`) + `Ctrl/Cmd+K` palette | `CivicBottomNavigation` + header quick controls |
| **Scroll Effects** | Passive RAF `#scrollProgress`, `.topbar.scrolled`, `IntersectionObserver` reveals, clamped KPI count-ups | Native `Flickable` / `ListView` momentum + header elevation |
| **Card Interactions** | Desktop-only `.tilt-card` & `.magnetic` | Native touch press scale feedback (`CivicButton`) |
| **Tab / Background Pause** | `document.visibilitychange` toggles `html.cs-paused` | Qt app lifecycle pause automatically halts frame animation |

## 2. Design Decisions

- **Why WebGL on web + QML Canvas on Android?** Desktop and mobile browsers ship mature WebGL pipelines ideal for 5-octave FBM shaders with transparent alpha cutout. On Qt 6.12 Android `arm64-v8a`, `Canvas` (`FramebufferObject`) delivers deterministic multi-layer fire visuals without risking GLSL shader compiler incompatibility across varied mobile Adreno/Mali/PowerVR GPUs.
- **No WebView replacement:** The Android APK remains a genuine C++20 + Qt Quick / QML native application.
