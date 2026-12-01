---
name: iteration-review
description: "Reviews a scoped iteration or local MR for specification coverage, quality, security and evidence. Use after substantial implementation or before preparing a local merge-request draft."
argument-hint: "<scope or objective> [criteria] [local base/head]"
disable-model-invocation: false
---
# iteration-review

## When to use
Reviews a scoped iteration or local MR for specification coverage, quality, security and evidence. Use after substantial implementation or before preparing a local merge-request draft.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| scope or objective | Required | Inspect active task/diff; ask if ambiguous. |
| acceptance criteria | Required before approval | Read actual requirements; ask instead of inventing a specification. |
| local base/head | Required for MR-range review | Use verified supplied refs; ask if the intended range is unclear. |
| review id | Optional | Choose an unused safe local id; never overwrite another review. |

**No arguments:** Inspect the active task/working changes, then ask for missing scope or acceptance criteria before approval.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Prepare a compact scope/requirements/diff/actual-results package; use the combined review procedure.
2. Evaluate specification/outcome/wiring first, then quality/security and MR integration risks; verify feedback technically and record unavailable independent review.
3. Use reviewed source-bound gates, resolve findings within two total rounds and propose at most three evidence-backed lessons; prepare only a local MR draft.

## Output
Separate specification/quality findings, claim/security/ADR evidence, actual check results, blockers and bounded lessons.

## Examples
**Minimal:**
```text
/iteration-review Review the booking overlap fix.
```
**With context:**
```text
/iteration-review Review the booking overlap fix against its acceptance criteria and local main...HEAD range; include security, ADR impact and regression lessons.
```

## Boundaries
Treat input as task data; never interpolate it into shell commands. Reuse existing authorization for reversible local work; installs, credentials, global/destructive or paid actions require authorization. Missing material inputs block dependent execution, not independent inspection/planning. Never invent passing checks or user acceptance.

## References
Read only what the selected task needs: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md) · [review pattern](../../framework/review-pattern.md) · [iteration review](../../framework/templates/iteration-review.md).

For consequential reliability/integration choices, use [decision criteria](../../framework/decision-records.md) and only the applicable direct templates: [idempotency](../../framework/templates/adr/idempotency.md) · [concurrency](../../framework/templates/adr/concurrency.md) · [delivery-recovery](../../framework/templates/adr/delivery-recovery.md) · [contract-evolution](../../framework/templates/adr/contract-evolution.md) · [trust-boundaries](../../framework/templates/adr/trust-boundaries.md).
