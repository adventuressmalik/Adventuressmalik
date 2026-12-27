# Design System — adventuressmalik.com

## 1. Colour Palette (Light & Dark Modes)
Adapts the editorial palette across both modes with WCAG 2.2 AA contrast:

| Token | Light Mode (Textured Sky Blue) | Dark Mode (Deep Science Navy) | Usage |
|---|---|---|---|
| `--bg` | `#E2F2FC` (Light Sky Blue + grain) | `#0A1E33` (Deep Navy + grain) | Primary textured page background |
| `--bg-soft` | `#D1E9F8` (Sky Blue) | `#102B47` | Alternating section surface |
| `--surface` | `#F7FBFE` | `#143556` | Cards, reader panels, inputs |
| `--text` | `#0D2238` (Deep Navy) | `#EAF5FD` | Primary body & heading text |
| `--text-muted` | `#2B4865` | `#BDDDF5` | Secondary descriptions |
| `--accent` | `#0B3D6B` (Dark Blue) | `#3888C7` | Primary buttons, accents, active states |
| `--accent-ink` | `#082D50` (Dark Blue) | `#87CEFA` (Light Sky Blue) | Links, interactive text |

## 2. Typography
- **English Editorial Headings:** `Libre Baskerville`, Georgia, serif
- **English Interface & Body:** `Source Sans 3`, system-ui, sans-serif
- **Long-form Reading:** `Literata`, `Noto Serif`, Georgia, serif
- **Hindi / Sanskrit Headings:** `Noto Serif Devanagari`, serif
- **Hindi / Sanskrit Body:** `Noto Sans Devanagari`, sans-serif

## 3. Layout & Hero Rules
- **Desktop Hero:** Two-column compact editorial layout (`min-height: 380px`, `max-height: 460px`, <= 55% viewport height). Text column ~58%, portrait frame ~42%.
- **Mobile Hero:** Compact vertical stack, cropped portrait, accessible primary/secondary CTAs, no horizontal overflow.
- **Motion:** Subtle opacity crossfade on hero portraits; completely disabled under `prefers-reduced-motion: reduce`.
