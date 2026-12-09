# Integrate review and handoff into an existing repository

Copy this prompt into either runtime and replace only the public reference or approved local source path if needed. No application stack, company or external service is assumed.

```text
Integrate reusable review and handoff workflows into the current repository for Claude Code and Codex. Implement a small working first pass and leave the diff for review; do not commit or push.

Inspect Git status, README, AGENTS.md, CLAUDE.md and imports, existing .claude/.agents skills, scripts, CI, review and handoff documents. Identify actual commands, conventions and local edits before changing files.

Inspect the approved local Foundry checkout, or https://github.com/tazbirul94/claude-project-foundry if available. Record the actual source revision. If another supplied setup source is inaccessible, continue with verifiable material and list exactly which sections/files/capabilities were skipped. Do not infer the contents of private sources.

Compare unified-review/handoff with existing equivalents before adding anything. Reuse approved procedures/supporting files and preserve behavior. Review must inspect the real diff, corroborate findings against code/tests and provide actionable locations/evidence without secrets. Handoff must record goal, verified state, actual checks, unresolved decisions and next action, preserving unrelated notes.

Keep runtime entry points thin with one repo-local source for common steps. Codex uses .agents/skills/<name>/SKILL.md and native $unified-review/$handoff. Claude uses .claude/skills/<name>/SKILL.md and native /unified-review or /handoff. Merge concise AGENTS.md instructions, preserve CLAUDE.md/imports/settings and use a supported @AGENTS.md import where appropriate. Verify current official runtime capabilities; do not assume Claude agents, slash commands, hooks or runners map to Codex.

Use existing testing, bugfix and verification commands. No new hooks, installs, services or paid calls by default. Keep pre-commit review and model evaluations optional until the first pass works. Preserve configurations and local edits, compare name collisions and keep repeated application safe. Do not change application behavior or CI unless genuinely required.

Validate frontmatter, config syntax and relative references for both entries; run harmless fixture smoke checks for review and handoff and relevant existing repository checks. Distinguish static/manual smoke checks from live native execution and give exact invocations for anything untested. Summarize changed files, supported invocations, source revisions, omitted material and remaining limits.

When contributing to Foundry itself, follow its source/docs layout, link this prompt from README, remove internal URLs/company/project paths and document runtime/distribution scope accurately. Leave all changes uncommitted for human review.
```
