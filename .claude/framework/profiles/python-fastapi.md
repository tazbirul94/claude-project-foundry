# Python / FastAPI
Detection: inspect pyproject.toml, lockfiles; record exact versions before applying this profile.
Structure and conventions: Respect installed Python/Pydantic versions and sync/async boundaries.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: declared lint/typecheck/test tasks in project configuration. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test dependency overrides, authorization and request validation. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid blocking network I/O in async handlers.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
