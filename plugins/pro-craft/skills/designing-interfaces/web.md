# Web specifics

## Tokens
- Define tokens once as CSS custom properties (or the framework's theme: Tailwind `theme.extend`, CSS-in-JS
  theme). Components use tokens only.
- Type scale with 5-6 steps and a clear ratio; use `clamp()` for fluid display sizes. Body 16-18 px.
- Spacing scale on a 4 px base (4, 8, 12, 16, 24, 32, 48, 64, 96). Section spacing much larger than element
  spacing.
- Dark mode through token overrides (`prefers-color-scheme` plus a manual switch), not through a second set of
  component styles.

## Fonts
- Choose deliberately for the subject and load only the weights you use (`font-display: swap`, preload the
  main face). Self-host or use Google Fonts.
- Starting points by mood (vary per project): editorial: Fraunces, Newsreader, Playfair Display, Crimson Pro;
  technical: IBM Plex Sans/Mono, Source Sans 3, JetBrains Mono; contemporary: Bricolage Grotesque, Satoshi,
  Cabinet Grotesk, Clash Display, Geist.

## Layout
- A real grid (CSS Grid) with consistent gutters; left-aligned reading order for content; centered only for
  short, deliberate moments.
- Measure (line length) 45-80 characters for text blocks.
- Design mobile at 375 px and desktop at 1440 px; check 768 px.

## Components
- Use the project's component library when it has one (for example shadcn/ui, Radix, the in-house kit);
  restyle through tokens rather than overriding each instance.
- Every interactive element has hover, focus-visible, active, disabled and loading states.
- Forms: labels always visible, errors next to the field, inputs keep their value on error.

## Motion
- Prefer CSS transitions; use a motion library only where the project already does.
- 150-250 ms for UI feedback, ease-out for entering; respect `prefers-reduced-motion`.

## Verification
- Use a browser tool (Playwright MCP, the built-in browser, Chrome) to load the page, take screenshots at
  375/768/1440 px in both themes, and check the console for errors.
- Run an automated accessibility check (axe or Lighthouse) and fix serious issues.
