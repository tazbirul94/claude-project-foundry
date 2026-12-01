# ASP.NET Core backend
Inspect global.json, *.csproj and locked dependencies before choosing ASP.NET Core/EF Core APIs. Keep endpoints, application behavior, domain rules and persistence boundaries aligned with confirmed design. A backend-only task does not generate Angular. Use actual dotnet build/test commands. If validation is disabled, do not add a validator package or silently claim coverage; preserve parsing, auth and database constraints. Inspect supplied schema dialect/keys/nullability before entity mapping. Dummy entities must remain fictional fixtures. Confirm migration ownership before generation/execution.

Profile guidance, not an installed stack or verified application example. Record actual versions, commands, results, unknowns and rollback implications.
