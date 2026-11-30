# Java / Spring
Detection: inspect pom.xml, build.gradle*, gradlew; record exact versions before applying this profile.
Structure and conventions: Use existing module boundaries; transaction boundaries belong to services.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: repository Maven/Gradle wrapper build and test tasks. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test validation, access controls and transaction rollback. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid proxy self-invocation assumptions and broad exception swallowing.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
