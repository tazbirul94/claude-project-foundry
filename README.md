# Claude Code Engineering Framework
A standalone project-local framework candidate, version 0.1.0. No public distribution license has been selected; owner choice is required before publication. Uses native Claude Code skills and agents with a standard-library Python installer and deterministic gates. It does not install an application stack or external orchestrator.

## Quick start
Requirements: Python 3.10+ (tested: 3.14), Git for version control, installed Claude Code (CLI validation tested: 2.1.332). Verified execution platform: macOS ARM64. Linux/Windows are unqualified; CI configuration is provided, not claimed executed.
Run from this repository, with an existing target directory:
```sh
python3 scripts/framework.py install --target /absolute/path/to/project --profiles go-vue --dry-run
python3 scripts/framework.py install --target /absolute/path/to/project --profiles go-vue
python3 scripts/framework.py doctor --target /absolute/path/to/project
```
For .NET/Angular select `dotnet-angular`. Omit profiles for a technology-agnostic core. Review all planned paths. Existing native files with conflicting ownership stop installation; CLAUDE.md receives a marked block and settings are merged only when hooks are selected. Backups and hashes live in a local ignored manifest.
Start a fresh trusted Claude session in the target project. Invoke `/eng-onboard`, `/eng-work fix <objective>`, `/eng-status` or `/eng-audit security`. The two agents are requested in natural language: “Use eng-reviewer to review these files and test evidence.” Native component inventory was enumerated; frontmatter was documentation/static-checked; actual model-driven invocation requires an approved live session and remains unverified here.

## Configure checks
Create `.claude/framework.local.json` in the target (ignored, preserved on uninstall):
```json
{"gates":[{"name":"tests","argv":["python3","-m","unittest","discover","-s","tests"],"timeout":60,"blocking":true}]}
```
Use only commands inspected in your target project. From that project:
```sh
python3 .claude/framework/framework.py gate
python3 .claude/framework/framework.py gate --execute
```
`gate` plans without execution. `--execute` runs the reviewed commands with your user privileges. No gates returns exit 2, failing blocking checks return 1, all blocking checks passing returns 0. Advisory failures remain in output. Raw diagnostics are preserved on stdout/stderr. Do not place secrets in commands; do not commit local configuration.

## Updates and removal
```sh
python3 scripts/framework.py update --target /absolute/path/to/project --dry-run
python3 scripts/framework.py update --target /absolute/path/to/project
python3 scripts/framework.py rollback --target /absolute/path/to/project --dry-run
python3 scripts/framework.py uninstall --target /absolute/path/to/project
```
Update preserves selections when flags are omitted. `--profiles` with no values removes all selected profiles; `--no-hooks` removes the framework hook and restores original settings. Rollback and uninstall are aliases restoring pre-install file bytes; they do not roll back an upstream release. Modified managed files block the operation before writes. Export your edits, remove using the previous release, then reinstall and reapply reviewed changes; no force overwrite exists. Locally retained gate/task state keeps ignore protection after uninstall. Empty directories may remain. Keep the installation manifest: deleting it loses automatic restoration. See [installation](docs/installation.md).

## Optional hooks and integrations
Add `--hooks` only after inspecting `runtime/.claude/framework/hooks/protect.py`; it merges an optional PreToolUse credential-path guard. The default adds no settings, grants no permissions and enables no MCP server or plugin. Hooks are not a sandbox and do not guard shell commands. External integrations and user-level installation require a separate reviewed approval; user-level installation is deliberately unsupported by this installer.

## Verification and limits
```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 scripts/validate_native.py
```
Read [validation status](reports/VALIDATION-STATUS.md), [security audit](reports/SECURITY-AUDIT.md), [research](docs/research/competitive-analysis.md), [architecture](docs/architecture/README.md), [evaluation protocol](evaluation/README.md) and [state](STATE.md).
No production-readiness, token-savings, stack-build or live MCP claims are made. Stack profiles are reviewed guidance, not qualified application templates. Model costs/availability and prompt behavior remain unmeasured.
