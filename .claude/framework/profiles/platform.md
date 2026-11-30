# Platform / Observability
Detection: inspect Dockerfile, Helm, Terraform, CI, deployment manifests; record exact versions before applying this profile.
Structure and conventions: Use existing Docker/Kubernetes/Helm/Terraform/Argo CD patterns. Pin images, least privilege, resource limits and structured telemetry without secrets.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: repository format/validate/plan and policy check commands; never auto-apply. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test rollout/rollback, readiness, telemetry and secret references. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid mutable tags, privileged containers and automatic infrastructure apply.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
