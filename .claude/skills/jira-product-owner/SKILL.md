---
name: jira-product-owner
description: "Drafts and maintains professional Jira epics, stories, bugs, tasks and subtasks through the user's MCP connection. Use to refine requirements, choose English/German, validate hierarchy and publish approved ticket details."
argument-hint: "[draft | create | update] [ticket goal or key] [English or German]"
disable-model-invocation: false
---
# jira-product-owner

## When to use
Drafts and maintains professional Jira epics, stories, bugs, tasks and subtasks through the user's MCP connection. Use to refine requirements, choose English/German, validate hierarchy and publish approved ticket details.

## Inputs
Invocation text: $ARGUMENTS

| Input | Requirement | If omitted |
|---|---|---|
| personal connection | Required before Jira access | Check existing authenticated identity; otherwise ask for secure personal credential setup, never a token pasted into chat. |
| language | Required before drafting | Read the user preference; otherwise ask English or German. Remember only an explicit always choice. |
| project, type and parent | Required before publication | Discover permitted Jira metadata and ask epic/story/bug/task/subtask and existing/new/no parent as appropriate. |
| outcome and acceptance | Required before a ready draft | Recover actual requirements; ask only missing material product questions and label unresolved decisions. |

**No arguments:** Start the personal-connection check, then ask English/German and what ticket or hierarchy the user wants; do not create an invented backlog.

## Workflow
Follow the [product-owner procedure](../../framework/portable-workflows/jira-product-owner.md) directly; use [ticket content guidance](references/ticket-content.md) for the selected type.

1. Establish the user's secure connection/identity, explicit language and actual target metadata.
2. Refine the outcome and type-specific details; draft a minimal useful hierarchy with measurable acceptance and verification.
3. Preview/validate details, obtain concrete publication scope, write via available MCP and read back links/relationships. Report partial failures without duplicate retries.

## Output
Professional EN/DE drafts or actual verified Jira keys/links, parent relationships, acceptance coverage, unresolved decisions and publication status.

## Examples
**Minimal:**
```text
/jira-product-owner
```
**With context:**
```text
/jira-product-owner draft a story under the existing billing epic. Ask for the missing project and use German; include measurable acceptance criteria and failure cases.
```

## Boundaries
No raw API keys in chat, files, shell argv or logs; use user-specific client/OS credential storage. Reuse an existing valid connection without repeatedly asking for secrets. Provider expiry/revocation rules apply; never promise a permanent token. No guessed Jira fields/IDs, unapproved writes, duplicate creation after ambiguous errors, unrelated status/permission changes or automatic ticket proliferation.

## References
[Detailed procedure](references/workflow.md) · [Common procedure](../../framework/portable-workflows/jira-product-owner.md) · [Content guidance](references/ticket-content.md).
