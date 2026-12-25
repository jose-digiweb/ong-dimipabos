# Handover: the logo

**The logo is a set of versions, accepted by jose on 2026-12-24** ("Yes, that's the set"). The round drawing he accepted earlier that day did not change. The brand page session (`local_e5bc9887-ee45-46a2-b9b2-05355a0f14a0`) made the versions and holds the logo now.

- Canvas page "Logo": https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn#page-logo. Boards 1 to 6 are the versions, then the small version, the icon, the white version beside a plain inversion, and which version goes on which background.
- Files in `.impeccable/brand/`: `logo/` (SVG), `pdf/` and `png/` (2000 px, transparent). Versions 1 to 4 and 6 are solid outlines only, no masks and no strokes, about as many points as the original. Rebuild them with `bash .impeccable/tools/logo-versions/make.sh <folder>`, which reads the round logo and the small one in `brand/logo/`.
- `logo-redondo-castanho-1cor` looks the same as the older `logo-redondo-1cor`. Since 2026-12-25 the brand page no longer links to the older file. Drop it once the client PDF is renewed too.

| Version | File ending | For |
| --- | --- | --- |
| 1. Full colour, light | `-fundo-claro` | white and light backgrounds, no disc |
| 2. Full colour, dark | `-fundo-escuro` | dark backgrounds: brown faces in a white outline, name and motto white |
| 3. Black, red heart | `-preto` | light backgrounds where the full colours are too much |
| 4. White, red heart | `-branco` | dark backgrounds, dark T-shirts, bright green |
| 5. On a disc | the existing `logo-redondo.svg` | photos, busy backgrounds, and light blue, where the side lines disappear |
| 6. One real ink only | `-preto-1cor`, `-castanho-1cor`, `-branco-1cor` | stamps, engraving, one-ink print, and white on a red background, where a red heart would disappear |

Each has a small version (`-pequeno`) for under 120 px or 35 mm. Under 56 px the name can't be read: use `icone.svg`.

What jose said on 2026-12-24 about the versions:
- "We have the normal logo, and then I believe we'll have a white logo that fits dark backgrounds, and dark logos that fits white backgrounds."
- The background may adapt: "It's not like the white background is part of the logo."
- "What probably should stay white is the other hand and the brain." So both are solid white in versions 1, 2, 4 and 5. Versions 3 and 6 leave them open, so there they are the colour of the paper.
- **"I think the heart should always be colored."** So the heart is red in versions 1 to 5. Version 6 is the only exception. The files from before this are in `.impeccable/review/logo-versoes/antes-coracao-vermelho/`.
- "We need proper vectors."
- The logo comes first. "The colors and designing system, they deserve their own space."

The white version is not a plain inversion: that turns the faces white and swaps the light and the dark hand.

Read the "Brand Commitments" part of `PRODUCT.md` first.

## What exists, all in `.impeccable/brand/`

- `logo/logo-redondo.svg`: the round logo, the only logo. Redrawn on top of the original. A one-colour version sits beside it, with real gaps instead of white, so it can be printed in one colour on any background.
- `logo/logo-redondo-pequeno.svg`: the same logo for under 35 mm or 120 px (phone header, business cards), with a larger name, fewer and thicker lines, and no motto. Accepted by jose on 2026-12-24.
- `logo/simbolo*.svg` (without the name) and `logo/icone.svg` (browser tab: faces, brain and heart).
- The same in `png/` and `pdf/`, plus `icones/` (tab and phone icons) and `social/` (profile picture, Facebook cover, share images).
- Set aside, not deleted: the versions with the name beside the symbol, in `.impeccable/review/nome-ao-lado/`, and all files from before the hands were corrected, in `.impeccable/review/logo-maos/antes/`. The two pictures jose decided on are in `.impeccable/review/logo-maos/`.
- The originals: `public/icon.png` (the sharpest, best to compare with), `src/assets/dimipabos_logo_2.webp`, `src/assets/dimipabos_logo.webp`.

## The logo in the website header: the logo is the sun or the moon

jose chose B on 2026-12-24 ("B, the logo as sun"). Canvas page "Header": https://claude.ai/artifact/2J5XBywBc8kCqxwwrnHoqn#page-header. The website session (`local_c4e92da8-0160-4069-95d4-4d123b4a0503`) draws it on all 22 pages. Once that is done, the Header page can go: the canvas holds each thing once.

- **One light in the sky.** The logo stands on a disc in the colour of the page's own light, with that page's glow round it. The drawn sun or moon goes on every page, home included. The glow on the horizon (index, contacto, dar, ajudar) stays. The disc takes the place of the white one, brain and light hand stay white.
- **Disc and glow:** index `#fff4d2` `#ffe0a0`, sobre `#fff8df` `#fff1c0`, centro `#fff3d0` `#ffe2a0`, parceiros `#fffbe9` `#fff4cc`, contacto `#ffefc9` `#ffc890`, dar `#ffeccb` `#ffc890`, ajudar `#f6ecd8` `#cfc6de`, 404 `#f7eecb` `#a9c8d8`, legal pages `#fffaf0` `#fff4d8`. Footer logo disc `#f3eee0`.
- **Sizes, home:** the full logo with the motto, below the menu. Computer 250 px, 104 px from the top. Tablet 164 px, 86 px from the top. Phone the small logo, 144 px, 42 px from the top.
- **Sizes, other pages:** the small logo in the menu line. Computer 150 px, tablet 122, phone 86.
- **Menu:** Sobre and O centro left of the logo, Ajudar and Contacto right, EN at the far right. White on index, contacto, dar, ajudar and 404. Deep brown `#291b1d` on sobre, centro, parceiros and the legal pages. Measured at 4.7:1 or more on the eight scene pages and termos, at three widths.
  **To be replaced once jose accepts the section below:** he rejected the word "Menu" on the phone and the "EN" in the corner on 2026-12-24.
- **Order of the layers:** sky, glow, headline, menu and logo. The glow is its own layer behind the headline. Above it, it washes the letters out.
- **Home headline:** the warm light in the letters moves under the logo, and the light on the water too, only its top part so it stays out of the text.
- **After sending a form** the disc follows the sky: contacto turns into the moon (`#f7eecb`, glow `#a9c8d8`), dar into the day sun (`#fff8df`, glow `#fff1c0`).
- **404:** the moonlight on the water also moves under the logo.
- **Done:** the website session drew this on all 22 pages and renewed all 66 boards on 2026-12-24, still with the word "Menu", the "EN" in the corner and the white disc in the footer and the phone menu. The pages are the source now, not the script below: there the 144 px phone logo applies to the header only.
- Script: `.impeccable/review/logo-cabecalho/make.py`. Run it from an empty folder: `python3 make.py sun index,sobre`. It reads `mocks/site/` and writes copies, never the originals.
- Not chosen: A, the logo straight on the sky (`make-choice.py`, `f2`). Dropped: the white disc, a white bar, a sand bar.

### Header, footer, icons and share picture: accepted on 2026-12-25

Canvas page "Header, footer, icons". All of it accepted on 2026-12-25. `.impeccable/review/logo-no-site/make.py` applies the header, menu and footer parts to copies of all 22 pages (run it from an empty folder). The website session has applied it to the pages and boards.

- **Language switch: a small track with the globe as its sun, and the code of the current language. Accepted for desktop and tablet on 2026-12-25 ("Yes, use that for desktop and tablet"). The phone header was drawn again after "the mobile still looks awful. The menu and the language switch, plus the sun in the middle, it just doesn't look good".** History: jose rejected "English" as a link beside the pages ("Why does the English look like a page?") and liked the small sun switch best of three. He asked for no words and less attention ("It's just a small tool"). A line globe dipped in the water was lovely, but "it doesn't look like a globe" and not "a clickable thing". A round button with a whole globe looked good, and he asked for the current language's code in it, "language code only", as part of the theme.
- **On the pages since 2026-12-25:** the website session put the switch, the four-link header and the new footer in all 22 pages for desktop and tablet and renewed those 44 boards; the phone there is unchanged. After a form is sent the switch's sun follows the sky, like the logo (moon `#f7eecb` on Contacto, day sun `#fff8df` on Dar). In the footer its box is 44 px high with the 38 px track centred. Parceiros keeps the line under Ajudar. The desktop and tablet boards on "Header, footer, icons" (header-1 to 5, 10) now repeat Português and English: taken off on 2026-12-25. Still there: Phone open menu (the only board that shows it, keep it), the switch close up, the icons and the share picture. `mocks/site` has the switch now, so `sol.py` and `fone.py` only work on the frozen copy from before.
- **For the code:** the English state has the class `isen` and the letters `lcp` and `lce`. The first names clashed with the forms on Contacto, Dar and Parceiros (fixed in `sol.py`, the website session was told).
- **How it works:** in Portuguese the globe sits on the left and PT on the right. In English the globe sits on the right and EN on the left. The three ripples under it follow the globe, like the sun's light.
- **On a computer and tablet:** track of 88 x 46 px, 1.5 px line, 10% white inside. The globe's disc is 37 px in the page's sun or moon colour, without glow, the globe deep brown with Africa in the middle. Code 19 px semibold. Lower left of the scene, centred on the yellow button. On the earth pages (O centro, Parceiros) one shadow instead of ripples. The header keeps its four page links: Sobre, O centro | Ajudar, Contacto.
- **Its movement:** pointing at it leans the globe 3 px to the other side, turns its disc white and shows the other language's name beside the track (200 ms, `cubic-bezier(.23,1,.32,1)`). On a click the globe crosses the track (240 ms, `cubic-bezier(.77,0,.175,1)`) and the page changes. By keyboard it gets a ring and the name. With reduced motion nothing moves. Screen readers hear "PT. Read in English" or "EN. Ler em português". The two languages are separate pages, so the crossing needs a page transition when it is built; without one the globe is simply on the other side.
- **On the phone:** the same track, 44 px high, at the top left, opposite the round menu button, also while the menu is open. The menu has no second switch. No name beside it.
- **Footer:** the same track, 38 px high, in the small line after Cookies. Not on 404, where the scene's switch is right above it. The footer's second list is Contacto, Parceiros, Facebook. Privacidade, Termos and Cookies have no scene, so on a computer the footer is their only switch.
- **Files:** `.impeccable/review/logo-lingua/sol.py` (all 22 pages; needs `earth.py`, `lang.py` and `shots.py` beside it). Superseded there: `botao.py` (round button), `globe.py` (dipped line globe) and `escolha.html` (the choice page).
- **Compared and not used:** the code standing on the water with its reflection (looks like a mistake that small), beside the button (loose), in a small moon badge (too small to read), in a filled long button (clear, but heavier and no sun that moves).
- **Checked:** text contrast on 102 views of all 22 pages (only the known big headlines of dar and contacto are listed), PT and EN on 42 views of 14 pages and states, sizes 1440, 1280, 834, 820, 390, 360 and 320. At 1280 x 720 the switch on the home page is cut by the bottom of the window, like the yellow button. Not checked: Safari, real phones, the crossing between two real pages.
- **Phone header: B, the sun on the left. Chosen on 2026-12-25** ("B home is the best option", said to the website session, which draws it on all 22 pages from `fone.py`, version b). In the open menu the cross sits where the two lines are (centre 53 px from the top). On all 22 pages since 2026-12-25, with the open menu and the phone footer; the 22 phone boards are renewed. The website session checked contrast on all pages, the open menu, the thank-you screens and 320 to 700 px. After a form is sent the switch moves beside the last link (in `fone.py` it ran into the shore on Dar). Not checked: Safari and real phones. A grey square in a picture of the open menu at 390 x 844, scale 2, is a fault of the screenshot, not of the page. A and C are off the canvas; their pictures stay in `review/logo-telemovel/img/`, the older boards in `review/logo-telemovel/canvas-antes/`. History of the choice: He said of the pill, the sun and the round menu button in one row: "the mobile still looks awful". Why: three discs of three shapes in one row, the cream globe reads as a second sun, and the pill is twice as wide as the ring. In all three the language switch moves to the water under the yellow button (track 76 x 40 px, tap area at least 44), left of the second link, as on the computer. They were first only on a choice page in the Browser pane and jose did not see them there ("What changed? I don't see it"); on the canvas he chose at once. Choice page: `.impeccable/review/logo-telemovel/escolha.html`; code `fone.py` beside it (needs a frozen copy of `mocks/site` called `base` next to it, and `shots.py`).
  - **A (recommended): four pages around the sun.** No menu button and no open menu. Sobre and O centro on the left, Ajudar and Contacto on the right, 18 px semibold, 44 px rows, the current page underlined. On Home and Contacto the sky darkens a little at both upper corners so the white words pass 4.5:1. Drawn on all 22 pages; contrast measured on 28 pages and states at three widths, looked at on 390 and 320 px.
  - **B: the sun on the left**, lined up with the headline, two thin lines without a ring on the right, an open menu as before.
  - **C: only the sun in the sky**, the four pages in a dark bar fixed at the bottom. Always covers a strip and sits above the browser's own bar.
  - The two entries below describe the version he rejected.
- **Phone:** the language track on the left (see above) and a round menu button of 44 px with a 1.5 px line and two lines on the right. No word "Menu". Screen readers hear "Menu".
- **Open phone menu:** the same track and button in the same place, the button now a cross. The small logo is the sun (disc `#fff8df`, glow `#fff1c0`). The same four links as the header.
- **Footer:** the version for dark backgrounds, no disc. Full logo 200 px (tablet 168), the small one 138 px on a phone.
- **Browser tab icon:** disc `#ffe9ae`. 16 px without folds and with a larger heart, 32 px with four thick folds, 48 px and up the full drawing.
- **Icon on a phone:** faces and hands in their sun on the sunrise sky, full square; the phone rounds the corners.
- **Share picture:** the sunrise with the small logo as the sun, 1200 x 630, in both languages.
- **Checked:** all 22 pages at three widths with the contrast tool. Only the big headlines on dar and contacto are listed, as before. On contacto the tablet glow is smaller (270 px), or two links would be too faint.
- **Tried and dropped:** the four links in a row across the phone (the logo ran into the headline), a floating menu button (covers the page), the language under the logo, and one language in each corner.
- **Icons and share picture accepted by jose on 2026-12-25** ("Yes, use them"). With that the whole page "Header, footer, icons" is settled. The files:
  - `brand/icones/`: drawings `icone-separador-16.svg`, `icone-separador-32.svg`, `icone-separador.svg` (48 px and up), `icone-app.svg`, `icone-app-android.svg`. From them `favicon.ico` (16, 32, 48), `favicon-16/32/48/512.png`, `apple-touch-180.png`, `icone-app-192.png`, `icone-app-512.png`, `icone-app-android-512.png`. Export again with `python3 .impeccable/tools/icones.py`.
  - `icone-app-android` is the same drawing at 92%, so the whole sun sits inside the 80% circle that Android never cuts. It is not on the canvas.
  - `brand/social/partilha-pt` and `partilha-en`, 1200 x 630: the PNG is the master, the JPG (about 110 KB) is for the website, because some apps skip heavy share pictures.
  - The files from before: `review/icones-antes/`. `logo/icone.svg` (white disc) is part of the logo set and did not change.
- **For the build, when jose asks for it:** `favicon.ico`, `favicon-512.png` as the site icon, `apple-touch-180.png`, and in the manifest `icone-app-192.png`, `icone-app-512.png` and `icone-app-android-512.png` with `purpose: "maskable"`. The manifest still has the old blue `theme_color` `#2563eb`. English pages need their own share picture: today `src/lib/seo/constants.ts` has one for both languages. `public/_headers` keeps the icons and share pictures for a year, so give the new files new names or people keep seeing the old ones.
- **Facebook cover: the logo as the sun. Chosen by jose on 2026-12-25** ("B, logo as sun"), knowing that the profile picture shows the same logo right under it. File: `brand/social/capa-facebook.png`, 1640 x 720, Portuguese, headline in the site's brown. The old one is in `review/icones-antes/social/`.
  - Facebook cuts it to about 820 x 312 on a computer (top and bottom) and 640 x 360 on a phone (sides), with the profile picture over the lower left. Everything important stays inside. The sizes come from guides, not from Facebook itself, and it was not tried on the real page.
  - Canvas: boards header-23 to 25. Draw it again with `python3 .impeccable/review/logo-capa/capa.py logo`, then `mock.py logo` for the two crops. Not chosen: the plain sun behind the headline (`capa.py sol`, `capa-sol.png`).
- **Profile picture:** `social/perfil-1080.png` has the current logo on white.

## What jose has said

- "That logo doesn't look good. It's pixelated, doesn't have quality. So we need to reconstruct it."
- The two faces are a man and a woman.
- "Let's not change the logo too much because, remember, it's already being used in other places." And: "I don't want to ask entire rebrand for the organization."
- Include "the other elements they have, the hand and the brain".
- Turned down: a version with a yellow sun and no brain or hands (looked like a rebrand), the name in one long line beside the symbol (too long), the name in two lines beside the symbol (did not look good).
- Then: "Can we try the logo as it was in the optimized one, of course, the one we recreated?" That is the round logo.
- On 2026-12-24, shown the original, the redraw and the redraw with corrected hands, he chose "Final, hands corrected". Asked about sizes below 35 mm or 120 px, he chose "Small version".

## Known differences from the original

- The hands now follow the original: the fingertips meet under the heart, with three fingers behind each thumb. The light hand's outline is still slightly thicker than in the original, so it survives small sizes.
- The small version shows one finger behind each thumb and keeps the thicker eyelash.
- The man's face sits about 1% of the logo's width further in, and the motto runs on a slightly wider circle. Neither shows without laying one over the other.
- Compare by laying one over the other before and after any change.

## Colours

Brown `#423235`, red `#da2e1b`, green `#11a461`, light blue `#a9d9ef`, white disc with a thin `#d5cfcd` rim. The faces are never white. On dark backgrounds use version 2 or 4, on photos the disc.

## If the logo changes

jose accepted this version, so change it only when he or the client asks. Show him any new version on a Design canvas, as `session-rules.md` says. The pictures from the first round are in `.impeccable/review/logo-maos/`. The favicons and `logo/icone.svg` have no hands, so the 2026-12-24 correction did not touch them. The Facebook cover shows the logo since 2026-12-25, so it has to be renewed too.

Export it again to `logo/`, `png/`, `pdf/`, `icones/` and `social/`, rebuild the versions, renew the canvas page "Logo", then tell whoever works on the website drawings and the brand page: both hold their own copies.

## Not done

- The client has not confirmed the redrawn logo.
- Printed colours need a proof.
- The live site still uses the old files.
- The client PDF still shows only the logo on its white disc. The brand page was renewed on 2026-12-25, see `brand-page.md`.
