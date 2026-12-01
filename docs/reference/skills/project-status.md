# /project-status
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/project-status/SKILL.md)

## Purpose
Resume or explain application progress from persisted project state and the actual source revision, without manufacturing progress.

## When to use
You return to a task, ask what remains, need blockers/next action, or want to invalidate stale evidence after a source change.

## When not to use
Do not use it as a hidden request to implement new work or treat framework construction reports as completed product features.

## Invocation
```text
/project-status <scoped objective or relevant context>
```
Arguments are ordinary request text, not helper CLI flags. Native model selection is eligible by description, not guaranteed; use the explicit command when needed.

## Inputs
Root STATE.md/ROADMAP.md, docs/project/config.json when present, optional .cef-task.json and actual Git/source state. Missing state is reported honestly.

## What it does
1. Read project records, not the whole framework research archive.
2. Compare recorded revision and working tree with current source; identify stale checks.
3. Report objective, stage, verified evidence, assumptions, blockers and next action.
4. If the project is NOT_STARTED, ask for a product description or direct an already supplied one to project-kickoff. Use doctor only for configuration/integrity questions.

## Outputs and ownership
A concise evidence-backed status/handoff. This skill does not promise to write files or execute implementation. Any requested state correction should preserve the record’s actual facts and ownership.

## Questions and decisions
Typically none beyond missing material context. If there is no product description/state, ask for it rather than inventing the project. A status question does not authorize dependency installation or a fresh implementation slice.

## Permissions and side effects
Uses normal conversation permissions, with no special tool/model grants or automatic service calls. The underlying skill does not carry a read-only tool inventory, so its status-only scope remains an instruction rather than a sandbox.

## Validation and completion
Every completed item/check must reference actual evidence and the revision it covers. Stale evidence is not silently reused. A pending design file or NOT_CONFIGURED application test suite remains visible; “files exist” is not “feature works.”

## Failure and recovery
Missing or conflicting records yield an explicit uncertainty/blocker. Do not reset the project or import framework build progress. Suggest the smallest next inspection or user answer needed; continue only when the user requests actionable work.

## Example
```text
/project-status What is verified for the current booking slice, which
checks became stale after the last commit, and what should we do next?
```
This is a usage example, not evidence that a live model completed the task.

## Related components
[project-kickoff](project-kickoff.md) · [implement-change](implement-change.md) · [codebase-onboarding](codebase-onboarding.md)

See [helper commands](../helpers.md), [configuration](../configuration.md), [workflow selection](../../when-to-use-what.md) and [known qualification limits](../../../reports/DOCUMENTATION-VALIDATION.md).
