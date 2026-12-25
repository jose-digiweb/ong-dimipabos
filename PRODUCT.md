# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Supporters in Europe: Guineans living abroad and friends of the cause who give time, goods or money. They arrive from a shared link, Facebook or WhatsApp, often on a phone, and decide in a minute or two whether a small organisation far away is real and worth their effort. Confirmed by jose on 2026-12-21.

Secondary readers, not confirmed as a priority: companies and institutions that may become partners, and people in Guinea-Bissau.

## Product Purpose

The website of DI MI PA BÔS, an NGO founded in 2021 and based in Bissau, Guinea-Bissau. The organisation started by delivering donated goods to people in need, and still does (confirmed by jose on 2026-12-23). It is now also working to build the country's first specialised treatment and rehabilitation centre for people with chemical dependency, planned for up to 20 residents.

The site explains the organisation and the centre, and turns a visitor into a volunteer, a partner or a contact. While donations are on hold, the home page's one action is the volunteer application. Success is a visitor who believes the organisation is real and applies.

## Positioning

The organisation states that this will be the first specialised treatment and rehabilitation centre for chemical dependency in Guinea-Bissau. The claim is the client's own and stays in their words.

The people behind it are named and reachable: one coordinator, a small volunteer team, a phone number and a WhatsApp line.

## Operating Context

- Portuguese is the default language, English lives under `/en`. Both carry the same pages.
- Visitors reach the organisation through three forms (contact, volunteer, partnership), email, a phone number, WhatsApp and Facebook.
- Eleven routes per language: home, about, projects and the centre's project page, three "how to help" pages, contact, three legal pages.

## Capabilities and Constraints

- Astro 7, prerendered, on the Cloudflare Workers Free plan. No paid services, no R2, no CMS. Copy lives in `messages/pt.json` and `messages/en.json`.
- The three forms run as Astro Actions with D1, Turnstile and Cloudflare Send Email.
- Donations have been on hold since 2026-08-01 because the organisation has no bank account that can receive money. `docs/donations-hold.md` is the checklist to switch them back on. The donate URLs stay live at HTTP 200.
- State of the centre, confirmed by jose on 2026-12-21: the land was bought in 2023 and construction has not started. The "10% of construction completed" figure on the current home and about pages is wrong and comes off.
- Gallery photos are resized through Cloudflare Image Transformations, capped at 5,000 unique transformations a month.
- Analytics are PostHog without cookies.
- The footer carries the fixed credit "Website por furtadotech" (EN "Website by furtadotech") on every page.

Open, to confirm with the client:

- Whether "5 active volunteers" and "2+ active partnerships" are current.
- Who the children in the current hero photo are, and whether their families agreed to the photo being published.

## Brand Commitments

- The name DI MI PA BÔS, also written dimipabos. It is Kriol for "from me to you" and can be used openly in headlines and copy. Confirmed by jose on 2026-12-23.
- The logo is already in use elsewhere (the car, among other places), so it must not change much (jose, 2026-12-23). It was redrawn as a vector on top of the original: a man on the left and a woman with an eyelash on the right, one brain, a red heart, one light and one dark hand, the name in red serif letters, blue side lines and the motto in green. This round logo is the only logo, used everywhere: website header and footer, letterhead, car, clothing and profile photo. Below 35 mm or 120 px (phone header, business cards) a small version of the same round logo is used, with a larger name, fewer lines and no motto. The browser tab uses only the faces, brain and heart. On 2026-12-24 jose asked to go back to the round logo because the name set beside the symbol did not look good to him; an earlier version with a yellow sun and without the brain and hands was dropped on 2026-12-23 because it looked like a rebrand. Later that day jose accepted the round logo as final, with the hands corrected so the fingertips meet under the heart as in the original, and the small version for small sizes. The client has not confirmed the redrawn logo yet. The faces are never shown in white. Later on 2026-12-24 jose accepted a set of versions of the same drawing: full colour for light backgrounds, full colour for dark backgrounds, black, white, and the white disc for photos. The heart is always red ("I think the heart should always be colored"), except where there is only one real ink or the background is red. The white behind the logo is not part of it, so the background may adapt; the brain and the light hand stay white. The website is designed to fit the logo, not the other way around. Which version goes where: `.impeccable/handover/logo.md`. Files and rules: `.impeccable/brand/` (`marca.html` is the brand sheet).
- The palette comes from the logo and was accepted by jose on 2026-12-24: brown for all text and drawings, red for the heart and the name only, green for good news, light blue, white, plus yellow for buttons, sand for the page and deep blue for dark areas. Values and rules: `.impeccable/handover/colours.md`.
- Type, layout and wording are open in the redesign. Facts are not.
- No look is pinned. On 2026-12-23 jose dropped the familiar charity page chosen on 2026-12-21 and asked for a complete restart. The live site's blue and yellow, the 2026-12-21 home, that round's other two looks (the plot, the woven cloth) and the first two of 2026-12-23 (water rings, first words) are all turned down. On 2026-12-23 jose chose "Um dia de cada vez" (one day in Bissau, dawn to night, colours from the organisation's photos) as the direction. The opening shows the river without a person: a casual snapshot of someone there made the organisation look less professional. Later that day jose approved the redrawn home page (`.impeccable/mocks/home/um-dia.html`, a drawn sunrise with the headline on the horizon) as the base for every other page.

## Evidence on Hand

- Logo: vector and PNG files in `.impeccable/brand/`. The old `src/assets/dimipabos_logo.webp` (100 px) and `src/assets/dimipabos_logo_2.webp` (466 px), and the icons in `public/`, are still used by the live code until the redesign is built.
- 28 phone photos in `public/images/gallery/`: deliveries of donated mattresses, mobility aids, chairs and bicycles, a shipping container being unloaded, meetings with officials, a television interview, the organisation's car with the logo on its door, a conference talk.
- `src/assets/team/cesaltina.webp`: Cesaltina, Coordenadora Geral.
- Contact facts in the footer: phone +31 631 791 165, contact@ongdimipabos.org, NIPC 910324840, a Facebook page, a WhatsApp link.

Not on hand, and not to be invented:

- Photos of the land, architect's plans or drawings of the centre.
- A construction figure, a budget or a timeline.
- A real testimonial. The "Maria" quote in the message files names a housing project the organisation does not run. Treat it as placeholder text.
- Vetted captions for the gallery photos: who, where, when.

## Product Principles

1. Say only what is true today. The land is bought and nothing is built. No invented numbers, quotes or progress.
2. Ask for what the organisation can receive now. Time and skills first. Money when a bank account exists.
3. Write for someone in Europe judging a small organisation from far away. Real people, real deliveries and a named contact do the convincing.
4. Portuguese first, English equal.

## Accessibility & Inclusion

The client has set no formal standard. The builder's standing rule applies: WCAG AA contrast and 44 px tap targets. Many visitors are on phones.
