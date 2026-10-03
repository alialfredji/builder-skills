# Provider actions and retries
Local state, a submitted HTTP request, provider acceptance, and observed persistence are distinct. Follow the user's exact account/target and authorized action. Keep provider-generated IDs, non-sensitive status, and read-back evidence when available.

On timeout, interrupted responses, or unclear success, mark the result uncertain and read it back before retrying. If it cannot be reconciled, stop that write path and report the uncertainty. Respect rate limits and retry-after guidance; reconnecting is not a throttling fix.

For idempotency, retain one key for the logical action across attempts; bind it to the payload; claim it atomically with a uniqueness guard; explicitly handle in-flight duplicates; preserve results for the actual retry/replay window. A provider without idempotency may need reconciliation rather than automated retries. Do not infer exactly-once external execution from queue delivery guarantees.
