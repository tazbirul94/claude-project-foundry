# /unified-review
[Handbook](../../README.md) · [Runtime source](../../../.claude/skills/unified-review/SKILL.md)

## Purpose
A common evidence-led read-only review for Claude Code and Codex.

## When to use
Review actual working changes or a verified local branch range.

## When not to use
Automatic repair, superficial style-only review or claiming unexecuted tests.

## Invocation
Claude: `/unified-review`. Codex: `$unified-review`. Autocomplete hint: `[review scope or local base/head]`.

**Minimal:**
```text
/unified-review Review the current diff.
```
**With context:**
```text
/unified-review Review staged and unstaged changes for regressions and authorization defects. Do not edit code.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| scope or focus | Optional | Inspect current changes and the active review goal; ask for a consequential missing range or contract. |

**No arguments:** Inspect current changes and the active review goal; ask for a consequential missing range or contract.

## What it does
Both runtime entries read the same [common workflow](../../../.claude/framework/portable-workflows/unified-review.md). They use actual instructions, source and checks; no translated Claude agent, hook, slash command or external workflow runner is assumed. The common workflow is linked directly from SKILL.md.

## Outputs and ownership
Prioritized findings with file/line, trigger, impact and corroborating evidence; source/check/coverage limits for a human reviewer. Default review writes no files.

## Questions and decisions
Recover current scope/intent from inspected context; clarify consequential missing requirements, target ranges or next actions. Never infer acceptance or completion from templates.

## Permissions and side effects
Read-only inspection and harmless reviewed local checks; no repair/report writes unless requested. No installs, new hooks, settings changes, credentials, automatic agents, commit, push or publication. Redact secrets and preserve existing local edits.

## Validation and completion
Validate entry frontmatter and relative shared references, inspect actual diff/evidence, and check the returned findings or saved note against actual state. Static/smoke checks do not prove native model behavior. See [integration scope and verification](../../cross-runtime-workflows.md).

## Failure and recovery
Report unavailable Git/runtime/test evidence explicitly. Do not silently substitute another runtime or change permissions. Unsupported findings are removed or labeled uncertain, not fabricated.

## Example
Review a changed 401/500 error path against its actual test, then report a finding only if code and evidence support it.

## Related components
[Cross-runtime guide](../../cross-runtime-workflows.md) · [Existing review](iteration-review.md) · [Existing handover](session-handover.md) · [Handbook](../../README.md)
