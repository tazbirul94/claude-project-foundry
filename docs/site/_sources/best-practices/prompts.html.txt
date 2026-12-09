# Write a short, precise task

Start with `/work` and the outcome. The repository supplies known conventions, stack, contracts and test commands; the prompt supplies information the repository cannot reveal.

```text
/work Fix expired-session handling.
/work Add invoice CSV export. Preserve the existing API and tenant boundaries.
/work Review the current changes; report findings without editing code.
```

Add observable acceptance criteria when they are new or unclear. For example, “Expired sessions return 401; active sessions keep working” is useful. Repeating generic demands for SOLID, security and tests on every ticket adds context without defining the new behavior; the project's instructions and selected workflow already carry those standards.

Use a specialist directly when you know which one you need. Preserve review-only and planning scope. A model should clarify consequential ambiguity, not guess business rules or ask you to repeat facts it can inspect.

Without installation, use the [standalone work prompt](../prompt-library.md), changing only the task line, or compose one with `python3 scripts/foundry.py prompt --task "Fix expired sessions"`. Optional --criteria/--constraints fill additional context without editing the reusable instructions. The command prints text only.

Judge the outcome using the final diff, actual checks and human review. A polished prompt or several agreeing models do not establish correctness. [Everyday workflow](../everyday-work.md) · [Task-specific inputs](../skill-usage.md)
