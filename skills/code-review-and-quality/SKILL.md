---
name: code-review-and-quality
description: "Review a diff or pull request for practical defects and maintainability. Use when review is requested or a substantial change needs review; separate blockers from suggestions."
---

# Code Review and Quality

Review the actual diff, its call sites, task requirements, and relevant tests. Default to a focused pass; deepen it when requested or when concrete stakes justify it. Do not expand a prototype into an architectural audit.

Consider correctness, readability, architectural fit, security boundaries, and performance in the context of the real project. Improve code health without requiring perfection or your preferred style.

Each actionable finding needs:
- File/location and the concrete triggering input or sequence.
- Observed or reasoned failure, its consequence, and realistic likelihood.
- Evidence and a proportionate fix.

Separate **Blocker**, **Suggestion**, and **Question**. Confidence that a claim is true does not establish that its triggering conditions are plausible. Label speculative risks and do not block on imagined scale or deployment modes the project does not have.

For credential, auth, publishing, or sensitive-data changes, use [references/security.md](references/security.md). For API retries, use [references/external-actions.md](references/external-actions.md). Load only the relevant reference.

Recheck fixes to reported findings and their regression checks. Stop when acceptance criteria and material findings are resolved; do not start endless full re-reviews without a new change or concern. If no actionable findings exist, say so.

State the reviewed scope and limitations. Reading code alone is not runtime or provider validation. Read-only review does not authorize editing, merging, or deployment.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
