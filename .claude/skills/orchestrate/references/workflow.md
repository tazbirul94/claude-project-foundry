# Sequential role-agent delivery

The main conversation is the coordinator. This is a foreground subagent chain, not parallel agents, a background scheduler or an agent team. Verify actual delegation tools and installed role definitions before starting. Use real eng-backend, eng-frontend, eng-tester, eng-qa and eng-bugfix agents; retain eng-reviewer for final independent analysis. Do not invoke a shell command named after an agent. If separate agents cannot run, report BLOCKED with missing capability; do not substitute same-session role-playing without user direction.

## Establish one scope
Recover task, acceptance criteria, constraints, repository instructions/decisions, actual source checkpoint and existing changes. Identify backend/frontend/test paths and agree only consequential missing contract/design choices. Protect unrelated edits. For new products resolve requirements/material design first using existing kickoff/design procedures, then resume this chain. Explicit planning/review-only requests do not authorize a delivery chain's writes.

Use a safe task id and the [handoff template](../../../framework/templates/sequential-handoff.json). The coordinator maintains `docs/project/reviews/<id>-orchestration.md` or an established review-journal location. Record actual agent identity/availability, stage status and source/evidence; journals are editable local records, not signed attestations. No full conversation or secrets in handoffs.

## One stage at a time

| Order | Agent | Ownership and exit evidence |
|---|---|---|
| 1 | eng-backend | Implement scoped API/domain/data work against an explicit contract; return changed paths, contract details and focused checks |
| 2 | eng-frontend | Integrate the UI with that actual contract; cover loading/empty/error/permission states and accessible responsive interaction; return checks and gaps |
| 3 | eng-tester | Add/run meaningful unit, integration and applicable end-to-end coverage against current integrated source; preserve real failures |
| 4 | eng-qa | Assess acceptance and user journeys independently of implementers; inspect tester evidence and run approved bounded local checks; return reproducible findings |
| 5, conditional | eng-bugfix | Repair only technically supported tester/QA/reviewer defects, with root-cause evidence and regression; never waive a requirement |
| After any repair | eng-tester then eng-qa | Rerun affected automated checks and acceptance journeys on the repaired source; mark older evidence stale |
| Final | eng-reviewer | Read-only correctness/security/integration review of actual final diff, criteria and raw evidence; no code edits or delegation |

Only start the next applicable agent after the previous returns and its changes/handoff are inspected. Await termination before reusing shared paths, even after a timeout/cancellation. The coordinator reconciles contracts; agents must not overwrite one another or delegate further. A nonapplicable stage is SKIPPED with reason, never a fake agent invocation. No defects means bugfix is SKIPPED, not gratuitous edits.

Pass each agent only objective/criteria, allowed paths and shared-contract ownership, relevant decisions, source checkpoint, earlier handoff and raw diagnostics. Each returns inspected/changed files, decisions, checks with exits/results, defects, gaps and next action. Log actual agent/session identity from the tool where available. Tools/model availability and permissions still apply; model inherit is not a guarantee of availability or lower cost.

## Bounded repair and final human packet
Count every bugfix/retest/QA/reviewer cycle against at most two total repair/review rounds; a final reviewer finding uses the same remaining budget. Do not restart the budget per role. At the limit preserve evidence and escalate unresolved blockers. Do not run dependent stages on a failed prerequisite, invent success or hide missing tools; safe independent inspection may continue.

Finalize intended source/state changes, then run required approved current-source gates using the existing review workflow. A later source/config change invalidates affected tests, QA and review evidence. If returning to an implementer changes the contract, revalidate both client/server integration rather than only the edited file. Independent QA and code review cannot be replaced by the author's claim of success.

Finish the journal with objective/criteria matrix, stage ledger, actual role identities, changed files/contracts, before/after defect evidence, tester/QA outcomes, reviewer findings/dispositions, source checkpoint, required gate results, skipped/unavailable coverage, rounds used and remaining risks. Reuse review.py prepare/run/check/report when applicable; empty gates remain NOT_CONFIGURED and local records are not authenticated. No unresolved required failures, missing mandatory stages/evidence or stale results may be labeled ready. Human review/merge stays pending; no automatic commit, push or deployment.

After a meaningful delivery, the coordinator may capture sanitized actual skill-use evidence through [project learning](../../../framework/project-learning.md); role agents return evidence rather than mutate their own skills. This ignored local capture must not refresh tracked dashboards after final application receipts. Run any reviewed skill improvement/benchmarks as a subsequent sequential maintenance cycle, not nested role self-modification.
