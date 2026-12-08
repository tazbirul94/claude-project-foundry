---
name: benchmark
description: "Runs or reports revision-bound skill benchmarks under matched conditions, one skill and arm at a time. Use for measured skill evaluation; project observations and structural scores are not benchmark results."
argument-hint: "[status | skill or benchmark scope]"
disable-model-invocation: false
---
# benchmark

## When to use
Runs or reports revision-bound skill benchmarks under matched conditions, one skill and arm at a time. Use for measured skill evaluation; project observations and structural scores are not benchmark results.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| scope | Required before execution | Recover the active learning cycle or used skills; otherwise report available evidence and ask for scope. |
| fixture and conditions | Required for a measured run | Inspect frozen cases, target fixture and approved model/tool/budget context; clarify only missing material conditions. |

**No arguments:** Recover an active cycle or clear skill scope; with none, show existing benchmark status and ask which skill to evaluate before execution.

## Workflow
Use [the detailed procedure](references/workflow.md); run internal helpers yourself rather than ask the user to type them.

1. For status, report current/stale evidence read-only. For execution, freeze the selected skill, suite, fixture and actual conditions.
2. Run baseline/candidate in separate clean copies sequentially using actually available authorized execution; capture outputs and metrics without fabricating provenance.
3. Import complete actual results, compare matched conditions and refresh/report internally; leave promotion to the reviewed learning cycle.

## Output
Current measured results or explicit NOT_RUN/BLOCKED, actual conditions/repetitions, quality and token/time deltas, coverage limits and local evidence/report paths.

## Examples
**Minimal:**
```text
/benchmark status
```
**With context:**
```text
/benchmark bugfix using the active learning cycle and approved model context.
```

## Boundaries
No synthetic/partial/stale results represented as measured. No guessed model identity, tokens, cost or execution APIs. No model/dependency/credential use outside existing authorization, no production traffic, no instruction promotion by this skill and no parallel benchmark arms.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
