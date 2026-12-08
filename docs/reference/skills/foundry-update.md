# /foundry-update

## Purpose
A project-local toolkit updater coordinated through one slash command.

## When to use
foundry-update requests after project-local installation; a short natural-language goal supplies any new scope.

## When not to use
Do not substitute this command for unrelated application work, unapproved external execution or automatic publication. Status requests stay read-only.

## Invocation
```text
/foundry-update
/foundry-update Use the reviewed local Foundry checkout and preserve my custom skills.
```

Native argument hint: `[status | update scope] [reviewed source]`.

## Inputs
| Input | Requirement | If omitted |
|---|---|---|
| update scope | Optional | Inspect distribution and source metadata, preview an available reviewed local update, then apply within the update request authorization. |
| reviewed source | Required before updater execution | Use the ignored installer source hint when valid; ask once only if the checkout cannot be recovered safely. |

**No arguments:** Inspect the installation and remembered source, preview a reviewed update and apply when ownership and existing authorization permit; report conflicts without overwriting.

## What it does
Reads minimal source metadata, validates the trusted checkout/distribution, previews/applies the existing updater and preserves local changes. Missing/legacy source is a material input, not a reason to fabricate ownership.

## Outputs and ownership
An applied reviewed toolkit update or concrete ownership/source conflicts, actual checks and fresh-session guidance.

## Questions and decisions
Recover existing context before asking. Clarify only consequential missing source, scope, provenance, execution/budget or actual review/authorization; never fabricate the answer.

## Permissions and side effects
Uses actual current tools and existing authorization. No added permission grants or background job. Helper execution belongs to Claude, not manual user steps. Preserve managed ownership and private artifacts.

## Validation and completion
Report actual source/evidence/check outcomes. Static metadata or a generated template does not prove live behavior or measured improvement.

## Failure and recovery
Keep the baseline and concrete gaps when prerequisites fail. Read-only status stays useful without mutating state. Do not silently force updates, simulate executions or invent reviewers.

## Example
The invocation examples are proposed usage, not captured live-model executions.

## Related components
[Daily slash workflow](../../everyday-work.md) · [Project learning](../../project-learning.md) · [Native source](../../../.claude/skills/foundry-update/SKILL.md)
