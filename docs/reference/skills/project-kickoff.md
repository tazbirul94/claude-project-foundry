# /project-kickoff
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/project-kickoff/SKILL.md)

## Purpose
Turn a new product description into project records, explicit design choices and the first authorized implementation slice.

## When to use
The application has not been initialized, or you are starting a new product from this clone. You know the goal and need help converting it into requirements, decisions and work.

## When not to use
Do not run kickoff over an established application to reset it. Use codebase-onboarding to understand existing code, implement-change for a bounded feature, or framework-audit for Foundry maintenance.

## Invocation
```text
/project-kickoff <scoped objective or relevant context>
```
Arguments are ordinary request text, not helper CLI flags. Native model selection is eligible by description, not guaranteed; use the explicit command when needed.

## Inputs
Supply the product name/goal, users, principal flows, first usable slice, constraints and any stack preferences. Existing STATE.md, manifests and docs/project records are inspected. Missing material facts become questions; preferences are not claimed as installed versions.

## What it does
1. Inspect scope, ownership and current state. Preserve existing files.
2. Use design-interview for unresolved material choices; reuse explicit preferences and wait before dependent generation.
3. Write a scoped JSON project request. Preview project.py init; apply only for authorized local setup. Exact pristine seeds may be replaced; conflicts route to onboarding.
4. Complete the brief, architecture, principles, profile selection and consequential ADRs with architecture-design. Separate proposed from accepted decisions.
5. For a requested backend slice hand off to backend-scaffold; otherwise use implement-change. Update state and actual setup/check documentation.

## Outputs and ownership
Expected records: docs/project-request.json; docs/project/{brief.md,architecture.md,principles.md,config.json,design.json,adr/}; root STATE.md/ROADMAP.md. Design records are created only from actual choices. The initializer does not populate accepted ADRs or a finished application. If building was requested, implementation artifacts follow the scoped slice.

## Questions and decisions
Uses design-interview in batches of at most three. Already supplied answers are reused. Unknown requirements are not filled with fictitious approval. Explicit delegation is recorded accurately; unresolved recommendations remain pending.

## Permissions and side effects
Uses the main conversation’s normal tool permissions, with no skill-specific grants or forced model. Authorized reversible local planning/implementation can write files. Package installation, global configuration, credentials, paid services and destructive actions require approval.

## Validation and completion
Run project.py check for document structure; inspect design.py check when choices exist. These do not accept architecture semantically. Run actual application checks for any implemented slice, with independent review of significant work. Design-only completion can be valid while application checks remain NOT_CONFIGURED.

## Failure and recovery
An existing differing project file stops deterministic initialization before writes. Do not delete the conflict or use a force reset. Inspect ownership, switch to onboarding and reconcile. Resume from STATE.md; do not run the initializer again after records have evolved.

## Example
```text
/project-kickoff Build a clinic booking API for receptionists and clinicians.
First slice: create/cancel appointments with authorization tests.
Prefer .NET; ask unresolved architecture/data questions, then implement the slice.
```
This is a usage example, not evidence that a live model completed the task.

## Related components
[design-interview](design-interview.md) · [architecture-design](architecture-design.md) · [backend-scaffold](backend-scaffold.md) · [implement-change](implement-change.md) · [codebase-onboarding](codebase-onboarding.md)

See [helper commands](../helpers.md), [configuration](../configuration.md), [workflow selection](../../when-to-use-what.md) and [known qualification limits](../../../reports/DOCUMENTATION-VALIDATION.md).
