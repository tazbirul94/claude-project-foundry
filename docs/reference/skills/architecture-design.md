# /architecture-design
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/architecture-design/SKILL.md)

## Purpose
Turn requirements and recorded choices into justified system boundaries, applicable design principles and consequential ADRs.

## When to use
You need to choose/revise deployment or module boundaries, data ownership, consistency, integration contracts or other architecture decisions.

## When not to use
Do not redesign the application for every feature, treat all patterns as mutually exclusive, or copy Foundry’s own construction ADRs as product decisions.

## Invocation
```text
/architecture-design <scoped objective or relevant context>
```
Arguments are ordinary request text, not helper CLI flags. Native model selection is eligible by description, not guaranteed; use the explicit command when needed.

## Inputs
The actual brief, existing architecture/principles/ADRs, confirmed design.json choices, nonfunctional constraints, inspected stack facts and source revision. Missing/changing choices invoke design-interview; settled choices are reused.

## What it does
1. Inspect current product decisions and relevant profiles only.
2. Separate deployment, layering/ports/slices, domain modeling, read/write model, event communication and distributed coordination.
3. Compare the simplest suitable design with credible alternatives against requirements and operational cost. Use eng-planner for substantial trade-offs.
4. Write or revise architecture.md and principles.md; show boundaries in a Mermaid diagram. Create ADRs only for consequential choices, superseding accepted decisions instead of erasing history.
5. Request eng-reviewer independently for significant proposals and record verification/next action.

## Outputs and ownership
docs/project/architecture.md, principles.md and necessary adr/NNNN-title.md entries; updates to STATE.md and downstream implementation acceptance criteria. No infrastructure, accepted user approval or compiled application is created merely by this skill.

## Questions and decisions
Ask only material missing or changed choices. Layered structure can coexist with DDD; CQRS/events/sagas each need separate justification. A recommendation is not an accepted decision without actual authorization or explicit delegated decision-making.

## Permissions and side effects
Uses the main conversation’s baseline tools/model. Planning may write project documents and use read-only agents. It does not provision infrastructure, install packages or access credentials. Escalate irreversible changes before execution.

## Validation and completion
Check requirement traceability, alternatives, consequences, diagram consistency, actual decision status and testable acceptance. A structural design helper pass does not prove suitability. Review migration/rollback implications when revising an existing architecture.

## Failure and recovery
Conflicting requirements/accepted decisions are reported before dependent irreversible work. Preserve accepted ADR history and supersede it with evidence. Stop when a material contract is missing; continue independent discovery that does not assume the answer.

## Example
```text
/architecture-design Should our appointment and billing modules remain
a modular monolith, or do our deployment and ownership constraints justify
separate services? Compare alternatives and write only the necessary ADR.
```
This is a usage example, not evidence that a live model completed the task.

## Related components
[design-interview](design-interview.md) · [project-kickoff](project-kickoff.md) · [implement-change](implement-change.md) · [backend-scaffold](backend-scaffold.md)

See [helper commands](../helpers.md), [configuration](../configuration.md), [workflow selection](../../when-to-use-what.md) and [known qualification limits](../../../reports/DOCUMENTATION-VALIDATION.md).
