# /framework-audit
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/framework-audit/SKILL.md)

## Purpose
Explicitly audit a selected Foundry area using inspected artifacts, source contracts and deterministic evidence.

## When to use
You request an audit of prompts, skills, agents, context, security, integrations, benchmarks, improvement, reporting or updates in the engineering template itself.

## When not to use
Do not use it as a substitute for application-specific security testing, a normal project feature, a paid benchmark run or permission to update external tools.

## Invocation
```text
/framework-audit
```
Autocomplete hint: `[area] [focus]`. Required information can be supplied in context; this is not a shell command or a CLI parser. Use plain-language arguments. See [argument conventions](../../skill-usage.md) for notation and permission boundaries.

**Minimal example:**
```text
/framework-audit
```
**With optional context:**
```text
/framework-audit skills: check argument contracts, references and instruction overlap; do not install upstream tools.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| area | Optional | Default to local configuration/integrity. |
| focus | Optional | Bound the selected area; do not expand into every integration. |

**No arguments:** Audit local configuration/integrity with doctor; report findings and limits.

Optional inputs are discovered where reliable; recommendations do not become confirmed choices. Conditional requirements must be resolved before their dependent action. Required information is enforced by skill instructions, not by native autocomplete. The detailed procedure is [linked directly from SKILL.md](../../../.claude/skills/framework-audit/references/workflow.md).

## What it does
1. Read policy and only the relevant artifacts.
2. Run the local doctor where relevant and inspect actual permissions/hook/configuration ownership.
3. For updates inspect pinned source evidence without installing; for benchmarks use the protocol and obtain model/credential/cost approval before execution.
4. Report finding IDs, severity, evidence, recommendation, revalidation status and next action. Bound review to two rounds.

## Outputs and ownership
Evidence-backed audit findings and reviewable recommendations, with inspected revision and skipped/unavailable checks. The skill does not automatically rewrite every report, approve risk, install integrations or publish anything.

## Questions and decisions
Clarify materially ambiguous audit scope or missing evidence. Do not treat agreement between agents as proof. Scope expansion, external installation, credentials and paid runs require actual authorization, not the word “audit.”

## Permissions and side effects
disable-model-invocation is true: this skill is explicit-only. No special tool/model grants. Audit inspection uses the main conversation; findings themselves do not waive native permissions or authorize production actions.

## Validation and completion
Run applicable deterministic checks and distinguish inspected/source facts from assumptions. Native inventory enumeration does not validate all metadata or live behavior. Benchmark metrics remain NOT_MEASURED unless actually captured under the documented conditions.

## Failure and recovery
Unavailable scanners, tools, services or model evaluations are named as unverified/blocked. Do not fabricate a clean audit or savings. Preserve raw relevant diagnostics safely and stop at the bounded review limit with remaining findings.

## Example
```text
/framework-audit security Inspect the optional hook, ignored local
configuration, installer ownership and schema-file handling. Report
actual findings and unverified live controls without installing tools.
```
This is a usage example, not evidence that a live model completed the task.

## Related components
[project-status](project-status.md) · [codebase-onboarding](codebase-onboarding.md)

See [helper commands](../helpers.md), [configuration](../configuration.md), [workflow selection](../../when-to-use-what.md) and [known qualification limits](../../../reports/DOCUMENTATION-VALIDATION.md).

## Skill scoring and improvement

Use `/framework-audit improvement unit-testing` (substitute the actual skill) to load the [bounded lab procedure](../../../.claude/framework/skill-improvement.md). [Dashboard guide](../../skill-dashboard.md) documents the structural rubric, imported observed assertions, same-suite comparisons, two-candidate limit and explicit promotion/rollback. The browser prepares briefs; the active Claude session drafts improvements. No installed model runner, evaluation budget or background job is inferred.
