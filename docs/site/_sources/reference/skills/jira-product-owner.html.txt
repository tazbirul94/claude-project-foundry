# Jira product owner

## Purpose

Refine professional Jira tickets for any company using its own personal MCP connection.

## When to use

Draft or maintain epics, stories, bugs, tasks and subtasks with measurable acceptance criteria.

## When not to use

Do not invent a backlog, request secrets in chat or assume company-specific Jira fields.

## Invocation

Claude Code: `/jira-product-owner`. Codex: `$jira-product-owner`.

/jira-product-owner

/jira-product-owner draft a story under the existing billing epic. Ask for the missing project and use German; include measurable acceptance criteria and failure cases.

## Inputs

| Input | Requirement | If omitted |
|---|---|---|
| personal connection | Required before Jira access | Check existing authenticated identity; otherwise ask for secure personal credential setup, never a token pasted into chat. |
| language | Required before drafting | Read the user preference; otherwise ask English or German. Remember only an explicit always choice. |
| project, type and parent | Required before publication | Discover permitted Jira metadata and ask epic/story/bug/task/subtask and existing/new/no parent as appropriate. |
| outcome and acceptance | Required before a ready draft | Recover actual requirements; ask only missing material product questions and label unresolved decisions. |

Start the personal-connection check, then ask English/German and what ticket or hierarchy the user wants; do not create an invented backlog.

## What it does

Follow the [shared procedure](../../../.claude/framework/portable-workflows/jira-product-owner.md): authenticate securely, establish language and real metadata, refine requirements, preview content, then publish the authorized scope and read back results.

## Outputs and ownership

Drafts belong to the requesting user. Only confirmed MCP results are reported as created tickets; no automatic exports of company data.

## Questions and decisions

Ask English or German unless a user preference exists. Remember only explicit “always English” or “always German”; a one-time override preserves the preference. Ask issue type, parent and missing material requirements.

## Permissions and side effects

Drafting has no Jira write. Publication requires a concrete authorized target and payload. Credentials stay in the personal MCP client or OS store; token lifetime follows Atlassian policy. Explicit language preferences alone are stored per OS user. No hooks are enabled.

## Validation and completion

Local helper validates content and conventional hierarchy; remote metadata, identity, permissions and read-back remain required. See the [usage guide](../../jira-product-owner.md).

## Failure and recovery

On missing auth, give secure connection instructions. On ambiguous write failure, search/read before retrying. Keep successful keys and report partial results; never blindly recreate or delete.

## Example

/jira-product-owner draft a story under the existing billing epic. Ask for the missing project and use German; include measurable acceptance criteria and failure cases.

## Related components

[Atlassian MCP](../../atlassian-mcp.md), [ticket guidance](../../../.claude/skills/jira-product-owner/references/ticket-content.md), [draft fixture](../../../.claude/framework/templates/jira-draft.example.json).
