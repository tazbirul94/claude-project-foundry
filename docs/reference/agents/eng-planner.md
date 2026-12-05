# eng-planner
[Handbook](../../README.md) · [Runtime source](../../../.claude/agents/eng-planner.md)

## Purpose
Architecture and high-risk migration planning.

## When to use
Material design alternatives, unclear boundaries or a significant migration need an independently inspected plan.

## When not to use
Trivial edits, established feature implementation or direct code-writing tasks.

## Invocation
Ask the main conversation in natural language to use this agent; it is not a slash-command skill.
```text
Use eng-planner to compare a modular monolith with separate billing and
booking services using our actual ownership/deployment constraints.
```

## Inputs
Supply a bounded objective, scoped files, relevant profile/contracts, acceptance criteria, inspected revision and actual validation evidence. Do not pass an entire transcript or secret-bearing logs by default.

## What it does
Inspect requirements, constraints, source revision and existing boundaries; compare the smallest credible alternatives; identify acceptance, failure and rollback considerations. Escalate conflicting requirements.

## Outputs and ownership
A plan/ADR recommendation with task_id, objective, status, files_inspected, files_changed (empty), decisions, verified_facts, assumptions, validation, risks, blockers and next_action. The main conversation owns implementation and report integration; the agent does not edit project decisions.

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
