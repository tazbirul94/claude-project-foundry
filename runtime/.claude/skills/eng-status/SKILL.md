---
name: eng-status
description: Resume engineering work from persisted evidence and report blockers.
disable-model-invocation: true
---
Read `.cef-task.json` if present and `.claude/framework/config.json`. Compare recorded revision with current Git state; invalidate stale checks. Report objective, status, verified evidence, assumptions, blockers and next action. Run doctor for local integrity when asked. Do not invent progress when state is missing.
