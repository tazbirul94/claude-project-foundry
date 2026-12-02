# frontend
Entry: User flow and API contract.
Steps and agents/skills: Implement responsive loading, error, empty and success states. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: UI and tests; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: build, accessibility and E2E where available; configure actual commands and justify non-applicable gates.
Approval: new dependencies; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
