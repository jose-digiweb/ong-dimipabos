# Handover: the brand

**State on 2026-12-25:** jose accepted the direction of the brand manual ("Yes, this direction"). He accepted the download page in the same look on the same day ("Yes, it's good"), and then the manual's phone and tablet layout ("Yes, it's good"). The client PDF is dropped. His words: "Drop the PDF for now. That PDF, it's not professional at all. It looks like a children's drawing somewhere. We need a proper branding, professional branding. Do all the research you can do to gather information about how to create one, but do it right." Don't bring the PDF back unasked. Nothing goes to the client until he says so.

## The brand manual

`.impeccable/brand/manual/manual.html`, 21 pages of 1920 x 1080, in Portuguese. On the canvas page "Marca" (https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn#page-marca) as "Brand manual 1 · Cover" to "Brand manual 21 · Files" (files `project/manual-01` to `-21`), three to a row.

- **The idea:** "De mim para si", the meaning of the name (Kriol, confirmed by jose). Three traits: Perto, Verdade, Calma.
- **The one graphic element:** the logo's own drawing seen very close (`corte-claro.svg`, `corte-escuro.svg`: the accepted versions without name, lines and motto). Never with text over it, and the name is always on the same piece.
- **Photos in one ink:** dark `#291b1d`, light `#fbf7ee`, so phone photos from different days belong together.
- **Colour amounts:** white and sand 46, brown 30, light blue 10, red 7, green 7.
- **Posters:** 70% picture, 30% words, title left with a full stop, logo bottom right.
- The sunrise belongs to the screens only (website, share picture, Facebook cover).

jose accepted the direction as a whole. He has not commented on these parts one by one, so they can still change: the three traits, the word list, the close crops, the one-ink photos, the colour amounts, the poster layout, the type sizes, the smallest print sizes and the CMYK values.

**How to change it:** edit `brand/manual/make.py` and run it. `make.py 7` builds only page 7, as `_page.html`, for a picture: `tools/shot.sh <_page.html> 1920 1080 <png> 1.5`, then JPEG at 88. Delete `_page.html` afterwards.

**When the website's home page changes:** page 20 shows it. Take new pictures of `mocks/site/index.html` (1440 x 900 at 1, 390 x 844 at 2) into `brand/manual/fotos/site.jpg` and `site-fone.jpg`, then rebuild page 20. Last done on 2026-12-25, after the website's final pass; the files from before are in `review/marca-4/`. Checked again on 2026-12-25, after the design system went into the pages, against the home page as saved at 19:34: the part shown here moved by one or two pixels, which can't be seen at this size, so the pictures stayed. They are older than the page on purpose. Next check: when `mocks/site/index.html` changes after that time.

**Typeface in the pictures:** `tools/shot.sh` could take a picture before Rosario had loaded (fixed on 2026-12-25). All pictures of the brand on the canvas were checked that day and are in Rosario. It could also leave out a rectangle of the page. Since the evening of 2026-12-25 it takes two pictures and keeps one only when they match. If they never match it gives an error and leaves no picture, so check that the file exists.

**Checked:** every page looked at; facts against `PRODUCT.md`; text and background pairs at least 4.5:1; every file it names exists. Clear space, circles and sizes are measured from the logo file.

**Not checked:** a native Portuguese reader; a printer's proof; an embroidery sample. It has no English version.

**Permission for photos:** the manual says people must agree in writing first. Nobody has confirmed that for the photos it uses: the woman with the chairs, the people at the container, the woman in front of the mattresses (small, page 10) and the portrait of the coordinator. Settle that before the manual leaves this Mac.

## The manual on a phone and a tablet

Asked for by jose on 2026-12-25 ("Yes, do it"). Made and accepted by him the same day. On the canvas page "Marca", under the download page, as "Brand manual · phone" (4 boards) and "Brand manual · tablet" (3 boards), files `project/manual-phone-1` to `-4` and `project/manual-tablet-1` to `-3`.

- **Same link:** `brand/manual/manual.html`. From 1100 px wide it shows the 21 wide pages, now scaled to the window. Under that it shows one long page: cover, index, then sections 3 to 21. The section name and a link back to the index stay at the top.
- **Where it lives:** `brand/manual/fone.py`, run by `make.py`. It takes the texts from the wide pages, so change them only in `make.py`. If a text it looks for is gone, the build stops and names it.
- **For the boards:** `tools/shot.sh` at 390 (x2) and 834 (x1.4), window 24000 high, with `.cv{min-height:844px!important}` (1112 on the tablet) in a temporary copy. Cut at the section starts; a board can be 8000 px tall at most.
- **Checked:** 834, 390 and 320 wide: nothing runs off the side; tap targets at least 44 px; no text of the wide manual is missing; every file it names exists. The wide pages are the same as before, pixel for pixel, at 1920.
- **Not checked:** Safari and a real phone. The example letter is a picture of a full A4, so its text is small on a phone (people can zoom).
- The files from before: `review/marca-5/`.

## What the research said

- Order of work: research, what the brand stands for, look, trial on real things, rules and files (Alina Wheeler, https://www.logodesignlove.com/brand-identity-process).
- Twelve official brand books measured: 12 to 75 pages, 34 in the middle. All name a contact, 11 of 12 show the logo versions and a page of mistakes. Only 2 cover photography and 3 cover writing (https://unrealmango.com/blog/brand-guidelines-examples/).
- Shelter: clear space from the logo itself, sizes in mm and px, red only to carry a message (https://design.shelter.org.uk/digital-framework/brand-guidelines-introduction).
- Turning Point, an addiction charity: one strong colour in small amounts, one shape from its own mark, people shown strong (https://www.davidcarrollandco.com/projects/turning-point/).
- Words: Dianova Portugal (https://dianova.pt/poderdaspalavras/) and NIDA. Photos: https://careforafrica.org.au/ethical-decision-making-framework/.
- Tree Aid 2026 kept what supporters know and put people in the photos. Read only as search results.
- Could not be read: IFRC, WaterAid, UNHCR, UNICEF, Bond.

## The download page

`.impeccable/brand/marca.html`, in Portuguese. On the canvas page "Marca", under the manual, as "Download page · computer", "· tablet" and "· phone" (files `project/download-1440`, `-834`, `-390`). Rebuilt in the manual's look and accepted by jose on 2026-12-25.

- **Its one job:** the right logo file, fast. The rules live in the manual. Order: opening with one button for everything, four uses with the real file as the picture, the six versions with a Grande / Pequeno switch, three rules, the manual, contact and credit.
- One close crop of the logo per piece, so only the opening has one. The only photo is the bicycles, because nobody is in it.
- Text and layout: `tools/brand-page/make.py` and `marca.css`. Running it also builds `brand/logotipo-dimipabos.zip`. File sizes on the page are read from the files.
- The four small manual pictures are in `brand/manual/paginas/`: renew them when pages 7, 11, 13 or 14 change.
- For the boards: `tools/shot.sh` at 1440 (x1.5), 834 (x1.5) and 390 (x2), at the page's full height.
- `tools/brand-refresh.py` made pictures for the old page (`brand/imagens/`). The new page doesn't use them.
- **Checked:** 1920, 1440, 834, 390 and 320 wide: nothing runs off the side; every link leads to a file; tap targets at least 44 px; text at least 6.7:1; the switch.
- **Not checked:** Safari and a real phone.
- **Open:** the address of the page.
- The version before it: `review/marca-4/pagina/`. The boards before that: `review/marca-3/`.

## The dropped PDF

`.impeccable/brand/cliente/logotipo-dimipabos.pdf`, source in `cliente/fonte/`. Untouched, still with the look of 2026-12-24.

## What jose has said before

- He asked for "a professional branding" built on the improved logo.
- He dropped the name set beside the symbol: "It doesn't look quite good to me."
- On 2026-12-24 he took all "Marca" boards off the canvas to finish the logo first.
- Older copies: `review/marca-1/`, `review/marca-2/`.
