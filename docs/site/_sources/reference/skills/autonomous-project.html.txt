# /autonomous-project
[Handbook](../../README.md) · [Runtime source](../../../.claude/skills/autonomous-project/SKILL.md)

## Purpose
Carry an agent-led project plan, existing-project setup or feature task through real edits, checks, bounded review repairs and a resumable handoff.

## When to use
Plan/setup/implement/resume when the user wants a complete bounded delivery workflow with actual source-aware checkpoints.

## When not to use
Unattended model execution, destructive setup, automatic hooks, secret handling, external publishing or bypassing existing project decisions.

## Invocation
Claude uses /autonomous-project; Codex uses $autonomous-project. Autocomplete hint: `<plan | setup | implement | resume> [task, criteria or run id]`.

```text
/autonomous-project plan
```
```text
/autonomous-project implement Add integer addition. Acceptance: add(2, 3) returns 5; preserve existing behavior. Use run id addition.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| mode | Optional | Use read-only plan until an active setup/implementation/resume request is clear. |
| task and acceptance | Required before implementation | Recover actual requirements/contracts; ask only about consequential gaps. |
| run id | Required before resume | Recover the current checkpoint path/id or ask which run to resume. |

**No arguments:** Inspect current context and produce a read-only plan; do not infer authority to implement from dirty files.

## What it does
Both entries read the same [common procedure](../../../.claude/framework/portable-workflows/autonomous-project.md), linked directly from SKILL.md. The agent inspects, selects actual capabilities, performs code/setup work and corroborates review. The portable helper controls durable source/check state; it does not call an LLM or prove a self-reported review.

## Outputs and ownership
Read-only plan or local delivery outcome, actual checks, findings/blockers and a private Git-admin run/handoff with exact resume command. User-owned app conventions/settings and unrelated changes remain intact.

## Questions and decisions
Recover actual acceptance criteria and check commands. Inspect runtime/tool prerequisites; ask only about consequential missing inputs, destructive actions, secret access or external writes. Use scaffolds only when applicable and delegate only with clear file ownership/integration.

## Permissions and side effects
Plan writes nothing. Setup/implementation use already authorized reversible local work, with inspected gate commands executing under user privileges. No implicit global installs, permissions, hooks, background model jobs, commit, push or deployment. Run summaries exclude raw logs and sensitive values.

## Validation and completion
See [workflow commands and mode semantics](../../autonomous-project-workflow.md). Run real focused checks before full configured gates, review the actual diff, and allow at most two total repair checkpoints. Only current full verification plus recorded zero supported findings produces VERIFIED_LOCAL; human acceptance and hosted/native model behavior remain separate. Resume refuses stale source/config and never auto-resets.

## Failure and recovery
Missing gates/dependencies remain blockers. Failed checks and unresolved review findings are recorded without raw output; inspect safe diagnostics separately. At the repair limit save an INCOMPLETE handoff. Branch/HEAD/tree/config drift requires inspection, not silent adoption. Interrupted run locks and Git/admin state need reviewed recovery; no force cleanup is provided.

## Example
Run plan, then implement the addition task above using the existing fixture tests; checkpoint each actual slice, run fast/full gates, review evidence and save handoff. Resume the returned run id in the same branch/worktree after revalidation.

## Related components
[Workflow guide](../../autonomous-project-workflow.md) · [Capability inventory](../../autonomous-capabilities.md) · [Unified review](unified-review.md) · [Handoff](handoff.md) · [Verification](verify.md)
