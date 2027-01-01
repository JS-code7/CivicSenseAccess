# CivicSense Access — Scroll Interactions Guide

## 1. Scroll Progress Hairline (`#scrollProgress`)

- Fixed top hairline bar updated inside a `requestAnimationFrame`-throttled passive `scroll` listener.
- Computes `(scrollY / maxScroll) * 100` clamped strictly to `[0, 100]%`.
- Zero layout thrashing (`passive: true`, single RAF gate).

## 2. Topbar Scroll State

- `.topbar` toggles `.scrolled` when `window.scrollY > 10`, elevating the header with a crisp hairline border and subtle surface backdrop so scrolled content never visually bleeds into navigation controls.

## 3. Section Reveals (`IntersectionObserver`)

- Elements marked `.reveal` enter cleanly as they cross `threshold: 0.08` (`rootMargin: "0px 0px -24px 0px"`), then immediately unobserve to release resources.
- **Above-the-fold safety guarantee:** Any `.reveal` element with `getBoundingClientRect().top < vh * 1.35` on initial paint is marked `.in-view` immediately so content is never trapped invisible.
- In `reduced` / `off` modes (or if `IntersectionObserver` is absent), all elements render visible immediately.

## 4. Real-Value KPI Count-Ups (`[data-count-to]`)

- Numbers animate over `540ms` using cubic ease-out (`1 - (1 - p)^3`) only once per element (`dataset.counted = "1"`).
- Initial and final values strictly match the real numeric attribute (`data-count-to`) — zero fabricated counts.
- In `reduced` / `off` modes, the exact final value renders instantaneously.

## 5. Gentle Parallax (`.parallax-layer`)

- Active strictly in `full` motion mode.
- Updates `--parallax-y` clamped to `[0, 48px]` (`min(y * 0.14, 48)`) to preserve spatial grounding without inducing motion discomfort.
