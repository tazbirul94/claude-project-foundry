# /verify
[Handbook](../../README.md) · [Skill index](README.md) · [Runtime source](../../../.claude/skills/verify/SKILL.md)

## Purpose
Run already configured project checks for rapid feedback or full gate coverage. This skill verifies existing behavior; testing specialists author tests and bugfix repairs failures.

## When to use
Request fast feedback on a bounded change or full configured verification before review.

## When not to use
Test authoring, automatic repairs, inferred dependency installation or replacing required full gates with a passing subset.

## Invocation
```text
/verify
```
Autocomplete hint: `[fast or full] [scope or configured check names]`. Arguments are task text, not CLI options.

**Minimal example:**
```text
/verify
```
**With optional context:**
```text
/verify fast for the changed billing code. Use the existing unit and typecheck gates; do not repair code.
```

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| mode | Optional | Use full mode; preview commands before executing within the task's authorization. |
| scope or check names | Required for fast mode | Inspect changed code and configured commands; select relevant named checks explicitly or explain missing coverage. |
| execution prerequisites | Required before commands run | Inspect tooling, command side effects and existing authorization; report unavailable prerequisites. |

**No arguments:** Inspect current source and configured gates, then run full verification when authorized and feasible; missing configuration remains NOT_CONFIGURED.

[Detailed procedure](../../../.claude/skills/verify/references/workflow.md) is linked directly from SKILL.md.

## What it does
Inspects actual source and gate commands, previews full execution or an explicit fast selection, runs authorized commands and reports actual diagnostics, discovery and omitted coverage. The detailed procedure is linked directly from SKILL.md.

## Outputs and ownership
Verification without skill-authored source edits, with mode, source checkpoint, selected/omitted gate names, actual results and remaining gaps. Project commands may produce their normal build/test artifacts. No source or gate configuration is edited by the skill.

## Questions and decisions
Default to full. Fast mode requires actual configured gate names selected from inspected changes. Missing useful focused gates remain a configuration gap, not invented runner flags. Inspect command side effects and missing environment prerequisites before execution.

## Permissions and side effects
Existing reviewed commands execute with user privileges and timeouts. Ordinary local checks use the verification request's authorization. Shared/production traffic, credentials, installs and destructive setup remain separate prerequisites. No repair, commit, push or remote rerun.

## Validation and completion
Internal full preview: `python3 .claude/framework/foundry.py verify --mode full`. Fast preview: append `--mode fast --checks unit typecheck` instead; names must actually exist. Append --execute for authorized execution. The installed tool also exposes `claude-foundry verify` with the same options.

Fast success is partial feedback and completion_eligible remains false. Full refuses --checks and runs all configured gates; passing blocking gates qualifies that gate stage only. Missing configuration returns 2, blocking failure/invalid selection returns 1, and passing selected blockers or a valid preview returns 0. Advisory failures remain visible. Inspect meaningful test discovery and source freshness; use iteration-review for full source-bound receipts.

## Failure and recovery
Report unsupported selection, missing tools, timeouts and useful raw failures. Do not edit commands or code to get green. Use bugfix/ci-fix for separately requested repairs. Changed source/gates invalidate older evidence.

## Example
Run `/verify fast for billing using unit and typecheck`, then `/verify full` when the slice is ready. A passing fast run cannot be described as the required full run.

## Related components
[Fast/full verification](../../verification-modes.md) · [Testing](../../testing-guide.md) · [Bugfix](bugfix.md) · [Review](iteration-review.md)
