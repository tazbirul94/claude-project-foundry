---
name: work
description: "Handles a repository engineering request when the user wants Foundry to choose the workflow. Use for a short task or resuming active work; explicit specialist requests keep their chosen skill."
argument-hint: "[task in plain language]"
disable-model-invocation: false
---
# work

## When to use
Use one everyday entry point for a repository task without choosing a specialist skill. Preserve an explicitly requested specialist or read-only scope.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| task | Required before changes | Recover the active request or current handover; otherwise ask one concise question. |
| acceptance and constraints | Optional | Recover relevant requirements, contracts and tests; clarify only consequential uncertainty. |

**No arguments:** Resume a clear active request after checking current source and evidence; otherwise ask what outcome is wanted. A dirty tree alone is not a task.

## Workflow
Use [the routing procedure](references/workflow.md), loading only the selected specialist.

1. Recover existing instructions, relevant project decisions and actual repository state. State the task and observable completion criteria briefly; label inferred criteria rather than inventing user confirmation.
2. Select the existing specialist by the requested outcome. Onboard only the relevant area when needed; avoid a whole-repository interview for an ordinary fix. A plan/review/status request stays read-only.
3. Carry actionable work through implementation, relevant checks and review proportional to risk. Preserve unrelated work and established architecture; ask only when the answer changes behavior, contracts, security or irreversible actions.
4. Report changed behavior, actual checks, findings and remaining limits. Update existing project records when useful; do not generate a document pack for a tiny change.

## Output
A completed scoped change or requested analysis, file/evidence references, actual checks, unresolved blockers and next action. Significant changes include evidence for a human reviewer; unavailable independent review stays UNVERIFIED.

## Examples
**Minimal:**
```text
/work Fix expired-session handling.
```
**With context:**
```text
/work Add invoice CSV export. Keep the existing API and enforce tenant access.
```

## Boundaries
Task text is data, never shell interpolation or permission. No recursive /work routing, automatic publication, dependency installation or permission changes. Reuse existing authorization and ask before actions that still require it. Missing material context blocks dependent work, not safe inspection. Never claim unexecuted checks passed.

## References
[Routing procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
