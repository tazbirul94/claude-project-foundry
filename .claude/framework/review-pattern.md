# Iteration review pattern
Read only for reviews. Application-specific lessons belong in docs/project/review-pattern.md.

1. Scope and source: objective, acceptance criteria, base/head and changed paths.
2. Correctness: trace happy path and failure paths against real contracts; run actual checks.
3. Security: trust boundaries, authn/authz, validation, injection, exposure, secrets, dependencies and configuration. Give evidence or UNVERIFIED / reasoned not-applicable.
4. Claims: inspect unfamiliar APIs and installed versions; unsupported claims must be corrected, removed or blocked. Model agreement is not evidence.
5. Architecture: compare decisions; create or supersede ADRs only for consequential choices.
6. Independent review: existing eng-reviewer, two rounds maximum. Missing reviewer remains UNVERIFIED.
7. Revalidate after changes; stale receipts do not pass. Local MR description reports real commands, findings and risks.
8. Next pattern: propose zero to three evidence-backed regression/checklist additions. Human/conversation review precedes changing the application checklist. Record finding, cause, fix and revalidation. Never relax permissions or grant tools through lessons.
