# Jira product owner

A reusable workflow for any company’s Jira project. No Jira account, API key, project or live backlog is bundled. Claude Code uses `/jira-product-owner`; Codex uses `$jira-product-owner`. This Codex entry point supports this skill specifically; it does not imply every Foundry skill has Codex wiring.

## Start a request

Invoke the skill and describe an outcome, for example:

```text
/jira-product-owner draft a story for invoice export under our billing epic. Use German.
```

The skill checks personal connection/identity first, asks English or German, then asks what type and parent you need: epic, story, bug, task or subtask. It discovers your actual site/project, hierarchy and required fields rather than guessing IDs. Draft-only work can continue without an active Jira connection, with remote validation explicitly pending.

Say “always English” or “always German” to remember that language for the current OS user across projects. A plain language answer applies to the current batch. A one-time override preserves the remembered default. Ask to forget the preference to reset it. Shared OS accounts share this preference; use separate OS profiles for separate people.

## Secure personal connection

Use your company's approved Jira MCP connection. Foundry installs no credentials or hooks. Prefer an existing valid authenticated connection and verify its identity before accessing company information. If a key is required, enter it only in the MCP client's secure personal configuration or OS credential store, never in chat, a Git file, shell arguments or logs. Do not copy secrets into draft examples.

The official Atlassian remote endpoint is `https://mcp.atlassian.com/v2/mcp`. OAuth setup, if allowed by your company:

```sh
claude mcp add --transport http atlassian https://mcp.atlassian.com/v2/mcp
# Then use /mcp inside Claude Code to authenticate.
codex mcp add atlassian --url https://mcp.atlassian.com/v2/mcp
codex mcp login atlassian
```

Use the client's personal scope, not a shared repository configuration, for secrets. These commands define an endpoint; they do not prove access or create tickets. Self-hosted or other connectors must be checked against their actual documentation and capabilities.

API-token authentication requires company permission. Personal email/token uses Basic authentication; service-account keys use a different Bearer flow. Base64 is not encryption. A skill cannot make a token permanent: Atlassian personal tokens expire in 1–365 days and can be revoked sooner. Reuse valid authentication until expiry or revocation; reauthenticate securely when necessary.

Sources: [Atlassian MCP setup](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/), [API-token authentication](https://support.atlassian.com/atlassian-ai-gateway/docs/configure-authentication-via-api-token/), [token lifetime](https://support.atlassian.com/atlassian-account/docs/manage-api-tokens-for-your-atlassian-account/), [supported tools](https://support.atlassian.com/atlassian-ai-gateway/docs/supported-tools/).

## Professional ticket content

All tickets include context, intended outcome, scope, measurable acceptance criteria, verification, dependencies, risks and unresolved decisions. Epics include business value and success measures; stories express user/need/benefit; bugs include reproduction, environment, expected/actual behavior and severity; tasks and subtasks define deliverables. Missing decisions stay visible rather than being invented. See [content guidance](../.claude/skills/jira-product-owner/references/ticket-content.md).

Before publication, inspect the target, full content, field mappings and hierarchy. The skill publishes only the concrete authorized scope, creates parents first and reads back actual Jira keys/relationships. After an ambiguous timeout it searches before retrying. Partial successes are retained and reported; no blind retries or rollback deletions.

## Local verification and preferences

These maintainer commands do not connect to Jira, translate prose or prove remote creatability:

```sh
python3 .claude/framework/jira_tickets.py check --input .claude/framework/templates/jira-draft.example.json
python3 .claude/framework/jira_tickets.py render --input .claude/framework/templates/jira-draft.example.json
python3 .claude/framework/jira_tickets.py preferences
# Only after an explicit always choice:
python3 .claude/framework/jira_tickets.py preferences --remember en
python3 .claude/framework/jira_tickets.py preferences --forget
```

The [example](../.claude/framework/templates/jira-draft.example.json) is fictional. Local validation supports conventional epic → standard issue → subtask hierarchy, not every custom Jira hierarchy. Real MCP metadata remains authoritative. English/German rendering localizes headings and story framing; the agent must author ticket prose in the selected language.

Only schema version and language are saved in the OS user's application configuration directory, outside Git, atomically with restrictive file permissions. No token, account, project or ticket content is stored there. Read-only preference checks create no files. Drafts are not automatically exported; choose a private location if saving company content.

See the [skill contract](reference/skills/jira-product-owner.md) and [validation report](../reports/JIRA-PRODUCT-OWNER-VALIDATION.md).

## Ticket-driven Git delivery

Use the [Git delivery skills](git-delivery.md) to agree a team policy and plan/create an isolated branch from assigned-ticket metadata. The current Jira skill remains focused on tickets; it does not push code or change release policy. See the [delivery backlog and status](framework/FUTURE-WORK.md) for scope and remaining live qualification.
