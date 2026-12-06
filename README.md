# Claude Project Foundry

A reusable local Claude Code toolkit for new and existing repositories: engineering skills, focused workflows, coding standards, validation and AI review reports for human reviewers.

Use it in three ways:

| What you want | Start here |
|---|---|
| Add skills and workflows to any repository | Local setup below |
| Use Claude without installing this toolkit | [Copy-and-paste prompts](docs/prompt-library.md) |
| Browse skills and copy prompts visually | [Local dashboard](#browse-the-local-dashboard) |

## Add Foundry to your repository

Requires Python 3.10+ and an existing Claude Code installation. Keep one Foundry source checkout outside your application repositories:

```sh
git clone https://github.com/tazbirul94/claude-project-foundry.git
cd claude-project-foundry
```

Preview setup for an existing repository, inspect the output, then apply:

```sh
python3 scripts/foundry.py setup --target /absolute/path/to/your-repo
python3 scripts/foundry.py setup --target /absolute/path/to/your-repo --apply
```

For a new repository, create an empty directory and use exactly the same setup:

```sh
mkdir ../my-application
python3 scripts/foundry.py setup --target ../my-application
python3 scripts/foundry.py setup --target ../my-application --apply
```

Setup adds project-local `.claude/skills/`, read-only review/planning agents, framework helpers and a marked block in `CLAUDE.md`. It preserves unrelated files and refuses conflicting owned paths. It does not install Claude, select a stack, change global settings, connect external services or run hooks by default. Add `--profiles python-fastapi` or another available profile when useful; add `--hooks` only after reviewing the optional local hook code.

From the application checkout, start Claude:

```sh
claude
```

For an existing repository:

```text
/codebase-onboarding Understand this repository's architecture, conventions,
tests and real check commands. Preserve existing decisions and report gaps.
```

For a new repository:

```text
/project-kickoff Build <your product>.
First slice: <observable outcome>.
Constraints: <stack, users, security and deployment requirements>.
Ask unresolved material questions, then implement and verify the first slice.
```

Commit the reviewed project setup through your normal workflow. Initialize Git if this is a new application; source-bound review helpers need a Git repository. The ignored ownership manifest stays local. Another developer can use the committed skills without running setup again; a managed update requires that installation's local manifest. [Detailed ownership and installation](docs/installation.md)

## Use prompts without installation

Open the [prompt library](docs/prompt-library.md), replace the marked fields and paste a prompt into Claude while working in your repository. Prompts are self-contained; they do not depend on slash skills, Python, the dashboard or a Foundry installation in the target repository.

From a Foundry checkout you can also print them locally:

```sh
python3 scripts/foundry.py prompt list
python3 scripts/foundry.py prompt implement
python3 scripts/foundry.py prompt review
```

Available: `onboard`, `kickoff`, `implement`, `review`, `test`, `improve-skill`, `handover`.

## Work, review and resume locally

| Task | Installed skill |
|---|---|
| Implement a feature, fix or refactor | `/implement-change <objective and acceptance criteria>` |
| Choose architecture and record tradeoffs | `/architecture-design <requirements>` |
| Add focused behavior tests | `/unit-testing <scope>` or `/integration-testing <boundary>` |
| Review requirements, quality and security | `/iteration-review <scope, criteria and base/head>` |
| Check progress | `/project-status` |
| Prepare a fresh session | `/session-handover` |

Configure actual application checks before claiming validation. The [shared engineering process](docs/team-engineering-process.md) supplies SOLID/architecture/security standards and human review expectations. Export a human-readable report after fresh review/check evidence:

```sh
python3 .claude/framework/review.py report --id ticket-123
```

A packet is an evidence summary, not merge approval. See [the complete review sequence](docs/team-engineering-process.md#generate-the-human-review-packet).

## Update, customize or remove

Review a newer Foundry source revision in your separate checkout, then preview and apply it from there:

```sh
python3 scripts/foundry.py update --target /absolute/path/to/your-repo
python3 scripts/foundry.py update --target /absolute/path/to/your-repo --apply
python3 scripts/foundry.py doctor --target /absolute/path/to/your-repo
```

Updates preserve profile/hook selections when flags are omitted. Managed local edits block replacement so customizations are not lost. Add your own uniquely named project skills under `.claude/skills/`; unowned files are preserved. For changes to shipped skills, use a reviewed source fork or explicitly reconcile local edits before updating. See [local customization and skill improvement](docs/portable-toolkit.md#customize-skills-locally).

Removal uses the same preview-first flow:

```sh
python3 scripts/foundry.py remove --target /absolute/path/to/your-repo
python3 scripts/foundry.py remove --target /absolute/path/to/your-repo --apply
```

Removal refuses changed managed files and retains unrelated project work. Full template clones and clean application exports have a separate, application-owned lifecycle; they are not automatically managed installations.

## Browse the local dashboard

```sh
python3 scripts/serve_docs.py --port 8000
```

Open [localhost:8000](http://127.0.0.1:8000/) for searchable skills, guides and copyable prompts. The dashboard is optional; setup, skills and prompt files work locally without hosting.

[Portable toolkit guide](docs/portable-toolkit.md) · [All skills](docs/skill-usage.md) · [Team adoption](docs/team-adoption.md) · [Clean application export](docs/boilerplate.md) · [Runnable backend example](examples/backend-starter/README.md) · [Handbook](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE.md)

The toolkit includes guidance and deterministic helpers, not a prebuilt production application. Test quality, native Claude behavior and token/cost improvement must be checked in your project; no universal productivity or savings guarantee is claimed.
