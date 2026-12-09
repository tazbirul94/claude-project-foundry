# Review and handoff in Claude Code and Codex

This small integration supports two repository-local workflows in the Foundry source checkout. It reuses existing review and handover behavior rather than replacing application conventions or translating all Claude features.

| Workflow | Claude Code | Codex | Common source |
|---|---|---|---|
| Read-only change review | `/unified-review <scope>` | `$unified-review <scope>` | `.claude/framework/portable-workflows/unified-review.md` |
| Session checkpoint | `/handoff [focus]` | `$handoff [focus]` | `.claude/framework/portable-workflows/handoff.md` |

Existing Claude `/iteration-review` still owns requested repair loops, review journals and source-bound completion receipts. `/session-handover` now reads the same handoff source as the new entry points. Choose the appropriate review once; aliases are not extra independent reviews.

## Runtime wiring

Codex entries live under `.agents/skills/` with portable name/description metadata and direct relative references. Root AGENTS.md supplies concise source-maintenance instructions. Claude entries live under `.claude/skills/` with native argument hints; source CLAUDE.md retains its original content and imports AGENTS.md. Existing settings/imports are preserved. No Codex config, agent, hook, MCP connection or global setup is added.

Both CLIs are available in the observed environment: Codex 0.174.0-alpha.17 and Claude Code 2.1.332. File discovery/frontmatter/reference checks and fixture smoke behavior are separate from live model execution. In a trusted session verify discovery and behavior with:

In Claude Code, send each request separately:

```text
/unified-review Review the current diff without edits.
/handoff Capture current state only.
```

In Codex, send each request separately:

```text
$unified-review Review the current diff without edits.
$handoff Capture current state only.
```

Codex `/skills` lists skills; restart the runtime if newly added files are not visible. Claude `/context all` can confirm the instruction import. Do not map `/iteration-review`, Claude eng-reviewer, hooks or workflow runners to Codex by name. The common review uses available tools and inspected repo commands, reporting missing independent review honestly.

## First-pass boundaries

Codex support is limited to these two skills in this checkout. Other Foundry skills/agents remain Claude-specific. The existing managed installer, clean exporter and package are not advertised as Codex installers: they do not yet deploy `.agents/` or merge AGENTS.md in consuming projects. Existing Claude distribution can carry the new Claude entry points and common procedures through its normal payload rules. A broader dual-runtime installer requires a separate ownership-aware change.

Pre-commit review and model-driven skill evaluations remain optional follow-ups. No hook is enabled, CI/application behavior is unchanged, and no new service, library or paid call is required for this pass. Shared procedures use existing testing, bugfix, verification and review owners where relevant.

## Sources and omissions

The actual local Foundry checkout was inspected at commit `99d93973e68be13de34d4ea35e54e72009e9211a`, matching the supplied [Foundry reference](https://github.com/tazbirul94/claude-project-foundry). Its README, source instructions, native settings, review/handover workflows, helper scripts, tests and CI were used. The remote README was reachable; local committed implementation is the source of truth for this change.

The supplied private Notion page was inaccessible and no Notion connector was available. Its README, Skills, workflow, hooks and practices sections could not be read; no Notion-specific files or claims were imported. No internal URL, company detail or application-specific integration was added. Existing local procedures provide the verifiable first-pass material.

Official capability checks: [Codex skills](https://developers.openai.com/codex/skills), [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md), [Claude instruction imports](https://code.claude.com/docs/en/memory). Current docs support project-local skill folders, native `$skill` invocation and `@AGENTS.md` imports. These do not imply interchangeable hooks/subagents or validated live behavior.

[Reusable onboarding prompt](prompts/dual-runtime-onboarding.md) · [Validation evidence](../reports/CROSS-RUNTIME-VALIDATION.md)
