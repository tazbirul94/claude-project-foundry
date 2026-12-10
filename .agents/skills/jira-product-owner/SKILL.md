---
name: jira-product-owner
description: "Refines, drafts and publishes Jira epics, stories, bugs, tasks and subtasks with explicit English/German choice and verified hierarchy through a personal MCP connection."
---
# Jira product owner

Use $jira-product-owner with draft/create/update, the desired outcome or issue key and English/German when known. Follow the [shared workflow](../../../.claude/framework/portable-workflows/jira-product-owner.md) and relevant [ticket guidance](../../../.claude/skills/jira-product-owner/references/ticket-content.md).

Check personal authentication first; ask for secure client credential setup if missing, never for a raw API token in conversation. Provider token expiry applies. Ask language, project, issue type and parent before preparing a professional draft. Use actual available MCP schemas, preview and confirm concrete write scope, create parents before children and verify read-back. Draft-only requests never write Jira. No invented API fields, duplicate retries or automatic Claude skill/agent/hook mappings. The local jira_tickets.py helper is portable and performs no network or credential operations.
