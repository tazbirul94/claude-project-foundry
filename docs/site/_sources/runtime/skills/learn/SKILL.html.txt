---
name: learn
description: "Coordinates project-driven skill learning from real task evidence and the local queue. Use to inspect learning status or improve skills sequentially; benchmarking uses its specialist and promotion retains review gates."
argument-hint: "[status | skill or improvement goal]"
disable-model-invocation: false
---
# learn

## When to use
Coordinates project-driven skill learning from real task evidence and the local queue. Use to inspect learning status or improve skills sequentially; benchmarking uses its specialist and promotion retains review gates.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| scope or goal | Optional | Inspect the active cycle and reviewed queue, then process the next eligible skill within existing authorization. |
| evidence and review | Required before an update | Recover actual task evidence and attribution; leave uncertain causes unknown and do not invent observations. |

**No arguments:** Inspect the active cycle and queue; continue the next eligible skill when evidence and authorization suffice, otherwise explain the missing prerequisite.

## Workflow
Use [the detailed procedure](references/workflow.md); run internal helpers yourself rather than ask the user to type them.

1. Recover actual project evidence and current learning state; status-only requests are read-only.
2. Prepare and record sanitized observations internally, then process one reviewed instruction-gap cycle using the existing learning and lab helpers.
3. Use the benchmark procedure for matched runs; apply only actually reviewed eligible updates, close the cycle and refresh the report before the next skill.

## Output
A plain-language learning summary, actual cycle/benchmark results, reviewed update or retention/blocking, and refreshed local report without manual helper steps.

## Examples
**Minimal:**
```text
/learn
```
**With context:**
```text
/learn Improve bugfix from the reviewed failures in this project, one cycle at a time.
```

## Boundaries
No fabricated observations, grades, reviewer identities or authorization. No mid-task self-modification, global update, private-data publication or automatic Git operations. Additional execution/providers outside existing scope need authorization. Missing evidence remains UNVERIFIED/NOT_RUN.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
