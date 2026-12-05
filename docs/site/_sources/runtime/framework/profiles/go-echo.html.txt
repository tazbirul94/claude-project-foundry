# Go / Echo backend
Inspect go.mod/go.sum before choosing Echo middleware, binder and validation contracts. Use small consumer-owned interfaces, explicit errors and request cancellation. A backend-only task does not generate Vue. Follow confirmed architecture/CQRS/event/saga choices only where justified. If no generated validation was selected, do not install a validator or claim invalid requests were tested. Inspect supplied schema and provider before repository mapping; fictional entities are explicit fixtures. Use existing go test/go vet commands; integration dependencies require approval.

Profile guidance, not an installed stack or verified application example. Record actual versions, commands, results, unknowns and rollback implications.
