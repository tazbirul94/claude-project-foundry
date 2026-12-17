# Example: small bug fix

Request: reject duplicate invoice requests. Use direct `/work`, clarify the idempotency key and expected response, write a meaningful RED test, implement minimum GREEN behavior, refactor only if useful, then run the focused test and `/verify fast` if configured. Human approves any commit.
