# Native app specifics (iOS / iPadOS, Android)

## Principles
- Platform first: system navigation, lists, forms, sheets, menus, search, and system typography (SF Pro /
  Roboto via text styles) usually look better than custom imitations. Customize through tokens, accent and
  layout, not by redrawing system controls.
- One hero element and one primary action per screen. Secondary content behind disclosure, sheets, segmented
  sections or a detail push.
- Inside a grouped list the section already is the card; do not draw another card in it.

## iOS (SwiftUI)
- Text styles (`.largeTitle` … `.caption`) with semantic weights; never fixed point sizes. Monospaced digits
  for changing numbers (`.monospacedDigit()`), `contentTransition(.numericText())` for counters.
- Tokens in one design-system module (type, spacing, colours, motion). Draw with the app's accent token, not a
  hard-coded colour.
- SF Symbols with consistent rendering mode and weight matching the adjacent text.
- Support Dynamic Type to the largest accessibility sizes; switch horizontal layouts to vertical at large
  sizes (`ViewThatFits` or size-class checks).
- Dark mode, Increased Contrast and Reduce Motion handled; VoiceOver labels, values and hints on custom
  controls; 44 × 44 pt targets.
- iPad: use the regular width (sidebar, split view, multiple columns); do not stretch the phone layout.

## Android (Compose)
- Material 3 theming through `MaterialTheme` tokens; dynamic colour optional, with a defined fallback.
- `sp` for text, `dp` for layout; 48 dp touch targets; TalkBack content descriptions.

## Verification
- Run in the simulator/emulator with realistic sample data. Screenshot iPhone light and dark, iPad, and a large
  accessibility text size (`xcrun simctl io booted screenshot <path>`; Android: `adb exec-out screencap -p`).
- Tap through every flow you built: open, save, cancel, dismiss by swipe, back, empty and error cases.
- At least one UI test for the primary flow of each new screen.
