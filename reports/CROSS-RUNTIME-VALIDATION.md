# Shared review and handoff validation — 2026-12-09

Source baseline: Foundry commit 99d93973e68be13de34d4ea35e54e72009e9211a. Integration branch: feature/claude-codex-integration. The current checkout was clean before integration. Actual source README, instructions, skills, settings, scripts, tests and CI were inspected before edits.

## Source availability and scope

Public Foundry README and official Codex/Claude documentation were reachable. The supplied private Notion page was inaccessible and no Notion connector was available; its README, Skills, workflow, hooks and practices sections were skipped. No Notion-only supporting files, hooks or claims were imported. No internal URL or project/company-specific integration was added.

Existing equivalents were compared: iteration-review owns scoped repair/review journals and source-bound checks; session-handover owns checkpointing. New unified-review/handoff entry pairs use common repository-local procedures. Existing session-handover now reuses the same handoff procedure; iteration-review links the read-only core while retaining its existing distinct scope. No duplicate automatic review is implied.

Codex support is intentionally two skills in this checkout, not a conversion of every Claude command/agent or the general installer. Root AGENTS.md adds source-maintenance instructions; CLAUDE.md preserves its existing content and imports AGENTS.md. Settings, registered hooks, application seeds and CI remain unchanged. No pre-commit hook is enabled.

## Qualification

Both CLI versions are available locally: codex-cli 0.174.0-alpha.17 and Claude Code 2.1.332. Codex app-server skills/list discovered both new entries with repo scope and no reported errors; only initialize/initialized/skills/list metadata messages were sent, with no thread/model turn started. Generic Codex skill validation passes for both name/description-only entries. Claude source validation covers its native metadata subset separately.

Executed validation:

- 267 framework tests in a disposable committed source snapshot: 266 passed, 1 skipped because PowerShell is unavailable locally. Four new tests cover both native metadata/reference contracts, existing handoff compatibility, the single AGENTS import and a harmless existing review-helper preview.
- Both Codex entries pass the existing generic skill frontmatter validator. The repository Claude supported-subset validator passes with 29 skills and 7 agents. Configuration JSON and Markdown links pass the existing source checks.
- Claude's local plugin inventory probe enumerates the aliases. Its malformed-metadata negative control also passes, so the probe is not presented as full frontmatter or native behavioral validation.
- A separate fixture review using the Codex entry found errors.py:2 returning 500 for an expired session against the test_contract.py:5 requirement of 401. The real test discovered one test and failed with 500 != 401, exit 1. No source repair was performed.
- A fixture handoff using the Claude entry saved/read back docs/project/HANDOVER.md with goal, branch/HEAD, dirty-source hashes, actual check, finding, pending repair decision, next action and resume prompt. Both reverse-runtime entries resolve the same common files. Source bytes/diff were preserved and the note contained no fixture secret. The fixture was removed after inspection.
- Built-wheel lifecycle smoke passes with existing Claude packaging. Codex source-checkout-only support is not misrepresented as a package installer feature.
- Existing CLAUDE content remains a byte-prefix of the new file. Claude settings, CI and application STATE/ROADMAP seeds match the baseline exactly. No existing imports were removed. The import is present exactly once and static skill paths resolve without per-run setup, so repeating the workflow does not append configuration or create duplicate entries.
- Documentation source checks, handbook/dashboard freshness and whitespace checks pass after regeneration. Semantic scenarios are linted, not model-evaluated. No observed benchmark grades were fabricated.

Discovery/static validation and manual fixture execution are not live native model interpretation. Exact Claude/Codex invocations to finish native behavioral verification are in docs/cross-runtime-workflows.md. Optional model evaluations and pre-commit hooks were not executed or enabled.

No dependency/global installation, new config grants, credential use, model call, commit, push or publication is included in this integration. Optional pre-commit review and model evaluations remain follow-ups.
