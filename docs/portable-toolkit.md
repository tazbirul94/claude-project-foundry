# Use Foundry anywhere, locally

Foundry's primary entry points are project-local setup and [copy-and-paste prompts](prompt-library.md). Keep a separate source checkout and reuse it across repositories. No hosted service, organization rollout or dashboard is required for daily use. [Quickstart](../README.md)

## Choose a path

| Path | Best use | Updates |
|---|---|---|
| `foundry.py setup` into a new or existing directory | Install reusable Claude skills without copying the whole Foundry repo | Preview/apply managed updates from your source checkout |
| Copy a prompt | Work immediately with no Foundry files in the application | Copy a reviewed newer prompt when needed |
| Clean application export | Start with application state, handbook and selected template assets | Application-owned Git changes; no managed updater |
| Full template clone | Explore or develop Foundry itself | Normal source Git workflow; keep framework and application work distinct |

The new entry point delegates to the existing ownership-aware installer. It adds no package manager, network updater, model runner or second installation engine. `setup`, `update` and `remove` preview by default; `--apply` is required to write. `doctor` checks locally and may invoke `claude --version`; it does not call a model. `prompt` prints text only. Paths with spaces are supported when shell-quoted.

## One setup path for new and existing repositories

Run from the separate Foundry source checkout, with an existing target directory:

```sh
python3 scripts/foundry.py setup --target /absolute/path/to/application
python3 scripts/foundry.py setup --target /absolute/path/to/application --apply
```

Existing source, conventions and unrelated Claude configuration remain application-owned. Unowned path collisions abort rather than overwrite. Setup defaults to no hook registration and no selected stack profiles; skills can inspect the repository and you can choose guidance later. Use `setup --help` for optional profile/hook selection. No Git init, remote creation, dependency installation or credential provisioning is performed.

For committed team installations, check the project-local skills, agents and framework files into the application's normal branch. Keep `.claude/framework-manifest.json` ignored because it can contain original file bytes. A teammate can use committed skills directly; they must not invent an ownership manifest to claim an existing payload. Assign a maintainer with the original manifest to perform shared upgrades, or reconcile ownership deliberately through ordinary source review. The same constraint applies after moving an installation to another machine without its local state.

## Day-to-day use

Open Claude in the application and type `/work` followed by a short task. Existing requirements, contracts and tests provide acceptance context; clarify only consequential gaps. The router selects onboarding, kickoff, implementation, testing or review as needed. [Everyday task guide](everyday-work.md) [Skill inputs and examples](skill-usage.md)

When skills are not installed, paste a matching standalone prompt from the library. Those prompts recover conventions from the actual repository; they do not assume Foundry's private state or commands. Neither installed skills nor prompt text can guarantee enforcement. Run real project checks and retain human review for merging significant changes.

Keep context focused: search relevant paths first, load the chosen workflow/profile, preserve useful error diagnostics, and hand over a compact source/evidence summary for a fresh session. Measure accepted-change cost and review effort rather than optimizing prompt length alone.

## Customize skills locally

For an application-specific capability, create a uniquely named `.claude/skills/<team-skill>/SKILL.md` and commit it with the application. Follow the [authoring guide](best-practices/skills.md), add direct references only when needed, and exercise normal, missing-input and adversarial examples. Unowned additions are preserved by managed updates/removal. Foundry's source validator enforces its own fixed canonical skill inventory; it is not a generic validator for arbitrary team-added skills.

For shipped skill changes choose one of these explicit ownership paths:

- **Reusable team changes:** edit and review a fork of the Foundry source; update managed applications from the approved fork. This gives every consuming repository the same baseline.
- **Application-local changes:** save a baseline/diff, edit the local skill and commit it. The managed updater detects this edit and blocks rather than overwrites it. Reconcile against the new source on an application branch before updating. There is no force overwrite.
- **Evidence-based improvement:** use the existing [skill lab](skill-dashboard.md) to prepare a candidate, evaluate known failures and compare results. Promotion and rollback are deliberate operations; local edits still affect installer ownership. A structural score is not a behavioral result.

Use the `improve-skill` standalone prompt to prepare a reviewable proposal without needing a skill-creator plugin. It does not automatically grant model execution, install plugins or change permissions. Keep upstream updates separate from improvements based on your own application's observed failures.

## Update and recover

Review the desired source revision/fork outside the application. From that source checkout:

```sh
python3 scripts/foundry.py update --target /absolute/path/to/application
python3 scripts/foundry.py update --target /absolute/path/to/application --apply
python3 scripts/foundry.py doctor --target /absolute/path/to/application
```

Omitting flags preserves previous hook/profile choices. `update` refuses targets without a managed manifest, and `setup` refuses already managed targets to avoid accidental reset. The original framework CLI remains available for advanced operations. Reopen Claude after changes so you can verify the current skills in a fresh session; native activation requires actual observation on your approved client.

Inspect application diffs and run relevant checks after upgrades. Keep normal Git recovery for application changes. `remove` previews restoring original owned bytes and removing unchanged managed additions; modified managed files block. It is not a migration tool for clean exports or full template clones. [Installer ownership and recovery limits](installation.md)

## Project-driven improvement

Use the [local learning queue](project-learning.md) to turn reviewed project evidence into sequential frozen-suite benchmark/update cycles. Observations/raw artifacts stay ignored by default; local promotion still affects installer ownership. No global updates or cross-project data collection occur automatically.

## Prompt maintenance

Use `python3 .claude/framework/foundry.py status` for local readiness without running application checks.

The standalone prompt source is `.claude/framework/prompts.json`. `python3 scripts/foundry.py prompt list` lists names; `prompt` defaults to the everyday work prompt; `prompt <name>` prints a specialist; `prompt all` renders the library. Fill a single task with `prompt --task "Fix expired sessions"`, adding --criteria/--constraints only when useful. Installed repositories can also run `python3 .claude/framework/foundry.py prompt <name>` offline. None of these commands invokes Claude.

When changing the catalog, regenerate its copyable documentation:

```sh
python3 scripts/foundry.py prompt all > docs/prompt-library.md
```

The local entry-point tests check that this page matches the catalog. Keep task prompts bounded, evidence-oriented and free of assumed Foundry installation dependencies. Improvements need observed outcomes; no fixed prompt can promise maximum productivity for every project.
