# Install once, use Foundry through Claude

Install the tool without a manual source clone, then initialize the target application:

```sh
uv tool install git+https://github.com/tazbirul94/claude-project-foundry.git
cd /absolute/path/to/application
claude-foundry init --here --apply
```

For a new directory use `claude-foundry init my-project --apply`. Omit --apply for a preview. [Prerequisites, updates and source-checkout alternative](installation.md)

Then open Claude in the application and use slash commands. Helper files remain implementation details; you do not need to invoke them manually.

## Everyday work

```text
/work Add invoice CSV export and enforce tenant access.
/bugfix Expired sessions return 500 instead of 401.
/qa Check the invoice export journey.
/orchestrate Build the API and UI with sequential role agents.
/learn
/benchmark bugfix
/foundry-update
```

Use `/learn status`, `/benchmark status`, `/project-status` or `/claude-bootstrap status` to inspect evidence without starting unrelated work. Claude recovers existing context, runs relevant internal helpers and asks only about material missing decisions. [Daily guide](everyday-work.md) · [All skills](skill-usage.md)

## Choose the installation path

| Path | Best use | Ownership and updates |
|---|---|---|
| CLI or source project-local installer | Add skills to any new/existing project without copying the full source repo | Managed update from remembered reviewed source through /foundry-update, or claude-foundry update |
| Copy a prompt | Work immediately without installing Foundry in the target | Copy a reviewed [standalone prompt](prompt-library.md) |
| Clean application export | Start with application state, handbook and selected assets | Application-owned Git changes; no fabricated managed ownership |
| Full source clone | Explore or develop Foundry | Normal reviewed source Git workflow |

Setup preserves existing source, conventions and unrelated Claude configuration. Unowned path collisions abort. No stack/profile, external service, account, global setting, credential or hook is selected by default. Python is the internal runtime invoked by the wrapper/skills; the daily interface is slash commands.

For shared installations, commit reviewed local skills/agents/framework assets through the application's normal workflow. Keep the ownership manifest ignored because it can contain original file bytes and a local source path. Teammates can use committed slash skills without rerunning setup; a clone without the manifest must not invent ownership for updates.

## Customize skills locally

Ask `/learn` to prepare a correction grounded in actual project evidence, or ask Claude to add a uniquely named application skill using the existing authoring conventions. Custom unowned skills are preserved by managed updates/removal. Foundry's own source validator checks its canonical inventory, not arbitrary team-added skills.

Choose ownership deliberately:

- Reusable team changes belong in a reviewed Foundry source/fork change, then consuming-project update PRs.
- Application-local changes stay in that project. Managed-file edits block replacement so learning is preserved.
- Evidence-based improvement uses `/learn` and `/benchmark`, with actual matched results, review and explicit retention/promotion decisions. A structural score is not behavioral evidence.

[Learning and benchmarking](project-learning.md) · [Skill authoring](best-practices/skills.md)

## Update and recover through Claude

Use `/foundry-update` to inspect the remembered source and ownership, preview a reviewed update and apply it within the update request. Profile/hook selections and unrelated files are preserved. A moved or legacy source hint may need one source choice; an ownership conflict needs reviewable reconciliation rather than force overwrite.

Status-only mode writes nothing. Source-template/clean-export distributions use reviewed source/Git reconciliation instead of the managed updater. No command silently resets a source branch or performs a Git commit/push/deployment. Verify new skills in a fresh trusted session when necessary.

For removal or unusual recovery, ask `/claude-bootstrap rollback` with the actual scope. It selects the correct setup/managed/candidate ownership workflow and preserves custom edits. [Ownership and recovery limits](installation.md)

## Maintainer implementation reference

CLI tools remain available for source maintenance, automation and troubleshooting; they are not required daily user steps. [Helper reference](reference/helpers.md) · [Learning helper schemas](reference/learning-cli.md) · [Contributing](../CONTRIBUTING.md)

The standalone prompt source is `.claude/framework/prompts.json`. Maintain/regenerate owned prompt and handbook outputs through the source tooling and verify freshness after changes. No prompt or slash workflow can guarantee productivity, correct routing or savings without real project evidence.
