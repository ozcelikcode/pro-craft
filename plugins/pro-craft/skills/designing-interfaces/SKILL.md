---
name: designing-interfaces
description: Makes user interfaces look intentional and professional instead of AI-generated. Use when building or restyling any screen, page, landing page, dashboard, component or native app view (web, React, SwiftUI, Android), when the user says the UI looks generic, amateur, templated, "AI slop", "yapay" or "amatör", or when reviewing UI screenshots. Covers design direction, tokens, banned defaults, copy, accessibility and the screenshot critique loop.
---

# Designing interfaces

Generic UI is the statistical median of the training data. You avoid it by deciding things explicitly before
writing code, and by looking at the result. You cannot see your output, so the screenshot loop is not optional.

## Workflow

```
- [ ] 1. Ground: subject, audience, the one job of this screen
- [ ] 2. Direction: write or read DESIGN.md (tone, references, tokens, bans)
- [ ] 3. Plan the screen: hierarchy, wireframe, states
- [ ] 4. Check the plan against the ban list; replace every default you did not choose on purpose
- [ ] 5. Build with tokens only
- [ ] 6. Screenshot → critique → fix, at least two rounds (critique-rubric.md)
```

### 1. Ground the design in the subject

Write one line each: who uses this, what they came to do, what they feel when it works. Design starts from
the subject's world (a running app is not a bank is not a recipe site), not from a SaaS template. If the brief
does not say, infer it, state your assumption, and continue.

### 2. Direction lives in DESIGN.md

If the project has `DESIGN.md` (or a design-language doc), read it and follow it; its explicit choices beat
everything below. If not, create it from `../bootstrapping-projects/templates/DESIGN.md` with:

- **Tone** in one phrase ("quiet paper notebook", "dense and technical", "editorial, big type").
- **Two or three real references** and what to take from each ("Things: whitespace and one primary action").
  Use the user's screenshots when they exist; they beat any description.
- **Tokens:** type families and scale, spacing scale, 4-6 named colors with hex values (neutrals, one accent,
  state colors), radius (1-2 values), elevation (0-2 levels), motion durations.
- **Bans** specific to the project.

When the user gave no direction, propose two clearly different directions in a few lines each and let them
pick. Do not average them.

### 3. Plan each screen

- One focal element and one primary action. Name both.
- Order content by what the user needs first. Secondary detail goes one step away (disclosure, tab, sheet,
  "show all"); nothing is deleted to look minimal.
- Sketch the layout as a small ASCII wireframe before code for any new screen.
- List the states: loading, empty (with a next action), error (with recovery), long content, many items.

### 4. Ban the defaults

Check the plan against `banned-defaults.md`. Every item there needs a reason if you keep it. When you replace
a default, choose deliberately; do not swap one cliché for the next popular one.

### 5. Build with tokens

No raw hex values, pixel sizes or durations in components; use the tokens. Typography does the hierarchy work:
few styles, strong contrast between levels. Color marks interaction and state; it is not decoration.
Platform details: `web.md` for web, `native.md` for iOS/Android.

### 6. Look at it

Run the real app. Screenshot at the sizes that matter (web: 1440 px and 375 px; iOS: iPhone, iPad, large
Dynamic Type) in light and dark. Open every screenshot and critique it with `critique-rubric.md`, fix the
3-5 most important issues, screenshot again. Two rounds minimum. Use the `design-critic` agent for an
independent pass on important screens.

## Copy is part of the design

- Plain verbs, sentence case, specific nouns. "Save changes", not "Submit"; "3 tasks due today", not
  "Stay on top of your workflow".
- A button's label matches what happens and the confirmation that follows.
- Errors say what happened and how to fix it, without apologizing or blaming.
- No placeholder or marketing filler ("Unlock", "Seamless", "Revolutionize", lorem ipsum). Write the real text.

## Quality floor (never trade away)

Responsive to the narrowest supported width, visible focus, keyboard/screen-reader operable, text contrast
≥ 4.5:1, touch targets ≥ 44 pt, reduced motion respected, text that scales without clipping.
