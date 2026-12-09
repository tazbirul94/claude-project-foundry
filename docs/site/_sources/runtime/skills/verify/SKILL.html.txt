---
name: verify
description: "Runs reviewed project checks in fast or full mode and reports current-source evidence. Use for verification feedback or completion gates, not test authoring or automatic code repair."
argument-hint: "[fast or full] [scope or configured check names]"
disable-model-invocation: false
---
# verify

## When to use
Runs reviewed project checks in fast or full mode and reports current-source evidence. Use for verification feedback or completion gates, not test authoring or automatic code repair.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| mode | Optional | Use full mode; preview commands before executing within the task's authorization. |
| scope or check names | Required for fast mode | Inspect changed code and configured commands; select relevant named checks explicitly or explain missing coverage. |
| execution prerequisites | Required before commands run | Inspect tooling, command side effects and existing authorization; report unavailable prerequisites. |

**No arguments:** Inspect current source and configured gates, then run full verification when authorized and feasible; missing configuration remains NOT_CONFIGURED.

## Workflow
Follow [the detailed procedure](references/workflow.md).

1. Inspect worktree, diff, actual gate configuration and source checkpoint; resolve only consequential scope or execution gaps.
2. Preview full checks, or an explicit relevant subset for fast mode, then run approved commands with existing tools.
3. Inspect raw failures and test discovery; report coverage, actual exits and omissions. Fast success never replaces full completion gates.

## Output
Mode, source checkpoint, selected/omitted checks, raw-result summary, supported failures, coverage limits and next action.

## Examples
**Minimal:**
```text
/verify
```
**With context:**
```text
/verify fast for the changed billing code. Use the existing unit and typecheck gates; do not repair code.
```

## Boundaries
No test/code edits, automatic gate configuration, dependency installation, production traffic, remote reruns, commit or push. Run only reviewed commands within existing authorization. A full pass covers configured gates, not every possible defect; a command exit without relevant test discovery is insufficient. Report NOT_RUN and missing setup honestly.

## References
[Detailed procedure](references/workflow.md) · [Testing evidence](../../framework/testing.md) · [Runtime policy](../../framework/policy.md).
