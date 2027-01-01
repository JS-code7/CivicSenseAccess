# MynU Visual Reference Audit

**Inspected Source of Truth (Read-Only):**  
`C:\Users\Jeet soni\Downloads\mynu-b4-main\mynu-b4-main` *(Next.js 16.5.3 + React 19.3.1 + Tailwind 4.3.3 + Capacitor 8)*  
*(Note: `C:\Users\Jeet soni\Downloads\MYNU-main\MYNU-main` contained only `README.md`, so `mynu-b4-main` is the authoritative complete source tree.)*

## Files Inspected
- `app/globals.css` — core CSS variables, Tailwind `@theme inline` tokens, shadows, radii, animations, reduced motion
- `app/layout.tsx` — `DM_Sans` + `Fraunces` font loading, `themeColor: "#F6F0E8"`
- `app/page.tsx` — warm landing layout with dual ceramic entry cards
- `components/admin/admin-shell.tsx` — responsive sidebar + header + main viewport shell
- `components/admin/admin-sidebar.tsx` — `w-64` ↔ `w-[4.5rem]` `#27231F` Ink sidebar with `#D49B54` Honey active pill
- `components/admin/metric-card.tsx` — serif `tabular-nums` KPI cards with rounded-full status icon wells
- `components/admin/status-badge.tsx` — rounded-full status pills pairing dot + label (AA contrast)
- `components/admin/page-header.tsx` — `SampleDataNotice` (honey border/tint), `Card`, `EmptyRow`
- `components/food-card.tsx` — `plate`, `feature` (`bg-secondary/70` blush tint), and `row` ceramic card variants

## Exact Extracted Colour Palette (`app/globals.css`)
| MynU Token | Exact Hex / Expression | Semantic Role |
|---|---|---|
| `--cream` | `#F6F0E8` | Warm porcelain / linen page canvas |
| `--soft-white` | `#FFFCF7` | Tactile ceramic card surface |
| `--cocoa` | `#6B432E` | Primary brand earth-brown |
| `--honey` | `#D49B54` | Golden accent, active nav pill, focus ring |
| `--sage` | `#89967C` | Positive / calm organic success tone |
| `--blush` | `#E6C9B8` | Warm secondary surface / feature card tint |
| `--terracotta` | `#D77C6A` | Warm clay alert / destructive tone |
| `--ink` | `#27231F` | Espresso-charcoal sidebar & primary text |
| `--border` | `color-mix(in oklab, #6B432E 14%, transparent)` | Warm cocoa hairline (`rgba(107, 67, 46, 0.14)`) |
| `--muted` | `color-mix(in oklab, #E6C9B8 35%, #F6F0E8)` | Soft tinted panel (`#F0E2D7` approx.) |
| `--muted-foreground` | `color-mix(in oklab, #27231F 68%, #F6F0E8)` | AA-readable warm secondary text |
| `--sage-ink` | `color-mix(in oklab, #89967C 42%, #27231F)` | AA-darkened success text on tint |
| `--honey-ink` | `color-mix(in oklab, #D49B54 38%, #27231F)` | AA-darkened warning text on tint |
| `--terracotta-ink` | `color-mix(in oklab, #D77C6A 48%, #27231F)` | AA-darkened danger text on tint |

## Typography, Shape, Shadow & Motion Extracted
- **Display Font:** `Fraunces` (soft variable serif, `axes: ["SOFT", "opsz"]`) → self-hosted fallback stack: `Georgia, "Iowan Old Style", "Palatino Linotype", "Noto Serif", ui-serif, serif` *(zero external Google Fonts CDN to preserve offline/self-hosted rule).*
- **Body Font:** `DM Sans` → self-hosted fallback stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", "Noto Sans Devanagari", "Noto Sans Gujarati", ui-sans-serif, sans-serif`.
- **Shape System:** `--radius: 1.25rem` (`20px` cards, `12px` medium, `8px` small, `28px` feature/hero, `999px` pill badges & circular icon wells).
- **Shadows (Warm Cocoa-Tinted):**
  - `--shadow-soft: 0 10px 30px -18px rgba(107, 67, 46, 0.40)`
  - `--shadow-plate: 0 18px 30px -14px rgba(107, 67, 46, 0.45), 0 4px 10px -4px rgba(107, 67, 46, 0.25)`
- **Motion Curves:** `cubic-bezier(0.2, 0.7, 0.2, 1)` (`rise 0.6s`, `drawer 0.35s`) + strict `prefers-reduced-motion: reduce`.
- **Surface Material / Texture:** MynU relies on warm handmade-ceramic tonal contrast (`#F6F0E8` cream vs `#FFFCF7` soft-white vs `#E6C9B8` blush) rather than raster noise images. We enhance this authentically with an ultra-lightweight seamless local SVG grain (`ceramic-grain.svg` at `4.5%` cocoa opacity, `espresso-grain.svg` for dark mode) that keeps zero tiling seams and full readability.

## Uncertain / Not Transferred Items
- **No external CDN fonts:** `Fraunces`/`DM Sans` are loaded via Google Fonts in Next.js, but CivicSense maintains a zero-CDN rule — fallback serif/sans stacks are documented clearly until local `.woff2` files are licensed and bundled.
- **No restaurant imagery or menu terminology:** Only MynU's visual design system (palette, serif/sans hierarchy, Ink/Honey sidebar, ceramic cards, blush feature surfaces, cocoa shadows, notice boxes) is transferred — all CivicSense branding, six engines, and citizen workflows remain untouched.
