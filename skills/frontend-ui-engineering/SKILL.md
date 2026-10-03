---
name: frontend-ui-engineering
description: "Implement accessible web, mobile, or desktop interfaces with platform-appropriate behavior. Use for layouts, components, navigation, responsive UI, or frontend state; pair design decisions with UI/UX Pro Max when available."
---

# Frontend UI Engineering

Own implementation, component boundaries, state, and platform behavior. Use the existing UI/UX Pro Max skill for visual direction, interaction guidance, and stack-specific design data; do not build a competing palette or design-system catalog.

Detect the stack and target surfaces from project files and the task. Responsive web, native iOS/Android, and native desktop are distinct targets. Do not introduce Expo, Flutter, Electron, or another platform merely because mobile or desktop friendliness is desired.

Use the available ui-ux-pro-max skill; if absent, the package includes a separately installable copy. Follow its script-location instructions, select the smallest relevant query, and reuse an existing project design system. If it is unavailable in a single-skill install, state that limitation and follow the project's design conventions rather than inventing search results.

Read the relevant sections of [references/platforms.md](references/platforms.md). Mobile friendliness includes touch, content priority, keyboard/safe-area behavior, and usable forms; desktop friendliness includes keyboard/pointer behavior, resizing, readable widths, and useful information density.

Use existing components and semantic controls. Keep local state local; add shared stores or abstractions only for demonstrated needs. Handle applicable loading, empty, success, error, and permission states without inventing backend capabilities.

Preserve supplied catalog and brand assets. Add purposeful hierarchy and copy that helps the user act. Keep implementation details out of the product's user flow unless they affect a real decision.

Verify the actual primary journey on relevant small and large surfaces, interaction states, focus, and text growth. Native functionality requires native runtime evidence; a web preview does not prove iOS/Android behavior. State unavailable devices and incomplete checks.

Adapted for Ali from Addy Osmani's agent-skills; see bundled [NOTICE.md](NOTICE.md).
