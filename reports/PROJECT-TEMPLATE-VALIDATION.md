# Project template 0.2.0 validation
Date: 2026-11-30. Source base: e42fe14 (0.1.0); implementation revision is this change's Git commit. Runtime evidence: reports/evidence/template-checks.json.

Observed local results: **34 tests passed**, static validation PASS (six skills/two agents), template helper doctor exit 0. Native temporary wrapper inventory enumerates six skills/two agents; deliberately malformed metadata also exits 0, so no native Markdown schema or semantic invocation claim is made. Application gates and project architecture are not initialized until the user supplies a real product description.

Covered changes: canonical native assets at root .claude, no setup needed to expose project-scoped paths, five model-invocation-eligible skills and one explicit audit skill; template diagnostics reject missing core components and invalid project profile choices; root helper works; optional installer excludes template marker and unselected profiles, preserves ownership and passes rollback regression suite. Product state/roadmap and framework construction history are separated; consequential product decisions go under docs/project. init workflow initializes the application rather than the framework.

Independent review: two passes; reviewer independently ran 34 tests, static checks and doctor. Findings/fixes are in REVIEW-SUMMARY.md. Final init workflow fix was inspected and statically revalidated; no extra semantic review round claimed.

Still unverified: actual Claude model skill selection/delegation and project generation, application stack builds, Linux/Windows execution, live MCP/credentials and token/productivity outcomes. The template is not an implemented business application or a production-readiness guarantee. GitHub publishing/template repository settings and a public distribution license are not configured. Normal use: clone/template-copy, run claude at root, /eng-start <actual project description>. No plugin flag or framework installer is required.

Local Git-clone smoke: cloned implementation commit `b562b34f5fd55aa95c1df9282409079f287915e6` into an isolated directory, ran the root template helper doctor (exit 0), and confirmed a clean cloned working tree without running the installer. Raw evidence: reports/evidence/template-clone-smoke.json. This tests clone contents and diagnostics, not paid/model invocation.
