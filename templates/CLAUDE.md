# Claude Project Foundry
Preserve existing application code, conventions and unrelated changes.
Use `/work <task>` as the everyday entry point; recover relevant repository context and route to the existing specialist. Explicit specialist requests keep their scope. Ask only unresolved questions that materially affect the outcome.
Read applicable instructions, existing STATE.md and relevant docs/project/ decisions when present. Their absence in existing code does not require initialization. Framework build history is under docs/framework/, not project state.
For new products use project-kickoff; obtain material choices before generation. For ordinary changes use established architecture. Apply practical SOLID, validation and applicable authorization without speculative layers.
Load only the selected workflow/profile from .claude/framework/. Read its policy for engineering work. Use iteration-review after significant changes; independent review unavailable means UNVERIFIED. Humans approve merges.
Local helpers: `python3 .claude/framework/foundry.py status`; `framework.py gate` previews project checks, `gate --execute` runs reviewed commands. No configured checks means NOT_CONFIGURED, not success.
Verify actual application behavior and report real commands/results, findings and limits. Never invent passing checks. Reuse existing authorization; global/destructive actions, installs, credentials, paid services and publication need authorization.
Use /bugfix for defects, /qa for acceptance; /orchestrate for sequential agents.
Use session-handover for a requested session switch; preserve source/evidence and next action.
For learning after task closure: .claude/framework/project-learning.md.
