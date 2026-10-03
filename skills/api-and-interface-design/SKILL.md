---
name: api-and-interface-design
description: "Design or change API contracts, typed boundaries, validation, errors, and retry behavior. Use for endpoints, provider integrations, or public/module interfaces."
---

# API and Interface Design

Read current consumers, existing contracts, installed versions, and repository patterns. For version-sensitive framework or provider behavior, verify current primary documentation or supplied concrete evidence; do not fabricate endpoints, scopes, or payloads.

Define the smallest input/output contract the use case needs, including validation, errors, and expected side effects. Validate untrusted input and upstream responses at relevant boundaries. Keep provider clients separate from application orchestration.

Preserve observable behavior that current consumers depend on. Add pagination or bounded limits for growing/remote lists; do not introduce versioning systems, generic adapters, or multiple response layers without a real consumer need.

For publishing, scheduling, payments, or other state-changing calls, read [references/external-actions.md](references/external-actions.md). Timeout or ambiguous provider responses may mean success; reconcile before retrying. An accepted idempotency header without enforcement does not make an operation safe to retry.

Use [references/security.md](references/security.md) for auth, secrets, sensitive data, or exposed input paths. Choose meaningful contract checks from [references/testing.md](references/testing.md).

Document inputs, outputs, error behavior, and retry safety alongside the implementation, using the project's existing types or API docs. For exploratory API labs, preserve meaningful upstream status and response evidence while redacting credentials.

Report separate proof layers: local contract/static checks, interactive/runtime checks, provider entitlement, and confirmed live writes. Mock success does not establish account access or real provider persistence.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
