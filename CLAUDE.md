# Claude Project Foundry
This repository is the workspace for the user's actual application. Preserve existing project files.
Project initializer/checker: `python3 .claude/framework/project.py` (preview by default; never overwrites existing project work).
For a new product description use project-kickoff (`/project-kickoff <project description>`); choose architecture, applicable principles and necessary ADRs from its requirements.
Read STATE.md and relevant docs/project/ decisions; keep them current. Framework build history is under docs/framework/, not project state.
For missing choices use design-interview in small batches; save value-bound confirmations and schema hashes in docs/project/design.json. Use backend-scaffold for a backend skeleton.
Use architecture-design for material design decisions, implement-change for implementation/fixes/tests, codebase-onboarding for existing code and project-status for resuming. Skills may be selected by matching descriptions; explicit slash commands are available when needed.
Use iteration-review after significant slices or for local MR/security review.
Read .claude/framework/policy.md for engineering work; load only the relevant workflow/profile. Keep substantial reviews independent and bounded.
Helper: `python3 .claude/framework/framework.py doctor`; `gate` plans configured checks, `gate --execute` runs reviewed commands.
Verify actual project behavior; framework self-tests do not prove the application works. Never invent passing checks.
Ask before global changes, installs, paid services, credential use or destructive operations.
Use resolve-conflicts for parallel-work planning and local Git conflict resolution; preserve unrelated work and verify integrated behavior.
Use session-handover before a requested session switch.
