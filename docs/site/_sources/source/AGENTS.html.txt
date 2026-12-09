# Foundry project instructions

This is the toolkit source checkout, not a business application. Preserve unrelated edits and root STATE.md/ROADMAP.md application seeds. Framework maintenance evidence belongs under reports/ or docs/framework/.

Use native Codex `$unified-review` and `$handoff`, or Claude `/unified-review` and `/handoff`. Both pairs read common procedures under .claude/framework/portable-workflows/. Existing Claude /iteration-review and /session-handover remain available. Do not translate Claude agents, permissions, hooks or slash commands into Codex configuration by assumption.

Inspect actual staged/unstaged/untracked scope and relevant code/tests before reporting findings. Corroborate each actionable finding with a location, observed evidence and impact; label missing checks. Review alone does not authorize fixes. Handoff captures actual state, decisions and the next step; redact secrets and preserve existing notes.

Relevant source checks:
- `python3 -m unittest discover -s tests`
- `python3 scripts/validate.py`
- `python3 scripts/check_docs.py`
- `python3 .claude/framework/skill_lab.py check`
- `python3 .claude/framework/docs.py --check`

Packaging/CLI changes also use the existing wheel build and scripts/check_package.py. Regenerate owned docs/dashboard outputs through their helpers. Clean exports require tracked source; test uncommitted additions in a disposable committed snapshot without staging the user's work. Local checks do not prove native/model behavior. No hooks, installs, credential use, remote changes, commit or push are implied by review/handoff.

Use $autonomous-project (Codex) or /autonomous-project (Claude) for plan/setup/implement/resume. Load only relevant capability inventory entries. The agent performs real edits/review; workflow.py records checkpoints and reviewed check results, with two total repair rounds and strict resume validation.
