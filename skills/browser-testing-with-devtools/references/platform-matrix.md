# Choose the relevant verification surfaces

| Surface | Useful checks | Evidence limit |
|---|---|---|
| Mobile web | Narrow portrait width, touch, overflow, keyboard/forms, sticky controls, safe areas where relevant | Viewport emulation does not prove a physical-device/browser combination |
| Desktop web | Large/resized window, pointer hover, tab/focus, readable widths, overlays and primary actions | A resting screenshot does not prove hover or keyboard behavior |
| Tablet | Portrait/landscape, intermediate navigation, text and content density | Use when the product targets this surface |
| Native mobile | Simulator/device journey, safe areas, system text growth, keyboard, back/permissions, background/resume when relevant | Browser preview cannot validate native APIs |
| Native desktop | Actual runtime, window resizing, keyboard shortcuts/focus, menus, file dialogs/permissions where relevant | Web renderer checks cannot prove OS integration |

Pick sizes from real content and project targets. A useful web baseline is narrow phone and wide desktop, with an intermediate width when layout changes. Do not treat one fixed set of widths as universal certification. Exercise loading/error states only where they apply. Report the exact surfaces and states tested.
