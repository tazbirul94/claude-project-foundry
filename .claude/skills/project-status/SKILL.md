---
name: project-status
description: Resume the application project or report its progress, blockers and next action from persisted project state and current source revision.
disable-model-invocation: false
---
Read STATE.md and ROADMAP.md plus docs/project/config.json if present. Optionally read `.cef-task.json` if present. Compare recorded revision and working tree; stale check evidence must be revalidated. Report project objective, status, verified facts, assumptions, blockers and next action. If project state is NOT_STARTED, ask for the product description or use project-kickoff when supplied. Framework construction history under docs/framework is not application progress. Do not invent progress or successful checks. Run framework doctor only for configuration/integrity questions.
