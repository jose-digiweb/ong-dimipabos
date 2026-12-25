# Handover: the colours

**Accepted by jose on 2026-12-24** ("Yes, use it"). The logo session (`local_e5bc9887-ee45-46a2-b9b2-05355a0f14a0`) holds this. The website session changes the drawings.

Canvas page "Colours": https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn#page-colours

| Colour | Hex | For |
| --- | --- | --- |
| Brown | `#423235` | from the logo: the people. All text and drawings |
| Red | `#da2e1b` | from the logo: the heart and the name, nothing else |
| Green | `#11a461` | from the logo: the motto. Good news: sent, done, open |
| Light blue | `#a9d9ef` | from the logo: the side lines. Sky and calm areas |
| White | `#ffffff` | from the logo: the brain and the light hand |
| Yellow | `#ffc94d` | helper: buttons only |
| Sand | `#efe6d6` | helper: the page behind the text |
| Deep blue | `#0f2a36` | helper: dark areas. The same hue as the logo's light blue |

Pale and deep shades: brown `#f2e8ea` `#291b1d`, red `#fde5e0` `#9d1a0c`, green `#d7f4e0` `#036a3c`, blue `#dff2fb` `#0f2a36`.

## Only on the website

Board 7 of the page "Colours", added on 2026-12-25 because the design system session asked for the page to be complete. All of them were already on the accepted pages. The accepted palette did not change. Names as in `DESIGN.md`, which holds the values for the build.

| Name | Hex | For |
| --- | --- | --- |
| Field | `#fffaf0` | the inside of a form field |
| Quiet | `#655655` | helper text on light ground |
| Field line | `#766865` | the border of a form field |
| Yellow hover | `#ffd873` | the button under the mouse |
| Yellow sending | `#ffe3a1` | the button while a form is sent |
| Night | `#0b1526` | the night sections |
| Night end | `#091220` | the bottom of the night, behind the footer |
| Cream | `#f4efe6` | text at night |
| Night quiet | `#c9cdd6` | supporting text at night |

## Rules

- Brown text on white, sand, light blue and yellow. On clay and sunset bands brown drops to between 3.8 and 4.4:1, so small text there uses deep brown. So do the big headlines on contacto and dar, where the last letters sank into the purple hills.
- Quiet tones, both the logo's brown mixed with sand: `#655655` for helper text, `#766865` for field borders. They replace the old cool greys.
- Red and green are too faint for small text on light backgrounds. Messages use the deep shade on the pale one.
- The colours of the skies, the river and the earth stay as the website drew them ("Um dia de cada vez").

## Tried and dropped

- A green or red button: both fade on the earth scene, and red looks like a warning.
- Moving the night blues to the logo's blue: the sky turned a murky green.

## On the website

Done by the website session on 2026-12-24, on all 22 pages and their boards. Deep blue is in one place, the treatment notice on contacto. No page has a good-news message yet, so the green pair is unused there. `python3 .impeccable/tools/check-contrast.py [page ...]` measures all text against the pixels behind it.

Scripts for the palette and its boards: `.impeccable/tools/colours/`. Not done: values for print (CMYK, Pantone), which need a printer's proof.
