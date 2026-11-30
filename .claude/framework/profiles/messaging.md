# Messaging
Detection: inspect broker client manifests and deployment configuration; record exact versions before applying this profile.
Structure and conventions: Inspect RabbitMQ/Azure Service Bus/Kafka client versions. Define ordering, delivery, idempotency, retries, dead letters and outbox only when justified.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: existing broker integration and contract test commands. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test duplicates, poison messages, crash recovery and retry limits. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid assuming exactly-once end-to-end effects.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
