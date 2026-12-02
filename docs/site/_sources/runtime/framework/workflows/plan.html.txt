# plan
Entry: Scoped objective.
Steps and agents/skills: Inspect constraints; decompose dependency-ordered tasks and acceptance criteria. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: plan and handoff; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: contract consistency; configure actual commands and justify non-applicable gates.
Approval: scope expansion; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
