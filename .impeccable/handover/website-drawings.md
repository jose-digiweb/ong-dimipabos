# Handover: the website drawings

State on 2026-12-25, evening, after the final pass and with the design system applied: the design is polished and ready for the build. Facts about the organisation, its rules and what may be claimed are in `PRODUCT.md`; read that first. This file holds only what `PRODUCT.md` does not.

## What exists

- 11 pages, clickable, in Portuguese (`.impeccable/mocks/site/*.html`) and English (`.impeccable/mocks/site/en/*.html`): home, sobre, centro, dar, ajudar, parceiros, contacto, 404, privacidade, termos, cookies. Each has a phone, a tablet and a desktop layout.
- Beside the pages: every form state, a sheet with every control, and the three emails the organisation gets. See "States".
- They are drawings. No site code has been changed. jose asked for the build once, then said "only design for now" and "Keep to the drawings".
- The idea: "Um dia de cada vez", one day in Bissau from dawn to night. Each page has its own hour, and its headline stands on the horizon. The full direction is in `.impeccable/surfaces/src-pages-locale-index-astro.md`.

## What jose has said

- He turned down four loud graphic looks before this one, then: "I like this idea and the direction."
- No person in the opening: "featuring her like that makes the organization not look so professional".
- On an earlier hero: "weak", and the idea "could be built a bit more thoughtful and more attention to details". The drawn sunrise answered that.
- "Yes, carry it on" after the home page, and "Yes, do the rest" after the centre, give a day and about pages.
- He has accepted four pages: home, centro, dar and sobre. On 2026-12-24 he agreed to one change each on contacto, parceiros and ajudar ("Draw all three"). They are drawn and he accepted them the same day ("They do look good, yes"). The same day he said yes to the rest ("Yes, do that"): the sunset frame on sobre, the tablet list on privacidade, and 404, termos and cookies as they are. So all 11 pages have his answer.
- Drawn that day, in both languages and at three widths:
  - contacto: Cesaltina in a rounded frame with the sunset, above the phone and WhatsApp lines. The treatment notice became a full-width strip under both columns (on the phone it stays between contacts and form).
  - parceiros: a photo of the open container (`public/images/gallery/13.jpeg`) beside "Em troca". The wheelbarrow now also ends the headline on the phone, so that headline is smaller there.
  - ajudar: the next seven days as links to the calendar with that day chosen, a drawn building site at dusk for companies, and "Dinheiro, mais tarde" smaller.
  - sobre: Cesaltina in the same sunset frame as on contacto, beside her name on desktop and tablet, under it on the phone. Her cut shoulder sits on the frame's right edge, so keep the photo there. The line she stood on is gone.
  - privacidade: links of two lines in the list of contents have space around them.
- He accepted the palette from the logo on 2026-12-24 ("Yes, use it", to the logo session). It is in all 22 pages, see "Colours" below.
- On 2026-12-25, about the finished pages on the canvas: "It looks good. Do a final pass, refine everything, polish everything, and make sure we have everything, all the pages state hidden states, hidden page, basically everything once the designing it's Polished and ready, let me know." That pass is done, see "The final pass". He has not commented on its result yet. The same day he accepted the design system, to the session that made it ("Yes, tidied"). It is in all 22 pages, see "The design system in the pages".
- On 2026-12-24 he asked to review on a canvas: "like this is hard for me to review", he had to scroll up in the chat for the right screens and could not tell which was the last.

## The review canvas

- https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn ("DI MI PA BÔS website", private to jose). Three canvas pages: Português, English and States. In the first two, one column per website page: desktop on top, tablet and phone below. States holds the open menu, the form states on phone and desktop, the thank-you pages, the control sheet and the emails, in Portuguese only.
- Show him work there, not as pictures in the chat. It holds only the latest version: replace a picture, never add a second version beside it. When he has to choose between options, show them side by side on a choice page in the browser, as Impeccable does, with a picture per option and a way to pick. Only the picked one goes on the canvas.
- Every reply about a design gives the canvas link and the names of the boards that changed (`session-rules.md`).
- Boards are pictures of the drawings, because the skies and water are too heavy to run 66 times. The HTML files stay the source. Text can't be edited on a board: he comments, the page changes, the picture is replaced.
- Cards above the columns: green is accepted, orange is a question for jose. Change them when he answers. All are green now.
- To renew a page after a change (in `.impeccable/tools/`):
  1. `bash canvas-heights.sh`, if its height may have changed.
  2. `bash canvas-pictures.sh <folder> .impeccable/tools/canvas-heights.txt contacto en/contacto` for the pages that changed (no names: all, about 50 seconds).
  3. Send the new pictures over `project/pictures/<same name>`. Up to about 19 MB in one go: 28 MB was refused on 2026-12-25.
  4. If a height changed: read `project/canvas.json` from the canvas first, then change only that board's `h` there. jose may have moved things.
  5. States: `python3 states-pictures.py <folder>` makes those pictures from the pages (canvas names `estado-<name>-<width>.jpg`), `python3 control-sheet.py` rebuilds the control sheet from `dar.html`. `.impeccable/review/site-11/board.py` laid out the page; don't send its `canvas.json` again.
  6. `.impeccable/review/site-12/canvas-send.py` is how all boards were renewed at once: it changes only our own boards in a fresh `canvas.json`, stops if anything else would change, and splits the pictures in parts of 17.5 MB.
- A board that is 1 px higher or lower than its picture was left alone on purpose.
- The logo session keeps its own canvas pages ("Logo", "Colours", "Marca") in the same file. Never touch them, and always start from the live `canvas.json`: a send on an old version is refused.
- `canvas-boards.py` made the first layout. Don't send its `canvas.json` again: it would undo what changed on the canvas since.

## Colours

Values and rules are in `colours.md`; the logo session holds them. How the pages use them:

- `--ink` is brown `#423235`: text, lines, silhouettes, selected choices. Button text is the same brown.
- Deep brown `#291b1d` where the brown is too faint: on home the sections `.goods`, `.aft` and `.dusk`; the big headlines on contacto and dar, which stand against dark hills; the menu on dar's thank-you screen.
- Deep blue `#0f2a36` is left in one place, the treatment notice on contacto, because it is a dark area.
- Quiet text is `#655655` and the borders of fields `#766865`: the brown mixed with sand. They replace two cool greys and are not in the palette.
- Errors: `#9d1a0c` on `#fde5e0`. No page has a "good news" message, so the green pair is not used.
- On the tablet home the light part of the sunset lasts longer, so the phone and email rows can be read.

## The header

jose chose "B, the logo as sun" on 2026-12-24, with the logo session. Values per page are in `logo.md`. It is in all 22 pages:

- The logo stands in the middle (on the phone on the left, see below), on a disc in the page's own light (`--disc` on `header .lg`). The glow is `.halo`, a layer behind the headline. The drawn suns and moons are gone from the files. The light on the horizon stays on home, contacto, dar and ajudar.
- Home has the full logo below the menu, the small one on the phone. Every other page has the small one.
- After sending, the disc follows the sky: contacto becomes the moon, dar the day sun.
- On 404 and home the light on the water moved under the logo.
- Checked: the open phone menu, the English pages, the thank-you screens, and widths of 320, 360, 390, 430, 700, 701, 768, 820 and 1101 px. Also the short Safari screen (390 x 664) and the smallest phone (320 x 568), on the pages and the open menu. The two menu lines stand out 5:1 or more on every sky.
- Desktop and tablet, since 2026-12-25 (jose, to the logo session: "Yes, use that for desktop and tablet"): four links in the header, no "EN". Sizes, colours and movement of the switch are in `logo.md`, "Language switch".
  - The switch is `.ls` inside `.water`, the first thing in `.say`. In English it also has the class `isen` (first `r`, which clashed with the form columns on contacto, dar and parceiros and pushed "EN" out of its track; fixed here and in the logo session's `sol.py`). The code letters are `lcp` and `lce`. On centro and parceiros it has `land`: one shadow, no ripples.
  - Its links go to the same page in the other language. The globe crossing the track on a click is not drawn: it needs a page transition in the build.
  - After sending, its sun follows the sky, like the logo: the moon on contacto, the day sun on dar.
  - Footer: the logo for dark backgrounds, Parceiros in the second list, the switch after Cookies, not on 404.
  - On parceiros "Ajudar" stays underlined in the header, because that page belongs to it.
- Phone (700 px and narrower), since 2026-12-25: B, "the sun on the left". jose chose it from three on the canvas ("B home is the best option."). In all 22 pages:
  - The small logo is the sun on the left, in line with the headline: 144 px on home, 86 px elsewhere. Two lines on the right open the menu, without a ring or the word "Menu" (screen readers hear it).
  - The open menu has the same sun, four links and the yellow button, no language link. Its cross sits exactly where the two lines were.
  - The switch stands under the yellow button, on the left of the second link. On ajudar, dar and parceiros there is no second link, so it stands alone. After sending it moves beside the last link (`.done .say .water`), or it would run into the shore on dar.
  - Footer as on desktop, with the small logo (`.lgf.fm`).
  - The light in the sky, on the water and in the home headline moved left with the sun.
- Icons and share picture: jose accepted them on 2026-12-25 ("Yes, use them", to the logo session). The browser tab icon in all 22 pages is `brand/icones/icone-separador-32.svg`, inline in `<link rel="icon">`. The other icons and the two share pictures (`brand/social/partilha-pt.jpg`, `partilha-en.jpg` for the English pages) are not in the drawings. Which file goes where in the build is in `logo.md`, "For the build".

## The final pass, 2026-12-25

Backup of all 22 pages before it: `.impeccable/review/site-11/antes/`, with the scripts beside it (`polish.py` builds all 22 pages from that backup). What changed:

- Photos: the wooden pole that seemed to stand on a head in the unloading photo is shorter, and the pale rim around Cesaltina's hair is dark. Old and new are in `site-11/img/`. The build must use the new ones, not the originals in `public/`. No person was changed.
- Arrows that leave the site are drawn, not typed, because the typeface has no such arrow and each device showed its own. Class `ne`.
- One look for all text links, own checkbox, `text-wrap: pretty`, a disc behind each calendar day.
- Line breaks: `br.br` works on the phone only, `br.bd` everywhere but the phone.
- Home headline: "A Guiné-Bissau precisa de um centro especializado em dependência química. Vamos construir o primeiro." / "Guinea-Bissau needs a specialised centre for chemical dependency. We are going to build the first." It says "specialised", the client's own word, because of question 3 below.
- English menu: "How to help". Footer line: "Quer dizer “de mim para si” em crioulo. ONG em Bissau, desde 2021." / "It means “from me to you” in Kriol. An NGO in Bissau, since 2021." It is not on the legal pages.
- Legal texts: small language corrections only (months in lower case, "a pedido", "apply to volunteer", "these analytics do not require"). Port them to `messages/`. What they say has not changed.
- Smaller English phone headlines on dar, centro and contacto, and the Portuguese one on dar, for room under the logo.
- When a form has errors, focus goes to the first field, day or choice that needs an answer.

## The design system in the pages, 2026-12-25

The values belong to the design system session: `DESIGN.md` and `.impeccable/handover/design-system.md`. Only its source, `.impeccable/design-system/tools/system.py`, sets them. In the pages:

- Backup of all 22 pages before it: `.impeccable/review/site-12/antes/`. `python3 .impeccable/review/site-12/apply.py <folder>` builds the pages from that backup again. It uses the copy of `system.py` beside it: copy the new one there first if the values change.
- Gaps are changed where they stood in the styles. Everything else is one block at the end of the styles, "design system, 25 December 2026": nine text sizes (`--t-…`), corners 12 px and 6 px (`--r`, `--r-s`), dividing lines, field borders, light text at night, focus rings.
- One difference with `system.py --trial`: the drawings have one fixed size per layout (1440, 834, 390) instead of a size that grows with the window, because a drawing is zoomed as a whole. The build uses the growing sizes from `DESIGN.md`.
- The night title on the English home may run 24 px into the gap beside it on desktop, or it breaks into three lines. The system starts this at 1280 px; in the drawings it starts at 1101 px, where their desktop layout starts (`apply.py` does this).
- The design system session compared all 22 pages with its own result on 2026-12-25: they match, and its checks of section edges, focus rings and widths pass.
- What you can see: rounded photos on home, slightly smaller headings on centro and ajudar, larger day numbers in the calendar on the phone, a few gaps. Page heights changed by about 2% at most.
- Changed by us on top of it: the error under the calendar on dar fits its text, like all other errors. It was a bar over the full width.

## States

Drawn in the final pass of 2026-12-25 (jose: "make sure we have everything, all the pages state hidden states, hidden page"). Add these to the address of dar, contacto or parceiros, in both languages:

- `#erros` fields missing, `#spam` the Cloudflare check needs a person, `#enviar` sending, `#falhou` not sent, `#fim` thank you, `#semjs` JavaScript switched off. On dar `#enviar` also shows three chosen days. In the drawing, sending takes 1.6 seconds and then ends in the thank-you screen.
- Sending: the button turns pale, a small sun rises over its line, the fields fade to 75%. With reduced motion the sun stands still.
- Not sent: a pale red panel right above the button, which becomes "Tentar de novo". Everything that was typed stays. One panel, four reasons. The drawing shows the first:
  - no connection: "Parece que está sem internet." / "You seem to be offline."
  - our side (`email_failed`, `storage_failed`, `unknown`): "O problema é do nosso lado." / "The problem is on our side."
  - `rate_limit`: "Estão a chegar muitos pedidos. Espere uns minutos." / "A lot of requests are coming in. Wait a few minutes."
  - `turnstile`: "A verificação contra spam não passou." / "The spam check did not pass."
  - each ends with "O que escreveu continua aqui." / "What you wrote is still here."
- Spam check: only appears when Cloudflare wants it (`appearance: 'interaction-only'`). The dashed box holds its place, 300 x 65 px, above the button. Use its light theme.
- Press, hover and focus are in all 22 pages, block "press and hover" at the end of the styles. Hover only with a mouse. The sheet `.impeccable/mocks/estados/controlos.html` shows every control in every state.
- Emails to the organisation: `.impeccable/mocks/email/pedidos.html`, one layout for the three forms, always in Portuguese, with the language the person wrote in at the bottom. People who send a form get no email, as today.
- There is no cookie notice, because the site sets no cookies that need one, and no "something went wrong" page, because every page is a ready file: only a form can fail.

## How the files work

- Every page is one standalone file with its styles, drawings and pictures inside. There is no shared stylesheet, so a change to the header, footer or menu has to be made in all 22 files. The scripts that generated and changed them were temporary: the HTML files are the source now.
- The logo is defined once per page as two symbols: `#lr` (full round logo: home header on desktop and tablet) and `#lp` (small version: every other header, and the phone menu). They are copies of `brand/logo/logo-redondo.svg` and `brand/logo/logo-redondo-pequeno.svg`. Sobre also draws the symbol large (`.sim .lgf`), a copy of `brand/logo/simbolo.svg`. All three hold the final logo since 2026-12-24.
- A small script at the end of each page scales the 1440, 834 and 390 layouts to the window. Between those widths the page is scaled, not fluid.
- Forms react (errors, thank-you states) but send nothing. Add `#erros` or `#fim` to an address to see them, or one of the others under "States".
- The pages as they were before the changes of 2026-12-24 are in `.impeccable/review/site-4/antes/` (already with the final logo), the pictures beside it. All 22 pages just before the logo was renewed are in `antes-do-logo/`. Sobre and privacidade before their last change are in `.impeccable/review/site-5/antes/`. All 22 in navy, before the brown, are in `.impeccable/review/site-6/antes/`. All 22 before the final pass are in `.impeccable/review/site-11/antes/`, and all 22 before the design system in `.impeccable/review/site-12/antes/`. All 22 with the old header are in `.impeccable/review/site-7/antes/`, all 22 before the language switch in `.impeccable/review/site-8/antes/`, all 22 before the new phone header in `.impeccable/review/site-9/antes/`, and all 22 before the new tab icon in `.impeccable/review/site-10/antes/`. The footer logos are copies of `brand/logo/logo-redondo-fundo-escuro.svg` and `logo-redondo-pequeno-fundo-escuro.svg`.

## Checks

- **The typeface can be missing in a picture.** Rosario comes from Google Fonts. Until 2026-12-25 `shot.sh` did not wait for it, so 14 of the 66 page pictures of the final pass showed a substitute typeface on the canvas: 13 of Portuguese pages and Contact on the phone in English. The States pictures were right. All were replaced that evening. Now `shot.sh` keeps a page blank until Rosario is there, tries up to six times and then stops with an error. The height, page, contrast and state tools check it too (`font=1` in `check-pages.sh`). It needs internet. Earlier measurements may have been taken in the wrong typeface; everything was measured again on 2026-12-25.
- `python3 .impeccable/tools/check-contrast.py [page ...]` measures all text against the pixels behind it, with the error and thank-you states (`contacto#erros`, `dar#fim`). Name a few pages at a time to keep it quick. Today it only lists the big headlines on dar and contacto, where it reads the hills at the letters' feet. "Até breve." can show up when it catches the sun moving, and a chosen subject when it catches the colour changing. Run on all pages with their error and thank-you states on 2026-12-25, after the design system.
- `bash .impeccable/tools/check-pages.sh` checks all pages at three widths in about a minute. Today it flags one thing: a decorative photo 6 px past the edge on the tablet home page, with no sideways scroll.
- `bash .impeccable/tools/shot.sh <file> <width> <height> <out.png> [ratio]` takes a picture of a page.
- `shot.sh` shows the footer over the open menu on the phone 404 page. That is the tool's frame, not the page.
- **A part of a page can be missing in a picture.** Chrome sometimes takes it before everything is painted (found by the brand session). `shot.sh` now takes two pictures and keeps one only when they match. On 66 pages that caught three incomplete ones. All pictures on the canvas were compared with a second set on 2026-12-25: none has a missing part.
- `python3 .impeccable/tools/check-320.py` looks for sideways scroll at 320 px, with the error states: none in 28 views.
- Tap areas at 390 px: menu 44 x 44, language switch 90 x 64, footer switch 74 x 44. The drawings shrink as a whole on narrower phones, so at 320 px the menu and the footer switch are 38 px high. In the build, keep them at 44 px on every phone.
- Not checked: Safari, real phones and tablets, how heavy the water and cloud effects are on a cheap phone, and the English by someone who knows the organisation.
- The app's Browser pane blocks the typeface (Rosario, from Google Fonts), so don't judge a page there. jose reviews on the canvas, not in the HTML files.

## Open questions for the client

1. Where should people who need treatment now be sent? The contact page only says the centre is not open.
2. Can someone help for a single day, and must they be in Bissau? The calendar depends on it.
3. Is it true that the country has no other treatment centre? Press reports from 2008 and 2009 describe one, Desafio Jovem, near Quinhamel, about 30 km from Bissau. VOA called it the only one in the country. Read only as search extracts, and it is not known whether it still runs. So the site says "the first specialised centre". If it still runs, ask whether "first" can stay.
4. Do the people in the photos agree to be shown, and are the captions right? They were written from what is visible.
5. The partnership page promises companies they will hear what was done with what they gave. Will the organisation do that?
6. The forms ask consent only for contact about the request, not for general news as today. Is that enough? (The partner form has a line instead of a tick, like the live site.)
7. Is Cesaltina happy to be the named contact?
8. The legal pages are the client's published text and no longer match the forms. The privacy page doesn't name the company, subject, days and area the forms ask for. Its section 4 says "Sub-processors" where "Processors" is probably meant. The cookies page names a language cookie the site doesn't use. The address names the country twice ("Guiné-Bissau, República da Guiné-Bissau"). May these be corrected?

## For the build, later

- The live site still says "10% da Construção Concluída" and still shows the "Maria" quote (`messages/pt.json`, and the English file).
- Two addresses use a dead domain, `dimipabos.org`: `src/lib/data/projects.ts:21` and the contact page, `src/pages/[...locale]/contato.astro:35`. The orchestrator has this one.
- "Projetos" goes away as a page; its address should lead to the centre page.
- Old addresses and where they should lead (308, in `public/_redirects`, also under `/en`): `/projetos` and `/projetos/*` to the centre page, `/como-ajudar/voluntario` to dar, `/como-ajudar/parceiros` to parceiros, `/contato` to contacto if that address changes. `/como-ajudar/doar` must stay live and answer 200 (`docs/donations-hold.md`), so give that address to ajudar or keep a page there.
- The forms change: dar asks for days and an area, contacto for a subject from four choices, and phone is asked only on dar and parceiros. The database, the checks and the emails in `src/` still have the old fields.
- Today a form whose request was saved but whose email failed says "failed", so people send it twice. Once it is saved, show the thank-you screen.
- Keep the limits of today: name, company and subject 120 characters, email 254, message 2000. Fields need `maxlength`, `required` and an error tied to the field (`aria-describedby`, drawn).
- Without JavaScript the panel of `#semjs` goes in a `<noscript>`, because the calendar and the sending both need it.
- The email's logo must be a hosted PNG: mail programs don't show SVG.
