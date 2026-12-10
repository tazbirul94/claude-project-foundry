---
name: git-strategy
description: "Inspects and records a repository Git branching and release-version policy. Use to establish or clarify branch bases, prefixes, merging and tag conventions without changing history or publishing releases."
argument-hint: "[inspect | policy] [existing policy or team choices]"
disable-model-invocation: false
---
# git-strategy

## When to use
Inspects and records a repository Git branching and release-version policy. Use to establish or clarify branch bases, prefixes, merging and tag conventions without changing history or publishing releases.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| repository | Required before inspection | Use the current Git root; ask for the target if it is not a Git repository. |
| branching and release policy | Required before saving | Recover repository conventions; ask unresolved strategy, base branches, prefixes, merge policy and version/tag choices. |
| scope | Optional | Inspect and preview only until the requested repository-local policy change is concrete. |

**No arguments:** Inspect the repository and existing policy, then show verified conventions and ask only unresolved policy choices; do not install a guessed default.

## Workflow
Follow the [shared procedure](../../framework/portable-workflows/git-strategy.md); these are its checkpoints.

1. Inspect branches, tags, contribution/release configuration and any available protection evidence without fetching or exposing remote credentials.
2. Resolve explicit team choices and preview one repository-local policy; preserve existing conventions and refuse conflicting overwrites.
3. Apply only the agreed local policy, verify reruns preserve it and hand off its path plus unresolved or unverified remote settings.

## Output
Verified conventions, unresolved decisions and a policy preview or saved local policy, with checks and known limits.

## Examples
**Minimal:**
```text
/git-strategy
```
**With context:**
```text
/git-strategy Keep our trunk-based workflow on main. Use feature, bugfix, hotfix and task prefixes; preview a policy and ask about release versioning.
```

## Boundaries
No invented branch protections, remote changes, automatic fetch, history rewriting, forced policy replacement, release/tag creation or credential storage. Branch classification and release version bumps are separate decisions.

## References
[Detailed procedure](references/workflow.md) · [Shared procedure](../../framework/portable-workflows/git-strategy.md).
