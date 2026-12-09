# Skill usage and argument reference
[Handbook](README.md) · [Skill index](reference/skills/README.md)

## Start with one task

Use `/work <task>` for everyday work. It recovers existing context and selects the relevant specialist; use the commands below when you want direct control.

```text
/work Fix expired-session handling.
/work Review the current changes without editing code.
/work Build a booking API for office staff.
```

Only describe the outcome and constraints the repository cannot reveal. The routing is model behavior, not a guaranteed scheduler.

## How invocation works
Open Claude Code at this repository's root and type `/skill-name` followed by ordinary task text. The project skills expose native `argument-hint` autocomplete guidance and receive the whole invocation through `$ARGUMENTS`. No skill invokes a shell with that text.

`<value>` marks information required for the indicated phase; `[value]` marks optional context in documentation. Do not type the brackets. These conventions describe the skill contract; they do not create a native parser or required-field validator. Inputs can be supplied in the invocation, previous conversation or inspected project records. Arguments can be a sentence or a multiline request. They are not Python CLI flags, and quoting is not required merely because the request contains spaces.

**Required** means ask if the information cannot be reliably recovered. **Required before ...** is conditional: planning/discovery can continue, but that action must wait. **Optional** means use the documented default/discovery behavior; it does not mean invent a choice, credential or approval. A shorter invocation may therefore lead to questions. No-argument skills with documented defaults can proceed without a fabricated task.

## Quick reference

| Skill | Required information | Optional information | If invoked without text |
|---|---|---|---|
| [/learn](reference/skills/learn.md) | actual evidence before updates | skill or goal | Inspect active cycle/queue; process only eligible evidence. |
| [/benchmark](reference/skills/benchmark.md) | actual scope/fixture/conditions before execution | status or selected skills | Recover cycle/scope or report evidence and ask which skill. |
| [/foundry-update](reference/skills/foundry-update.md) | reviewed source before updater execution | status or update scope | Recover remembered source/ownership and preserve conflicts. |
| [/bugfix](reference/skills/bugfix.md) | defect and expected behavior | reproduction/path evidence | Recover a concrete active defect or ask what is broken. |
| [/qa](reference/skills/qa.md) | scope/criteria before a verdict | environment and test evidence | Recover current change or clarify scope. |
| [/orchestrate](reference/skills/orchestrate.md) | delivery goal, criteria and real delegation | constraints and paths | Recover task and verify agent availability. |
| [/work](reference/skills/work.md) | task, recovered from context when clear | acceptance and constraints | Recover active task/handover or ask one outcome question. |
| [/project-kickoff](reference/skills/project-kickoff.md) | product goal (Required); users and acceptance (Required before design) | constraints and stack | Ask for the product goal; do not initialize an invented application. |
| [/design-interview](reference/skills/design-interview.md) | project goal (Required before recommendations); schema artifact (Required if schema mode) | existing preferences | Read project context and resume pending choices; ask for the goal if none exists. |
| [/architecture-design](reference/skills/architecture-design.md) | decision or goal (Required); owner acceptance (Required to mark accepted) | constraints and ADRs | Inspect the brief/current request; ask which material decision needs resolution if unclear. |
| [/backend-scaffold](reference/skills/backend-scaffold.md) | backend slice (Required); stack and design choices (Required before generation); model source and validation (Required before generation); schema artifact (Required if schema mode) | None | Inspect project/design records; ask for the backend slice and any missing material choices. |
| [/implement-change](reference/skills/implement-change.md) | change request (Required); acceptance criteria (Required before declaring done) | paths and constraints | Resume a clear active task; otherwise ask what change is wanted without editing unrelated code. |
| [/codebase-onboarding](reference/skills/codebase-onboarding.md) | None | focus or paths; constraints | Inventory the current repository without resetting or reinitializing existing application records. |
| [/session-handover](reference/skills/session-handover.md) | None | focus or next task | Checkpoint the current session without new implementation. |
| [/project-status](reference/skills/project-status.md) | None | focus or question | Read STATE/ROADMAP and current source status; do not invent progress or start implementation. |
| [/framework-audit](reference/skills/framework-audit.md) | None | area; focus | Audit local configuration/integrity with doctor; report findings and limits. |
| [/iteration-review](reference/skills/iteration-review.md) | scope or objective (Required); acceptance criteria (Required before approval); local base/head (Required for MR-range review) | review id | Inspect the active task/working changes, then ask for missing scope or acceptance criteria before approval. |
| [/verify](reference/skills/verify.md) | scope or check names (Required for fast mode); execution prerequisites (Required before commands run) | mode | Inspect current source and configured gates, then run full verification when authorized and feasible; missing configuration remains NOT_CONFIGURED. |
| [/ci-fix](reference/skills/ci-fix.md) | failed run, job or log (Required for diagnosis); source revision and environment (Required before claiming a repair); expected behavior (Required before changing checks) | None | Inspect an active supplied failure and relevant local CI configuration; otherwise ask which failing run to diagnose without starting unrelated work. |
| [/unified-review](reference/skills/unified-review.md) | None | scope or focus | Inspect current changes and the active review goal; ask for a consequential missing range or contract. |
| [/handoff](reference/skills/handoff.md) | None | scope or focus | Capture the current session and actual repository state without new implementation. |
| [/autonomous-project](reference/skills/autonomous-project.md) | task and acceptance (Required before implementation); run id (Required before resume) | mode | Inspect current context and produce a read-only plan; do not infer authority to implement from dirty files. |
| [/worktree](reference/skills/worktree.md) | task or mode (Required before creation); session ownership (Required before reuse) | branch, base and path | Inspect current branch and worktrees. Create for a clear active task; otherwise remain read-only and ask the intended task. |
| [/resolve-conflicts](reference/skills/resolve-conflicts.md) | scope and owners (Required before semantic resolution); integration target/strategy (Required before starting integration) | plan or resolve | Run read-only inventory; if no conflict exists, ask for the intended collaboration task without starting a merge. |
| [/unit-testing](reference/skills/unit-testing.md) | unit or behavior (Required); expected behavior (Required before assertions) | paths, cases and runner | Inspect an active change for a clear unit; otherwise ask what behavior needs coverage. |
| [/integration-testing](reference/skills/integration-testing.md) | boundary and expected behavior (Required); real/fake topology (Required before coverage claims); environment/access and fixture ownership (Required before dependency execution) | scenarios and cleanup details | Identify the active boundary; ask for missing real-dependency/environment details before execution. |
| [/load-testing](reference/skills/load-testing.md) | journey and target ownership (Required before traffic); traffic model and resource limits (Required before traffic); thresholds, stop and cleanup (Required before traffic) | runner and output location | Ask what journey/target is intended; prepare a plan but send no traffic until execution inputs are resolved. |
| [/performance-testing](reference/skills/performance-testing.md) | path and metric (Required); dataset/environment and run budget (Required before measurement); baseline/candidate (Required for improvement claims) | threshold and profiler | Ask for the path/metric unless clear from the task; do not invent a bottleneck or speedup. |
| [/n8n-workflow-integration](reference/skills/n8n-workflow-integration.md) | automation goal and success criteria (Required); project scope and trigger/contracts (Required before implementation); n8n version/deployment and node contracts (Required before executable workflow generation); instance access and credential mapping (Required before remote import/test/publish) | artifact paths and existing export | Inspect existing project context and ask what automation is wanted; do not initialize a new application or connect to n8n. |

## Practical examples
```text
/project-status
/unit-testing Cover the booking overlap calculation.
```
The status command uses persisted project state by default. The unit-testing request identifies a behavior; if expected edge cases are not in the contract or conversation, Claude must ask before inventing assertions. The example is illustrative: the named application behavior is not supplied by this template.

To provide fuller optional context:
```text
/unit-testing Cover the booking overlap calculation in our existing service.
Expected: adjacent intervals are allowed; intersecting intervals are rejected.
Use the existing test runner and include failure-path regressions.
```

To plan execution with unresolved required details:
```text
/load-testing Plan a bounded booking API workload.
Do not send traffic until we agree the exact authorized target,
traffic/resource limits, thresholds, stop conditions and cleanup.
```
A goal and a URL do not supply all required load-execution inputs. No agreed baseline means performance-testing may measure a candidate, but cannot claim an improvement. A schema path is required only when schema-backed model generation is selected.

## Native syntax versus helper flags
```text
/project-kickoff Build an internal booking API; prefer Go and ask about unresolved design choices.
```
This is a Claude skill invocation. Compare the deterministic helper command:
```sh
python3 .claude/framework/project.py init --spec docs/project-request.json
```
The helper really parses `--spec`; `--apply` changes its preview into a local write. A slash skill does not gain those flags merely because a helper has them. See [helper commands](reference/helpers.md) for enforced CLI syntax. Do not pass an argument string to a shell as a command or assume an `--execute` phrase grants target/credential/installation permissions.

## Where the contract lives
Each native SKILL.md has third-person discovery text, argument-hint, input table with omission behavior, workflow, output, examples, boundaries and direct references. Detailed procedures are under that skill's references/workflow.md; common project instructions/templates are linked directly from SKILL.md. Only the relevant references should be read.

The [catalog](reference/catalog.json) is a documentation/QA index. Its input fields are not native Claude frontmatter or a runtime parser. Offline checks compare the catalog, SKILL.md and manual to detect drift. `argument-hint` is a Claude Code extension; these skills are not claimed compatible with direct claude.ai/Skills API upload, which has a different accepted-field set.

## Authoring and verification
See [authoring guidance](best-practices/skills.md), [official Claude Code skills](https://code.claude.com/docs/en/skills) and [Anthropic authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Sources were checked against installed CLI 2.1.332 on 2026-12-01. Documentation/inventory checks do not prove native autocomplete rendering or model behavior. Forty-six prepared semantic scenarios remain NOT_RUN until an authorized live evaluation; no multi-model qualification or performance claim is made.

Use [/claude-bootstrap](reference/skills/claude-bootstrap.md) for unified explicit infrastructure discovery/init/plan/review/feedback/improve/evaluate/maintain/upgrade/rollback/doctor/status. plan is read-only; the helper CLI is separate from natural-language modes.
