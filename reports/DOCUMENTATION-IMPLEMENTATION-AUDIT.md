# Documentation and implementation audit — 2026-12-09

## Scope and method

Inventoried every existing Git-visible Markdown file, including runtime procedures, user guides, framework history, templates, examples and archived third-party evidence. The [hashed inventory](evidence/documentation-audit.json) records per-file scope and unfinished-work markers. Generated HTML is checked separately by the handbook freshness check. Ignored build directories and private local evidence are excluded.

The inventory is a full-file structural/marker scan, not a claim that every natural-language assertion was semantically verified. Current commands, role definitions, installer ownership, shared gates and learning/reporting procedures were cross-checked against source and targeted execution. Historical research and reports retain their original dated conclusions; templates intentionally retain fields to fill from actual project evidence.

## Findings and resolutions

| Finding | Resolution | Evidence |
|---|---|---|
| Command-selection and mechanism guides described obsolete skill/agent counts and default settings | Removed obsolete counts; documented all current specialist entry points, scoped delivery roles and distribution-specific hook defaults | Component/documentation checks and current native definitions |
| Portable/team setup still required a source clone and manual helper calls | Made CLI installation, preview/apply and slash-command setup the normal path; retained explicitly labeled maintenance alternatives | CLI lifecycle check and aligned installation/helper guides |
| Source-helper restrictions were presented as restrictions of the whole product | Distinguished existing-directory source helper from new-directory CLI initialization and global tool install from project-local skill discovery | Installation guide and built-wheel checks |
| CLI update could not express profile/hook changes that the documented installer supports | Added update --profiles/--hooks/--no-hooks forwarding; omitted flags retain existing selections | CLI unit regressions and installed-wheel profile replacement |
| Invalid init profile created a directory before failing | Validate available bundled profiles before directory creation; report creation errors clearly | Invalid-profile regression and built-wheel no-write assertion |
| CI tested helper source but did not install the packaged CLI | Added wheel build and isolated installed-package lifecycle check to each OS job | Locally executed package check; hosted CI not executed in this audit |
| Shared gate guidance still pointed exclusively to private configuration | Corrected setup/configuration guides to separate shared gates from personal additions | Configuration source and existing gate/review tests |
| Historical qualification pages could appear current | Added a current capability map and clear links from historical status pages | Handbook links and freshness validation |

## Intentional limits

The [implementation status map](../docs/implementation-status.md) separates delivered functionality from optional future work. Live model/role execution, real matched benchmark outcomes, service integrations, global Claude skill deployment, recurring jobs, signed attestations, crash-safe concurrent transactions and release publication cannot be established by this local audit. No evidence or measurements were fabricated to fill those gaps.

No unrelated skill rewrite, paid evaluation, credential use, publication, history rewrite, commit or push was performed. Root application STATE.md and ROADMAP.md remain pristine templates.

## Validation

Local checks qualify only this source snapshot and the cases actually exercised; CI configuration is not a hosted run result.

- Markdown inventory: 335 files read and hashed, excluding this report to avoid self-reference. Scope: 109 runtime instructions, 23 intentional templates, 108 current guides/references, 58 historical/research records, 5 teaching examples and 32 archived source-evidence files.
- `python3 -m unittest discover -s tests`: 239 tests run, 238 passed and 1 skipped (PowerShell unavailable locally).
- Teaching sample: 3 tests passed. Backend API example: 5 tests passed.
- Built the wheel with `python3 -m pip wheel --no-deps --wheel-dir /tmp/foundry-audit-wheel .` and ran `python3 scripts/check_package.py --wheel-dir /tmp/foundry-audit-wheel`: PASS in an isolated environment without a source checkout.
- `python3 scripts/validate.py`: PASS, 24 skills and 7 agents.
- `python3 scripts/check_docs.py`: PASS, 702 local links and documented component/example alignment. Its 73 semantic scenarios were linted, not model-executed.
- Handbook build/freshness: CURRENT, 203 pages. Dashboard freshness: CURRENT; no behavioral benchmark results claimed.
- `git diff --check`: PASS.

Execution environment: local macOS, Python 3.14. Browser, native agent invocation, hosted CI and external/model integration qualification were not rerun. No independent agent review was performed in this audit.
