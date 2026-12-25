---
name: DI MI PA BÔS
description: One day, from dawn to night. Text and forms on warm sand, under a sky that changes per page.
---

# Design System: DI MI PA BÔS

Accepted by jose on 25 December 2026. Pictures of every part: canvas page "Design system", with "Colours" and "States" next to it (https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn). The pages themselves: `.impeccable/mocks/site/`. What the site is for and what it may claim: `PRODUCT.md`.

## Overview

"Um dia de cada vez." Every page is one hour of the same day on the river in Bissau. The scene at the top shows the hour, the logo is its sun or moon, and the page runs from light into night, where twenty lights stand for the twenty places in the centre.

There are two kinds of things, and they behave differently:

- **Scenes** (sky, water, sand, hills, sunset, river, headline) are pictures. They scale with the window.
- **Words** (text, buttons, fields, lists, menus) keep their own size and wrap. They never scale with a scene.

## Values

The only place where values are written down. Use the names, never a loose number.

```css
@theme {
  --font-sans: Rosario, sans-serif;

  --breakpoint-tablet: 43.8125rem; /* 701px */
  --breakpoint-desktop: 68.8125rem; /* 1101px */
  --breakpoint-wide: 80rem; /* 1280px */

  --text-title: clamp(2.25rem, calc(1.5071rem + 3.0476vw), 4.25rem); /* 36 to 68 */
  --text-title--line-height: 1.05;
  --text-title--font-weight: 600;
  --text-title--letter-spacing: -0.022em;
  --text-statement: clamp(1.875rem, calc(1.3643rem + 2.0952vw), 3.25rem); /* 30 to 52 */
  --text-statement--line-height: 1.15;
  --text-statement--font-weight: 600;
  --text-statement--letter-spacing: -0.018em;
  --text-heading: clamp(1.6875rem, calc(1.4786rem + 0.8571vw), 2.25rem); /* 27 to 36 */
  --text-heading--line-height: 1.15;
  --text-heading--font-weight: 600;
  --text-heading--letter-spacing: -0.015em;
  --text-subheading: clamp(1.5rem, calc(1.3607rem + 0.5714vw), 1.875rem); /* 24 to 30 */
  --text-subheading--line-height: 1.15;
  --text-subheading--font-weight: 600;
  --text-subheading--letter-spacing: -0.012em;
  --text-lead: clamp(1.1875rem, calc(1.0714rem + 0.4762vw), 1.5rem); /* 19 to 24 */
  --text-lead--line-height: 1.42;
  --text-lead--font-weight: 400;
  --text-button: clamp(1.25rem, calc(1.2036rem + 0.1905vw), 1.375rem); /* 20 to 22 */
  --text-button--line-height: 1;
  --text-button--font-weight: 600;
  --text-body: clamp(1.125rem, calc(1.0554rem + 0.2857vw), 1.3125rem); /* 18 to 21 */
  --text-body--line-height: 1.5;
  --text-body--font-weight: 400;
  --text-small: clamp(1.0625rem, calc(1.0161rem + 0.1905vw), 1.1875rem); /* 17 to 19 */
  --text-small--line-height: 1.4;
  --text-small--font-weight: 400;
  --text-tiny: clamp(0.75rem, calc(0.7036rem + 0.1905vw), 0.875rem); /* 12 to 14 */
  --text-tiny--line-height: 1;
  --text-tiny--font-weight: 500;

  --spacing-edge: clamp(20px, calc(0.686px + 4.9524vw), 72px); /* 20 to 72 */
  --spacing-section: clamp(52px, calc(32.686px + 4.9524vw), 104px); /* 52 to 104 */
  --spacing-ruler: clamp(32px, calc(23.086px + 2.2857vw), 56px); /* 32 to 56 */

  --radius-md: 12px;
  --radius-sm: 6px;

  --color-brown: #423235;
  --color-red: #da2e1b;
  --color-green: #11a461;
  --color-sky: #a9d9ef;
  --color-white: #ffffff;
  --color-yellow: #ffc94d;
  --color-sand: #efe6d6;
  --color-deep: #0f2a36;
  --color-brown-deep: #291b1d;
  --color-red-pale: #fde5e0;
  --color-red-deep: #9d1a0c;
  --color-green-pale: #d7f4e0;
  --color-green-deep: #036a3c;
  --color-quiet: #655655;
  --color-field-line: #766865;
  --color-field: #fffaf0;
  --color-line: #42323540;
  --color-line-night: #ffffff33;
  --color-night: #0b1526;
  --color-night-end: #091220;
  --color-cream: #f4efe6;
  --color-night-quiet: #c9cdd6;
  --color-yellow-hover: #ffd873;
  --color-yellow-sending: #ffe3a1;

  --ease-out: cubic-bezier(.23, 1, .32, 1);
  --ease-move: cubic-bezier(.77, 0, .175, 1);
  --ease-day: cubic-bezier(.22, .61, .36, 1);
}
```

Gaps: 4, 8, 12, 16, 20, 24, 32, 44, 56, 72, 104 px. That is Tailwind's `1 2 3 4 5 6 8 11 14 18 26`. Inside scenes, logos and the calendar the drawn distances stay.

## Colors

- **Brown** is all text and every drawing on light ground. **Cream** is text on night, **night-quiet** supports it. On water and sand scenes text is white.
- **Yellow** is for buttons only, one yellow button per view. Hover is `yellow-hover`, while sending `yellow-sending`.
- **Red** and **green** come from the logo and are too faint for small text. Messages use the deep shade on the pale one, and always say it in words too.
- **Deep** is only the notice on Contacto. **Quiet** is helper text on light ground, **field-line** the border of a field.
- `brown-deep` is the headline on Contacto and Dar, and small text on clay or sunset, where brown is too light.
- The colours of the skies, water and earth belong to the scenes and stay in them.
- Text needs 4.5 to 1, big text and focus rings 3 to 1. Known gap: parts of the headlines on Contacto and Dar measure 2.0 to 2.9 over the hills.

## Typography

Rosario, in 400, 500 and 600. Sizes are in `rem` with `clamp()`, so they grow in a straight line from 390 to 1440 px and follow the letter size people set in their browser.

| Step | For |
| --- | --- |
| title | section titles, title of a legal page, links in the phone menu |
| statement | one sentence that stands alone; also a title in a half-width column under 1280 px |
| heading | headings inside a section |
| subheading | headings of cards and list rows |
| lead | the text under a headline or a statement |
| button | buttons, numbers in the calendar (500, chosen day 600) |
| body | all running text and fields; labels and text links in 600 |
| small | menu, footer, captions, choices, notes, checkbox text |
| tiny | inside a calendar day only |

- The **headline** (h1 in a scene) is not a step. It runs from margin to margin, so each page has its own size, in drawn pixels:

| Page | Hour | Portuguese: phone, tablet, computer | English | Falls as |
| --- | --- | --- | --- | --- |
| Home | dawn | 73, 96, 165 | 73, 96, 165 | mirror in water |
| Dar um dia | 6 in the morning | 106, 124, 214 | 104, 138, 238 | mirror in water |
| Sobre | 9 in the morning | 112, 122, 211 | 98, 117, 202 | mirror in water |
| Parceiros | noon | 96, 119, 206 | 84, 93, 161 | shadow on sand |
| O centro | 4 in the afternoon | 95, 115, 198 | 104, 139, 240 | shadow on sand |
| Contacto | sunset | 88, 129, 222 | 104, 139, 240 | mirror in water |
| Ajudar | 8 at night | 98, 119, 206 | 89, 102, 176 | mirror in water |
| 404 | night | 120, 138, 238 | 120, 139, 240 | mirror in water |

- The mirror and the shadow are drawings of the headline: `aria-hidden`, never a second heading.
- Home's five room names (42, 36, 60) stand in the sand and scale with it.
- Text lines are at most 34em long. Headings use `text-wrap: balance`. Nothing in capitals.

## Layout

| Window | Layout |
| --- | --- |
| 320 to 700 | one column; photos, fields and buttons fill the width |
| 701 to 1100 | two columns, drawn at 834 |
| 1101 to 1440 | computer page, drawn at 1440; columns narrow with the window |
| above 1440 | words stay 1296 px wide in the middle, scenery reaches both edges |

- Page edge: `max(var(--spacing-edge), calc(50vw - 648px))`.
- Columns are fractions with `minmax(0, 1fr)`, never fixed pixels. Two halves have a gap of `clamp(24px, calc(-75px + 11.9vw), 96px)`. Home's night form is not halves: `680fr 548fr` from 1101 px, gap 48 to 68 px, and its title may run 24 px into the gap from 1280 px.
- Home's path (2021 to later) is drawn from 1280 px. Below that it is a list with dots.
- **One drawn pixel**, `--u`, scales every scene. Heights, the headline and the big suns are written as `calc(<drawn px> * var(--u))`:

```css
:root { --u: calc(min(100vw, 480px) / 390); }
@media (width >= 701px) { :root { --u: calc(100vw / 834); } }
@media (width >= 1101px) { :root { --u: calc(min(100vw, 1440px) / 1440); } }
```

- Where `--u` has stopped (480 to 700 px, and above 1440), scenery only stretches sideways: SVGs of sky, hills and shore at `width: 100%` with `preserveAspectRatio="none"`. Suns, boats and letters never stretch.
- A scene has a `min-height`, never a fixed height. It grows when its text needs room: 52 px under the last button, 92 px on a phone.
- Every section lies 1 px over the one above it (`position: relative; margin-top: -1px`), the first one also above the scene. Without this, thin lines show between sections on many Android phones and Windows laptops.
- A section starts with the day's ruler, then `ruler`, then the title. It ends with `section`.

## Elevation & Depth

No shadows on cards, fields or buttons. Depth comes from the scene. The only glow is light: the sun, the moon, the lamps, and the dot for "now".

## Shapes

- 12 px (`md`): buttons, fields, choices, photos, panels. 6 px (`sm`): small photos, checkbox, error notes. Round: calendar days, suns, dots.
- Lines are 1.5 px, `line` on light ground and `line-night` on dark. A field has 1.5 px, with an error 2.5 px in `red-deep`.
- Home's portrait of Cesaltina touches the right edge and has no corners.

## Components

Two numbers mean phone and computer.

| Part | Values and behaviour |
| --- | --- |
| Header | logo 86 and 150 px with a glow of 240 and 430; menu in small, 600, the current page underlined |
| Home's logo | 144 and 250 px, tablet 164; on the computer it hangs under the menu |
| Phone menu | up to 700 px, over the whole screen; links in title, rows of 68 px, button at the bottom |
| Language switch | 88 by 46 px, the globe is its sun; on the water and in the footer |
| Footer | logo without disc, 138 and 200 px; last line has the credit "Website por furtadotech" (EN "Website by furtadotech"), fixed copy, not in a CMS |
| Button | 58 and 64 px high, 32 px at the sides; full width on a phone; long text wraps, never cut |
| Text link | body, 600, underlined, 44 px high; next to the language switch it keeps 12 px and wraps |
| Choices | 48 and 50 px high, 16 and 20 px at the sides, 8 px apart; radio or checkbox underneath |
| Calendar | round days of 44 to 64 px, seven across; on phones under 390 px it grows into the margins so a day stays 44 px; Home picks one day, Dar more than one, and its button counts them ("Dar 6 dias") |
| Field | 56 and 60 px high, text box 124 px and growing; label always above, 8 px; email and phone side by side from 1101 px |
| Error note | under the field, 8 px, small, `red-deep` on `red-pale`; says what to do; wraps and pushes the next field down |
| Not sent | the same red pair as a panel above the button; what was written stays; always offers WhatsApp |
| Checkbox | 28 px, 12 px from its text; the whole sentence can be tapped |
| List with lines | line above each row, 20 and 24 px of space; two columns from 1101 px |
| List with dots | dot of 16 px: full is done, glowing is now, open is later; the word next to it says the same |
| Contact rows | 58 and 66 px, the whole row is the link; under 360 px the label stands above the value |
| Other ways | three columns from 701 px, one on a phone; the links stand on one line |
| Photo | fills its column, cropped, never squeezed; caption in small, 8 px below |
| Day's ruler | 46 and 58 px high, dot of 19 px, the hour in small, 600 |
| Shore, sunset, night river | 44 and 80; 210 and 340; 230 and 300 drawn px high; sunset and river close six pages, Home has its own river |

**Tap areas** are at least 44 by 44 px. A link inside a sentence gets it as an invisible area.

**Focus** is one ring everywhere: 3 px, 4 px away (1 px on fields). It takes the colour of the text *around* it: brown on light ground, cream on water, sand scenes and night. Not the button's own text colour, which disappears there. On the logo it lies 3 px inside the disc, in brown.

**Motion:** press and hover .16 s `ease-out`; something that moves .24 s `ease-move`; the small sun while sending 1.5 s linear, repeating; the sun rises once in 2.6 s `ease-day`. With reduced motion nothing moves and the end picture is there at once.

**Content that is not perfect:**
- Long addresses break inside their row (`overflow-wrap: anywhere`, `min-width: 0`). Card and room headings use `hyphens: auto`, so `lang` must be right.
- A missing photo keeps its place and its ratio, in brown at 8%, with its description as text.
- A missing text closes up: no empty line, no dash.
- Without JavaScript the page reads the same, and the forms point to WhatsApp and email.
- It holds at 125% letter size on every width, and at 200% on a phone.

## Do's and Don'ts

- Do take a step, a gap or a colour from the list. If nothing fits, ask first.
- Do write Portuguese first and check that English fits as well.
- Do use only photos that `PRODUCT.md` clears, and say when a picture is a drawing ("O desenho é só um desenho").
- Don't redraw, recolour or crop the logo. The site adapts to it.
- Don't add a second yellow button to a view, or a red or green one.
- Don't show the default scrollbar. Scrolling itself always works.
- Don't scale text with a scene, and don't put a fixed height around text.
- Don't use a scene on legal pages: they have a light sky and the text.
