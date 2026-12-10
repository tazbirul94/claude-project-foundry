# Maintainer helper command reference

Daily use is through /work, /bugfix, /qa, /orchestrate, /learn, /benchmark and /foundry-update. Claude executes the internal commands below; users need not type them.
[Handbook](../README.md) · [Verification](../verification.md) · [Configuration](configuration.md)

These are Python CLI commands, not slash skills. Run from the project root; commands operating on project files accept --target. Stateless route and source-maintenance scripts do not share that target flag. Helpers require Python 3.10+; local execution is qualified only on the documented platform. Template entry points forward to scripts/; optional installation ships standalone helper files. Use `--help` on the actual command before scripting it.

## Installed tool

```sh
claude-foundry init --here
claude-foundry init my-project --profiles python-fastapi --apply
claude-foundry update --profiles go-echo --no-hooks
claude-foundry update --apply
claude-foundry status
claude-foundry doctor
claude-foundry source
claude-foundry remove
```

Init accepts a path or --here, exclusively, and can create a new directory only with --apply. Profiles are checked before creation. Init and update accept --profiles, --hooks and --no-hooks; omitted update selections are preserved. Update/remove preview unless --apply is given; all commands except init accept --target. Doctor may return failure when Claude or expected configuration is unavailable. The package bundles the source runtime; no manually cloned checkout is needed. See [installation](../installation.md).

## Everyday local entry point

```sh
python3 .claude/framework/foundry.py status
python3 .claude/framework/foundry.py prompt --task "Fix expired sessions"
python3 .claude/framework/foundry.py prompt review --task "Review current changes"
```

Status delegates to local workspace readiness and runs no application commands. Prompt defaults to work, prints text only, and accepts optional --criteria/--constraints with --task. Use prompt list for names. These Python setup/update/remove entry points require source assets, either a reviewed source checkout or the CLI bundle; they preview unless --apply is supplied.

## Worktree isolation

```sh
python3 .claude/framework/worktrees.py list
python3 .claude/framework/worktrees.py ready
python3 .claude/framework/worktrees.py create --branch feature/invoice-export --base main
python3 .claude/framework/worktrees.py create --branch feature/invoice-export --base main --apply
python3 .claude/framework/worktrees.py create --branch bugfix/auth --existing --apply
python3 .claude/framework/worktrees.py enter --path /absolute/path/to/checkout
```

Global --target precedes the subcommand. Create previews unless --apply is given; --path overrides the sibling default. --existing requires an existing local branch not checked out elsewhere and cannot combine with --base. List/enter are read-only; enter verifies membership/branch/HEAD but cannot switch a conversation's cwd. Exit 0 means helper success, 1 means refusal/error. No fetch, stash, secret copy, install, cleanup, commit or push. See [parallel sessions](../worktrees.md).

## Fast/full verification

`claude-foundry verify --mode fast --checks NAME ...` previews selected named gates; append --execute for authorized execution. `claude-foundry verify --mode full` previews all configured gates and refuses --checks. --target selects another project. The installed internal foundry.py verify and framework.py gate entry points have equivalent mode/selection options. Fast reports omitted checks and never qualifies completion. [Mode semantics and exits](../verification-modes.md)

Worktree readiness reads shared .claude/framework/readiness.json without running project commands. Its fields are tools/files/directories/environment string arrays and integer ports. Configured paths must stay project-relative without symlinks; no values or prerequisite file contents are emitted. Exit 2 means missing config/prerequisites; readiness is not application verification. [Readiness contract](../worktrees.md#check-readiness-before-starting-services)

## Project preparation
```sh
python3 .claude/framework/project.py init --spec docs/project-request.json
python3 .claude/framework/project.py init --spec docs/project-request.json --apply
python3 .claude/framework/project.py check
```
init requires a JSON request path relative to target. No --apply means preview with no writes. Applying preflights all destinations, permits only exact pristine state/roadmap replacement and refuses different existing project files. Repeat unchanged initialization is idempotent; evolved records use onboarding rather than forced reset.

check is read-only. Exit 2 means incomplete/missing records or pending captured design choices, 1 means invalid input/path/operation, 0 means the supported document structure passed. Absent legacy design records are reported as NOT_CAPTURED rather than falsely confirmed. Architecture/application correctness remains unverified.

## Design questions and records
```sh
python3 .claude/framework/design.py interview --section foundation
python3 .claude/framework/design.py interview --section data --answers docs/project/design.json
python3 .claude/framework/design.py check
```
Both read scoped answer/catalog/schema data; neither writes answers or asks a live UI itself. interview returns 0 for a valid listing even while answers are pending. check returns 2 pending, 1 invalid/stale data/path, 0 structurally recorded. --section filters the interview listing, not whole-record check completeness. Sections: foundation, structure, behavior, data, backend, delivery. The [full interview contract](../design-interview.md) covers exact enum/custom confirmations and schema pins.

## Doctor and routing
```sh
python3 .claude/framework/framework.py doctor
python3 .claude/framework/framework.py route fix --small
python3 .claude/framework/framework.py route architecture --risk high
```
Doctor reads template/managed ownership, supported config shapes, selected profiles and project settings/MCP presence, then invokes installed claude --version. It does not repair files, authenticate, connect MCP or validate every native setting. Issues return 1; success returns 0. A version mismatch is a warning requiring requalification, not an update or a complete compatibility proof.

route accepts the implemented intent enum (see --help). High risk or architecture/migration/security/incident -> deep; small fix/discovery/documentation -> fast; other recognized requests -> standard. It prints a suggested workflow and advisory limits, not model scheduling or automatic approval enforcement. --small does not bypass relevant checks.

## Reviewed application gates
```sh
python3 .claude/framework/framework.py gate
python3 .claude/framework/framework.py gate --execute
```
Reads shared .claude/framework/gates.json and additive ignored .claude/framework.local.json. Names must be distinct across both. Required top-level field: gates array. Each gate: unique nonempty name, nonempty string argv array, optional integer timeout 1–600 seconds (default 60), optional boolean blocking (default true). Unknown fields/types fail before any command runs.

Without --execute it lists commands without running them. With --execute argv runs in the target directory under user privileges, with stdout/stderr preserved. Empty gates return 2 even for a plan. Blocking failure/missing executable/timeout returns 1; advisory failures stay visible without blocking an otherwise successful run. Exit 0 does not imply omitted checks or semantic acceptance. No implicit shell is added, but the selected executable can do anything its user can do.

## Optional distribution installer
```sh
python3 scripts/framework.py install --target /path/to/another-repository --profiles go-echo --dry-run
python3 scripts/framework.py install --target /path/to/another-repository --profiles go-echo
python3 scripts/framework.py update --target /path/to/another-repository --dry-run
python3 scripts/framework.py uninstall --target /path/to/another-repository --dry-run
```
Not needed inside a normal template clone. --hooks opts into the limited path guard; --no-hooks removes its managed addition. Omitted update flags preserve selections; --profiles with no values removes profile selections. rollback/uninstall are aliases restoring original owned bytes, not upstream release rollback. Modified managed files or unowned collisions stop before writes. No force/global installer exists. Retained local files keep appropriate ignore protection. See the [complete ownership/rollback contract](../installation.md).

## Framework maintenance and evaluation
```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 scripts/check_docs.py
python3 scripts/validate_native.py
```
Tests exercise Foundry fixtures, not the actual application. Static checks validate a supported subset. Docs checks validate guides/examples/artifacts offline. Native probing invokes installed CLI inventory in a temporary wrapper and a deliberately malformed control; it does not call a model or claim Markdown schema validation. Do not equate any of these with live native invocation.

`python3 scripts/research.py` refreshes public-source evidence over the network using curl and writes research snapshots/pins. It executes no upstream installer; run it only for requested research/update work, not routine application startup. `python3 scripts/evaluate.py records.jsonl` checks and summarizes supplied matched benchmark records; it invokes no model, authenticates no logs and computes no savings. See [evaluation protocol](../../evaluation/README.md) before an approved budgeted live experiment. Missing metrics stay null/not measured.

## Iteration review
```sh
python3 .claude/framework/review.py prepare --id slice-001
python3 .claude/framework/review.py prepare --id slice-001 --apply
python3 .claude/framework/review.py run
python3 .claude/framework/review.py run --execute
python3 .claude/framework/review.py check --id slice-001
```
The optional global `--target` precedes the subcommand. A Git working tree is required. Preview is default for prepare/run. `run --execute` executes only the fully prevalidated local gates and records a source/config-bound receipt. At least one passing blocking gate is required. Timeout/failure/source or config mutation fails; malformed config runs nothing. Check exit 2 means missing/stale/self-reported review evidence or blockers, exit 1 is an invalid operation, exit 0 means STRUCTURE_CHECKED only. See [the walkthrough](../walkthroughs/bootstrap-example.md) for exclusions, trust and semantic limits.

## Collaboration inventory
```sh
python3 .claude/framework/collaboration.py status
```
Read-only local Git inventory: branch/head, operation, dirty flag, unmerged paths/stages and ready_for_new_integration. Global --target precedes status and must be a worktree root. Exit 0: no operation/conflict (dirty work may remain); 2: operation/conflict needs attention; 1: invalid Git/path/tool input. No remote freshness, semantic resolution or test claim. See [resolve-conflicts](skills/resolve-conflicts.md).

## Styled handbook
```sh
python3 .claude/framework/docs.py
python3 .claude/framework/docs.py --check
```
Optional --root selects an existing project root; default current directory. Build owns docs/site through its manifest and refuses modified/unowned output collisions. Check is read-only and fails on stale output. No server, network, install or deployment action. See [documentation style](../documentation-style.md) for renderer/clipboard/data-review limits.

## Skill lab

`python3 .claude/framework/skill_lab.py scan --apply` refreshes the local skill dashboard and structural history. `seed`, `prepare-eval`, `import-eval`, `propose`, `compare`, `promote` and `rollback` support evaluation definitions, supplied evidence and bounded candidate management. No model/network execution. [Full commands and argument contract](../skill-dashboard.md).

## Project-use learning queue

```sh
python3 .claude/framework/learning.py prepare --skill bugfix
python3 .claude/framework/learning.py queue
python3 .claude/framework/learning.py report
python3 .claude/framework/learning.py refresh
```

Record/begin/close preview unless --apply is supplied. Queue/report inspect local records; refresh rebuilds the owned dashboard using existing lab evidence. No model/test/promotion/Git operation is executed by this helper. [Full schemas and lifecycle](../project-learning.md).

## Internal source hint for /foundry-update

`foundry.py source --target PATH` returns only distribution/version/source-checkout/update-mode metadata. It does not expose original-file backups. Source hints live in the ignored installer manifest; legacy installs may have no hint until a reviewed update records it. The slash workflow validates the checkout rather than treating a path as execution authority.

## Jira drafts and language preferences

`python3 .claude/framework/jira_tickets.py check --input <draft.json>` validates the [example schema](../../.claude/framework/templates/jira-draft.example.json); `render --input <draft.json>` writes localized Markdown to stdout. Neither connects to Jira. `preferences` reads the per-user default; `preferences --remember en` or `de` persists an explicit always choice, and `preferences --forget` resets it. No credentials are accepted or stored. See the [Jira guide](../jira-product-owner.md).

## Git strategy and ticket branches

`python3 .claude/framework/git_delivery.py --root <repo> inspect` is read-only. `policy --input <policy.json>` previews; add `--apply` only for an agreed local policy. `plan --ticket <ticket.json>` resolves assignment, kind, branch and base; `create --ticket <ticket.json> --expected-base <reviewed-base-commit> --expected-policy <reviewed-policy-sha256> --apply` creates an isolated worktree. `create --ticket <ticket.json> --resume` verifies its receipt.

`python3 .claude/framework/git_providers.py inspect --root <repo>` inspects metadata without network. `publish --root <repo> --plan <plan.json> --commit <reviewed-tip>` previews; `--check-remote` reads the server, `--apply` is an explicitly scoped create-only remote write. Both helpers use stdlib and Git, with no credential store. See the [visual guide](../git-delivery.md) and [policy schema](../../.claude/framework/templates/git-policy.example.json).
