# Troubleshooting

Start with `/claude-bootstrap status` for local readiness. Use `/learn status` or `/benchmark status` for evidence. Internal helpers and prompt-generation commands are maintainer tools.

- Collision or modified managed file: inspect Git diff, export edits, restore known installed bytes after review, then retry dry-run. No force flag exists.
- Missing skill: restart a trusted Claude session at the target root; inspect `.claude/skills/*/SKILL.md` and use native component validation. Do not assume arbitrary profile folders are discovered.
- Doctor failure: address the actual file/config/version result. A version warning requires requalification, not an automatic update.
- Empty gates: configure actual shared commands in `.claude/framework/gates.json`, with personal additions in ignored `.claude/framework.local.json`; empty config cannot prove completion.
- Hook blocked: use a sanitized fixture and human review; do not disable safeguards to read credentials automatically. Hook command assumes python3 and POSIX shell; Windows is unqualified.
- Missing MCP: default disabled is intentional. Doctor does not test connectivity. Review the integration catalog before approval.
- Stale task evidence: compare revision and working tree, rerun relevant checks.
- Interrupted installer: inspect manifest and Git diff; atomic individual writes do not guarantee crash-atomic multi-file installation.

- Clone-and-prompt: start Claude at the repository root so root .claude skills/agents and CLAUDE.md are in native scope. There is no plugin-loading step. Use /project-kickoff explicitly if natural-language skill selection is missed.
- NOT_STARTED state: supply the actual product description; framework construction history is deliberately not treated as application work.
- No application tests yet: mark them NOT_CONFIGURED and validate the design milestone honestly; framework self-tests do not establish application correctness.

## CLI installation and update

- Command not found after uv installation: inspect uv's executable-path message and shell configuration; tool installation is separate from Claude's slash commands.
- Invalid profile: choose a shipped profile; init rejects it before creating the target directory.
- New directory not created: initialization without --apply is a read-only preview.
- Changed profile/hook selection: use claude-foundry update with explicit --profiles/--hooks/--no-hooks; omitted options retain the installed choices.
- Missing remembered source: the old CLI environment or checkout may have moved. Run the trusted current CLI updater against the project to record its bundled source, preserving ownership checks.
- Package upgraded but project unchanged: preview and apply claude-foundry update in that project. A tool upgrade does not write application assets.

## Handbook and examples
| Symptom | Inspect | Recovery |
|---|---|---|
| Wrong skill or no selection | Native name/frontmatter and current session | Use the explicit current command; restart after merging renames. No legacy aliases are shipped. |
| Unsure which task entry point applies | docs/when-to-use-what.md | Start existing code with onboarding, not pristine kickoff. |
| Guide missing or invocation eligibility differs | scripts/check_docs.py output and docs/reference/catalog.json | Update actual source and its guide/catalog together; do not hide the warning. |
| Example schema pin is stale | docs/examples/schema/clinic.sql and matching example JSON | Inspect intentional fixture changes, preserve LF bytes, recompute its actual hash; do not copy fixture confirmation as user approval. |
| Pending design despite chosen options | design.py check pending details | Confirm exact current enum/custom text; inspect and pin the actual schema path/content. No automatic defaults. |
| PNG is cropped or wrong aspect | SVG width/height versus PNG dimensions | Re-render full-size using a verified renderer, inspect visually, then rerun docs checks. |
| Native example differs from its claimed shape | Inactive settings/MCP example and canonical hook entry | Keep examples inactive; reconcile the source/JSON without overwriting active settings. |
| New docs are not in model context | Handbook is intentionally on-demand | Ask for the relevant page; do not import the whole handbook into CLAUDE.md. |

Doc checks are offline structural checks. They do not execute SQL, activate hooks, contact MCP, invoke a model or prove an application works. Reviewer availability/hosted CI and live native behavior are separate evidence items.
