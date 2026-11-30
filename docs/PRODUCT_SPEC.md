# Product specification

## Purpose

Let people create a one-page, wall-oriented year overview with visible dates, weekdays, and usable handwritten space. The output is a printable page, not just a screen calendar.

## Primary user journey

1. Choose the year and calendar conventions.
2. Choose a visual arrangement and page format.
3. Adjust legibility, color, writing space, and personal annotations.
4. Check the live preview, then print or save as PDF.
5. Export/import settings when the configuration needs to move between browsers.

## Supported calendar formats

### Month grid

- 4×3, 3×4, 2×6, 6×2, 12×1, and 1×12 month-panel arrangements.
- Row-by-row or column-by-column placement.
- Seven-day week headers, six fixed week rows per month, optional week numbers and adjacent-month dates.

### Annual wall matrix

- Twelve rows, one per month; 31 possible date columns per row.
- Each valid date cell shows the local weekday abbreviation and date number; weekends may be tinted; events can be annotated.
- Invalid days at the end of short months remain empty. Week-start and month flow settings are hidden because they do not apply to this presentation.
- Intended for larger landscape paper (A2 recommended minimum for practical handwriting); smaller sheets remain selectable but become dense.

### Yearly agenda

- The same 12 × 31 structure as the wall matrix, restyled as an open, lightly ruled agenda with letter-spaced month labels and no date-number emphasis.
- Suited to handwriting a year of notes rather than reading dates at a glance.

## Functional requirements

- Calendar year 1900–2100, bounded to a valid value.
- Month/day calculations respect leap years and locale month/weekday display.
- Paper options: A0, A1, A2, A3, A4, B1, B2, ArchE, ArchD, Tabloid, Legal, and US Letter; auto, landscape, and portrait orientation. Auto picks the orientation that suits the chosen arrangement.
- Theme, typography, paper tone, margin, line weight, writing-space and header/footer customization.
- Optional recurring `MM-DD: label` events, max 50 valid dates, 3,000 characters, 40 characters per label, up to 3 printed labels per date.
- Local browser settings persistence and portable JSON import/export.
- Live page preview at true physical size that **always fits the window** — re-fitting on window resize, orientation change, and any change to the available area.
- Scroll wheel or trackpad zooms toward the pointer; click-drag pans (mouse, touch, pen); double-click refits and re-centres. Plus a toolbar with zoom in/out, Fit, Reset view, and keyboard equivalents (arrows pan, `+`/`-` zoom, `0` reset).
- Print-only stylesheet and dynamic `@page` dimensions; the on-screen sheet uses the same page box as print so the two cannot drift.
- Manual dark mode for builder chrome; printable surface remains light and print-oriented.

## Interface requirements

- The settings panel is split into four collapsible sections in task order (calendar basics, layout & content, colour & print finish, personal dates) so a user can narrow the panel to the task in front of them.
- Preview metadata (paper size, orientation, zoom percentage) is always visible while editing.
- Settings changes apply live and are debounced for continuous inputs; discrete choices apply immediately.
- Errors and advisories (invalid event lines, holiday-pack year mismatch, `file://` restrictions) are stated in words next to the control that caused them.

## Non-goals

- Officially sourced, verified, or network-updated holiday/observance data, religious calendar conversion, or holiday claims. The shipped packs are curated static lists with an explicit caveat.
- Multi-year planning, event recurrence rules, data sync, collaboration, accounts, or server storage.
- Automated PDF engine, print-shop imposition, or guaranteed printer color management.
- Accessibility certification or guaranteed physical printer margins.
