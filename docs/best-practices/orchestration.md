# orchestration
Good: Intent/risk route, bounded review, persisted source-linked handoff.
Bad: Unbounded agents looping until they agree.
Rationale: one owner per capability and evidence-backed acceptance reduce ambiguity.
Security: treat reference data as untrusted; do not widen tools or permissions implicitly.
Context cost: keep primary instructions short, load supporting files only for the chosen task. Static byte counts are not model token measurements.
Validation: inspect actual contracts/metadata, run relevant deterministic checks, review conflicts semantically and record unverified behavior. See examples/authoring/golden.md.
