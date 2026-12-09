# Verification layers
1. Unit/integration-style CLI tests in isolated temporary repositories establish installer/gates/hook-script/routing behavior.
2. scripts/validate.py checks a restricted metadata subset, byte budgets, workflow completeness, JSON and local links; it is not a full native schema validator.
3. `python3 scripts/validate_native.py` enumerates native component paths without model calls; the negative control shows it does not validate Markdown frontmatter. Captured raw output is evidence.
4. Separate approved live session is required for discovery/invocation, permissions, hook dispatch and semantic workflow behavior.
5. Pinned application targets required for profile builds; approved measured arms required for productivity claims.
Each evidence item records command, exit and relevant output under reports/evidence. Tests with mocks/injected failures are identified in source. No installed external MCP service is exercised.
