# MCP opt-in catalog
Default tier: no .mcp.json installed, no server processes or network. Standard proposal: choose Context7 for specific documentation or Serena for a demonstrated large-repo need, one at a time. Extended proposal: GitHub, Playwright, explicitly scoped read-only database/platform/API tools. These tiers are approval plans, not active configurations.

Sources/revisions/license evidence are in reports/evidence/upstream-lock.json and docs/research/competitive-analysis.md. Template mcp.disabled.json is a native empty project-server map and is not installed. Each proposed connection must record canonical URL, exact version, purpose, transport, executable/endpoint, env-variable names (no values), auth scope, tool inventory, filesystem/database/network boundaries, startup/context overhead and test/disable/rollback. Do not invent executable arguments for uninspected servers.

Context7: docs/network, credentials if required only after approval. Serena: repository/language-server access; restrict root and writes. GitHub: minimal token scopes and tool subset; remote writes need user direction. Playwright: isolated browser profile; inspect external navigation/data. Filesystem: prefer native tools. Database: select actual driver/server and read-only identity; no generic server enabled. Platform/API docs: select authoritative source and approved endpoint before configuration.

Setup: inspect pinned install/lifecycle source and license, prepare exact project-local config diff, get installation/auth approval, test isolated handshake, inventory actual tools, negative authorization/timeouts and disable behavior. Remove only the reviewed server entry to disable; restore captured original bytes for rollback. Never auto-run npx/uvx/latest. Doctor only detects nonempty project MCP config and reports live connection verification required. No credentials inspected here.

## Jira and Confluence

The optional [Atlassian setup guide](../../docs/atlassian-mcp.md) uses the official hosted HTTP endpoint for Jira and Confluence. A credential-free [example server definition](atlassian.example.json) is provided; it is not loaded or installed by default. Configure it in the application repository and authenticate each developer separately.
