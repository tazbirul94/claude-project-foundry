# Parallel sessions with Git worktrees

Use `/worktree` when you want a separate checkout for each feature, bugfix or modernization task. Worktrees share one Git repository's history and remote while each has its own files, branch and index. Use a different branch and path for every active session.

## Start a task in isolation

In Claude, from your application:

```text
/worktree Add invoice export in a feature branch and continue there.
```

For explicit choices:

```text
/worktree Create bugfix/expired-session from main, switch this session there and fix the 500 response. Preserve my current edits.
```

The skill inspects the current repository, previews a new worktree and creates it within the task's authorization. By default it uses committed HEAD and a sibling path such as `/projects/service.worktrees/feature--invoice-export`. It verifies the target before any task edits.

Current staged, unstaged, ignored and untracked files remain in the original checkout. If Foundry was just installed but never committed, the new branch will not contain those files. Review/commit the required setup separately, or choose a base that already contains it; the skill does not automatically commit or copy private state.

## Run different tasks in different sessions

| Session | Request | Example branch |
|---|---|---|
| A | `/worktree Build invoice export.` | `feature/invoice-export` |
| B | `/worktree Fix expired-session handling.` | `bugfix/expired-session` |
| C | `/worktree Modernize the runtime without changing API behavior.` | `modernization/runtime` |

Open each session at its returned checkout path. Share contract/ownership decisions, then integrate through the normal review process. This supports concurrent independent sessions; `/orchestrate` still runs its roles sequentially inside one task. No sessions or paid agent processes are launched in the background by this skill.

## Select an existing checkout

```text
/worktree list
/worktree Enter the existing bugfix/expired-session worktree.
```

If a branch exists locally but has no checkout, the skill can create one using that existing branch. If it is checked out already, it reports the path. Enter it only when the previous session is finished or ownership has explicitly transferred. A second active session needs a different task branch, not forced reuse. Inventory and ownership notes are not a lock or live-session detector.

## What “switch” means

Prefer the available native `EnterWorktree` tool when it supports the selected existing path. Verify actual top-level directory, branch and HEAD afterward. The host may request approval to enter a sibling worktree; the skill respects that prompt and does not bypass a denied switch.

If native switching is unavailable, the agent can explicitly bind shell workdirs and absolute file paths to the worktree where its tools allow that. It reports this accurately rather than claiming the UI/project root changed. If tools remain confined to the original project, it gives a handoff for a fresh terminal/session:

```sh
cd '/absolute/path/to/service.worktrees/bugfix--expired-session'
claude
```

The path above is illustrative; use the actual returned path and appropriate shell quoting. A shell `cd` alone is not proof that all conversation tools switched. Do not resume the same live conversation concurrently. Claude's native worktree and hook behavior is version/tool dependent; see [native worktrees](https://code.claude.com/docs/en/worktrees).

## Check readiness before starting services

```text
/worktree ready
```

The helper inspects the current/selected checkout without executing project commands. Shared `.claude/framework/readiness.json` can declare executable names, required files/directories, environment variable names and local IPv4 ports. The [inactive example](../.claude/framework/templates/readiness.example.json) is illustrative; choose checks from your actual project. Ask `/work` to configure reviewed readiness checks when needed; ready-only requests do not create configuration.

The check reports READY only when configured prerequisites pass. Missing configuration is NOT_CONFIGURED; missing prerequisites or an unavailable port produce NOT_READY. It checks dependency-directory presence, not package/version integrity, and does not load .env, read prerequisite file contents or print environment values. Variables must already be present in the helper's environment. Ports are briefly bound on 127.0.0.1 and released; this is a momentary check, not a reservation or guarantee about IPv6, containers or databases.

No dependency installation, private-file copying or service startup occurs. The configuration is user-owned and retained through managed update/removal. Missing prerequisites block dependent execution, not independent code inspection. Maintainer helper: `python3 .claude/framework/worktrees.py ready`; exit 0 means configured prerequisites passed, 2 means NOT_CONFIGURED/NOT_READY, 1 means invalid input/operational error.

## What to avoid

- Do not use forced checkout, auto-stash, reset, prune or branch deletion to free a busy branch.
- Do not copy `.env`, ignored manifests, private learning records, dependency folders or credentials automatically.
- Do not assume worktrees isolate services, ports, databases, Git config or shared refs. Choose separate test resources where needed.
- Do not assume dependencies are installed or source-bound evidence remains valid in a different branch.
- Do not delete checkouts automatically at session end. Review outstanding changes/commits before separately requested integration or cleanup.

[Skill inputs and completion](reference/skills/worktree.md) · [Conflict resolution](reference/skills/resolve-conflicts.md) · [Engineering process](team-engineering-process.md) · [Git reference](https://git-scm.com/docs/git-worktree)

[Validation evidence and limits](../reports/WORKTREE-SKILL-VALIDATION.md)
