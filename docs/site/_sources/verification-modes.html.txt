# Fast feedback and full verification

Use `/verify` to run existing reviewed project checks. Use testing specialists when tests need to be written, and `/bugfix` or `/ci-fix` when failures need repair.

```text
/verify fast for changed billing code using unit and typecheck.
/verify full
```

A bare `/verify` defaults to full. Check names above are illustrative: they must exist in the actual project's configured gates.

| Mode | Selection | What success establishes |
|---|---|---|
| Fast | Explicit named gates selected from inspected changes | Feedback for those checks only; omitted gates are listed and completion_eligible is false. |
| Full | Every shared and personal configured gate | The configured gate stage passed its blockers; application coverage, independent review and human approval still need inspection. |

Full mode refuses a subset. Neither mode edits code/configuration or installs tools. Commands preview before execution and keep their existing blocking/advisory rules and timeouts. Missing configuration is NOT_CONFIGURED; failed commands, unavailable tools and timeouts remain visible.

## Configure actual commands once

Shared commands belong in `.claude/framework/gates.json`; personal additions belong in ignored `.claude/framework.local.json` with distinct names. Use commands inspected in the actual project, not examples copied from another stack. A gate may be focused (for example one package's unit suite) or broad (for example all integration tests). There is no inferred dependency graph, automatic runner flag or guarantee that a changed filename identifies every affected test.

A verification-only request does not authorize rewriting gate configuration. Ask `/work` to configure actual reviewed checks when needed. Never store secret values in argv or reports.

## Maintainer CLI

```sh
claude-foundry verify --mode fast --checks unit typecheck
claude-foundry verify --mode fast --checks unit typecheck --execute
claude-foundry verify --mode full
claude-foundry verify --mode full --execute
```

Use --target PATH for another project. Internal source/installed helper entry: `python3 .claude/framework/foundry.py verify` with the same options. The underlying framework gate command also accepts --mode/--checks. Preview is read-only; --execute runs reviewed commands with user privileges. Exit 2 means no configured gates in full/default mode, 1 means invalid selection or a failing blocker, 0 means a valid preview or passing selected blockers. A fast request without explicit valid checks is refused. Advisory failures remain in results.

Inspect actual test discovery, assertions, source revision/dirty diff and omitted scope. Changing source/gates invalidates earlier evidence. A passing fast run cannot become a full review receipt. Significant delivery uses [iteration-review](reference/skills/iteration-review.md) and its existing source-bound full checks.

[Skill reference](reference/skills/verify.md) · [Verification limits](verification.md) · [Testing](testing-guide.md)

[Validation evidence](../reports/PRODUCTIVITY-WORKFLOWS-VALIDATION.md)
