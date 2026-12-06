---
name: qa
description: "Assesses acceptance criteria and user journeys with evidence, exploratory checks and actionable defects. Use for functional quality assurance or release readiness; testing skills own automated test implementation and bugfix owns repairs."
argument-hint: "[scope or user journey] [acceptance criteria] [environment]"
disable-model-invocation: false
---
# qa

## When to use
Assesses acceptance criteria and user journeys with evidence, exploratory checks and actionable defects. Use for functional quality assurance or release readiness; testing skills own automated test implementation and bugfix owns repairs.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| scope and acceptance criteria | Required before a QA verdict | Recover the task, requirements and actual diff; ask only about material ambiguity. |
| environment and test evidence | Required for executed validation | Inspect available local tools and supplied results; report inaccessible coverage as UNVERIFIED. |

**No arguments:** Inspect the active change and requirements; ask for scope if unclear and do not invent a release verdict.

## Workflow
Follow [the detailed procedure](references/workflow.md); load only relevant project context.

1. Map criteria and critical user journeys to current-source evidence; include invalid input, permissions and relevant accessibility/responsiveness.
2. Inspect or run approved local acceptance/smoke checks and exploratory scenarios; separate actual outcomes from inferred coverage.
3. Return reproducible defects and coverage gaps without fixing application code; recheck supplied fixes and leave human acceptance explicit.

## Output
Acceptance matrix, executed/exploratory evidence, severity-ranked defects with reproduction, coverage gaps and a human-review readiness recommendation.

## Examples
**Minimal:**
```text
/qa Check the invoice export journey.
```
**With context:**
```text
/qa Validate invoice export for tenant isolation, empty/error states, keyboard access and narrow screens using the local app.
```

## Boundaries
Do not edit application code or weaken tests to obtain a pass. Review-only requests return findings without execution or report-file writes. Execute only approved bounded local checks; avoid production data, live transactions, new dependencies or external access without authorization. Missing tools or evidence stay UNVERIFIED; QA is not human merge approval.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
