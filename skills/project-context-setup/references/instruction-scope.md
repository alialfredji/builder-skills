# Root and nested guidance
For Codex, inspect the actual session's instruction chain and current host documentation when setup depends on discovery details. Ancestor guidance and directory-scoped nested files form project context; the more local file supplies local differences within that subtree, subject to higher-priority instructions. Do not assume a dynamically created file is already loaded in the current session: read it explicitly and verify discovery in a fresh session when that matters.

Other hosts use different discovery names, locations, and nested-file behavior. Maintain one canonical project guide and use a small host-specific reference/import only when supported by the host in use. Do not advertise universal command syntax. In Codex, skill invocation is normally `$skill-name`; other agents may expose `/skill-name` or a selector.

Root: purpose, real commands, broad file map, stable conventions. Nested: module-specific run/test commands, platform constraints, ownership or data rules. Task files: progress, receipts, next steps. Decision notes: rationale worth preserving. Avoid duplicating the full root file in each folder.
