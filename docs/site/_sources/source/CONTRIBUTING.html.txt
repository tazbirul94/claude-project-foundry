# Contributing
Use a branch and scoped changes. Read CLAUDE.md and the relevant source, tests and framework ADR before editing. Root STATE.md and ROADMAP.md are application templates, not toolkit maintenance state. Add meaningful regression tests for installer, ownership or security behavior. Run unit suite, scripts/validate.py and native component validation on a supported installed Claude version. Update relevant reports and changelog with actual results and skipped checks. Do not commit credentials, local manifests or raw private transcripts. Independent review is required for significant changes, at most two rounds before escalation. No external dependency or global config addition without explicit owner approval.

## Validate a change

```sh
python3 -m unittest discover -s tests
python3 -m pip wheel --no-deps --wheel-dir dist .
python3 scripts/check_package.py --wheel-dir dist
python3 scripts/validate.py
python3 scripts/check_docs.py
python3 .claude/framework/skill_lab.py check
python3 .claude/framework/docs.py --check
```

Regenerate owned dashboard/handbook outputs when their inputs change. Use a disposable clean export to exercise standalone helpers, workspace setup/status/rollback, application gate preview and onboarding. Native/model behavior and cross-platform/hosted results need separate evidence. Framework maintenance state belongs under docs/framework/; preserve pristine application STATE/ROADMAP in this source template.

Original contributions are distributed under the MIT license. Retain upstream notices for third-party material; do not copy code of unknown provenance. Use the pull-request template to record scope, executed checks, skipped qualification, review and rollback.

## Keep documentation focused

- README covers installation, first use and command selection; the handbook routes readers to detailed guides.
- Runtime instructions live in `.claude/`; do not add duplicate build prompts or copy generated HTML into source guides.
- Keep historical evidence dated. It proves only the checks recorded for that revision.
- Edit Markdown sources and regenerate owned outputs. Keep screenshots only when they explain an actual interface; prefer editable diagrams for workflows.

To refresh generated pages after a documentation or skill change:

```sh
python3 .claude/framework/skill_lab.py scan --apply
python3 .claude/framework/docs.py
```

Run the freshness checks above after regeneration. Routine users use slash commands; these commands are for contributors.

The package check installs only the built local wheel into a temporary environment and exercises console entry, initialization, profile updates, modification protection and removal. Build in an empty wheel output directory; keep build outputs out of Git. CI runs this lifecycle on each configured OS. Hosted results and native Claude behavior remain separate evidence.
