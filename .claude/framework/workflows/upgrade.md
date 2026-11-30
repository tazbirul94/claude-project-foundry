# upgrade
Entry: Pinned current version.
Steps and agents/skills: Research release/advisories and installation source; test upgrade in isolation. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: dependency diff and compatibility report; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: build, regression, rollback; configure actual commands and justify non-applicable gates.
Approval: third-party installation; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
