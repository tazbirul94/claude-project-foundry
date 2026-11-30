# pr
Entry: Reviewable revision.
Steps and agents/skills: Inspect diff, run checks, summarize behavior and limitations. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: PR description and evidence; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: applicable gates and independent review; configure actual commands and justify non-applicable gates.
Approval: external publication; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
