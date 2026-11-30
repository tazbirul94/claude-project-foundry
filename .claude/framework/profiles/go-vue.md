# Go / Echo and Vue
Detection: inspect go.mod, go.sum, package.json, vite.config.*; record exact versions before applying this profile.
Structure and conventions: Use existing Echo version and middleware signatures. Small interfaces at consumers, context cancellation, explicit error mapping. Vue composables own shared logic; components remain focused.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: go test ./...; go vet ./...; use package.json scripts for Vue. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test handler validation/auth, cancellation, repository errors and UI loading/error states. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid global mutable services, ignored errors and implicit transaction ownership.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
