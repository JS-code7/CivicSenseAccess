# CivicSense Access — MynU-Inspired Design Specification

Defines the semantic token layer derived strictly from the real MynU source inspection ([`MYNU_VISUAL_REFERENCE_AUDIT.md`](MYNU_VISUAL_REFERENCE_AUDIT.md)).

## Core Semantic Tokens
| Semantic Token | Light (`everyday_life`) | Dark (Warm Espresso) |
|---|---|---|
| `--brand-primary` | `#6B432E` (Cocoa) | `#D49B54` (Honey) |
| `--brand-secondary` | `#89967C` (Sage) | `#A3B195` |
| `--brand-accent` | `#D49B54` (Honey) | `#E5B572` |
| `--canvas-primary` | `#F6F0E8` (Cream) | `#1B1714` (Warm Espresso) |
| `--canvas-secondary` | `#EFE6DA` | `#231E1A` |
| `--surface-primary` | `#FFFCF7` (Soft White) | `#26211D` |
| `--surface-secondary` | `#F0E2D7` (Blush-Cream mix) | `#2F2924` |
| `--surface-elevated` | `#FFFFFF` | `#362F29` |
| `--sidebar-bg` | `#27231F` (Ink) | `#15120F` |
| `--sidebar-active` | `#D49B54` (Honey pill, `#27231F` ink text) | `#D49B54` (`#1B1714` ink text) |
| `--text-primary` | `#27231F` (Ink) | `#F6F0E8` (Cream) |
| `--text-secondary` | `#5F554C` | `#D6CABC` |
| `--text-muted` | `#746A60` | `#ABA093` |
| `--border-primary` | `rgba(107, 67, 46, 0.16)` | `rgba(246, 240, 232, 0.14)` |
| `--state-success` | `#89967C` (`#474D3F` ink) | `#9EB08E` |
| `--state-warning` | `#D49B54` (`#6D4E26` ink) | `#E5B572` |
| `--state-error` | `#D77C6A` (`#7A3F34` ink) | `#E89382` |
| `--state-information` | `#6B432E` | `#D9B69A` |

## Texture & Material Variables
- `--texture-background`: `url("/static/civicsense-ui/textures/ceramic-grain.svg")` (`espresso-grain.svg` in dark mode)
- `--texture-surface`: warm subtle top radial blush highlight (`rgba(230, 201, 184, 0.22)`)
- `--texture-card`: pure ceramic soft-white `#FFFCF7` with `1px` cocoa border (`rgba(107, 67, 46, 0.14)`)
- `--texture-highlight`: warm honey glow ring on focus (`#D49B54`)

## Three MynU-Rooted Experience Themes
1. **`everyday_life` (Ceramic Editorial — Default):** `#F6F0E8` Cream canvas, `#27231F` Ink sidebar, `#D49B54` Honey active pill, `#6B432E` Cocoa primary, `#FFFCF7` ceramic cards (`20px` radius, `48dp` touch).
2. **`kids_play` (Honey & Apricot Studio):** `#FBF3E8` warm sunlit cream canvas, `#6B432E` Cocoa sidebar, `#D49B54` Honey + `#D77C6A` Terracotta + `#89967C` Sage accents, chunky `26px` cards with tactile `4px` cocoa-tinted bottom rim (`54dp` touch).
3. **`wonderland` (Sage & Linen Sanctuary):** `#FBF8F1` warm ivory (strictly preserved for C++ `civicsense_theme_tests`), `#3F4D3C` Deep Sage sidebar, `#89967C` Sage primary, `#E6C9B8` Blush surfaces, generous airy padding (`56dp` touch).
