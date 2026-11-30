"""Guard the render-path and state regressions fixed in 1.2.0.

Two layers, both dependency-free:

1. Static invariants read straight from ``index.html`` (the agenda CSS/renderer key
   agreement, a declared debounce timer, reset persistence, no percentage width
   override on the printable sheet inside the mobile media query).
2. An optional jsdom smoke test that boots the real application, dispatches events,
   and asserts on the resulting DOM. It is skipped when jsdom is not importable.

Run directly::

    python3 tests/test_render_paths.py

or through ``python3 scripts/check_project.py``, which invokes it.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "index.html"

FAILURES: list[str] = []
QUIET = "--quiet" in sys.argv


def check(condition: bool, message: str) -> None:
    if condition:
        if not QUIET:
            print(f"PASS  {message}")
    else:
        print(f"FAIL  {message}")
        FAILURES.append(message)


def static_checks(html: str) -> None:
    # The agenda layout must style itself through the same attribute the renderer sets.
    check('[data-layout="agenda"]' in html, "agenda stylesheet keys off data-layout")
    check(
        "paper.dataset.layout = isAgenda ? 'agenda'" in html,
        "renderer emits data-layout=agenda for the yearly agenda",
    )
    check('data-agenda' not in html, "no stale data-agenda hook remains")

    # A debounce timer must be declared before it is used.
    check(
        re.search(r"\blet\s+renderTimer\b", html) is not None,
        "renderTimer is declared",
    )

    # Reset must persist, not only repaint.
    reset = re.search(r"function defaultsReset\(\)\s*\{(.*?)\n  \}", html, re.S)
    check(reset is not None, "defaultsReset is present")
    if reset:
        body = reset.group(1)
        check("saveLocal()" in body, "defaultsReset persists to storage")

    # The printable sheet must keep its true page box on mobile.
    mobile = re.search(r"@media \(max-width: 760px\) \{(.*?)\n    \}", html, re.S)
    check(mobile is not None, "mobile media query is present")
    if mobile:
        body = mobile.group(1)
        check(
            re.search(r"\.paper\s*\{[^}]*width:\s*var\(--page-w\)", body) is not None,
            "mobile keeps the sheet at its true page width",
        )
        check(
            re.search(r"\.paper\s*\{[^}]*width:\s*min\(100%", body) is None,
            "mobile no longer overrides the sheet width with a percentage",
        )

    # Panning should use pointer events so touch and pen work.
    check("pointerdown" in html and "pointermove" in html, "panning uses pointer events")
    check("setPointerCapture" in html, "panning captures the pointer")

    # Resize should refit rather than re-render the year.
    check(
        re.search(r"addEventListener\('resize'[\s\S]{0,200}updateFit", html) is not None,
        "resize refits the sheet instead of re-rendering",
    )

    # Icon-only collapse must not strip accessible names from topbar buttons.
    topbar = re.search(r'<header class="topbar">(.*?)</header>', html, re.S)
    check(topbar is not None, "topbar markup is present")
    if topbar:
        buttons = re.findall(r"<button\b[^>]*>", topbar.group(1))
        unnamed = [
            b for b in buttons
            if "aria-label=" not in b and "title=" not in b
        ]
        check(not unnamed, f"every topbar button has an accessible name ({len(buttons)} checked)")

    # The collapsed preview stage must be reachable and described.
    stage = re.search(r'<div class="stage" id="stage"[^>]*>', html)
    check(stage is not None, "preview stage markup is present")
    if stage:
        tag = stage.group(0)
        check('tabindex="0"' in tag, "preview stage is keyboard focusable")
        check('aria-label=' in tag, "preview stage has an accessible name")
        check('role="region"' in tag, "preview stage exposes a region role")

    # Collapsible sections must pair their button with the body they control.
    toggles = re.findall(r'aria-controls="([^"]+)"', html)
    bodies = set(re.findall(r'class="section-body" id="([^"]+)"', html))
    check(bool(toggles), "collapsible section buttons are present")
    check(set(toggles) == bodies, f"section toggles target real bodies ({len(toggles)} checked)")

    # Every DOM id referenced by the script must exist in the markup.
    declared = set(re.findall(r'\bid="([^"]+)"', html))
    referenced = set(re.findall(r"\$\('([A-Za-z0-9_-]+)'\)", html))
    missing = sorted(referenced - declared)
    check(not missing, f"$() references resolve ({len(referenced)} checked)")
    if missing:
        print("      missing ids: " + ", ".join(missing))


THEME_PAIRS = [
    # (label, foreground token, background token, minimum ratio)
    ("ink on canvas", "--ui-ink", "--ui-paper", 4.5),
    ("ink on stage", "--ui-ink", "--ui-stage", 4.5),
    ("muted on canvas", "--ui-muted", "--ui-paper", 4.5),
    ("muted on stage", "--ui-muted", "--ui-stage", 4.5),
    ("muted on card", "--ui-muted", "--ui-card", 4.5),
    ("brand on canvas", "--brand", "--ui-paper", 4.5),
    ("brand on card", "--brand", "--ui-card", 4.5),
    ("error on canvas", "--ui-error", "--ui-paper", 4.5),
    ("success on canvas", "--ui-success", "--ui-paper", 4.5),
    ("warning on canvas", "--ui-warning", "--ui-paper", 4.5),
]


def relative_luminance(hex_color: str) -> float:
    value = hex_color.lstrip("#")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast_ratio(a: str, b: str) -> float:
    high, low = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def theme_blocks(html: str) -> dict[str, dict[str, str]]:
    """Extract the light (:root) and dark (body.dark-mode) token maps."""
    def tokens(block: str) -> dict[str, str]:
        return {
            name: value.lower()
            for name, value in re.findall(r"(--[a-z0-9-]+):\s*(#[0-9a-fA-F]{6})\s*;", block)
        }

    root = re.search(r":root\s*\{(.*?)\n    \}", html, re.S)
    dark = re.search(r"body\.dark-mode\s*\{(.*?)\n    \}", html, re.S)
    themes = {}
    if root:
        themes["light"] = tokens(root.group(1))
    if dark:
        # Dark mode overrides a subset; inherit anything it does not restate.
        merged = dict(themes.get("light", {}))
        merged.update(tokens(dark.group(1)))
        themes["dark"] = merged
    return themes


def contrast_checks(html: str) -> None:
    themes = theme_blocks(html)
    check(set(themes) == {"light", "dark"}, "light and dark token blocks are parseable")
    for theme, tokens in themes.items():
        failures = []
        for label, fg, bg, minimum in THEME_PAIRS:
            if fg not in tokens or bg not in tokens:
                failures.append(f"{label}: token missing")
                continue
            ratio = contrast_ratio(tokens[fg], tokens[bg])
            if ratio < minimum:
                failures.append(f"{label}: {ratio:.2f} < {minimum}")
        check(not failures, f"{theme} text contrast meets WCAG AA ({len(THEME_PAIRS)} pairs)")
        for problem in failures:
            print("      " + problem)


JSDOM_TEST = r"""
const fs = require('fs');
const assert = require('node:assert/strict');
let JSDOM, VirtualConsole;
try {
  ({ JSDOM, VirtualConsole } = require('jsdom'));
} catch (err) {
  console.log('SKIP  jsdom not installed');
  process.exit(0);
}

const src = fs.readFileSync(process.argv[2], 'utf8');
const errors = [];
const vc = new VirtualConsole();
vc.on('jsdomError', e => errors.push(String(e.message).split('\n')[0]));

// jsdom does not implement CSS layout, so give the stage a measurable box before the
// app boots. This is what makes the fit/zoom percentage assertions below meaningful.
const rect = (w, h) => () => ({
  width: w, height: h, top: 0, left: 0, right: w, bottom: h, x: 0, y: 0,
  toJSON() { return { width: w, height: h }; },
});

const dom = new JSDOM(src, {
  runScripts: 'dangerously',
  pretendToBeVisual: true,
  url: 'http://localhost:8000/',
  virtualConsole: vc,
  beforeParse(w) {
    w.confirm = () => true;
    Object.defineProperty(w.HTMLElement.prototype, 'clientWidth', {
      configurable: true, get() { return 1200; },
    });
    Object.defineProperty(w.HTMLElement.prototype, 'clientHeight', {
      configurable: true, get() { return 760; },
    });
    w.HTMLElement.prototype.getBoundingClientRect = rect(1200, 760);
  },
});
const { window } = dom;
const d = window.document;
const fire = (id, value, type = 'change') => {
  const el = d.getElementById(id);
  el.value = value;
  el.dispatchEvent(new window.Event(type, { bubbles: true }));
};
const pickLayout = value => {
  const el = d.querySelector(`input[name="layout"][value="${value}"]`);
  el.checked = true;
  el.dispatchEvent(new window.Event('change', { bubbles: true }));
};

setTimeout(() => {
  try {
    const paper = d.getElementById('paper');

    // Default render: twelve mini-month panels.
    assert.equal(d.querySelectorAll('.month').length, 12, 'default months');
    assert.equal(paper.dataset.layout, 'months', 'default layout key');

    // Every non-matrix arrangement still renders twelve panels.
    for (const value of ['3x4', '2x6', '6x2', '12x1', '1x12']) {
      pickLayout(value);
      assert.equal(d.querySelectorAll('.month').length, 12, `${value} months`);
      assert.equal(paper.dataset.layout, 'months', `${value} layout key`);
    }

    // Annual wall matrix.
    pickLayout('matrix');
    assert.equal(paper.dataset.layout, 'matrix', 'matrix layout key');
    assert.equal(d.querySelectorAll('.month').length, 0, 'matrix has no mini-month panels');
    assert.equal(d.querySelectorAll('.matrix-month-label').length, 12, 'matrix month labels');
    assert.equal(d.querySelectorAll('.matrix-day').length, 372, 'matrix date cells (31 x 12)');

    // Yearly agenda shares the grid structure but must identify itself as agenda.
    pickLayout('agenda');
    assert.equal(paper.dataset.layout, 'agenda', 'agenda layout key');
    assert.equal(d.querySelectorAll('.matrix-month-label').length, 12, 'agenda month labels');

    // Preview metadata follows paper size and orientation.
    pickLayout('4x3');
    fire('paperSize', 'A3');
    fire('year', '2030');
    assert.match(d.getElementById('previewMeta').textContent, /A3/, 'preview meta shows paper');

    // Debounced typing must not throw and must keep the render alive.
    fire('events', '03-14: Birthday\n12-25: Holiday', 'input');
    fire('title', 'Studio Test', 'input');
    assert.equal(d.getElementById('paper').dataset.layout, 'months', 'still rendering');

    // Fit maths: the sheet is fitted to the stage box, and zoom multiplies that fit.
    const zoomLabel = () => parseInt(d.getElementById('zoomLevel').textContent, 10);
    const fitPct = zoomLabel();
    assert.ok(fitPct > 5 && fitPct < 100, `fit percentage is plausible (got ${fitPct}%)`);
    d.getElementById('zoomInBtn').click();
    assert.ok(zoomLabel() > fitPct, 'zoom in raises the percentage');
    d.getElementById('zoomOutBtn').click();
    assert.equal(zoomLabel(), fitPct, 'zoom out returns to the fit percentage');
    d.getElementById('zoomFitBtn').click();
    assert.equal(zoomLabel(), fitPct, 'Fit restores the whole-page percentage');

    // Reset persists to storage.
    d.getElementById('year').value = '2031';
    d.getElementById('resetBtn').click();
    const saved = window.localStorage.getItem('yaag-studio-settings');
    assert.ok(saved, 'settings written to storage');
    assert.equal(JSON.parse(saved).year, 2027, 'reset persisted the default year');

    // Dark mode: the toggle must round-trip and repaint the body class.
    const darkBtn = d.getElementById('darkModeBtn');
    darkBtn.click();
    const afterFirst = d.body.classList.contains('dark-mode');
    darkBtn.click();
    assert.notEqual(d.body.classList.contains('dark-mode'), afterFirst, 'dark mode toggles');

    // No uncaught handler errors during the whole run.
    assert.deepEqual(errors, [], 'no uncaught errors');

    console.log('PASS  jsdom render-path and state checks');
  } catch (err) {
    console.error('FAIL  ' + (err && err.message ? err.message : String(err)));
    if (errors.length) console.error('      page errors: ' + errors.join(' | '));
    process.exit(1);
  }
}, 700);
"""


def jsdom_check() -> None:
    node = shutil.which("node")
    if not node:
        print("SKIP  render-path smoke test requires Node.js")
        return
    probe = subprocess.run(
        [node, "-e", "require('jsdom')"], capture_output=True, text=True
    )
    if probe.returncode:
        print("SKIP  jsdom not installed (npm i jsdom, or add NODE_PATH)")
        return
    import tempfile

    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as temp:
        temp.write(JSDOM_TEST)
        script = Path(temp.name)
    try:
        result = subprocess.run(
            [node, str(script), str(APP)], capture_output=True, text=True
        )
    finally:
        script.unlink(missing_ok=True)
    output = (result.stdout + result.stderr).strip()
    if output:
        print(output)
    if result.returncode:
        FAILURES.append("jsdom render-path checks")


def main() -> int:
    html = APP.read_text(encoding="utf-8")
    static_checks(html)
    contrast_checks(html)
    jsdom_check()
    if FAILURES:
        print(f"{len(FAILURES)} render-path check(s) failed")
        return 1
    print("PASS  render paths, layout keys, and reset persistence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
