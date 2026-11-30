# Known limitations and proposed next steps

## Current limitations

1. **Print engine is the browser.** Print-to-PDF layout, physical margins, paper availability, and color reproduction vary by browser and printer. No bundled PDF library guarantees identical output.
2. **Single-page output.** 12×1, 1×12, and matrix layouts are intentionally dense; only larger landscape stock keeps the annual matrix comfortable for handwriting.
3. **Holiday packs are a curated static list, not a feed.** Five optional packs (India 2027, US, GB, CA, AU) ship as fixed `MM-DD: label` data inside the single file. There is no network call, no update mechanism, and no verification against an official source. Fixed-date observances stay correct across years, but movable feasts (Easter, Eid, Diwali, Thanksgiving-style rules) and the India pack's festival dates are tied to specific years — the panel shows a warning when the India pack is viewed for a non-2027 year. The nearest source of truth is the user's own entry.
4. **Annual event recurrence only.** Entries repeat by month/day; there are no year-specific dates, recurring rules, or multiple calendars. Google Calendar import (read-only OAuth, birthdays/events) is optional, requires your own OAuth client ID, needs the page served over `http(s)` rather than `file://`, and is bounded by the same 50-date / 3,000-character limits as manual entry.
5. **Week numbering conventions.** The mini-month week-number option uses calendar rows from the selected week start; it is not a configurable ISO/locale week-number standard.
6. **Custom-color contrast.** Accent text is darkened as needed to reach a 4.5:1 ratio against white, but decorative accents/tints and printer output are not automatically certified for every paper tone.
7. **Storage scope.** Local settings belong to the current browser profile; users need JSON export to move them.
8. **Localization scope.** Month and weekday names are localized for the listed locales; builder controls, print metadata, and event date-entry syntax remain English/Western numeric format.
9. **No automated browser/print visual tests.** Static checks and a manual QA matrix are provided, but cross-browser print rendering and physical proofing remain necessary.
10. **Layout density.** On screen and small paper, some formats are previews rather than comfortable handwriting layouts. A2/A3 wall matrix should be proofed before print.

## Suggested improvements (not silently enabled)

- Replace the hand-curated holiday packs with an optional, attributable data source (and a documented update policy), keeping the current offline default.
- Provide explicit ISO / locale week-number convention selection.
- Add a separate page-per-month or multi-page export mode for users who want larger event areas.
- Add automatic contrast warnings and print-friendly palette presets with a contrast preview.
- Add browser automation (Playwright) and image-based print regression tests when CI/build infrastructure is acceptable.
- Consider a locale-aware event editor and import/export format with version migrations.
