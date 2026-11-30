# review
Entry: Diff and requirements available.
Steps and agents/skills: Use eng-reviewer with scoped diff and raw test evidence. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: findings with severity and file; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: findings traced to inspected code; configure actual commands and justify non-applicable gates.
Approval: waiving blocking findings; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
