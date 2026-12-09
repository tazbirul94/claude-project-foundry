# Gate ownership

Shared, reviewed application commands belong in `.claude/framework/gates.json`; personal additions belong in ignored `.claude/framework.local.json`. Claude invokes the internal gate helper when the workflow calls for it. Empty gates block; subprocess timeouts are enforced, and blocking versus advisory outcomes remain visible. Gate commands execute with the current user's privileges.

See the [verification guide](../../docs/verification.md) for configuration, execution and evidence requirements.
