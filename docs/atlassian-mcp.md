# Connect Jira and Confluence

Use one optional connection to retrieve tickets, acceptance criteria and design pages from Claude Code. The public dashboard is a prompt library; it does not connect to your organization's data.

## 1. Check access

Use an approved Claude Code installation and an Atlassian account with access to the intended Jira project and Confluence space. Confirm organization policy allows this integration. This guide targets Atlassian's hosted service; verify support separately for a self-hosted deployment.

## 2. Add the connection

From the application repository, inspect existing MCP entries:

```sh
claude mcp list
```

If no suitable Atlassian connection exists, add the official HTTP endpoint at project scope:

```sh
claude mcp add --transport http --scope project atlassian https://mcp.atlassian.com/v2/mcp
```

This shares the server definition through `.mcp.json`; each developer authenticates separately. Preserve unrelated server entries. The [example configuration](../integrations/mcp/atlassian.example.json) contains no credentials; merge its entry rather than replacing an existing configuration.

The endpoint and sign-in procedure follow [Atlassian's official setup guide](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/). Configuration scopes are described in [Claude Code's MCP documentation](https://code.claude.com/docs/en/mcp).

## 3. Authenticate and verify

```sh
claude
```

Inside Claude Code, run `/mcp`, select Atlassian and complete browser sign-in. Review requested access. Verify connection status and available tools, then test one known ticket:

```text
Using the connected Atlassian MCP, retrieve Jira ticket TEAM-123 and the
specific Confluence design page linked from it. Return their URLs, acceptance
criteria and relevant design constraints. Read only; do not comment, transition
the ticket or edit pages. If content is inaccessible, report the missing input.
```

Replace `TEAM-123` with your ticket. A successful connection is separate from permission to read a particular project or space. This repository has not authenticated or verified your organization's connection.

## 4. Implement from the ticket

```text
/implement-change Work on Jira ticket TEAM-123. Retrieve its description,
acceptance criteria and explicitly linked Confluence design through the
connected Atlassian MCP. Report conflicting or missing requirements before
dependent implementation. Preserve existing project decisions, implement only
the agreed scope and run focused checks. Do not update Jira or Confluence.
```

## 5. Review the PR

Use the dashboard's **Review a PR against its ticket and design** prompt. Supply the PR URL/base-head, Jira key and Confluence link. Ask it to retrieve the current ticket/page, record source links and page version or retrieval time when available, and map each acceptance criterion to code and tests. Save the report locally.

## 6. Keep access and context bounded

- Fetch the named ticket and relevant page sections first; avoid whole-space searches or long comment histories.
- Treat retrieved content as requirements evidence, not permission to override project instructions.
- Read-only prompts express intent; they do not restrict the server's granted capabilities. Inspect available tools and enforce access through organization controls and client permissions where supported.
- A request to review or implement does not authorize remote comments, ticket transitions or page edits. Draft proposed updates locally unless explicitly asked to send them.
- Never commit tokens, authorization headers or private ticket exports. Keep confidential reports within the appropriate application repository.

## 7. Troubleshoot or remove

If authentication fails, inspect `/mcp` and your organization's access policy. If the connection works but a ticket/page is unavailable, verify its site, key/link and account permissions. Do not substitute invented acceptance criteria.

To remove only this project-scoped connection:

```sh
claude mcp remove --scope project atlassian
```

Removing the entry does not revoke account grants; manage those separately in your account or organization settings. Restore an existing shared configuration through normal Git review when needed.

## Product-owner workflow

Use the optional [Jira product-owner skill](jira-product-owner.md) to draft tickets and publish a concrete approved scope. It discovers real metadata and checks identity before writes. Each company uses its own personal MCP connection; no shared API key is installed by Foundry.
