# Agentic Engineering Handbook

An optional, self-contained learning resource for planning and delivering software with bounded agent contexts, explicit ownership, requirements discovery, test-first feedback and source-bound evidence.

This folder is documentation and inactive templates. It is not a second Foundry runtime. Foundry remains authoritative for `/work`, `/orchestrate`, `/verify`, `/session-handover`, `/learn` and `/benchmark`.

## Quick start

1. Read [getting started](guides/getting-started.md).
2. Choose a lightweight or staged workflow in [when to use what](guides/when-to-use-what.md).
3. Copy one prompt from [the prompt library](prompts/README.md).
4. Record decisions, commands, exit codes and limitations in the handoff.
5. Keep templates inactive until a target project explicitly adopts them.

## Learning path

`context → requirements → architecture → implementation → RED/GREEN/REFACTOR → independent review → verification → handover`

```mermaid
flowchart LR
  A[Outcome] --> B[Discover requirements]
  B --> C[Plan architecture]
  C --> D[Implement]
  D --> E[Test and review]
  E --> F[Verify evidence]
  F --> G[Human delivery approval]
  G --> H[Handover or resume]
```

## Navigation

| Need | Start here |
|---|---|
| Roles, context and ownership | [architecture](architecture/overview.md) |
| Copyable prompts | [prompts](prompts/README.md) |
| Optional GSD | [GSD adapter](integrations/gsd/README.md) |
| Optional Superpowers | [Superpowers adapter](integrations/superpowers/README.md) |
| End-to-end recipes | [workflows](workflows/agentic-development.md) |
| Small and complex examples | [examples](examples/simple-feature.md) |
| Inactive project files | [templates](templates/CLAUDE.md) |

## Decision guide

Use direct `/work` for a small, well-understood change. Use `/design-interview` or the requirements prompt when business gaps could invalidate implementation. Use `/orchestrate` for genuinely separable sequential roles. Use a fresh handoff when context becomes noisy. Add GSD or Superpowers only when one selected capability is missing; do not run two complete pipelines.

## Evidence status

Foundry-specific behavior is based on the checked-in repository and its reports. Claude Code behavior and third-party integrations are linked to upstream sources and labeled as documentation claims. No plugin was installed or activated during authoring. Commands marked “untested” must not be reported as executed.

