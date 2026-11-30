# onboard
Entry: Existing repository.
Steps and agents/skills: Inspect versions, instructions, CI and ownership; propose profile and checks. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: stack inventory and gate config; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: doctor and reviewed target checks; configure actual commands and justify non-applicable gates.
Approval: new command execution; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
