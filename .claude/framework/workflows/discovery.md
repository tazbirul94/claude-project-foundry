# discovery
Entry: Bounded question.
Steps and agents/skills: Use targeted filenames and search, then inspect selected symbols. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: source-linked answer; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: facts trace to inspected files; configure actual commands and justify non-applicable gates.
Approval: expanded access; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
