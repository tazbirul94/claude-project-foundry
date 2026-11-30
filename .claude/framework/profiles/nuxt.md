# Nuxt
Detection: inspect package.json, nuxt.config.*; record exact versions before applying this profile.
Structure and conventions: Follow installed Nuxt version, SSR boundaries and server-route conventions.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: package.json build/test/typecheck scripts. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test hydration, server authorization and loading states. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid relying on client-only auth checks.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
