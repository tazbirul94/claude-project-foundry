---
name: unified-review
description: "Reviews actual scoped changes against code, tests and requirements, returning evidence-backed findings without repairs. Use for a portable read-only change review."
argument-hint: "[review scope or local base/head]"
disable-model-invocation: false
---
# unified-review

## When to use
Reviews actual scoped changes against code, tests and requirements, returning evidence-backed findings without repairs. Use for a portable read-only change review.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| scope or focus | Optional | Inspect current changes and the active review goal; ask for a consequential missing range or contract. |

**No arguments:** Inspect current changes and the active review goal; ask for a consequential missing range or contract.

## Workflow
Follow the [common procedure](../../framework/portable-workflows/unified-review.md) directly. These are shared workflow steps, not an instruction to invoke another runtime.

1. Inspect actual request, project instructions, source state and existing evidence.
2. Corroborate findings from actual diff, code and tests; keep review read-only.
3. Report actual checks, gaps and next action; never imply an unperformed native invocation or independent review.

## Output
Prioritized actionable findings with locations/evidence and human review gaps.

## Examples
**Minimal:**
```text
/unified-review Review the current diff.
```
**With context:**
```text
/unified-review Review staged and unstaged changes for regressions and authorization defects. Do not edit code.
```

## Boundaries
No source edits or report writes unless requested. No installs, hooks, global settings, credential changes, automatic subagents, commit, push or publication. Preserve local work and report missing verification honestly.

## References
[Detailed procedure](references/workflow.md) · [Common procedure](../../framework/portable-workflows/unified-review.md).
