# Contributing
Use a branch and scoped changes. Read STATE.md and the relevant architecture/ADR before editing. Add meaningful regression tests for installer, ownership or security behavior. Run unit suite, scripts/validate.py and native component validation on a supported installed Claude version. Update relevant reports and changelog with actual results and skipped checks. Do not commit credentials, local manifests or raw private transcripts. Independent review is required for significant changes, at most two rounds before escalation. No external dependency or global config addition without explicit owner approval.

## Validate a change

```sh
python3 -m unittest discover -s tests
python3 scripts/validate.py
python3 scripts/check_docs.py
python3 .claude/framework/skill_lab.py check
python3 .claude/framework/docs.py --check
```

Regenerate owned dashboard/handbook outputs when their inputs change. Use a disposable clean export to exercise standalone helpers, workspace setup/status/rollback, application gate preview and onboarding. Native/model behavior and cross-platform/hosted results need separate evidence. Framework maintenance state belongs under docs/framework/; preserve pristine application STATE/ROADMAP in this source template.

Original contributions are distributed under the MIT license. Retain upstream notices for third-party material; do not copy code of unknown provenance. Use the pull-request template to record scope, executed checks, skipped qualification, review and rollback.
