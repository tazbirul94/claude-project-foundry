# migration
Entry: Schema/version change with owner.
Steps and agents/skills: Plan expand/contract, backfill, compatibility, backup and restore rehearsal. Main conversation implements; eng-reviewer reviews significant changes independently. Follow policy limits.
Artifacts: migration and rollback plan; structured handoff with source revision and next action.
Dependencies: actual repository manifests/contracts, selected profile, reviewed commands; no automatic installation.
Gates: isolated migration, rollback and data-integrity checks; configure actual commands and justify non-applicable gates.
Approval: production data writes; also all global, destructive, credential and paid actions.
Recovery: on failure preserve raw diagnostic evidence, retry at most once after a reasoned fix, then mark BLOCKED with next action. Never waive a gate silently.
Completion: artifacts inspected, applicable gates executed, independent review addressed and handoff updated. Skip irrelevant stages explicitly with reason.
