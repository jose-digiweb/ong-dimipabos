# Handover: design system

Session "design system" (`local_635c294b-f4d6-40d2-8140-080968c1d308`), started by the orchestrator. State on 25 December 2026, evening.
Task: one design system for the finished pages, on the canvas page "Design system" and in `DESIGN.md`. It follows the pages jose accepted. It is not a redesign.

## Where it stands
- **Accepted by jose on 25 December ("Yes, tidied"):** the values and the small differences tidied.
- **All ten boards accepted by jose on 25 December ("Yes, accepted").** Page id `system`, files `project/system-1..10.dc.html`, notes `system-t`, `system-q` (green), `system-how` (blue). Always read the live version before sending.
- `DESIGN.md` is written in the project root. Its values block comes from `system.py --theme`.
- Sent on 25 December: the exact changes to the website session (`local_c4e92da8-0160-4069-95d4-4d123b4a0503`), seven unnamed colours to the brand session (`local_e5bc9887-ee45-46a2-b9b2-05355a0f14a0`).
- I changed no page, nothing in `src/`, nothing in git.
- Because the pages now have the system in them, `system.py --trial` reports "0 gaps moved". That is right. The pages before the change are in `.impeccable/review/` (website session).

## Done, and how to go on
The task is finished: canvas accepted, `DESIGN.md` written, the 22 pages follow the system, orchestrator told.
- The website session applied the system on 25 December (`mocks/site/`, own route: `.impeccable/review/site-12/apply.py` with a copy of `system.py`). Compared with my result, 11,251 elements: the same, except the calendar error note (theirs, on purpose, taken over). The night title on English Home may run 24px into the gap: in the drawings from 1101px because they are zoomed from there, in the build from 1280px.
- A value changes: change it in `system.py`, copy `--theme` into `DESIGN.md`, run the checks, make the boards again, then tell the website session.
- For the build: `DESIGN.md` has the rules, and `system.py --trial <folder> --fluid` writes working pages that hold from 320 to 1920 px, to compare with.
- Before going live: test on a real phone and in Safari and Firefox.

## Files (all mine, `.impeccable/design-system/`)
- `tools/system.py`: **the only source of the values.** `--trial <folder>` writes the 22 pages with the system applied; add `--fluid` for the working pages that hold at every width. `--css` prints the change layer, `--theme` the Tailwind block for `DESIGN.md`.
- `tools/fluid.css`: how the pages behave between and beyond the drawn widths. For the build, not for the drawings.
- `for-the-pages.css`, `for-the-pages-gaps.txt`: what the website session got.
- Checks, each takes a folder with pages: `widths.mjs` (sideways scroll, text outside, overlap, tap areas; `ROOT=20px` tests bigger letters), `focus.mjs` (rings 3 to 1), `seams.mjs` (thin lines between sections), `worst.mjs` (long words, missing things), `part-sizes.mjs` (size of every part).
- Boards: `boards.py`, `part-pictures.mjs <pictures folder> <working pages>`, `worst-pictures.mjs`, `board-check.mjs`, `canvas-index.py` (adds only the `system` entries and stops if anything else would change).
- `canvas/project/`: boards and pictures as sent. `canvas/canvas-sent.json`: the index as sent, never to be sent again. Read a fresh one first.
- `choice/`: the answered choice page. The six boards of the proposal are in `.impeccable/review/design-system-proposal/`.

## What was found
Text sizes 51 sets, 9 in the system. Line heights 18, 5. Weights 4, 3. Gaps 51, 11. Corners 5, 2 plus round. Dividing lines 5, 2. Light text at night 7, 2. Speeds 6, 4.
The drawn sizes on 390, 834 and 1440 lie almost on one straight line, so each size is one `clamp()` from 390 to 1440.
On purpose, stays: headline size, hour and light per page; Home's five room names in the sand; the deep brown headline on contacto and dar; the big logo on Home; legal pages without scene.
The seven colours for forms and night are on the canvas page "Colours", board 7, since 25 December, with the same names and values as `DESIGN.md`. The brand session holds them.

## Checked, and not
- Change layer against the finished pages, 22 pages on 3 widths: 65 of 66 within 2% of their length, largest privacidade on tablet 2.2%.
- Working pages: PT at 9 widths from 320 to 1920, EN at 5, with error and thank you states: nothing runs over. The only reports are two links in one consent sentence that lie close together. Focus rings all pass, section edges 0 lines, long words and missing things pass. Text at 125% passes on every width tried, at 200% on a phone within 2 px.
- Contrast: only the big headlines on dar and contacto are under 3 to 1 (2.0 to 2.9). They were so before.
- The first trial, shown with the proposal, did not have the gaps in it. They were added and tested on 25 December, after jose's yes. Said to jose the same evening.
- Not checked: a real phone, Safari and Firefox (all tests ran in Chrome), the live canvas by eye (it needs a sign-in).
