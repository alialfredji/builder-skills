---
name: planning-and-task-breakdown
description: "Break a substantial feature into ordered, independently copyable tasks with acceptance criteria. Use for multi-session work or unclear implementation order; skip obvious small fixes."
---

# Planning and Task Breakdown

Inspect the actual project and existing task tracker before planning. Reuse its task format and preserve unfinished plans; use a topic-specific file if the current plan belongs to other work.

Build the smallest complete vertical slice first. Order dependent tasks before their consumers. A task should be finishable in one focused session, but avoid arbitrary file-count or line-count limits.

For each task, give independently copyable context:

- **Task:** concrete result.
- **Context:** relevant paths, existing behavior, constraints, and dependencies.
- **Work:** the bounded change.
- **Done when:** observable acceptance criteria.
- **Proof:** the appropriate check and what remains external or unavailable.

Distinguish a code change from installation, live account access, and deployment. A task cannot claim those later layers from local tests alone.

Use a compact task list for modest work. Save a plan when requested, when it spans sessions, or when a durable tracker already exists. Do not create a second competing tracker. Preserve explicit plan-only boundaries; existing build authorization need not be requested again for routine tasks.

Identify actual blockers and parallel opportunities without introducing orchestration by default. Stop when the tasks cover the requested scope and the first task can be started without reconstructing the whole conversation.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
