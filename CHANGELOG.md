# Changelog

## 1.2.2 — 2026-11-30

Preview fitting and navigation.

### Fixed
- **The sheet could be clipped at the bottom.** The workspace height was hard-coded to `calc(100vh - 84px)`; when the topbar wrapped to a second row (narrow windows, browser zoom, extra actions) the preview silently overflowed. The app is now a flex column, so the workspace always receives exactly the height left under the topbar.
- Fit was only recalculated on `window.resize`. It now also re-fits on orientation change and whenever the stage itself changes size (`ResizeObserver`), covering topbar wrapping, sidebar sections collapsing, and scrollbars appearing.
- Panning could push the sheet completely out of view. The pan offset is now clamped to the sheet's overhang, so a zoomed sheet is always reachable.

### Changed
- **Wheel / trackpad scroll now zooms toward the pointer** instead of a fixed step at the centre, and the delta is normalised across `deltaMode` values so Firefox and trackpads behave like pixel deltas.
- **Click-drag pans** with a 3px threshold and immediate pointer capture, so a click is never mistaken for a drag and a fast drag that leaves the stage keeps panning.
- Zoom steps are multiplicative (×1.2) rather than additive, so the control feels consistent at every depth.
- Zoom is bounded to `1×`–`5×` of the fit scale. The old floor of 65% of the fit scale is gone; there is no reason to shrink the sheet smaller than the window.
- Double-click, the `Fit` button, and clicking the percentage readout all refit and re-centre; `Reset view` and `0` clear the pan offset.

## 1.2.1 — 2026-11-30

Palette change only. No layout, behaviour, layout maths, or print output changed.

### Design
- Replaced the botanical green / warm-neutral interface with a **cool grey and steel-blue** palette: `#F2F4F6` canvas, `#E7EAEE` preview surface, `#1A2129` slate ink, and a single `#2B5C86` steel-blue accent.
- Dark mode is now a deep slate-blue room (`#0D1117` canvas, `#182028` cards) lit by an ice-blue accent (`#84B8E4`).
- Ambient wash, glass fills, dividers, hover tints, shadows, the primary button gradient, layout thumbnails, the favicon tile, and the brand mark's accent cell were all retuned to the cool palette.
- Every text pair was re-verified: all 20 light/dark combinations clear WCAG AA 4.5:1 (lowest light 4.84:1, lowest dark 7.23:1).
- The nine sheet palettes (Forest, Ocean, Clay, Lavender, Citrus, Rose, Mono, Slate, Cobalt) are **unchanged** — they describe printable content, not the interface theme, and the default remains Forest.

## 1.2.0 — 2026-11-30

Interface redesign plus a round of correctness, performance, and accessibility fixes found while auditing the app end to end. No features were removed and no dependencies were added.

### Design — "Print Studio" identity
- Replaced the cool blue product palette with a botanical print-studio palette: warm neutral canvas, ink-green type, forest accent, and a matching sage dark mode. Every token pair was re-checked for text contrast.
- Introduced a documented type ramp (`--text-2xs` … `--text-xl`) and tabular numerals for dates, zoom, and length values so numeric values scan cleanly.
- Rebuilt the workspace as three floating spatial layers over a near-invisible ambient wash: glass topbar, glass settings panel, and a glass preview surface. Print surfaces stay fully opaque.
- Added a floating glass preview toolbar with zoom out / percentage / zoom in / **Fit** / **Reset view**, and a live paper + orientation readout.
- Sidebar sections are collapsible (`aria-expanded`), so long settings lists can be folded down to the task at hand.
- The Google Calendar setup dialog now opens with a short fade/rise animation, traps focus on open, closes on Escape or backdrop click, and returns focus to the trigger.
- Toasts now carry a status icon, and error versus success is signalled by icon and text as well as colour.

### Fixes
- **Yearly agenda layout was inert.** The stylesheet keyed off `[data-agenda="true"]` while the renderer emitted `data-layout="matrix"`, so the agenda rendered as a wall matrix. Both keys are now `data-layout`, and the agenda variant renders as designed.
- **Debounced edits threw a `ReferenceError`.** `scheduleRender()` used a `renderTimer` variable that was never declared, so any debounced text/range input failed before re-rendering.
- **Reset did not persist.** "Reset to defaults" updated the screen but never wrote to storage, so the previous settings returned on reload.
- **Mobile sheet was distorted.** Below 760 px the sheet width was overridden with a percentage while its height stayed in millimetres, breaking the page ratio. The sheet now keeps its true page box and is fitted with a transform.
- **Window resize re-rendered the whole calendar.** It now refits the existing sheet, which is both faster and avoids losing scroll/pan state.
- **Panning was mouse-only.** Dragging now uses pointer events with pointer capture, so it works on touch and pen, and no longer leaks listeners on `window`.
- **PNG export was blurry at small zoom levels.** Export dimensions are now derived from the real page size in millimetres instead of the zoomed bounding box.
- **Zoom controls could not be reset meaningfully.** "Fit" re-measures the stage; "Reset view" clears both pan and zoom.

### Accessibility
- The preview stage is focusable with an accessible name and description, and supports arrow-key panning plus `+`, `-`, and `0` zoom shortcuts.
- Collapsible sections, the zoom toolbar, the preview stage, and the dialog expose correct roles, labels, and expanded state.
- Focus-visible rings, list-style separators, and reduced-motion behaviour are unchanged or strengthened; no text relies on colour alone.

### Housekeeping
- Added `.gitignore` and stopped tracking compiled Python bytecode.
- Corrected the README project map (it listed a PDF that is not in the repository) and documented the new preview controls, collapsible sections, and keyboard shortcuts.
- Updated `docs/DESIGN_SYSTEM.md`, `docs/UI_AUDIT.md`, `docs/QA_CHECKLIST.md`, and `docs/ARCHITECTURE.md` to match the shipped interface.

## 1.1.0 — 2026-11-26

Premium visual refinement, responsive polish, and documented design direction.

- Replaced the decorative radial canvas with a quiet print-studio neutral and reduced sheet shadow; the paper remains the visual focal point.
- Added a restrained, translucent functional top bar with opaque, legible controls and fallback surfaces; no glass is applied to the printable content.
- Replaced Unicode action glyphs with consistent inline SVG icons and the generic monogram with a 12-cell calendar signature mark.
- Reduced tracked all-caps copy, systematized spacing/color/type/radius tokens, improved mobile toolbar wrapping and zoom, and added visible active/focus states.
- Added `prefers-reduced-motion` support and dark-mode semantic tokens.
- Added pre-change UI audit, design system, Unslop adaptation/attribution, and updated project docs.

## 1.0.0 — 2026-11-26

First reviewed YAAG Studio release.

- Added the reference-inspired 12-month-row × 31-date annual wall matrix.
- Added single-row/single-column month overviews, row/column flow for grid layouts, and a persistent builder dark mode.
- Hardened imported settings and calendar-year/event input handling; bounded event annotations and setup-file size, and report malformed/impossible dates.
- Fixed week-number calculations to use UTC arithmetic (avoids DST drift), removed duplicate custom-color render handlers, and made margin/date-size indicators reflect their current values.
- Added a color-contrast adjustment for accent-colored text on the printable page while preserving the selected accent for decorative fills.
- Corrected the editorial month-heading selector and ensured weekend shading respects its toggle in the annual matrix.
- Added project architecture/product/privacy/accessibility/limitations/release documentation, design summaries, QA guidance, and static + calendar-core checks.
