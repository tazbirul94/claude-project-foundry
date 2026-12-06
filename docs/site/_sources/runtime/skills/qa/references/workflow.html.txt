# Quality assurance against actual outcomes

## Scope and evidence
Recover the requested scope, observable acceptance criteria, current source/diff and environment. Distinguish tester-authored automated coverage from QA's acceptance/user-journey judgment. Read only relevant product decisions and contracts. A test count is not evidence that a journey works; mocked APIs do not prove a live browser-to-server integration.

Build a compact matrix: criterion/journey, applicable risks, check or inspection, expected/observed outcome, source checkpoint and status. Statuses are VERIFIED, INFERRED, UNVERIFIED, FAILED or BLOCKED with evidence/reason; SKIPPED needs an explicit applicability reason. No criteria means no acceptance verdict: continue safe inspection and clarify material ambiguity.

## Validate without repairing
Use an existing local app, disposable fixtures and approved commands/tools. Check relevant success and failure journeys, boundary/invalid inputs, authn/authz and tenant isolation, empty/loading/error states, persistence and recovery. For UI work include keyboard/navigation, basic accessible labeling and narrow-screen behavior where tools permit. For APIs cover real status/payload/error contracts and validation. Apply only relevant lenses; do not fabricate a UI for a backend-only request.

Review-only requests do not execute commands or write files. Otherwise inspect argv and tool side effects before bounded local acceptance/smoke checks. No application edits, assertion weakening, dependencies, real transactions, production data or live service credentials by implication. A Bash-capable QA role is instruction-constrained, not a filesystem sandbox. Missing browser, test runner, accounts, fixtures or external environment stays UNVERIFIED/BLOCKED as appropriate.

For every defect supply severity, requirement, source location when known, environment, exact reproduction, expected/observed behavior and evidence. Separate confirmed defects from hypotheses and suggestions. Send repairs to [bugfix](../../bugfix/SKILL.md); do not silently fix them while judging acceptance. After a fix inspect changed paths and rerun affected journeys only when authorized; invalidate stale checks and request retesting where appropriate.

## Handoff
Return the acceptance matrix, executed check results, defect list, missing coverage and readiness recommendation. Required failed criteria, unresolved material defects or missing mandatory evidence block readiness. No findings means no supported defect was found, not proof of no defects. Return findings in chat unless a report file was requested. Human review decides acceptance/merge.
