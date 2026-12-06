---
name: orchestrate
description: "Coordinates explicitly requested sequential backend, frontend, tester, QA and bugfix agents with bounded repairs and a final independent review. Use for multi-agent delivery, not ordinary single-task routing."
argument-hint: "<delivery goal> [acceptance criteria] [constraints]"
disable-model-invocation: false
---
# orchestrate

## When to use
Coordinates explicitly requested sequential backend, frontend, tester, QA and bugfix agents with bounded repairs and a final independent review. Use for multi-agent delivery, not ordinary single-task routing.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| delivery goal | Required | Recover the current delivery request; otherwise ask for the desired outcome. |
| criteria and constraints | Required before dependent implementation | Recover contracts and existing decisions; clarify material product or security gaps. |
| delegation capability | Required for separate-agent execution | Verify actual agent tools/availability; report BLOCKED rather than impersonate separate agents. |

**No arguments:** Recover a clear delivery task and inspect delegation availability; otherwise ask for the goal before starting agents.

## Workflow
Follow [the detailed procedure](references/workflow.md); load only relevant project context.

1. As the main coordinator, establish criteria, contract boundaries, source checkpoint and relevant stage scope.
2. Run backend, frontend, tester and QA as separate foreground agents one at a time; pass compact evidence handoffs and skip inapplicable roles with reasons.
3. If defects exist, run bugfix then tester and QA again, within two total repair/review rounds; finish with independent eng-reviewer and a human review packet.

## Output
Scoped integrated changes, agent/stage ledger, acceptance and test evidence, verified defect dispositions, current-source review report and unresolved blockers.

## Examples
**Minimal:**
```text
/orchestrate Add tenant-scoped invoice CSV export.
```
**With context:**
```text
/orchestrate Add invoice CSV export in the existing API and UI. Preserve contracts, check tenant isolation and run each role agent one at a time.
```

## Boundaries
One active role agent and one writer at a time; agents never delegate. Do not equate role-playing with separate agents. No recursive orchestration or unlimited fix loops. Preserve existing permission boundaries; no automatic installs, credentials, production actions, commits, merge or deployment. Missing required stages/evidence block closure.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
