# Claude Project Foundry
This repository is the workspace for the user's actual application. Preserve existing project files.
Project initializer/checker: `python3 .claude/framework/project.py` (preview by default; never overwrites existing project work).
For a new product description use eng-start (`/eng-start <project description>`); choose architecture, applicable principles and necessary ADRs from its requirements.
Read STATE.md and relevant docs/project/ decisions; keep them current. Framework build history is under docs/framework/, not project state.
Use eng-architecture for material design decisions, eng-work for implementation/fixes/tests, eng-onboard for existing code and eng-status for resuming. Skills may be selected by matching descriptions; explicit slash commands are available when needed.
Read .claude/framework/policy.md for engineering work; load only the relevant workflow/profile. Keep substantial reviews independent and bounded.
Helper: `python3 .claude/framework/framework.py doctor`; `gate` plans configured checks, `gate --execute` runs reviewed commands.
Verify actual project behavior; framework self-tests do not prove the application works. Never invent passing checks.
Ask before global changes, installs, paid services, credential use or destructive operations.
