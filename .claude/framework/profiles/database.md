# Data systems
Detection: inspect schema, migration directories, database driver manifests; record exact versions before applying this profile.
Structure and conventions: Choose PostgreSQL/SQL Server/MySQL/Redis/MongoDB based on existing requirements. Specify constraints, indexes, consistency and backup ownership.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: project migration dry-run, integration and backup-restore commands. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test upgrade and rollback on isolated representative data; inspect locks and query plans. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid destructive one-step migrations or unverified backup claims.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
