---
name: git-workflow-and-versioning
description: "Organize branches, worktrees, commits, pushes, and releases without disturbing unrelated changes. Use for Git operations, concurrent work, PR preparation, or versioning."
---

# Git Workflow and Versioning

Inspect repository root, branch, status, and relevant diffs before changing Git state. Preserve unrelated edits and existing repository conventions.

Use an isolated branch or worktree when concurrent writers or review boundaries make it useful. Do not create one mechanically for every trivial change. Check that worktree cleanup has no uncommitted or unpushed work before removing it.

Stage exact intended paths, inspect the staged diff, and commit coherent save points with messages that explain the behavior or reason. Avoid blanket staging when the tree has unrelated work. Do not use hard resets, force pushes, or overwrite shared history as routine recovery.

Run appropriate checks before committing; existing evidence still applies when relevant files have not changed. Inspect tracked output for secrets and accidental generated/private files. Respect the project's ignored-file policy.

Push or create a PR when requested or within established authorization. Preserve actual newlines in PR bodies and describe the final change, relevant validation, and limitations. After a push, read back the remote branch commit; a local commit alone does not prove remote persistence.

For releases with consumers, choose the version based on compatibility impact, keep a user-facing change note, and tag the intended commit according to existing conventions. Do not introduce release machinery for a throwaway prototype.

Report the checkout, branch, commit/PR, and any unverified remote state concisely.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
