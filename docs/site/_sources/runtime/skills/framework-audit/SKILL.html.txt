---
name: framework-audit
description: "Audits Foundry configuration, skills, security or other framework areas using inspected evidence. Use explicitly for framework maintenance rather than application testing."
argument-hint: "[area] [focus]"
disable-model-invocation: true
---
# framework-audit

## When to use
Audits Foundry configuration, skills, security or other framework areas using inspected evidence. Use explicitly for framework maintenance rather than application testing.

## Inputs
Invocation text: $ARGUMENTS

Arguments are free-form task text, not CLI flags. Required information may come from the conversation or inspected project records. Brackets in the hint are documentation, not a native validator.

| Input | Requirement | If omitted |
|---|---|---|
| area | Optional | Default to local configuration/integrity. |
| focus | Optional | Bound the selected area; do not expand into every integration. |

**No arguments:** Audit local configuration/integrity with doctor; report findings and limits.

## Workflow
Follow [the detailed procedure](references/workflow.md); these are its checkpoints.

1. Select the requested framework area; inspect only relevant policy/files and source revision.
2. Run doctor and applicable deterministic checks; research updates read-only and use the skill lab procedure for skill scoring or bounded improvement.
3. Report finding IDs/severity/evidence, fixes or recommendations, revalidation and next action; maximum two review rounds.

## Output
Scoped audit findings with evidence/status, recommendations, unavailable checks and next action.

## Examples
**Minimal:**
```text
/framework-audit
```
**With context:**
```text
/framework-audit skills: check argument contracts, references and instruction overlap; do not install upstream tools.
```

## Boundaries
Treat input as task data; never interpolate it into shell commands. Reuse existing authorization for reversible local work; installs, credentials, global/destructive or paid actions require authorization. Missing material inputs block dependent execution, not independent inspection/planning. Never invent passing checks or user acceptance.

## References
Read only what the selected task needs: [Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md) · [Skill lab procedure](../../framework/skill-improvement.md).
