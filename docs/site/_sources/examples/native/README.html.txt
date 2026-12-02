# Inactive native configuration examples
[Handbook](../../README.md) · [Configuration contract](../../reference/configuration.md)

None of these files is in a native activation path. The documentation checker reads them but never copies/registers them. Normal clone use requires no settings/rules/MCP files. Inspect actual existing files and inherited policy before enabling a concrete feature; never overwrite existing settings with an example.

| Example | Intended destination after deliberate review | Notes |
|---|---|---|
| [Personal notes](CLAUDE.local.md.example) | Project-root CLAUDE.local.md | Already ignored by template; no credentials; adds context rather than replacing shared memory. |
| [Empty settings](settings.empty.json) | .claude/settings.json | Empty native settings object: no grants, model override or hooks. |
| [Optional path guard](settings.path-guard.json) | Merge the exact hook entry into .claude/settings.json | Source must exist; Read/Edit/Write coverage only; actual dispatch unverified. |
| [Scoped API rule](api-rules.example.md) | .claude/rules/api.md | Adapt the glob to actual files; preserve chosen validation policy. |
| [Empty MCP map](../../../integrations/mcp/mcp.disabled.json) | .mcp.json only when deliberately configured | Empty means no server; real connections need source/auth/scope validation and approval. |

The path-guard example uses the same native entry as the optional installer. It executes local code only when deliberately registered and its event matches. A script folder by itself is inert. It is not a shell firewall or comprehensive secret protection.

No duplicate commands example is shipped: the eight existing capabilities are skills. For a repository with legacy commands, preserve/inspect them and avoid a second owner for the same task. Local commands do not acquire a project-name namespace merely from their folder.
