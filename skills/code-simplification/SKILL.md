---
name: code-simplification
description: "Simplify working code without changing observable behavior. Use for requested refactors, unnecessary layers, duplication, or difficult control flow; avoid unrelated cleanup."
---

# Code Simplification

Understand the code's responsibility, callers, error behavior, and the reason for existing branches before removing them. Read applicable project conventions and useful history when intent is unclear.

Prefer changes that remove concepts: delete an unneeded pass-through layer, collapse duplicate branches, name an unclear decision, or make a boundary explicit. Fewer lines alone do not mean simpler code.

Preserve inputs, outputs, side effects, error behavior, ordering, and relevant timing semantics. An async wrapper, truthiness expression, or moved catch can change behavior even if it looks equivalent.

Make small, reviewable changes within the requested scope. Keep material refactors separate from behavior changes; a harmless local rename does not need its own PR. Do not weaken error handling or modify behavior tests just to accommodate a purported refactor.

Run existing relevant checks and targeted behavior checks when equivalence is uncertain. For UI code, exercise the affected interaction states. If the restructuring merely moves complexity or obscures intent, reconsider it.

Report what became easier to understand and what verified preserved behavior. Skip this workflow when code is already clear or the task is an unrelated simple edit.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
