---
name: incremental-implementation
description: "Implement an approved feature or prototype in small usable slices. Use for multi-file behavior changes or continuing a task plan, without requiring a full lifecycle for small edits."
---

# Incremental Implementation

Read the current task, applicable project instructions, nearby implementation patterns, and working-tree state. Confirm what already exists before adding a new layer.

Implement one user-visible or API-usable slice, check the behavior it changes, then continue. Keep the project runnable between slices where practical. Prefer direct code and existing infrastructure over speculative workers, schemas, history, or abstractions.

Match verification to the work:
- A reversible prototype needs a working main journey and clearly identified simulation or missing integration.
- Logic, bug fixes, and data transformations need meaningful assertions. Reproduce a bug before fixing it; read [references/testing.md](references/testing.md) for test design.
- Browser-facing changes need actual interaction evidence, including relevant touch, hover, keyboard, and viewport states.
- Account actions and retry-sensitive integrations need provider evidence and read-back; read [references/external-actions.md](references/external-actions.md).

Use the project's real commands. Run checks that can be affected by the change; repeat a successful check only after subsequent relevant changes, a new failure, or stale evidence. Do not disable assertions or checks merely to get green.

Do not require TDD for copy edits, new feature flags for every prototype, or a commit for every tiny edit. Use a flag when exposure needs control and commits at useful, coherent save points according to the task's authorization.

Finish with the delivered behavior, location, relevant evidence, and material limitations. Keep requested scope intact, including explicit milestone boundaries.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
