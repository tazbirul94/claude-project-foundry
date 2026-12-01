---
name: contract-check
description: "Checks APIs when contracts change."
argument-hint: "<change> [schema path]"
disable-model-invocation: true
---
Request: $ARGUMENTS
Require a change; ask if missing.
Schema path is optional; inspect repo.
Check real callers/schema and tests.
Return findings and actual evidence.
