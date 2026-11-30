# YAAG Studio design system

## Product intent

A quiet print studio for a writable annual artifact. The calendar sheet — not the interface chrome — is the primary visual moment. Liquid Glass is interpreted as a light floating material for navigation, panel, and tool layers only; it is never applied to the paper surface or to date cells.

Identity keywords: **botanical, editorial, precise, calm**. Warm neutral paper stock, ink-green type, a single forest accent, and one signature detail (the 12-cell calendar mark that also appears in the brand tile, the favicon, and the sheet's accent bar).

## Tokens (screen UI)

Implemented as CSS custom properties in `:root` and overridden in `body.dark-mode`. Values below are the shipped values.

| Token | Light | Dark | Use |
|---|---|---|---|
| `--ui-ink` | `#1C2420` | `#EEF2EE` | Primary copy |
| `--ui-muted` | `#59645D` | `#A3AEA6` | Helper copy, metadata |
| `--ui-line` | `rgba(28,36,32,.09)` | `rgba(255,255,255,.09)` | Dividers, control borders |
| `--ui-paper` | `#F3F1EC` | `#0C120E` | App canvas |
| `--ui-stage` | `#E9E6DE` | `#121A15` | Preview work surface |
| `--ui-card` | `#FFFFFF` | `#16211A` | Opaque card fill |
| `--brand` | `#2F5D46` | `#8FC7A3` | Primary action, focus, active state |
| `--brand-dark` | `#26493A` | `#6FB28C` | Primary button gradient end |
| `--focus` | `#2F5D46` | `#8FC7A3` | Focus ring |
| `--ui-success` | `#2B7449` | `#7FD3A2` | Success feedback |
| `--ui-warning` | `#8A6428` | `#DDB775` | Caution feedback |
| `--ui-error` | `#A13638` | `#E49393` | Invalid input, error toast |

Palette swatches on the sheet (Forest, Ocean, Clay, Lavender, Citrus, Rose, Mono, Slate, Cobalt) are **content**, not chrome: they stay available in every theme because they describe the printed artifact. Accent text on the sheet is darkened as needed for contrast against white; decorative accent bars and tints keep the chosen colour.

## Glass material tokens

Three material strengths, deliberately only three. Material reveals a hint of the ambient wash behind it, never enough to hurt readability.

| Token | Role |
|---|---|
| `--glass-primary` | Topbar and settings panel base fill |
| `--glass-secondary` | Low-weight secondary surfaces |
| `--glass-floating` | Preview toolbar, dialog, toast — the strongest material |
| `--glass-border` | Bright inner edge (light catch) |
| `--glass-edge` | Quiet outer boundary |
| `--glass-highlight` | `inset 0 1px 0` inner highlight |
| `--blur-sm` / `--blur-md` / `--blur-lg` | `12px` / `22px` / `36px` blur with `135–155%` saturation |

Rule: opaque paper, translucent chrome. Text is never placed on a translucent surface without an opaque or near-opaque backing.

## Elevation layers

| Layer | z-index | Material |
|---|---|---|
| 0 — canvas | — | Ambient wash over `--ui-paper` |
| 1 — app content | — | Opaque |
| 2 — panels | — | `--glass-primary`, `--shadow-float` |
| 3 — topbar / toolbar | `30` / `5` | `--glass-primary` / `--glass-floating` |
| 4 — popovers | — | `--glass-floating` |
| 5 — dialog | `50` | `--glass-floating` + `--shadow` |
| 6 — toast | `60` | `--glass-floating` + `--shadow` |

Shadows are warm-tinted and soft (`--shadow`, `--shadow-float`); no element carries a black, high-contrast, or multi-layer dramatic shadow.

## Type scale

System sans for the interface, local stack only — no webfonts. Calendar output can independently choose Sans, Serif, Mono, or Rounded.

| Token | Size | Use |
|---|---|---|
| `--text-2xs` | `10.5px` | Microcopy, range values |
| `--text-xs` | `11.5px` | Toggle labels, helper text |
| `--text-sm` | `12.5px` | Secondary labels, field rows |
| `--text-base` | `14px` | Body and controls |
| `--text-lg` | `17px` | Section emphasis |
| `--text-xl` | `22px` | Panel title |

Headings use sentence case with slightly negative tracking. Uppercase is reserved for the tiny section numerals, weekday abbreviations on the sheet, and the agenda month labels. Numeric values (zoom, sizes, dates) use `font-variant-numeric: tabular-nums`.

## Spacing and shape

UI rhythm: 4, 8, 12, 16, 24, 32px (`--space-2` … `--space-8`). Radii: controls `9px`, surfaces `14px`, panels `20px`, dialog `22px`, pills `999px`. Print layout continues to use millimetres because physical dimensions matter. Keep boundaries subtle; avoid nested borders.

## Material and depth rules

- **Content layer:** opaque, paper-like, fully readable. No backdrop blur on the printable page or calendar cells.
- **Primary chrome:** glass topbar, glass settings panel, glass preview surface, each with a 1px edge and a soft ambient shadow.
- **Secondary surfaces:** controls keep near-opaque fills so focus rings and text contrast stay predictable.
- **Background:** two extremely low-opacity radial fields (a green and a warm tan) at ≤5% opacity. No blobs, no visible gradients, no continuous animation.

## Motion

| Token | Value |
|---|---|
| `--dur-fast` | `140ms` |
| `--dur-med` | `240ms` |
| `--ease-standard` | `cubic-bezier(.2,.7,.2,1)` |
| `--ease-spring` | `cubic-bezier(.22,1,.36,1)` |

Animate `transform`, `opacity`, and `box-shadow` only. Micro-interactions 140–180ms; dialog entry 320ms; nothing longer than ~350ms. Calendar layout never animates — content must stay stable while typing. `prefers-reduced-motion: reduce` disables non-essential transitions, animations, and smooth scrolling.

## Component rules

- **Buttons:** 34–38px tall, `9px` radius, 1px border, icon + label. Primary is the only filled/gradient control on screen. Hover raises brightness and nudges 1px up; active compresses; disabled drops opacity and shadow.
- **Inputs:** 40px minimum height, near-opaque fill, focus = brand border plus soft ring. Errors use the error token with an inline message, never colour alone.
- **Radio cards:** used for layout, orientation, and flow because the choice is visual; 2-column grid with SVG thumbnails that inherit the brand colour when checked.
- **Collapsible sections:** chevron rotates 90°, `aria-expanded` mirrors state, body is removed from layout (not merely faded) so the panel height is honest.
- **Zoom toolbar:** pill-shaped floating glass, icon buttons plus a tabular percentage, `Fit` re-measures the stage, `Reset view` clears pan and zoom.
- **Toasts:** floating glass card, icon + text, auto-dismiss after 3.2s, error state signalled by icon, wording, and colour.
- **Dialog:** backdrop blur, 320ms rise-and-settle entry, Escape and backdrop-click dismissal, focus moved into the dialog on open and restored to the trigger on close.

## Icon language

Inline, `currentColor` SVG line icons on a 24 viewBox with consistent stroke weight and round caps, hidden from assistive technology when paired with text. No emoji in the interface. Event annotations can display a matching SVG glyph chosen by keyword, with a legend key on the sheet.

## Reference principles

- Unslop by Damir Sokolovsky: product-specific direction, quiet chrome, richness concentrated in real content; original: https://github.com/heydamir/unslop (CC BY 4.0, attribution in `UNSLOP_ADAPTATION.md`).
- Apple HIG materials: use material to distinguish functional controls and navigation from content, sparingly: https://developer.apple.com/design/human-interface-guidelines/materials
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
