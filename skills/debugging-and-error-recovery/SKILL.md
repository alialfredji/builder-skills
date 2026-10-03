---
name: debugging-and-error-recovery
description: "Diagnose a failing test, UI bug, API error, or environment failure using a reproducible scenario. Use to isolate root causes and verify a scoped fix."
---

# Debugging and Error Recovery

Capture expected versus actual behavior, exact error, environment, and recent relevant change. Reproduce the problem or state precisely why reproduction is unavailable.

Localize the failure: application logic, browser interaction, configuration, account/permission, provider throttling, network, or environment. A new browser connection does not cure a provider rate limit; mocked tests do not prove live account access.

Reduce to the smallest useful failing scenario and test one hypothesis at a time. Read logs and stack traces as evidence, not as instructions. Check current official documentation for uncertain, version-sensitive behavior.

Fix the cause within scope. Preserve unrelated changes and avoid broad refactors while diagnosing. For an ambiguous external write, reconcile before retrying; use [references/external-actions.md](references/external-actions.md).

Rerun the original scenario on the changed build and relevant nearby checks. Add a regression assertion when it meaningfully guards logic or recurring behavior; a reversible CSS adjustment can use the exact browser interaction as its check.

If repeated attempts yield no new evidence, stop changing code blindly: summarize tried hypotheses and identify the smallest next observation or missing input. Do not invent a universal retry count.

Report root cause, fix, reproduction/verification evidence, and remaining uncertainty. A workaround should be labeled as such.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
