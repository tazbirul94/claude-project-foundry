# Your Claude automation workspace

For daily use, invoke /work, /learn, /benchmark and /foundry-update in Claude. Claude runs helpers internally; explicit configuration commands below are maintainer references.

## First run
Inspect the native hook scripts/settings, then use the project-local helpers from this directory. They require Python 3.10+ and do not install dependencies or call models.

```sh
python3 .claude/framework/workspace.py status
python3 .claude/framework/workspace.py configure --mode new --preset solo
python3 .claude/framework/workspace.py configure --mode new --preset solo --apply
```

Use `--mode existing` for existing code and `--preset team` for team handoffs/reviews. Optional `--profiles go-echo messaging` selects available guidance, not confirmed architecture or installed packages. A missing profile must be added from reviewed source; no download occurs. `--checks-file PATH` accepts reviewed actual gate commands in a project-relative JSON file. Configuration is preview-first and idempotent; `workspace.py rollback` previews removing only unchanged setup-owned files, and `--apply` applies it.

New product: `/project-kickoff <product, users, constraints, first acceptance criteria>`. Existing code: `/codebase-onboarding <scope>`. Resume: `/project-status`. Product setup and architecture decisions remain distinct from workspace configuration. No application is created by configure.

## Daily delivery
1. Inspect source/Git state and actual requirements; use design-interview for unresolved material choices.
2. Use architecture-design for consequential boundaries and ADRs, then implement-change for a scoped feature/fix/refactor.
3. Run focused unit/integration/load/performance skills as appropriate; missing tools/data are reported, not invented.
4. Use iteration-review for scoped security, claim-evidence, local merge-request review and ADR impact. Keep significant reviews independent and bounded to two rounds.
5. Update application STATE/ROADMAP with actual checks, findings and next action. Use resolve-conflicts before concurrent shared-file changes and during integration.

The main Claude session implements. eng-planner compares material design alternatives; eng-reviewer independently inspects changes. Planner/reviewer are read-only and all agents use inherited model preferences. Explicit orchestrate requests may use scoped delivery role agents sequentially, with one active agent and no nested delegation. Agent availability/selection remains a live capability to verify; no automatic agent swarm is configured.

## Shared application checks
Put reviewed team commands in `.claude/framework/gates.json` as `{"gates": [...]}`. Each gate has `name`, an `argv` string array, optional `timeout` (1..600 seconds, default 60), and optional `blocking` boolean (default true). Shared commands are not executed just because they are committed or configured.

Ignored `.claude/framework.local.json` can add personal gates. Shared/local gate names must be distinct: local configuration cannot silently replace a team check. Never include secrets. Commands execute directly without a shell, from the project root, only when explicitly requested:

```sh
python3 .claude/framework/framework.py gate
python3 .claude/framework/framework.py gate --execute
```

Empty gates return NOT_CONFIGURED and exit 2. Passing framework tests or readiness is not passing application tests. review.py uses the same combined gate list when capturing source-bound receipts. An independent review remains a separate requirement; a command receipt is not a reviewer.

## Skills, hooks and evaluation
Seventeen predefined native skills cover kickoff, discovery, design, architecture, backend scaffolding, implementation, unit/integration/load/performance testing, iteration/MR review, collaboration conflicts, status, n8n integration and framework audit. Detailed input contracts are in docs/engineering/skills/ and native procedures in .claude/skills/. Use `/skill-name` plus ordinary task text; hints are not a CLI parser.

SessionStart provides bounded setup/resume guidance. PreToolUse registers a narrow Read/Edit/Write path guard when hooks were included. Inspect actual .claude/settings.json; no permission grants, MCP server, automatic full-suite run, secret-scanner guarantee or global installation is supplied. Optional hooks remain subject to native trust and permission handling.

`python3 .claude/framework/skill_lab.py scan --apply` builds docs/skill-dashboard/index.html. Structure scores and supplied observed behavior are separate. `/framework-audit improvement SKILL_NAME` prepares at most two isolated candidates; promotion requires actual evidence, comparison and explicit review/apply. No background self-modification or paid evaluation starts automatically.

## Reuse and ownership
The framework's MIT notice is retained at .claude/framework/LICENSE.md. Application code and its license are your separate decision. Preserve that notice when redistributing framework assets. New source/history/reports/CI are not copied from the framework repository. Review and merge upstream changes deliberately; this clean boilerplate is application-owned. Native settings, hooks and imported workflow artifacts are executable/trust-sensitive project content, so inspect changes before running them.
