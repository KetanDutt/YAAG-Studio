# Tests

Two complementary, dependency-free layers:

- `../scripts/check_project.py` — repeatable static checks, an optional Node syntax check, and both test suites below. This is the single command to run.
- `../docs/QA_CHECKLIST.md` — manual functional, accessibility, responsive, and physical-print scenarios that static analysis cannot cover.

## Suites

### `test_calendar_core.py`

Extracts the pure helpers (`monthLength`, `weekNumber`, `parseEvents`, `readableAccent`, colour maths) from the inline script and exercises them in Node. Covers leap years, century rules, week numbering for both week starts, impossible-date rejection, and accent contrast.

### `test_render_paths.py`

Guards the state and render-path regressions fixed in 1.2.0.

- **Static invariants** read directly from `index.html`: the agenda stylesheet and renderer agree on `data-layout`, no stale `data-agenda` hook remains, `renderTimer` is declared, reset persists to storage, the mobile rules keep the printable sheet at its true page width, panning uses pointer events with capture, resize refits instead of re-rendering, and every `$('id')` reference resolves to real markup.
- **jsdom smoke test** (optional) boots the real application, switches through all eight layouts, changes paper size and year, types into debounced fields, and clicks reset — asserting on 12 mini-month panels, 372 matrix cells, the `data-layout` key for each variant, the live preview metadata, persisted defaults, and zero uncaught errors.

## Running an individual suite

```sh
python3 tests/test_calendar_core.py
python3 tests/test_render_paths.py          # verbose
python3 tests/test_render_paths.py --quiet  # one summary line (used by the checker)
```

## Enabling the jsdom layer

jsdom is **not** a project dependency and the app never needs it. Install it anywhere and point Node at it:

```sh
npm install --prefix /tmp/domtools jsdom
NODE_PATH=/tmp/domtools/node_modules python3 tests/test_render_paths.py
```

Without it, that layer prints `SKIP` and the static layer still runs. The project has no CI by policy (see `../docs/RELEASE.md`), so these checks are run locally before a release alongside the manual QA checklist.
