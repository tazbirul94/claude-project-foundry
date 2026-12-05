# ASP.NET Core / EF Core and Angular
Detection: inspect *.sln, *.csproj, global.json, package.json, angular.json; record exact versions before applying this profile.
Structure and conventions: Keep API, application/domain and persistence boundaries where justified. Use existing DI and async cancellation patterns; explicit DTOs, validation and auth policies. Angular components own presentation; services own API access.
Architecture decisions: prefer the smallest boundary satisfying requirements. Record ADRs for DDD, CQRS, microservices or event-driven changes; do not impose them by default.
Commands to verify, not automatically execute: dotnet build; dotnet test; use package.json scripts for Angular build/test/lint. Inspect scripts before execution; do not invent missing tasks.
Tests and security: Test transaction rollback, authorization policies, EF migration compatibility and UI error states. Verify OAuth2/OIDC/JWT issuer, audience and authorization with the actual library; review OWASP-relevant boundaries. Never include credentials in examples.
Anti-patterns: Avoid leaking EF entities as API contracts, sync-over-async and unbounded UI subscriptions.
Example status: guidance only; target-stack build and native API examples remain UNVERIFIED until run in a target repository. See examples/scenarios.md for acceptance plans. This profile does not install a stack.
