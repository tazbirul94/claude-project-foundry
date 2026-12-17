# Context management

Progressive loading means a small root instruction file points to task-specific procedures; it does not eagerly import every report, history file or generated document. Path-scoped rules, folder-level `CLAUDE.md`, skills and agents should each have one clear activation boundary. References are read when a task needs them.

Before a context reset, capture:

```text
Objective and acceptance criteria:
Approved decisions and assumptions:
Scoped files and current revision:
Commands, exit codes and evidence paths:
Unresolved findings/blockers:
Exact next action:
```

After resuming, inspect `git status`, re-open the scoped files and rerun checks affected by changes. A summary is a navigation aid, not source-of-truth evidence.

