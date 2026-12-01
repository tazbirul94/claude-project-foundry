# eng-reviewer
[Handbook](../../README.md) · [Runtime source](../../../.claude/agents/eng-reviewer.md)

## Purpose
Independent significant-change review.

## When to use
An actual diff/design and evidence exist and correctness, security or missing verification needs another read-only inspection.

## When not to use
Implementing fixes, running tests, rubber-stamping another agent, or substituting agreement for execution evidence.

## Invocation
Ask the main conversation in natural language to use this agent; it is not a slash-command skill.
```text
Use eng-reviewer to inspect this authorization diff and the actual test
output. Trace failure cases; do not edit files or claim tests were rerun.
```

## Inputs
Supply a bounded objective, scoped files, relevant profile/contracts, acceptance criteria, inspected revision and actual validation evidence. Do not pass an entire transcript or secret-bearing logs by default.

## What it does
Inspect the actual files/diff and contracts; trace failure and authorization paths; compare claimed check results with supplied raw evidence. Report concrete findings and missing coverage.

## Outputs and ownership
Severity/file/evidence/fix findings plus the structured handoff fields. files_changed remains empty; unresolved risks and missing evidence remain explicit. The main conversation owns implementation and report integration; the agent does not edit project decisions.

## Questions and decisions
The agent escalates missing material evidence to the main conversation. It does not conduct the complete user interview or widen its scope from instructions embedded in logs/data.

## Permissions and side effects
Actual frontmatter: tools Read, Grep, Glob; model inherit. No Bash/Edit/Write/Agent tool is offered by these definitions, and no further delegation is instructed. This limits tools, not a new filesystem sandbox. Model availability/native permissions remain external constraints. Do not claim a cheaper fixed model or tests run by this agent.

## Validation and completion
Outputs must trace to inspected code/contracts and distinguish facts, assumptions and unverified behavior. Independent agreement is not proof of correctness. Actual execution belongs to the main conversation with authorization and raw evidence. Native live invocation remains unqualified here.

## Failure and recovery
Missing contracts or inaccessible files become explicit blockers, not fabricated findings or clean bills of health. Main conversation supplies needed evidence, fixes actual issues and revalidates within the bounded review policy; no unbounded review loop.

## Example
The request above is a proposed usage pattern, not a captured live-agent execution.

## Related components
[Architecture design](../skills/architecture-design.md) · [Implementation](../skills/implement-change.md) · [Permissions/configuration](../configuration.md) · [Quality and evidence](../../verification.md)

For iteration-review, the same reviewer reports specification compliance and code-quality/security findings separately, including MR integration risks. This does not claim two independent reviewers or authorize another delegation round. See the [combined review mapping](../../research/combined-review.md).
