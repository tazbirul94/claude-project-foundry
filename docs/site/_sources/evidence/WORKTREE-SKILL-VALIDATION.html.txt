# Worktree skill validation — 2026-12-09

## Implemented

`/worktree` creates or selects a linked Git checkout for a feature, bugfix or modernization task. Its standalone `worktrees.py` helper inventories paths/branches and dirty source state, previews creation, validates branch/path ownership constraints, creates a new or explicitly selected existing branch and verifies a session target. It never switches the caller's cwd itself. The skill prefers a supported native EnterWorktree operation, verifies actual context, and distinguishes explicitly bound tool paths from a fresh-session handoff.

The helper is included in managed installs, built CLI wheels and tracked-source clean exports. Catalog, skill/manual input contracts, examples, documentation, source doctor and structural inventory include the new component. One active session per worktree/branch is a coordination rule, not a distributed lock.

## Executed qualification

- 11 real-Git regressions passed: read-only preview; dirty source preservation; committed versus private/untracked files; existing local branch attachment; occupied branch refusal; invalid branch/base rejection; destination collision/nesting; foreign repository refusal; locked checkout refusal; creation from a linked worktree; literal paths containing spaces/shell characters; and unborn-repository inventory/refusal. Several assertions are grouped within the eleven test methods.
- Disposable committed source snapshot: 250 framework tests run, 249 passed, 1 skipped because PowerShell is unavailable locally. Snapshot validation preserves the user's source index while exercising tracked-source exports.
- Built-wheel lifecycle check: PASS in an isolated environment. The installed helper created a worktree from committed project setup, the new checkout contained the skill/helper, ignored ownership metadata was absent, and the standalone helper ran from the linked checkout. Existing profile/update/restoration tests also passed.
- Source static validation: PASS, 25 skills and 7 agents. Documentation contracts/examples and generated outputs pass their final source checks.
- Independent forward testing in disposable fixtures: dirty-source feature creation, explicitly targeted fixture editing and occupied bugfix-branch refusal passed. Original edits/private files remained untouched. No supported unresolved defect was reported.

The generic Codex skill quick validator rejects Claude-specific argument-hint and disable-model-invocation fields. Those existing native Claude metadata fields are intentionally retained; the repository's Claude supported-subset and documentation validators pass. This is not a native Claude execution test.

## Limits and safety

Local environment: macOS, Python 3.14 and local Git. Real native Claude session switching, UI/editor scope, permissions prompts, concurrent live Claude sessions and application/model benchmarks were not executed. Four new semantic scenarios are defined/linted; no measured benchmark grades are claimed. No background session or paid model executor was launched.

Creation uses committed content; source edits and ignored files are never stashed or copied. No branch reset/force, dependency install in the project, fetch, merge, delete/prune, commit or push is part of the skill. Native Git checkout hooks/filters can run in a trusted repository. Worktrees share refs, configuration and external services; callers must coordinate ports/databases and task ownership.

Native behavior was checked against [Git worktree](https://git-scm.com/docs/git-worktree), [Claude worktrees](https://code.claude.com/docs/en/worktrees) and [Claude tool reference](https://code.claude.com/docs/en/tools-reference). Tool availability and native prompts must still be inspected in the actual session. A denied native switch must not be bypassed with another tool.
