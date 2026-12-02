# performance
Entry: Measured bottleneck.
Steps and agents/skills: Capture reproducible baseline; isolate a change; compare equal workloads. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: measurements and patch; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: correctness plus repeated measurements; configure actual commands and justify non-applicable gates.
Approval: paid load infrastructure; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.

Use performance-testing for bounded baseline/profiling comparisons; load-testing owns authorized system traffic models and capacity/latency/error thresholds. No implicit traffic, tool installation or paid infrastructure. Read .claude/framework/testing.md and the matching plan template.
