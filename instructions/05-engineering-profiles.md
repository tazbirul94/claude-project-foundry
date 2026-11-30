# Engineering profiles and quality standards
Prioritize .NET/ASP.NET Core/EF Core + Angular and Go/Echo + Vue. Extend selectively to React/Next.js, Nuxt, Java/Spring, Node/TypeScript and Python/FastAPI. Detect the actual stack and versions before loading profiles.

Architecture: requirements, ADRs, system design, clean/hexagonal architecture, DDD, modular monolith, microservices, EDA, CQRS and design patterns. Choose patterns based on trade-offs, not fashion.
Backend: REST/OpenAPI, GraphQL, auth, async, transactions, idempotency, messaging, caching, resilience, error handling and performance.
Frontend: component boundaries, state, responsive design, accessibility, design systems, API integration, error/loading states and performance.
Data: PostgreSQL, SQL Server, MySQL, Redis, MongoDB; schema design, indexes, migration safety, backup and rollback.
Messaging: RabbitMQ, Azure Service Bus, Kafka; delivery semantics, retries, dead-letter handling, outbox where justified.
Platform: Docker, Kubernetes, Helm, Terraform, Argo CD, Azure/AWS, CI/CD, GitOps, OpenTelemetry, Prometheus, Grafana, structured logs and tracing.
Security: Keycloak, OAuth2/OIDC, JWT, OWASP, threat modeling, secret scanning and dependency security.
QA: TDD/BDD where useful, unit/integration/contract/E2E/regression tests, accessibility, coverage and performance checks. Test failure paths and authorization boundaries, not only happy paths.

Each profile includes structure, conventions, architecture decisions, commands, tests, security, anti-patterns and verified examples. Load only relevant profiles. Quality gates cover build, lint, formatting, static analysis, tests, vulnerabilities, secrets, API compatibility, accessibility and documentation as applicable. Separate blocking and advisory findings; document authorized overrides.
