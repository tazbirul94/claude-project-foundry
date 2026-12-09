# Foundry source maintenance
This checkout contains the Claude Project Foundry toolkit. Preserve existing work. Do not initialize a product here or overwrite the pristine application STATE.md/ROADMAP.md with framework progress.
Canonical runtime: .claude/skills/, .claude/agents/ and .claude/framework/. Source Python helpers live in scripts/; .claude/framework/*.py wrappers forward in this checkout and ship standalone on installation. Installer ownership and existing-file preservation are required invariants.
`/work <task>` is the everyday application entry point. Keep specialist skills, metadata, docs/reference/catalog.json, guides and scenario definitions consistent. Load only relevant procedures/profiles, not historical research or generated docs.
Templates/CLAUDE.md is the installed application instruction block; keep it under 1800 bytes. Source docs and prompt catalog are authoritative; regenerate derived outputs rather than hand-edit them.
Validate with unit tests, scripts/validate.py and scripts/check_docs.py. Regenerate docs with .claude/framework/docs.py and dashboard with skill_lab.py scan --apply, then check freshness. Clean exports require tracked canonical source; test uncommitted additions in a disposable committed snapshot, not by staging unrelated work.
Framework self-tests do not prove application quality or native model behavior. Report actual results and limits. Significant changes need independent review when available; humans approve merges. No permission grants, external installs, paid model calls or publishing are implied by a maintenance task.

Shared cross-runtime instructions: @AGENTS.md
