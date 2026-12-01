# ADR <unique project id>: <consequential decision>
Status: proposed — mark accepted only with actual owner authorization; supersede rather than erase accepted history.
Date / source revision / owner / supersedes or superseded by:

## Context and decision trigger
Actual requirement, affected callers/writers, existing contracts and why a decision is needed now. Explain why existing mechanisms are insufficient. Do not select a pattern only because it is available.

## Invariant and failure cases
State the observable business/security/data invariant and authoritative enforcement boundary. Describe concrete duplicate, concurrent, crash, compatibility or trust-boundary scenarios as relevant; unrelated concerns may be omitted with a reason.

## Decision and rationale
Chosen mechanism and scope, unresolved owner choices, provider/version assumptions and why it satisfies the invariant. A proposal is not evidence that the mechanism is implemented or the decision accepted.

## Alternatives and tradeoffs
Compare credible simpler/existing options, correctness/failure limits, latency/availability, cost and operational complexity. Reject options with requirement-linked evidence, not preference alone.

## Validation and evidence
Concrete acceptance/failure tests, actual commands/results and source/provider versions; mark planned tests NOT_RUN and unknown guarantees UNVERIFIED. Independent agreement is not execution evidence.

## Consequences, rollout and rollback
Migration/backfill, mixed-version deployment, observability/owner, retention/replay, rollback/compensation and irreversible side effects as applicable. List residual risks, acceptance authorization where required, and next action.
