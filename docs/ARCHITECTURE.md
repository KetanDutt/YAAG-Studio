# Architecture

## Runtime shape

`index.html` is deliberately self-contained. Its markup, CSS, and application JavaScript are inline so a user can keep one file, open it offline, and retain a portable print workflow. There are no package installs, external fonts, CDN assets, APIs, or build steps.

## Main components

- **Settings sidebar:** native inputs, selects, checkboxes, radio cards with generated inline-SVG layout diagrams, palette controls, and event text area.
- **Preview page:** a page-sized semantic article containing title/year, month layout, and footer.
- **State:** one JavaScript `state` object. UI settings are read into state, normalized, then used to render and persist.
- **Persistence:** browser `localStorage`, guarded with `try/catch` for restricted/file contexts.
- **Portable setup:** JSON export via Blob/download; JSON import via `FileReader`, size-limited and normalized against allowlists.
- **Print:** CSS variables carry chosen physical dimensions. A dynamic `@page` rule, exact mm page box, and `@media print` hide the builder UI.

## Render paths

- **Month-grid path:** creates twelve mini-month panels; each has weekday labels and a fixed 6×7 date grid. Grid placement is row-first or column-first.
- **Annual-matrix path:** creates a 12-row CSS grid with a month-label column and 31 date columns. Every actual date is calculated from the selected year; short-month trailing cells remain blank.
- Shared settings (year, labels, palette, type, page dimensions, notes, events) are applied to both render paths where relevant.

## Input safety and resilience

- Imported keys/options are constrained to explicit allowed values; imported booleans must be true booleans.
- Titles and notes are assigned with `textContent`, not HTML interpolation.
- Color values are validated as six-digit hex before being applied.
- Event text is length-limited and parsed as bounded lines; impossible month/day combinations are ignored and reported.
- Local storage, export downloads, and file import fail gracefully where browser permissions are restricted.

## Render paths (layout variants)

`paper.dataset.layout` selects the stylesheet branch and is one of `months`, `matrix`, or `agenda`:

- `months` — the twelve mini-month panel path.
- `matrix` — the annual wall matrix (12 rows × 31 date columns).
- `agenda` — the same 12 × 31 grid structure as the matrix, styled as open ruled agenda cells with letter-spaced month labels. It shares the matrix renderer but its own CSS branch; keep the two in sync.

## App shell and height chain

`.app` is a flex column (`min-height: 100dvh`), so the topbar takes whatever height it needs and `.workspace` absorbs exactly the remainder via `flex: 1 1 auto; min-height: 0`. This replaced a hard-coded `height: calc(100vh - 84px)`, which silently cut the bottom off the preview whenever the topbar wrapped to a second row at narrow or zoomed viewports. Stretching the type scale or adding a topbar action can no longer break the fit.

Mobile (≤760px) restores normal document flow: the workspace stops flexing and the page scrolls, with the sheet scaled as a whole rather than re-flowed.

## Preview transform and fitting

The sheet is always laid out at its true physical size in millimetres (`--page-w` / `--page-h`). Screen fitting is purely visual: `fitScale` is computed from the stage's client size, and the sheet is transformed with `translate(panX, panY) scale(fitScale * zoom)`. Consequences:

- A window resize only needs `updateFit()`, not a full re-render. A `ResizeObserver` on the stage covers container-driven changes too (topbar wrap, sidebar toggle, scrollbar).
- The percentage readout is `fitScale * zoom`, so 100% of the fit is the natural "see the whole page" state.
- The printed output strips the transform entirely, so screen and paper cannot drift apart.
- PNG export derives its pixel dimensions from the millimetre page size, not the transformed bounding box, so exports stay sharp at any zoom.

### Zoom and pan maths

`zoom` is a multiplier over `fitScale`, so `1` always means "the whole sheet fits". `zoomAt(next, focalX, focalY)` converts the pointer into stage-centred coordinates and scales the existing pan offset by the same ratio, which is what keeps the point under the cursor fixed:

```text
ratio = next / zoom
panX  = cx - (cx - panX) * ratio      // cx = pointer x relative to stage centre
```

`clampPan()` then limits the offset to the overhang of the zoomed sheet:

```text
halfX = max(0, (pageW * mm2px * fitScale * zoom - stageW) / 2)
panX  = clamp(panX, -halfX, halfX)
```

Because the clamp depends on the rendered size, it is re-applied after every zoom, drag, and refit. Zoom is bounded to `[1, 5]`× the fit scale.

## Performance notes

The entire year is a small bounded DOM (up to 504 date cells in the mini-month grid, or 372 date cells plus 12 month labels in the matrix/agenda grid), rendered locally. There is no network or runtime dependency cost.

- Text, number, range, and colour inputs are debounced (60ms for range/colour, 140ms for text) through a single `scheduleRender()` timer; discrete controls (`select`, checkbox, radio, year, custom hex) render immediately on `change`.
- Pointer panning writes only a `transform` and does not re-render.
- Palette application is a single pass; custom colour input has one render path.
- Backdrop blur is limited to three chrome surfaces, and continuous animation is avoided so compositing stays cheap on mobile.

## Trade-offs

The inline single-file model makes offline use and handoff simple, but makes automated unit-level testing and code navigation less modular than a bundled multi-file application. This project favors portability over a framework/build pipeline.