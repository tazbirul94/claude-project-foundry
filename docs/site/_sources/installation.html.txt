# Install the CLI, then use slash commands

## Recommended: install as a tool

Install [uv](https://docs.astral.sh/uv/) first. With Python 3.10+, Git and Claude Code available:

```sh
uv tool install git+https://github.com/tazbirul94/claude-project-foundry.git
claude-foundry init --here --apply
```

Run init in your existing repository. For a new directory use `claude-foundry init my-project --apply`. Without --apply, initialization previews only and creates no directory. Git is used by the package installer; users do not maintain a separate checkout. The package bundles canonical skills, agents, profiles and helpers without third-party runtime dependencies. It does not install Claude Code.

Install a revision that contains the CLI package. This is Git-based distribution, not a published PyPI package. Pin a reviewed revision by appending `@<commit>` to the Git URL. Contributors can test unpublished code with `uv tool install .` from this source directory; avoid editable installs because the runtime is assembled at build time.

Use `--profiles go-echo` (or another shipped profile) and `--hooks` only when intended. `claude-foundry update --profiles go-echo --no-hooks` previews a selection change; append `--apply` after inspection. Omitted update options preserve installed selections; `--profiles` with no values clears the profile selection.

### Inspect, update and remove

```sh
claude-foundry status
claude-foundry doctor
claude-foundry update
claude-foundry update --apply
claude-foundry remove
claude-foundry remove --apply
```

These operate on the current project; use --target PATH for another project. Update and removal preview by default. First update the CLI package with `uv tool upgrade claude-project-foundry` (or reinstall a reviewed pinned Git URL), then preview/apply the project update. Modified managed files remain conflicts, including local learned skill changes; reconcile them explicitly. A tool upgrade alone does not modify applications. Keep the tool installed while projects depend on its remembered bundled source; if it moves, use the CLI update command to record the current source path. `/foundry-update` can use the trusted bundled source for the installed version, but does not upgrade the tool globally.

`uv tool uninstall claude-project-foundry` removes the CLI, not installed project files. Use project removal first if desired. Neither path removes user learning evidence. A teammate's clone lacks your ignored ownership manifest and cannot claim ownership through update; installed slash commands still work.

## Alternative: source-checkout installer

Keep a separate reviewed Foundry checkout. From it, install into any existing repository or new empty project directory:

```sh
bash install.sh --target /absolute/path/to/project --apply
```

Omit --apply for a read-only preview. Python 3.10+ is the internal runtime; the wrapper and later Claude workflows invoke it. No third-party/global installation or hook registration is enabled by default.

In PowerShell:

```powershell
.\install.ps1 -Target C:\projects\my-project -Apply
```

Open Claude in the application and use `/work`, `/bugfix`, `/qa`, `/orchestrate`, `/learn`, `/benchmark` and `/foundry-update`. You do not need to run helper scripts manually. [Daily command guide](everyday-work.md)

Managed setup/update remembers the source checkout in the ignored ownership manifest. `/foundry-update` reads only selected metadata, verifies the reviewed source and performs the existing preview/apply workflow. Legacy or moved source paths may require one source choice. Teammates can use committed skills directly; a clone without the local manifest cannot fabricate managed update ownership.

## Maintainer ownership reference

The rest of this page documents installation internals and recovery for maintainers.

Use the [portable toolkit quickstart](portable-toolkit.md) to add project-local skills to any new or existing repository. `python3 scripts/foundry.py setup --target PATH` previews; add `--apply` to install. Keep a separate source checkout. The full template and clean application exporter are optional alternatives with different ownership. Root .claude assets are canonical; the source template marker is not copied. Do not run this installer into the source template itself.

The source distribution is a Git repository; no marketplace, package manager or external runtime dependency is needed. Use CLI flags for noninteractive and interactive-terminal use; there is no separate wizard. The default target is the current directory; prefer an explicit absolute path. The source helper requires an existing target directory; the CLI init command can create a new one. Home, root, global Claude directories and symlink target ancestry are refused. The source helper does not install a user-level tool; the recommended uv path above installs the CLI in an isolated tool environment.

Managed payload: `.claude/agents/eng-*.md`, `.claude/skills/*/SKILL.md`, `.claude/framework/`, marked CLAUDE.md block, ignore additions and optional merged settings. `.claude/framework/config.json` records selections and advisory limits, not editable project gates. Shared gates belong to `.claude/framework/gates.json`; ignored `.claude/framework.local.json` adds personal gates. Gate commands execute only with `--execute`. All installed payload paths and original bytes are in `.claude/framework-manifest.json`.

Existing unrelated files remain untouched. Unowned collisions abort before writes. Merge supports CLAUDE.md append/marked replacement, .gitignore line additions and adding one hook entry while retaining settings keys. It is not a general JSON/YAML semantic merge. For ownership safety edits anywhere in managed CLAUDE.md/settings/.gitignore also block later updates/removal. Inspect diffs and export local changes first; no silent override. Omitted update flags preserve selections; explicit profiles/hook flags replace those selections.

Each write uses atomic replacement; ordinary exceptions trigger best-effort restoration of completed writes. This is not a crash/power-loss transaction or concurrency lock. Run one installer at a time in a trusted, quiescent repository. Unexpected process termination requires inspecting the ignored manifest and Git diff before retrying. Do not run installer against adversarial directories or concurrently mutate files.

Backups may contain original settings with sensitive environment values. The installer ignores its manifest and local gate/task state; this is not encryption or a secret scanner. Never force-add the manifest. Existing tracked secret-bearing settings require separate remediation. Rollback retains local configuration/task files and ensures their ignore entries remain, even if this means .gitignore differs from its original bytes. Otherwise rollback restores original bytes. It removes only owned files, not user directories. Manifest deletion/corruption or post-install managed edits require manual review; no destructive recovery command is provided.

Dependency detection: doctor checks Claude availability/version, owned-file hashes, JSON mapping validity, local gate schema, permission grants and presence of MCP entries/hooks. It does not connect MCP, audit all settings schema fields, discover every user/managed source or verify model availability. Use Claude's native configuration diagnostics in a separately approved trusted session for effective settings. Local results qualify the environment recorded for each run. CI defines Linux, macOS and Windows jobs; inspect the relevant run before claiming a platform result. Native hooks and live Claude behavior need separate qualification.

Shared team gates can now live in `.claude/framework/gates.json`; ignored `.claude/framework.local.json` adds distinct personal gate names. Preview/execute remains explicit, and review receipts use the same combined list. Workspace configure/status provides preview-first new/existing and solo/team setup. See [workspace automation](automation-template.md).

Project-use observations/cycles and raw skill-lab artifacts are private by default through ignored docs/project/skill-lab/learning/ and artifacts/ paths. Removal preserves these ignore rules while local data remains; no project evidence is automatically published or merged into the shared toolkit. See [the learning lifecycle](project-learning.md).

Managed setup now adds the three supported Codex skill folders and a marked project AGENTS.md block while retaining existing content. Removal restores original instruction bytes; local modifications still block replacement. Claude application instructions import AGENTS.md. No Codex config, agent, hook or global setup is generated. See [autonomous workflow](autonomous-project-workflow.md).
