# What belongs to the autonomous workflow branch

This scope follows the actual branch-creation prompt and recorded Git history. It separates additions from inherited main content; it does not claim that inaccessible Notion material was imported.

## Branch layers

| Layer | Commit | Purpose |
|---|---|---|
| Main baseline | `99d93973e68be13de34d4ea35e54e72009e9211a` | Existing Foundry toolkit, including its earlier worktree, verification and CI-repair capabilities. |
| Required integration base | `6cf53cf8f7b7f147cb447413a5f3d66c9a118a39` | Shared unified-review/handoff procedures, Claude/Codex entry pairs, source AGENTS instructions and integration documentation. |
| Autonomous workflow addition | `dc95d1e` | Agent-led plan/setup/implement/resume, checkpoint helper, pinned inventory, two-round repairs, dual-runtime distribution and verification fixtures. |

The original autonomous request explicitly selected feature/claude-codex-integration as the base, feature/autonomous-project-workflow as the new branch, and an isolated worktree. That is why the autonomous branch contains the integration layer. Main has neither feature commit in the inspected local history.

Git branches retain the baseline tree. Unchanged Foundry files are inherited; they are not additions made by this branch. The comparisons below isolate the actual work without adding baseline deletions to a future merge.

## Keep: workflow and required supporting changes

| Group | Owned locations |
|---|---|
| New workflow entry points | `.agents/skills/autonomous-project/`, `.claude/skills/autonomous-project/` |
| Shared workflow and state driver | `.claude/framework/portable-workflows/autonomous-project.md`, `.claude/framework/workflow.py`, `scripts/workflow.py` |
| Inventory required by the original prompt | `.claude/framework/capability-inventory.json`, `docs/autonomous-capabilities.md` |
| Real CLI/fixture verification | `scripts/check_workflow.py`, `tests/test_workflow.py` |
| Reusable installation support | AGENTS merge/payload handling in `scripts/framework.py`, `templates/AGENTS.md`, the application CLAUDE import, exporter/package manifests and lifecycle checks |
| Native discovery and user documentation | Catalog/scenario registration, README, workflow/installation/runtime guides and validation report |
| Existing integration dependencies | Shared unified-review/handoff procedures and their thin Claude/Codex entries from `6cf53cf` |

The code does not invoke every inventoried capability. The inventory accounts for the pinned base and records prerequisites/runtime/side effects; only relevant, actually available capabilities are selected by a task.

## Remove: unnecessary generated republication

The capability index previously linked every inherited source/reference file. The handbook builder followed those links and produced extra rendered copies of baseline assets. The index now lists those base locations as code paths. Source files, source hashes and all capability metadata remain available; the generated handbook is rebuilt through its ownership manifest to remove unused copies safely.

No new runtime behavior, installer feature, hook or application scaffold is introduced by this cleanup. Main and the integration checkout remain unchanged.

## Verify the separation

From this repository:

```sh
git log --oneline main..feature/autonomous-project-workflow
git diff --name-status main...feature/claude-codex-integration
git diff --name-status feature/claude-codex-integration...feature/autonomous-project-workflow
```

The first comparison lists the two feature layers; the second isolates inherited integration; the third isolates the autonomous workflow. Generated files under docs/site, dashboard outputs and scan history can be filtered out when reviewing implementation source. Inspect the working-tree diff separately for this local cleanup.

## Source limitation

The Notion page was inaccessible during implementation. Its README, Skills, workflow, hooks and practices sections were skipped. These are repository-authored/reused workflows, not verified Notion imports. Actual Notion-only extraction requires the source content before its provenance can be asserted.

[Workflow usage](autonomous-project-workflow.md) · [Capability inventory](autonomous-capabilities.md) · [Original validation](../reports/AUTONOMOUS-WORKFLOW-VALIDATION.md)
