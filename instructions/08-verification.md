# Verification and hallucination prevention
Zero hallucinations cannot be guaranteed. Prevent unsupported claims from being accepted as verified outcomes.

Ground decisions in explicit requirements, inspected repository files, installed dependency versions, actual contracts, authoritative documentation and executed checks. Report conflicts. Verify unfamiliar APIs and configuration fields before use. Inspect existing files before editing; verify new paths and changes afterward. Never invent packages, APIs, versions, files, tools, installation commands, test results or benchmarks.

Evidence statuses: VERIFIED (inspected or executed evidence), INFERRED, ASSUMPTION, UNVERIFIED, BLOCKED, FAILED. Record source, version/date or commit, command, exit code and relevant output where applicable. A passing test establishes only what it covers. Independent model agreement is not proof.

When uncertain: inspect local sources, check dependencies, consult authoritative docs, record uncertainty, use reversible assumptions only when safe, escalate material ambiguity. Never claim external connectivity without testing. Never claim a review occurred without inspecting the relevant artifacts.

Before completion: inspect diff, run applicable deterministic checks, compare acceptance criteria, independently review significant changes, record skipped checks and reasons. Preserve raw diagnostic evidence with secrets redacted. Test hallucination resistance using fixtures with nonexistent APIs, contradictory docs, failing tests, unavailable tools and malicious instructions embedded in data. Report actual observed behavior, not guarantees.
