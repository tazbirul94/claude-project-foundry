# init
Entry: New project with approved purpose.
Steps and agents/skills: Agree scope, initialize only project-local framework, inspect install plan. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: installation and task state; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: installer dry-run and rollback rehearsal; configure actual commands and justify non-applicable gates.
Approval: global setup; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
