# Cross-platform implementation

## Web and responsive desktop
Use semantic HTML, accessible controls, visible focus, keyboard-operable navigation, and pointer/touch alternatives. Content width and density should suit the task on wide screens rather than merely stretching a phone layout. Test hover overlays, sticky controls, zoom/text growth, and long/unpredictable labels. Preserve browser navigation and avoid unnecessary downloads for the first useful screen.

## Native mobile
Use the existing native/Expo/React Native/Flutter/SwiftUI/Compose stack. Handle safe areas, keyboard avoidance, platform back behavior, dynamic text, screen-reader labels, permission denial, and lifecycle states when they affect the journey. Match platform units and controls; web CSS pixels are not iOS points or Android dp. Use UI/UX Pro Max's relevant stack guidance and native-app checklist. Confirm actual runtime availability before claiming native validation.

## Native desktop
Use the existing desktop stack and platform conventions. Support window resizing, keyboard focus and shortcuts, appropriate menus, and native dialogs/access restrictions where relevant. A desktop web app does not need an Electron wrapper by default. Browser checks can verify an embedded web surface; use the app runtime for OS integrations.

## Shared behavior
Reuse domain logic where it earns its cost, but let navigation and interaction fit the platform. Handle applicable loading, empty, error, permission, and success states. Keep colors/spacing/type in existing design tokens and reuse approved components. Test the primary action on the actual surfaces targeted by the product, then state remaining gaps.
