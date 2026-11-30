# Release process

The app intentionally has no dependency installation or compilation step.

1. Update `VERSION` and `CHANGELOG.md`.
2. Run `python3 scripts/check_project.py`. It parses the HTML, checks DOM-ID integrity, runs the JavaScript syntax check, the calendar-core suite, the render-path/contrast suite, and verifies required docs exist. To include the optional jsdom boot, install jsdom outside the repo and expose it:
   ```sh
   npm install --prefix /tmp/domtools jsdom
   NODE_PATH=/tmp/domtools/node_modules python3 scripts/check_project.py
   ```
3. Complete relevant browser, accessibility, and print scenarios in `QA_CHECKLIST.md`.
4. Review `README.md`, `PRODUCT_SPEC.md`, and `KNOWN_LIMITATIONS.md` against actual behavior.
5. Create a clean archive that includes `index.html`, `README.md`, `VERSION`, `CHANGELOG.md`, `docs/`, `scripts/`, and `tests/`. Include the reference image only when sharing the documented design context; do not include user event data or exported settings.
6. Test opening the archived `index.html` offline and run a sample print/save-as-PDF.
7. Record browser versions and printer/paper details for any release-specific visual sign-off.

Do not describe the app as WCAG certified or guarantee print dimensions/colors without completed independent audits and physical proofs.

## No-CI Policy

**Never add GitHub Actions workflows (`.github/workflows/`) or CI pipelines to this project in the future.** All verification is run locally via `python3 scripts/check_project.py`, which covers both suites in `tests/`.

## Release checklist at a glance

| Step | Command / action |
|---|---|
| Version bump | edit `VERSION`, add a `CHANGELOG.md` entry |
| Docs in sync | `README.md`, `docs/DESIGN_SYSTEM.md`, `docs/KNOWN_LIMITATIONS.md`, `docs/PRODUCT_SPEC.md` |
| Structural checks | `python3 scripts/check_project.py` |
| Visual/print proof | work through `docs/QA_CHECKLIST.md` in a real browser |
| Offline check | open the packaged `index.html` from disk with no network |
| Archive | `index.html`, `README.md`, `LICENSE`, `VERSION`, `CHANGELOG.md`, `.gitignore`, `docs/`, `scripts/`, `tests/` |
