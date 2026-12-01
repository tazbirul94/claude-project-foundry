---
name: implement-change
description: Implement features, fix bugs, refactor or test the actual project using its established architecture, relevant profiles, quality gates and bounded independent review.
disable-model-invocation: false
---
Input: $ARGUMENTS or the user's scoped feature/fix/refactor/test request. Not for framework catalog research or unrelated writing.
Read `.claude/framework/policy.md`, `STATE.md` and relevant `docs/project/` decisions. If this is a new undescribed product, use project-kickoff; if a change requires new system boundaries, use architecture-design. For a new backend skeleton use backend-scaffold; otherwise use established decisions without redesigning every task. Reuse confirmed design.json choices; ask only about materially missing/changed choices. Project planning files can be checked with `python3 .claude/framework/project.py check`; passing that structural check is not semantic acceptance or an application test.
Determine intent/risk, use `python3 .claude/framework/framework.py route <intent>` when useful, and read only the matching workflow in `.claude/framework/workflows/`. Read selected relevant profile files, never all profiles. Select profiles from `docs/project/config.json` if present; for the optional installer fallback to `.claude/framework/config.json`. Validate assumptions against actual manifests.
Implement the smallest reviewable slice in the project's chosen source layout. Inspect existing commands before running them; no invented tests/packages/APIs. Configure actual reviewed checks using `.claude/framework.local.json` only when needed and keep it ignored. Empty gates do not establish success. Independent eng-reviewer reviews significant changes; depth <=1, retries <=1 and review rounds <=2 are advisory bounds.
Update project ROADMAP.md/STATE.md and use `.claude/framework/templates/handoff.json` for compact task evidence if useful. Record source revision, changes, actual commands/exits, unresolved findings and next action. Run relevant project tests and inspect diff before delivery; do not substitute framework self-tests for application checks.
Global changes, package installation, credentials, paid services, destructive operations and publication require authorization. Stop at failed blocking checks or missing material contracts and report evidence rather than claiming completion.

After significant slices use iteration-review for source-bound gates, security, claim evidence, MR findings and bounded review-pattern lessons.
Use resolve-conflicts if concurrent work or Git conflicts block the task; do not overwrite another contributor’s changes.
For focused testing, use unit-testing or integration-testing for behavior/boundaries, load-testing for bounded system traffic, and performance-testing for profiling/baseline comparisons; select only relevant skills.
