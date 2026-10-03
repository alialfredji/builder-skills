---
name: context-and-handoff
description: "Prepare focused context, concise documentation, decisions, or a session handoff. Use when resuming work, documenting a meaningful choice, or handing a project to another session."
---

# Context and Handoff

Give the next session enough verified context to continue, not a transcript dump. Read applicable project guidance, current files, working-tree state, and the active task before relying on older notes.

For a handoff, record:
- Project location, branch/worktree, and commit when relevant.
- Goal and authorized scope, including explicit milestone or plan-only boundaries.
- Delivered behavior and the files that matter.
- Checks actually run and their results; distinguish code, runtime, provider, and deployment evidence.
- Open blockers and the next independently actionable task.

Keep stable project commands and conventions in the project's existing context file, transient progress in its active task/handoff, and architectural rationale in a short decision note only when it prevents repeated investigation. Do not create all three for a tiny change.

For project instruction setup, use the available project-context-setup workflow or follow the same principles directly: inspect before writing, preserve existing guidance, and add folder-level rules only for genuine local differences.

Read [assets/handoff.md](assets/handoff.md) or [assets/decision.md](assets/decision.md) as a starting format when a saved artifact is useful. Adapt rather than requiring every field.

Treat past evidence as historical unless it still applies to the current files and environment. Reconfirm current API contracts, account entitlements, and deployment state when they matter. Do not promote every observation into permanent memory or modify global memory without a user request.

Use plain language and document why a surprising constraint exists. Update docs that changed behavior makes incorrect; avoid README archaeology and speculative architecture manuals.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
