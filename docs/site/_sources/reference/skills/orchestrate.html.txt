# /orchestrate
[Native source](../../../.claude/skills/orchestrate/SKILL.md)

## Purpose
Opt-in delivery with separate backend, frontend, tester, QA and bugfix agents, one stage at a time, followed by independent code review.

## When to use
The user explicitly requests coordinated sequential agent delivery. Use /work for ordinary scoped work without this overhead.

## When not to use
Parallel writers, same-session role-playing presented as independent agents, unbounded repair loops or an environment with no delegation capability.

## Invocation
```text
/orchestrate Add tenant-scoped invoice CSV export.
/orchestrate Add invoice CSV export in the existing API and UI. Preserve contracts, check tenant isolation and run each role agent one at a time.
```

Native argument hint: `<delivery goal> [acceptance criteria] [constraints]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| delivery goal | Required | Recover the current delivery request; otherwise ask for the desired outcome. |
| criteria and constraints | Required before dependent implementation | Recover contracts and existing decisions; clarify material product or security gaps. |
| delegation capability | Required for separate-agent execution | Verify actual agent tools/availability; report BLOCKED rather than impersonate separate agents. |

**No arguments:** Recover a clear delivery task and inspect delegation availability; otherwise ask for the goal before starting agents.

## What it does
The main coordinator scopes contracts/paths, invokes actual role agents in foreground order, inspects compact handoffs, repairs supported findings within two total rounds and records current-source validation and final review.

## Outputs and ownership
Integrated scoped changes and a human review packet with actual identities, stage ledger, source checkpoints, checks, acceptance coverage, findings/dispositions and remaining risks. Coordinator owns shared contracts and evidence integration.

## Questions and decisions
Resolve consequential product/security/contract gaps and verify agent availability. Inapplicable roles are SKIPPED with reasons; absent required agents are not impersonated.

## Permissions and side effects
Implementation/testing roles have scoped write/command tools; QA has command execution but no Edit/Write inventory; final reviewer stays read-only. Permissions still govern actions and Bash is not a sandbox. No nested delegation, installs, credentials, production writes, commit or deployment by implication.

## Validation and completion
Wait for one role to return before the next. After repairs run tester then QA on the changed source. Required gate failures, stale evidence, missing mandatory stages or unresolved material findings block readiness; humans approve merge.

## Failure and recovery
Stop dependent work on failed prerequisites, await termination before reusing shared paths, and escalate after at most two total repair/review rounds. No silent single-session fallback when separate agents are unavailable.

## Example
The invocation examples above illustrate requests, not captured live-model executions.

## Related components
[Backend agent](../agents/eng-backend.md) · [Frontend agent](../agents/eng-frontend.md) · [Tester](../agents/eng-tester.md) · [QA agent](../agents/eng-qa.md) · [Bugfix agent](../agents/eng-bugfix.md) · [Reviewer](../agents/eng-reviewer.md) · [Sequential delivery](../../sequential-delivery.md)
