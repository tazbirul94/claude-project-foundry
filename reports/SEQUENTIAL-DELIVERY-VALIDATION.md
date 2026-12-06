# Bugfix, QA and sequential delivery validation — 2026-12-06

## Delivered

- `/bugfix`: safe reproduction or explicit diagnostic gap, supported root cause, minimal repair, meaningful regression and actual before/after checks.
- `/qa`: acceptance/user-journey matrix, relevant exploratory/local acceptance checks, reproducible defects and coverage gaps without application repairs.
- `/orchestrate`: an opt-in main coordinator using actual separate foreground backend, frontend, tester and QA agents, conditional bugfix → tester → QA repair cycles, and final independent eng-reviewer.
- Five new role definitions: eng-backend, eng-frontend, eng-tester, eng-qa and eng-bugfix. Existing planner/reviewer remain read-only. Delivery writers have scoped Edit/Write/Bash; QA has Bash but no Edit/Write. Bash is not a filesystem sandbox and existing permissions apply.
- Standalone bugfix/QA/orchestrate prompts accept a single task plus optional criteria/constraints through foundry.py. Printing them never executes agents or a model.
- Compact handoff template, actual-identity/source/evidence ledger, one active role at a time, no nested delegation and two total repair/review rounds for the entire chain. Inapplicable stages are SKIPPED with reasons; absent required agents are not impersonated.
- Current-source human packet guidance, explicit blockers and human merge approval. No automatic installs, credentials/production access, commit, push or deployment.

## Validation performed

| Check | Result and coverage |
|---|---|
| Full unit suite | 213 passed in a disposable committed source snapshot, including clean export/standalone helper tests; the user/source Git index was untouched |
| New distribution regressions | Four tests pass for complete role/skill/handoff packaging, no setup-time execution, custom QA collision refusal before writes, offline installed prompts, edited-role update/removal refusal and preservation of application work |
| Existing prompt CLI tests | Eight pass, including literal task handling, catalog rendering and read-only readiness |
| Static source/native subset | PASS, 21 skills and 7 agents; role-specific tool inventories validated without broadening planner/reviewer tools |
| Documentation | PASS, 64 semantic scenario definitions linted; nine new normal/missing/adversarial definitions are not live evaluation results |
| Native CLI inventory | Enumerated 21 skills and 7 agents; malformed-metadata negative control also exited 0, so enumeration does not prove metadata semantics or behavior |
| Dashboard | [Desktop/mobile browser checks pass](evidence/sequential-dashboard-checks.json), including all local guide links, task search/filter/copying and no document overflow |
| Derived output | Handbook/dashboard freshness checked; structure SVG/PNG regenerated locally |
| Whitespace | git diff --check passes |

An independent read-only repository review found no supported defect in the reviewed skill/role/prompt/installer definitions. It noted that clean export only accepts Git-tracked canonical source; export was therefore tested in a disposable committed snapshot containing the intended new assets, not by staging the user's work.

## Limits

The orchestration is a model-followed prompt/procedure over available native delegation, not a deterministic Python scheduler or automatic agent team. No live Claude role chain, application ticket, paid Claude session, production service, new dependency or hosted deployment was run. Scope/ordering/review behavior still requires live qualification in the approved environment. Local handoffs and reviewer identities are editable, self-reported evidence rather than signed attestations. No token, cost, productivity or defect-rate improvement was measured.

Native definitions use the documented [Claude subagent syntax](https://code.claude.com/docs/en/sub-agents) and [skill syntax](https://code.claude.com/docs/en/skills). Installation/update preserves existing ownership and refuses unowned collisions or changed managed files. Use the reviewed source update before expecting new roles in an existing installation.
