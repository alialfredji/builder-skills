---
name: project-context-setup
description: "Set up or repair project guidance and documentation, including root and nested AGENTS.md files. Use when onboarding a repository to AI sessions or clarifying folder-specific commands and boundaries."
---

# Project Context Setup

Create project-grounded guidance that helps a new AI session act correctly. Do not generate generic instruction files across every directory.

1. Inspect the requested project root, existing root and ancestor instruction files, relevant nested guidance, README, actual manifests/scripts, app entry points, and Git status. Do not scan private unrelated projects.
2. Reuse existing guidance and documentation. Preserve user-authored text, active plans, and rules from other agents. Extend a clearly owned section or propose a scoped patch; do not replace the entire file for cosmetic consistency.
3. Add or update root `AGENTS.md` with the product purpose, verified stack, actual useful commands, important file map, and a few durable conventions. Distinguish verified commands from suggestions; do not invent npm scripts or credentials.
4. Add nested `AGENTS.md` only where local commands, platform behavior, data handling, or ownership genuinely differ, such as a native app, API service, or infrastructure folder. Root guidance supplies common context; nested guidance states only the local differences.
5. Read [references/instruction-scope.md](references/instruction-scope.md) before describing inheritance. Tool-specific discovery differs; do not promise that all hosts load nested files identically. A CLAUDE.md bridge or other host file is useful only for a host the project uses, and should reference the canonical guidance rather than duplicate it.
6. Update the README quick start if missing or incorrect. Add a decision note only for a consequential choice and a handoff only for ongoing work. Keep transient task status and run receipts out of always-loaded instructions.

Use [assets/root-AGENTS.md](assets/root-AGENTS.md) and [assets/nested-AGENTS.md](assets/nested-AGENTS.md) as optional outlines. Fill them from actual project evidence and omit irrelevant sections. Do not copy this skills repository's contributor AGENTS.md into another project.

Default to prototype-scale guidance. Increase checks only for maintained or consequential behavior. Do not mandate specs, TDD, reviews, ADRs, or commits for every small change. Existing user authorization controls implementation and external actions; these files must not create repeated permission requests.

Verify the written paths, local links, command definitions, instruction consistency, and preservation of pre-existing content. Run safe project commands when feasible and label commands whose execution is unverified. Report changed files and any context that still needs user input.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
