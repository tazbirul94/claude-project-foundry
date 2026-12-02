# Profile reference
[Handbook](../README.md) · [Design questions](../design-interview.md)

Profiles are selective guidance, not installed stacks, agents, package installers or auto-discovered directories. Inspect real manifests and versions first; read only the profiles relevant to the task. Record selected names in docs/project/config.json; optional managed distribution uses its installation config as fallback. Available names are validated against the helper's actual enum/files.

| Profile | When to load |
|---|---|
| [aspnet-core](../../.claude/framework/profiles/aspnet-core.md) | Backend-only ASP.NET Core/EF guidance; no automatic Angular. |
| [go-echo](../../.claude/framework/profiles/go-echo.md) | Backend-only Go/Echo guidance; no automatic Vue. |
| [dotnet-angular](../../.claude/framework/profiles/dotnet-angular.md) | .NET/ASP.NET Core/EF Core plus Angular when both are relevant. |
| [go-vue](../../.claude/framework/profiles/go-vue.md) | Go/Echo plus Vue when both are relevant. |
| [java-spring](../../.claude/framework/profiles/java-spring.md) | Java/Spring backend conventions and transaction boundaries. |
| [node-typescript](../../.claude/framework/profiles/node-typescript.md) | Node/TypeScript boundary validation and existing package scripts. |
| [python-fastapi](../../.claude/framework/profiles/python-fastapi.md) | Python/FastAPI/Pydantic sync/async and contract concerns. |
| [react-next](../../.claude/framework/profiles/react-next.md) | React/Next server/client boundaries and actual router/version. |
| [nuxt](../../.claude/framework/profiles/nuxt.md) | Nuxt SSR/server routing and hydration boundaries. |
| [database](../../.claude/framework/profiles/database.md) | Schema/index/consistency, safe migrations and restore evidence. |
| [messaging](../../.claude/framework/profiles/messaging.md) | Delivery/idempotency/retry/dead-letter/outbox trade-offs. |
| [platform](../../.claude/framework/profiles/platform.md) | Existing container/IaC/deployment/telemetry checks without auto-apply. |

A backend-only request uses backend guidance without generating a frontend. The backend interview names ASP.NET Core/Go/Java/Node/Python or an explicit other stack; custom contracts need inspection rather than an invented generic API. A selected profile does not mean build/test/example qualification for that stack.

Database/messaging/platform guidance is added only when requirements need those boundaries. A schema selection does not authorize connections or migrations. A platform selection does not run Terraform/Kubernetes commands or provision cloud services. Preserve the chosen validation/model/test scope and report actual coverage.

To add a profile, follow the [extension checklist](../extending-foundry.md): confirm necessity, source/version/security, overlap, commands, meaningful verification and rollback. Updating only a directory name is not native discovery or a compatibility test.
