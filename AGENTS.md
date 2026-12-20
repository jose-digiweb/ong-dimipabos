# AGENTS.md

## Overview

- This is an Astro 7 static-first site for DI MI PA BÔS (`ongdimipabos.org`), deployed to Cloudflare Workers via `@astrojs/cloudflare` v15 and `cf`.
- All 22 localized pages (11 routes across `pt` unprefixed and `en` under `/en`), `404.html`, `sitemap.xml`, `robots.txt`, `manifest.webmanifest`, icons, and gallery images are prerendered as Cloudflare Static Assets (`output: 'static'`).
- Only the 3 public forms execute server-side via Astro Actions (`/_actions/forms.*`), backed by Cloudflare D1 (`dimipabos`), Turnstile verification, and Cloudflare Send Email (`EMAIL`).
- There is no React, no EmDash CMS, no R2, and no Workers KV session namespace (`session: false`).
- Prefer concise, focused changes that preserve the Portuguese and English copy in `messages/pt.json` and `messages/en.json` and existing visual patterns.

## Commands

- Install dependencies with `bun install`.
- Start local development with `bun run dev` (runs Astro 7 on `workerd`).
- Build the production bundle with `bun run build`.
- Preview the production build locally with `bun run preview`.
- Deploy to Cloudflare Workers with `bun run deploy` (`cf deploy`).
- Type-check Astro and TypeScript with `bun run typecheck` (`astro sync && tsc --noEmit`).
- Lint with `bun run lint` (`oxlint`).
- Format with `bun run format` (`oxfmt`) or check read-only with `bun run format:check`.
- Database workflow:
  - `bun run db:generate` generates Drizzle migration SQL from `src/lib/db/schema.ts`.
  - `bun run db:migrate:local` applies D1 migrations locally via `cf`.
  - `bun run db:migrate:remote` applies D1 migrations remotely via `cf`.
  - `bun run db:studio` opens Drizzle Studio (requires `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_D1_DATABASE_ID`, `CLOUDFLARE_D1_TOKEN`).
- Live logs and single secrets use `npx wrangler tail ong-dimipabos` and `npx wrangler secret put <NAME> --name ong-dimipabos` until `cf` covers them.

## Project Structure

- `astro.config.ts`: Astro 7 config (`output: 'static'`, `session: false`, `imageService: 'compile'`, i18n, Google Inter font via built-in Fonts API, `astro:env` schema, Tailwind v4 Vite plugin).
- `cloudflare.config.ts`: Typed Cloudflare Workers config (`cf/config`) with pinned `accountId`, `DB` (D1), `EMAIL` (`sendEmail`), `ASSETS`, `CONTACT_*` text vars, and `TURNSTILE_SECRET_KEY` secret.
- `src/worker.ts`: Custom Worker entrypoint wrapping `@astrojs/cloudflare/handler`. In production, forwards only `POST /_actions/*` to Astro and serves static `/404.html` (or `405`) directly from `env.ASSETS` for all other misses.
- `src/actions/`: Astro 7 Actions handling `forms.contact`, `forms.volunteer`, and `forms.partnership`.
- `src/emails/`: Plain escaped HTML and text email builders (no React Email).
- `src/i18n/`: Locale config, static catalog loader (`messages/pt.json`, `messages/en.json`), translator helper, and URL localization helpers.
- `src/layouts/BaseLayout.astro`: Shared document shell, Inter font, canonical/`hreflang`/OG/Twitter meta tags, JSON-LD, PostHog cookie-less init, `Header`, and `Footer` (with fixed `furtadotech` credit).
- `src/pages/[...locale]/`: All 11 localized routes prerendered for `pt` (unprefixed) and `en` (`/en/*`).
- `src/pages/404.astro`: Static 404 page wrapped in `BaseLayout`.
- `src/pages/sitemap.xml.ts`, `robots.txt.ts`, `manifest.webmanifest.ts`: Prerendered metadata endpoints.
- `src/components/`: Pure `.astro` components and bundled `<script>` progressive enhancement (Embla carousel, lightbox, tabs, header dropdown/drawer, native forms).
- `src/lib/db/`: Drizzle schema, `getDb()` via `cloudflare:workers`, and repository classes.
- `src/lib/forms/`: Zod 4 schemas (`astro/zod`) and shared client form helpers.
- `src/lib/gallery-images/`: Static gallery image listing served from `public/images/gallery/`.
- `src/assets/`: Local images optimized at build time by Astro (`imageService: 'compile'`).
- `public/_redirects`: 308 permanent redirects from legacy `/pt` and `/pt/*` URLs.
- `public/_headers`: Immutable cache headers for static icons and OG images.
- `drizzle/`: SQLite / D1 migrations (do not churn).

## Conventions & Environment Pitfalls

- TypeScript is strict (`astro/tsconfigs/strict`) with `@/*` mapped to `./src/*`.
- Always import `z` from `astro/zod` and use Zod 4 syntax (`z.email()`, `{ error: '...' }`).
- Keep `session: false` and `imageService: 'compile'` in `astro.config.ts` so Cloudflare does not auto-provision KV or Images bindings.
- Do not reintroduce `wrangler.jsonc`; `@astrojs/cloudflare` v15 reads `cloudflare.config.ts` only.
- Do not add R2 or any paid subscription service. The site runs on the Workers Free plan (10 ms CPU per request, 100,000 requests/day).
- `CONTACT_TO_ADDRESS` must stay a verified Email Routing destination address (`ongdimipabos8@gmail.com`) listed in `allowedDestinationAddresses`.
- Gallery photos are resized via Cloudflare Image Transformations (`cfImage` in `src/lib/img.ts`), capped at 5,000 unique transformations/month on the Free plan.
- Hide default browser scrollbars globally (`scrollbar-width: none`, `::-webkit-scrollbar { display: none }`).
