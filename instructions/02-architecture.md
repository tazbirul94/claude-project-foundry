# Architecture and repository design
Design a technology-agnostic core with independently selectable profiles and integrations. Use SOLID, DRY, KISS, YAGNI, separation of concerns and least privilege. Prefer simple architecture; justify DDD, CQRS, hexagonal architecture, modular monoliths, microservices and event-driven patterns based on requirements.

Proposed layout (verify native paths before implementation):
```
CLAUDE.md
README.md
ROADMAP.md
STATE.md
CHANGELOG.md
.claude/{agents,skills,rules}/
orchestration/{routing,workflows,quality-gates}/
profiles/{backend,frontend,database,messaging,platform}/
integrations/{mcp,plugins,token-optimization}/
governance/
validation/
evaluation/
scripts/
templates/
examples/
docs/{architecture,adr,best-practices,research}/
reports/
benchmarks/
tests/
```
Add native settings, hooks and MCP configuration only in verified supported locations. Arbitrary folders do not imply automatic discovery. Separate build-time specifications from runtime instructions. Evaluate repository template, native plugin and marketplace distribution; choose a minimal supported approach first.

Document component boundaries, instruction ownership, precedence, configuration schema, extension points, failure modes, trust boundaries and migration strategy. Use Mermaid diagrams and ADRs with alternatives, consequences and evidence. Avoid custom orchestration infrastructure unless native capabilities are insufficient.
