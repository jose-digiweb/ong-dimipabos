import cloudflare from '@astrojs/cloudflare'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig, envField, fontProviders } from 'astro/config'

/**
 * The default Astro configuration
 * @description Static-first Astro 7 site deployed to Cloudflare Workers via `@astrojs/cloudflare` v15.
 * Only Astro Actions (`/_actions/*`) execute on the Worker; all 22 pages, 404, and metadata files are prerendered.
 */
export default defineConfig({
  site: 'https://ongdimipabos.org',
  output: 'static',
  build: {
    format: 'file',
  },
  session: false,
  compressHTML: true,
  adapter: cloudflare({
    imageService: 'compile',
  }),
  i18n: {
    defaultLocale: 'pt',
    locales: ['pt', 'en'],
    routing: {
      prefixDefaultLocale: false,
    },
  },
  fonts: [
    {
      provider: fontProviders.google(),
      name: 'Inter',
      cssVariable: '--font-inter',
      weights: ['100 900'],
    },
  ],
  env: {
    schema: {
      PUBLIC_TURNSTILE_SITE_KEY: envField.string({
        context: 'client',
        access: 'public',
        default: '0x4AAAAAADX_maCjLdoRjeSa',
      }),
      PUBLIC_POSTHOG_HOST: envField.string({
        context: 'client',
        access: 'public',
        default: 'https://eu.i.posthog.com',
      }),
      PUBLIC_POSTHOG_KEY: envField.string({
        context: 'client',
        access: 'public',
        default: 'phc_xSuwnWBCaGkFiTiphNHvZKmDczJ5Je8jd87Jjf65tkbd',
      }),
    },
  },
  vite: {
    plugins: [tailwindcss()],
  },
})
