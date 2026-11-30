---
name: eng-work
description: Perform a scoped engineering workflow selected by intent.
disable-model-invocation: true
---
Input: $ARGUMENTS (intent plus objective). If missing, ask for the objective.
Read `.claude/framework/policy.md`, route the intent with framework.py, then read the matching workflow and selected profile only. Use natural-language requests the same way. Follow entry, artifacts, dependencies, gates, approval and recovery in that workflow.
Persist a handoff using `.claude/framework/templates/handoff.json` into a user-approved task path (default `.cef-task.json`). Resume from it after resets, checking the source revision before trusting old evidence. Record stage skips and why.
Outputs: implemented artifacts, actual check results, independent review for significant changes, residual risks and next action. Stop for missing contracts or failed blocking gates; never manufacture a successful result.
