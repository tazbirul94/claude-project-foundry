# Security and reporting

Review native settings, hooks and project commands before trusting a clone. Hook registration is executable project content, not a complete sandbox. Shared gates run only through explicit execution; no template configuration authorizes credential use, package installation, global/destructive operations or deployment by itself.

Do not include credentials, private transcripts or exploitable details in public issues. Use the repository's private vulnerability reporting channel if its maintainers have enabled it. If no private channel is available, ask maintainers for one without disclosing sensitive details. No private reporting service, email address, response SLA or support commitment is asserted here.

Include the affected revision, component, impact, minimal redacted reproduction and proposed mitigation. Preserve existing project work. See the security guide under docs/security.md for trust boundaries and qualification limits. A passing test or model review is not a security guarantee.
