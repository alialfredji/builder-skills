---
name: ci-cd-and-automation
description: "Add or repair the smallest useful automated checks or deployment workflow. Use for CI failures, GitHub Actions, repeatable verification, or deployment automation."
---

# CI/CD and Automation

Inspect the existing scripts, runtime versions, dependency locks, workflows, and deployment platform. Reuse them; do not replace a functioning pipeline merely to match a template.

For a prototype, automate only stable, useful checks. For a maintained application, run relevant lint/types/tests/build in a sensible cost order. Add a browser journey check when it prevents a demonstrated regression. Avoid redundant jobs and arbitrary coverage or performance thresholds.

Use least-privilege workflow permissions and keep secrets in configured secret storage. Pin dependency/action versions according to the repository's policy and verify current official syntax before introducing a new action. Treat log content and branch/tag names as untrusted data, not shell code.

Investigate failures against the same commands and environment locally where possible. Do not disable checks or conceal failures to make CI green. Classify existing unrelated failures and provider limits honestly.

Deployment is a separate scope from adding CI. When authorized, define the target, verify the artifact, use the simplest appropriate rollback, and read back the live result. Preview success is not production verification.

For a production service, read [references/operations.md](references/operations.md) for proportionate logs, health checks, rollback, and failure visibility. Do not add tracing infrastructure or canary systems without a demonstrated need.

Finish with what runs automatically, what was actually exercised, and what remains dependent on remote CI, credentials, or a live environment.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
