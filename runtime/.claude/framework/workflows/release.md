# release
Entry: Candidate revision and configured checks.
Steps and agents/skills: Inspect clean diff, tests, independent review, changelog, rollback and known risks. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: release checklist and evidence; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: all applicable blocking gates and no critical findings; configure actual commands and justify non-applicable gates.
Approval: publish, deploy or tag; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
