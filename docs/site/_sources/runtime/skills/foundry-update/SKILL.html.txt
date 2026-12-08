---
name: foundry-update
description: "Inspects and applies a reviewed project-local Foundry toolkit update while preserving ownership and customizations. Use when the user requests toolkit updates, not application dependencies or learned-skill promotion."
argument-hint: "[status | update scope] [reviewed source]"
disable-model-invocation: false
---
# foundry-update

## When to use
Inspects and applies a reviewed project-local Foundry toolkit update while preserving ownership and customizations. Use when the user requests toolkit updates, not application dependencies or learned-skill promotion.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| update scope | Optional | Inspect distribution and source metadata, preview an available reviewed local update, then apply within the update request authorization. |
| reviewed source | Required before updater execution | Use the ignored installer source hint when valid; ask once only if the checkout cannot be recovered safely. |

**No arguments:** Inspect the installation and remembered source, preview a reviewed update and apply when ownership and existing authorization permit; report conflicts without overwriting.

## Workflow
Use [the detailed procedure](references/workflow.md); run internal helpers yourself rather than ask the user to type them.

1. Inspect minimal source/distribution metadata internally; status-only requests write nothing.
2. Validate the trusted source and current ownership, review changed runtime code/settings, then preview and apply the existing updater.
3. Preserve local edits and selections, run relevant checks and explain actual results and new-session availability.

## Output
Updated project-local toolkit or concrete ownership/source blockers, checked paths/results and next action, without asking the user to invoke Python helpers.

## Examples
**Minimal:**
```text
/foundry-update
```
**With context:**
```text
/foundry-update Use the reviewed local Foundry checkout and preserve my custom skills.
```

## Boundaries
No forced overwrite, fabricated ownership, global changes, package installation, implicit source-branch reset, commit, push or deployment. An unavailable source is a material missing input, not permission to guess or execute downloaded code.

## References
[Detailed procedure](references/workflow.md) · [Runtime policy](../../framework/policy.md).
