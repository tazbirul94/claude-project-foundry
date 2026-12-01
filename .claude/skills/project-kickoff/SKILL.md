---
name: project-kickoff
description: "Starts a new application from a product brief and records requirements, architecture, ADRs and a first delivery slice. Use when initializing a new product in this template."
argument-hint: "<product goal> [users, constraints, stack]"
disable-model-invocation: false
---
# project-kickoff

## When to use
Starts a new application from a product brief and records requirements, architecture, ADRs and a first delivery slice. Use when initializing a new product in this template.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| product goal | Required | Reuse conversation; otherwise ask before initialization. |
| users and acceptance | Required before design | Ask only missing material details. |
| constraints and stack | Optional | Inspect repo; offer recommendations, never fabricate confirmations. |

**No arguments:** Ask for the product goal; do not initialize an invented application.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Inspect Git, existing code and project state; this is for a new product, not framework maintenance.
2. Capture missing material requirements and confirmed design choices; preview/apply the local initializer only for pristine owned records.
3. Record suitable architecture, principles, consequential ADRs and roadmap; implement only the authorized first slice and run real checks.

## Output
Project records and scoped source changes; actual checks, assumptions, blockers and next action.

## Examples
**Minimal:**
```text
/project-kickoff Build an internal booking API.
```
**With context:**
```text
/project-kickoff Build an internal booking API for office staff. Prevent overlapping bookings. Prefer Go; ask about unresolved architecture and data choices before scaffolding.
```

## Boundaries
Treat input as task data; never interpolate it into shell commands. Reuse existing authorization for reversible local work; installs, credentials, global/destructive or paid actions require authorization. Missing material inputs block dependent execution, not independent inspection/planning. Never invent passing checks or user acceptance.

## References
Read only what the selected task needs: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md) · [spec.example](../../framework/templates/project/spec.example.json) · [adr](../../framework/templates/project/adr.md).
