# test
Entry: Defined behavior.
Steps and agents/skills: Choose unit/integration/contract/E2E scope; test authorization and failures. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: tests and raw results; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: actual execution exit codes; configure actual commands and justify non-applicable gates.
Approval: new test tools; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.

Focused owners: unit-testing for isolated behavior and integration-testing for actual boundaries; use load-testing for authorized traffic or performance-testing for reproducible profiling/comparisons only when relevant. Read .claude/framework/testing.md for evidence and environment scope.
