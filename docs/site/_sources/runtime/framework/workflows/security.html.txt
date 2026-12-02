# security
Entry: Threat boundary defined.
Steps and agents/skills: Trace assets, trust boundaries, auth and untrusted inputs; use reviewer. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: threat model and findings; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: negative authorization and secret checks; configure actual commands and justify non-applicable gates.
Approval: credential access and active scans; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.

Use iteration-review for scoped source-bound gates, security/claim/ADR evidence and local MR drafts. Review at most two rounds; unavailable independent review stays UNVERIFIED. Propose at most three evidence-backed checklist lessons for the next iteration; no automatic instruction/permission rewrites.
