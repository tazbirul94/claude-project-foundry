# Visual README validation — 2026-12-07

The README now introduces the toolkit visually, then walks through one-time installation, first requests, command selection, sequential delivery, learning and the relevant guides. Daily use remains slash-command-first.

## Assets

- Three local editable SVG diagrams explain the repository model, sequential role/repair loop and evidence-driven learning cycle. They use local font fallbacks with no remote assets, scripts or embedded images.
- The dashboard PNG is a fresh real local screenshot, not a mock execution or benchmark. Its task is illustrative and no passing application result is asserted.
- Diagram source is maintained in scripts/render_readme.py; actual screenshots require capturing the current local dashboard. SVGs include title/description metadata and Markdown images have descriptive alt text. Essential setup and workflow information remains available in text.
- The real screenshot exposed a Python refresh command in the old sidebar copy. It was changed to slash-command guidance before the final capture; no runtime behavior was changed.

## Checks performed

- Visual inspection of rendered diagrams and the generated README desktop preview; a long bugfix label was shortened to avoid crowding its box.
- [README browser checks](evidence/readme-browser-checks.json) pass: all four images decode, local anchors resolve, the installer copy control preserves its text, and desktop/390px mobile layouts have no document overflow or out-of-viewport images. Clipboard API was stubbed.
- All SVGs parse as XML and have title/description metadata; no active/remote image content was generated.
- Focused suites: 35 skill-lab tests and 12 documentation-renderer tests passed.
- Source metadata/documentation checks and Git whitespace checks pass; handbook and dashboard are rebuilt and freshness-checked after the changes.

Local headless rendering is not live GitHub rendering or a full accessibility audit. No application behavior, model benchmark, deployment or publication was exercised by this documentation change. The full application/framework suite was not rerun for this scoped visual/copy change.
