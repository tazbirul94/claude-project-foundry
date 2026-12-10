# /git-strategy

## Purpose

Inspects and records a repository Git branching and release-version policy. Use to establish or clarify branch bases, prefixes, merging and tag conventions without changing history or publishing releases.

## When to use

Establish the team Git policy.

## When not to use

Not an automatic release, merge, reassignment, protection editor or history-rewriting tool.

## Invocation

Claude Code: `/git-strategy`. Codex: `$git-strategy`.

/git-strategy

/git-strategy Keep our trunk-based workflow on main. Use feature, bugfix, hotfix and task prefixes; preview a policy and ask about release versioning.

Argument hint: `[inspect | policy] [existing policy or team choices]`.

## Inputs

| Input | Requirement | If omitted |
|---|---|---|
| repository | Required before inspection | Use the current Git root; ask for the target if it is not a Git repository. |
| branching and release policy | Required before saving | Recover repository conventions; ask unresolved strategy, base branches, prefixes, merge policy and version/tag choices. |
| scope | Optional | Inspect and preview only until the requested repository-local policy change is concrete. |

Inspect the repository and existing policy, then show verified conventions and ask only unresolved policy choices; do not install a guessed default.

## What it does

1. Inspect branches, tags, contribution/release configuration and any available protection evidence without fetching or exposing remote credentials.
2. Resolve explicit team choices and preview one repository-local policy; preserve existing conventions and refuse conflicting overwrites.
3. Apply only the agreed local policy, verify reruns preserve it and hand off its path plus unresolved or unverified remote settings.

## Outputs and ownership

Verified conventions, unresolved decisions and a policy preview or saved local policy, with checks and known limits. Existing files and worktrees remain user-owned.

## Questions and decisions

Ask consequential missing policy, assignment, hotfix urgency or target-base decisions. Key-only branch names avoid copying confidential summaries by default.

## Permissions and side effects

No invented branch protections, remote changes, automatic fetch, history rewriting, forced policy replacement, release/tag creation or credential storage. Branch classification and release version bumps are separate decisions. Planning is read-only. Policy saving and local checkout creation are separate from opt-in publication; no hooks are enabled.

## Validation and completion

Inspect the exact helper results, branch/HEAD, receipt and any performed read-back. Local fixture checks do not prove authenticated provider access. See the [delivery guide](../../git-delivery.md).

## Failure and recovery

Refuse conflicting policy or branch ownership, preserve dirty work and report missing authentication. Inspect remote state after ambiguous publication before retrying. Resume only after checking recorded identity, branch, path and base.

## Example

/git-strategy Keep our trunk-based workflow on main. Use feature, bugfix, hotfix and task prefixes; preview a policy and ask about release versioning.

## Related components

[Shared procedure](../../../.claude/framework/portable-workflows/git-strategy.md) · [Worktrees](worktree.md) · [Jira](jira-product-owner.md) · [Review](iteration-review.md) · [Handoff](session-handover.md)
