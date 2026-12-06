# Everyday work with one short request

Start with `/work` and describe the outcome. You do not need to choose a workflow, repeat the technology stack, paste a checklist or fill in a long form.

```text
/work Fix expired-session handling.
/work Add invoice CSV export. Preserve the current API.
/work Review the current changes for tenant authorization; do not edit code.
```

For a new product, give the product, users and first outcome in one or two sentences. For an existing service, describe the change. Add constraints only when the repository and current conversation do not already establish them.

## What happens

| Stage | Expected behavior |
|---|---|
| Recover context | Read applicable instructions, current request/handover, relevant source and decisions. Missing Foundry project records in existing code do not force initialization |
| Establish completion | State observable criteria briefly; recover existing contracts/tests and label inferred requirements |
| Select a specialist | Reuse kickoff, onboarding, implementation, testing, architecture, review or status/handover; load only what the task needs |
| Complete the request | Carry authorized changes through relevant checks. A plan, review or status request stays read-only |
| Report evidence | Give behavior/findings, actual checks, blockers and next action. Significant changes include evidence for a human reviewer |

The router is an instruction-following workflow, not a deterministic scheduler. Explicit specialist requests keep their chosen skill. A bare `/work` resumes only a clear active task or handover; otherwise it asks one concise outcome question. Dirty files alone do not authorize a guessed task. Material ambiguity about contracts, security or irreversible actions still needs a decision.

## Keep context reusable

Repository instructions, actual commands, architecture decisions and relevant tests supply the stable context. Capture decisions in the project's established location after review; do not paste them into every request. Use a compact handover before a fresh session and verify its source/evidence on resume. Do not copy a full conversation or load all profiles and research archives.

| Information | Place to keep it |
|---|---|
| Purpose, commands and key boundaries | Short project `CLAUDE.md`, respecting existing instructions |
| Architecture, tradeoffs and accepted constraints | Existing ADRs or `docs/project/` decisions |
| Actual shared check commands | `.claude/framework/gates.json` after inspection |
| Personal additional checks | Ignored `.claude/framework.local.json` with distinct names |
| Findings and human review evidence | Existing PR process and source-bound review journal |
| Current work and next step | Existing project state/handover, updated when useful |

These are guidance locations, not a demand to migrate an established repository. A small change does not require a document pack or a new architectural abstraction.

## Without installation

Open the [work prompt](prompt-library.md#everyday-work-one-task-the-appropriate-workflow-work), change its single task line and paste it into Claude. Or print a filled prompt from your separate Foundry checkout:

```sh
python3 scripts/foundry.py prompt --task "Fix expired-session handling"
python3 scripts/foundry.py prompt review --task "Review current working changes only"
```

Use `--criteria` and `--constraints` only for additional information. Text is inserted literally, never evaluated as shell or Python. Optional criteria/constraints require `--task`. `prompt list` lists names and `prompt all` renders the library. Prompt commands do not call a model, install anything or inspect private application files.

## Readiness and completion are different

Run `python3 .claude/framework/foundry.py status` inside the application to inspect available skills, setup and configured checks. Missing check configuration stays NOT_CONFIGURED. Status does not infer a new project from missing Foundry records and never runs application tests.

Use actual relevant tests and required gates for completion. Independent AI review may be unavailable; report UNVERIFIED rather than inventing it. Human reviewers inspect the diff, evidence and unresolved findings before merge. [Review process](team-engineering-process.md) · [Direct skill inputs](skill-usage.md)
