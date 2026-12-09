# Autonomous project setup and delivery

The active Claude Code or Codex agent performs the work. A portable local helper persists checkpoints and check results, validates resume, and bounds repairs. This is not an unattended LLM executor: starting a run alone does not implement a feature or review code.

## Native entry points

| Mode | Claude Code | Codex |
|---|---|---|
| Plan without writes | `/autonomous-project plan` | `$autonomous-project plan` |
| Prepare existing project | `/autonomous-project setup <goal>` | `$autonomous-project setup <goal>` |
| Deliver feature | `/autonomous-project implement <task and acceptance>` | `$autonomous-project implement <task and acceptance>` |
| Resume recorded run | `/autonomous-project resume <id>` | `$autonomous-project resume <id>` |

Example, sent in the target application's session:

```text
/autonomous-project implement Add integer addition. Acceptance: add(2, 3) returns 5;
preserve existing behavior. Use run id addition.
```

In Codex, use the same request beginning with `$autonomous-project`. The [base capability inventory](autonomous-capabilities.md) includes every discovered reusable base asset and its prerequisites/runtime/side effects. It is not proof every tool is available; load only relevant entries and inspect current target capabilities.

## Modes and state

Plan inspects the actual committed Git root, branch, manifests, available entries and configured checks without writing target files or run state. Missing inputs/checks remain visible. Setup preserves conventions and uses scaffolding only when justified; it runs the real configured baseline. Implement resolves criteria, selects relevant specialists, implements small real slices, runs fast/full checks, reviews findings and produces a handoff. Resume compares recorded branch, HEAD, safe Git-visible file/index hashes and gate configuration before allowing continuation.

Run state is private to the current worktree's Git administrative directory under `foundry-workflow/runs/<id>/`. The helper prints its exact handoff path and a shell-quoted resume command. It stores base commit, task/criteria, completed stages, selected capabilities, check exits/output hashes, blockers and repair count. Raw diagnostic output is neither persisted nor printed by this helper; inspect safe diagnostics through existing test tools. Text must be sanitized: pattern rejection is a guardrail, not a complete secret scanner. Ignored/private contents are excluded; changed tracked private paths block instead of being read.

A named branch and committed Git base are required. This first pass snapshots regular Git-visible files up to 15 MB each and 150 MB total; submodule/directory entries require explicit qualification rather than silently incomplete hashing. Ignored build artifacts should remain ignored. No cross-branch resume, automatic source adoption, force unlock, signed attestation or crash-atomic multi-file transaction is promised. One writer owns a run lock; interrupted locks require inspection. A source change made during a check blocks completion and leaves resume stale. Local review fields are agent-supplied evidence, not proof an independent reviewer ran.

## Portable commands (normally invoked by the skill)

Global --target precedes the mode. These commands work from a source checkout or an installed toolkit:

```sh
python3 .claude/framework/workflow.py plan --task 'Add integers' --acceptance 'add(2,3) returns 5'
python3 .claude/framework/workflow.py implement --id addition --task 'Add integers' --acceptance 'add(2,3) returns 5' --apply
python3 .claude/framework/workflow.py checkpoint --id addition --stage select --summary 'Existing unit checks selected' --capability skill:unit-testing
```

The agent now performs actual code/test edits, then records them:

```sh
python3 .claude/framework/workflow.py checkpoint --id addition --stage implement --summary 'Implemented addition and its regression'
python3 .claude/framework/workflow.py verify --id addition --mode fast --checks unit --execute
python3 .claude/framework/workflow.py verify --id addition --mode full --execute
```

Only after actual diff review, record its supported findings and hand off:

```sh
python3 .claude/framework/workflow.py review --id addition --findings 0 --summary 'Inspected diff, contract and actual regression result'
python3 .claude/framework/workflow.py handoff --id addition
python3 .claude/framework/workflow.py resume --id addition
```

Check names are project-specific, not supplied defaults. Configure actual reviewed shared/local gates through the existing workflow. Fast selects explicit names and never marks full verification complete. Full cannot omit gates. Failed checks or confirmed findings permit at most two total repair checkpoints; then unresolved work stays blocked with an INCOMPLETE handoff. If fix-review-findings exists in the actual target, use its inspected procedure; the pinned base has no dedicated entry, so reuse scoped bugfix/review steps.

For an already prepared existing project with inspected configured gates, `setup --id baseline --apply --execute` records the no-scaffold preparation and verifies baseline. Repeating the same setup id/request is unchanged and preserves failures/nonzero status; it appends no target configuration. If setup needs actual preparation, start setup --apply, perform the necessary authorized work, checkpoint select/setup and verify. Mode commands preview without --apply; verification previews without --execute. Exit 0 means the reported operation succeeded, 2 means blocked/stale/incomplete, 1 means invalid input/operational refusal. These are not universal application-quality guarantees.

## Runtime and installation boundaries

Both native entries read one [shared procedure](../.claude/framework/portable-workflows/autonomous-project.md). Claude skills/agents/hooks remain Claude-specific; Codex has three explicitly supported native skills: autonomous-project, unified-review and handoff. Check tools before delegation, agree file ownership and integrate/check independent changes. No runtime-specific permission/hook mapping is invented.

The managed installer and clean export carry these three Codex entry folders and a concise project AGENTS.md; existing AGENTS text is preserved through a marked managed block. Source-maintenance AGENTS.md is not copied into applications. Claude's application instruction block imports the project AGENTS.md. Existing settings and defaults remain unchanged; hooks stay opt-in. User edits to managed files still block replacement/removal, and original bytes are restored by ownership-aware rollback.

No new hook, service, external write, dependency install or paid model call is enabled. Inspect hook triggers, commands, prerequisites and side effects before any separately requested activation. Continue reversible authorized local work; pause for missing consequential inputs, destructive changes, secret access or pushes/deployments/ticket updates.

[Capability inventory](autonomous-capabilities.md) · [Skill reference](reference/skills/autonomous-project.md) · [Verification modes](verification-modes.md) · [Validation evidence](../reports/AUTONOMOUS-WORKFLOW-VALIDATION.md)

Maintainer E2E smoke: `python3 scripts/check_workflow.py` runs disposable CLI fixtures under both runtime parameters without model calls. `--helper PATH` exercises an installed helper instead. These are portable helper runs, not live native skill/model sessions.

[Branch scope: additions versus inherited main](autonomous-branch-scope.md)
