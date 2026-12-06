# Claude Project Foundry

Start backend development with a runnable example or create your own application workspace with Claude Code.

## Run the dashboard locally

Requires Python 3.10+. From the cloned repository directory:

```sh
python3 scripts/serve_docs.py --port 8000
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) for the dashboard. The engineering handbook is available at [http://127.0.0.1:8000/docs/index.html](http://127.0.0.1:8000/docs/index.html).

Keep the terminal running. Press **Ctrl+C** to stop. If port 8000 is already in use, run `python3 scripts/serve_docs.py --port 8001` and open `http://127.0.0.1:8001/`. Use separate ports when running the backend example and dashboard together.

## Deploy to Cloudflare Pages

The hosted dashboard is at [claude-project-foundry.pages.dev](https://claude-project-foundry.pages.dev/).

To rebuild and deploy from the repository root (requires Python, Node.js and access to the Cloudflare project):

```sh
python3 scripts/build_cloudflare.py
npx --yes wrangler@4.171.0 pages deploy .cloudflare-dist --project-name claude-project-foundry --branch main
```

If needed, authenticate first with `npx --yes wrangler@4.171.0 login`. The build packages only generated dashboard and handbook assets into ignored `.cloudflare-dist/`, including the root redirect and a proper 404 page. Deployment publishes the static guides; it does not deploy the example backend. Updates are manual with the commands above.

## Run your first backend

Requires Python 3.10+ with SQLite support. No packages, accounts or AI assistant are needed.

```sh
cd examples/backend-starter
python3 app.py
```

In another terminal, create a task and read it back:

```sh
curl -i -X POST http://127.0.0.1:8000/tasks \
  -H 'Content-Type: application/json' \
  -d '{"title":"Learn backend development"}'
curl -i http://127.0.0.1:8000/tasks
```

Run tests from `examples/backend-starter`:

```sh
python3 -m unittest discover -s tests -v
```

This local learning API stores tasks in SQLite. [Example setup and API contract](examples/backend-starter/README.md) · [Backend learning guide](docs/backend-start.md)

## Start your own application

The template provides skills for requirements, design, implementation, testing and review. You choose the stack. Requires Claude Code and Python 3.10+.

From the repository root, preview and create a clean workspace:

```sh
mkdir ../my-application
python3 scripts/create_project.py --target ../my-application --name "My Application"
python3 scripts/create_project.py --target ../my-application --name "My Application" --apply
cd ../my-application
git init
claude
```

Then describe what you want to build:

```text
/project-kickoff Build a backend task API for our internal team.
First slice: users create and list only their own tasks.
Backend only. Ask about unresolved stack and data choices in small batches.
Implement the slice with startup instructions and API tests.
```

Generated workspaces contain engineering guidance, not a prebuilt application. Framework checks do not prove application correctness. [Workspace options](docs/automation-template.md) · [Existing repository setup](docs/installation.md)

## Find the right skill, hook or agent

Open the [engineering dashboard](docs/skill-dashboard/index.html) for searchable usage guides, scaffolding steps, review workflows and editable prompts you can copy into Claude Code.

## Adopt this with your team

Follow the [team adoption guide](docs/team-adoption.md) for setup, daily ticket delivery, PR review, session handover and a two-week pilot.

The [shared engineering process](docs/team-engineering-process.md) defines standards, ownership, merge gates and human review packets.

## Keep working

Before switching sessions or anticipated compaction, use `/session-handover` to save a checkpoint and fresh-session resume prompt.

Use `/implement-change` for a feature or fix, `/project-status` to resume, and `/iteration-review` for a substantial change. Keep application decisions in `docs/project/` and progress in `STATE.md` and `ROADMAP.md`.

[Handbook](docs/README.md) · [Skill reference](docs/skill-usage.md) · [Troubleshooting](docs/troubleshooting.md) · [Contributing and checks](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE.md)

Framework research, historical reports and optional tooling remain available for maintainers. They are separate from the backend quickstart and are excluded from clean application exports. See [export contents and ownership](docs/boilerplate.md).
