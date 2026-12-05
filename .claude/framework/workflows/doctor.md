# doctor
Entry: cloned project template or optionally installed framework.
Steps and agents/skills: Run local doctor; inspect reported conflicts without auto-fixing. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: diagnostic report; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: integrity and config checks; configure actual commands and justify non-applicable gates.
Approval: repairs beyond owned files; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
