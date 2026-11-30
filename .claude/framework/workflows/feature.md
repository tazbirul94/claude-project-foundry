# feature
Entry: Acceptance criteria available.
Steps and agents/skills: Implement smallest vertical slice; test success and failure paths. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: code, tests and docs; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: build, relevant tests, independent eng-reviewer; configure actual commands and justify non-applicable gates.
Approval: external services; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
