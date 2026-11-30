# QA and release checklist

## Automated static check

Run `python3 scripts/check_project.py` from the project root. If Node.js is installed, it also syntax-checks the extracted inline application script.

## Functional scenarios

- [ ] Fresh browser state starts on year 2027, A2 landscape, 4×3, Monday-first.
- [ ] Change year to a leap year (2024): February has 29 days; 2023 has 28.
- [ ] Change year to a common-year century (2100): February has 28 days; confirm upper/lower bounds are reflected back into the input.
- [ ] Toggle Monday/Sunday; verify mini-month positions and week-number labels.
- [ ] Switch month grid through all arrangements; confirm all twelve months appear once.
- [ ] Switch row-first/column-first on a multi-row month grid; check chronological reading order.
- [ ] Select 12×1 and 1×12; verify density hint and no overflow.
- [ ] Select Annual wall matrix: 12 month rows, day columns 1–31, correct weekday per real date, and blank dates after 28/29/30-day months.
- [ ] Check matrix weekend tint on/off; check events in valid matrix cells.
- [ ] Add valid events, malformed dates, impossible dates (for example 02-30), multiple labels for one date, and >50 lines; confirm accepted labels and warning status.
- [ ] Exercise palettes, custom hex/color picker, paper tones, line weights, date size, margin label, and all title/footer toggles.
- [ ] Toggle dark mode; reload; verify it persists and the printed calendar surface remains light.
- [ ] Export a setup, import it, and verify state. Try invalid/oversized JSON and confirm graceful handling.
- [ ] Reset defaults and confirm it returns to the initial configuration, and that a reload keeps the reset state.
- [ ] Select Yearly agenda; confirm month labels are shown once per row and cells are open/ruled rather than the wall-matrix grid.
- [ ] Collapse and expand each sidebar section; confirm `aria-expanded` flips and the chevron rotates.
- [ ] Type rapidly in the events box and drag a range slider; confirm the preview updates without console errors and without a full render per keystroke.
- [ ] Confirm the sheet fits on first paint at every window size, including narrow laptops, browser-zoomed layouts (110–150%), and after the topbar wraps to two rows. Nothing should be clipped at the bottom.
- [ ] Use the zoom toolbar: zoom in/out, **Fit**, and **Reset view**; confirm the percentage readout and that Fit restores the whole-page view after a window resize.
- [ ] Scroll-wheel zoom: the point under the cursor stays under the cursor. Verify in both Chrome and Firefox (line-based wheel deltas).
- [ ] Trackpad pinch/scroll zooms smoothly and never jumps more than ~10% per notch.
- [ ] Click-drag the sheet to pan when zoomed in; the cursor shows a grab/grabbing state and a plain click does not shift the view.
- [ ] Pan far in one direction, then zoom out — the sheet must remain reachable and re-centre rather than drifting off-screen.
- [ ] Resize the window and rotate a phone/tablet while zoomed; the sheet refits and stays centred.
- [ ] Drag the preview to pan on mouse, touch, and pen; confirm the drag ends cleanly outside the stage.
- [ ] Focus the preview stage and use arrows to pan, `+`/`-` to zoom, `0` to reset.
- [ ] Trigger a success toast and an error toast; confirm the icon, wording, and colour all agree.
- [ ] Open the Google Calendar dialog with the keyboard; confirm focus moves inside, Escape closes it, and focus returns to the trigger when closed.

## Browser and accessibility smoke checks

- [ ] Test in current Chrome/Edge and Firefox; include Safari if available.
- [ ] Tab through controls; confirm focus is visible and radio/select actions are operable.
- [ ] Inspect labels with a screen reader or accessibility tree; confirm date cells have understandable names in matrix mode.
- [ ] Resize to a narrow viewport; confirm settings and preview remain reachable.
- [ ] Test high zoom and browser text zoom; check clipped controls and calendar title.
- [ ] Emulate `prefers-reduced-motion: reduce`; confirm smooth scrolling and transitions are suppressed.
- [ ] Check top-bar translucency with backdrop-filter supported and unsupported; text/action contrast must remain clear.
- [ ] Verify the opaque paper surface remains print-faithful in both builder light and dark modes.

## Print checks

- [ ] Print/save to PDF at A2 landscape in 100% scale; confirm one page, full year, no UI controls.
- [ ] Check A3 and A4 landscape and portrait; confirm the selected layout's proportions and legibility.
- [ ] Compare Annual wall matrix on A2 and A3; check label/date readability and open writing area.
- [ ] Confirm browser headers/footers are disabled and chosen paper is supported by the dialog/printer.
- [ ] Print one physical sample; evaluate faint lines, custom accent, and actual non-printable margins.

## DOM-level regression harness (optional)

A quick way to exercise the real render paths without a browser: load `index.html` in jsdom, dispatch `change`/`input` events on the controls, and assert on the resulting DOM. Useful assertions that already catch real regressions:

- `.month` count is 12 in every `months` layout, and 0 in `matrix`/`agenda`.
- `#paper` `data-layout` equals `months`, `matrix`, or `agenda` — never a stale value.
- `.matrix-day` count is 372 and `.matrix-month-label` count is 12.
- `#previewMeta` reflects the current paper size and orientation.
- `#packHint` warns when the India pack is shown for a non-2027 year.
- No `jsdomError` entries are emitted (catches undeclared variables and thrown handlers).
- Long-run checks: typing in `#events` must not throw, and "Reset to defaults" must persist to `localStorage`.

## Known test limitation

This project has no automated browser or visual-regression harness in the repository (and no CI by policy — see `RELEASE.md`). The repository check validates structure and JavaScript syntax, not rendered layout, screen-reader behavior, browser-specific print engines, or physical output. Complete manual checks before a public production release.