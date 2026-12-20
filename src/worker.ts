import { handle } from '@astrojs/cloudflare/handler'

/**
 * The {@link ALLOWED_STATIC_METHODS} constant
 * @description HTTP methods permitted for static assets and fallback pages
 */
const ALLOWED_STATIC_METHODS = new Set(['GET', 'HEAD'])

/**
 * The {@link ACTIONS_PREFIX} constant
 * @description URL prefix where Astro Actions are served
 */
const ACTIONS_PREFIX = '/_actions/'

/**
 * The {@link NOT_FOUND_ASSET_PATH} constant
 * @description Prerendered 404 page served directly from static assets
 */
const NOT_FOUND_ASSET_PATH = '/404.html'

export default {
  async fetch(request, env, ctx) {
    // Allow Astro's Vite dev server to handle all routes cleanly during local development
    if (import.meta.env.DEV) {
      return handle(request, env, ctx)
    }

    const url = new URL(request.url)

    // Only forward POST requests to Astro Actions into the server handler
    if (url.pathname.startsWith(ACTIONS_PREFIX)) {
      if (request.method !== 'POST') {
        return new Response('Method Not Allowed', {
          status: 405,
          headers: { Allow: 'POST' },
        })
      }
      return handle(request, env, ctx)
    }

    // Reject non-GET/HEAD requests outside Astro Actions without running Astro SSR
    if (!ALLOWED_STATIC_METHODS.has(request.method)) {
      return new Response('Method Not Allowed', {
        status: 405,
        headers: { Allow: 'GET, HEAD' },
      })
    }

    // Serve the prerendered 404 page straight from static assets for any miss
    const notFoundUrl = new URL(NOT_FOUND_ASSET_PATH, url.origin)
    const assetResponse = await env.ASSETS.fetch(new Request(notFoundUrl, { method: 'GET' }))
    if (assetResponse.ok) {
      return new Response(request.method === 'HEAD' ? null : assetResponse.body, {
        status: 404,
        headers: {
          'content-type': 'text/html; charset=utf-8',
          'cache-control': 'no-store',
        },
      })
    }

    return new Response('Not Found', {
      status: 404,
      headers: {
        'content-type': 'text/plain; charset=utf-8',
        'cache-control': 'no-store',
      },
    })
  },
} satisfies ExportedHandler<Env>
