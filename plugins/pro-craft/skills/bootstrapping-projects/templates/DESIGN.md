# <Project> design direction

## Subject
- Audience: <who>
- Primary job: <what they come to do>
- Feeling when it works: <one phrase>

## Tone
<One phrase, e.g. "quiet paper notebook", "dense and technical", "editorial with big type">.

## References
| Product / source | What we take from it |
|---|---|
| <name> | <specific quality: whitespace, type scale, density, motion moment> |
| <name> | <…> |

Screenshots: `docs/design/references/`.

## Tokens

### Type
| Role | Family | Size / weight | Use |
|---|---|---|---|
| Display | <family> | <size / weight> | One per screen |
| Heading | <family> | <…> | Section titles |
| Body | <family> | <…> | Running text |
| Caption | <family> | <…> | Metadata |

### Colour
| Token | Light | Dark | Use |
|---|---|---|---|
| background | <hex> | <hex> | Page |
| surface | <hex> | <hex> | Raised areas |
| text | <hex> | <hex> | Primary text |
| text-muted | <hex> | <hex> | Secondary text |
| accent | <hex> | <hex> | Interaction and selection only |
| success / warning / danger | <hex> | <hex> | State only |

Contrast of every text colour on its background ≥ 4.5:1.

### Spacing, radius, elevation, motion
- Spacing: 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64
- Radius: <value> (controls), <value> (containers)
- Elevation: <none / one level for overlays>
- Motion: <150-250 ms ease-out for feedback; the one orchestrated moment is: …>

## Screen rules
- One focal element and one primary action per screen.
- Secondary content behind <disclosure / tabs / sheets>; nothing is removed to look minimal.
- Cards only for <cases>; never a card inside a list section.

## Banned for this project
- <project-specific bans, on top of the pro-craft banned-defaults list>

## Voice
- <Sentence case, plain verbs, how errors are written, terms we always use>
