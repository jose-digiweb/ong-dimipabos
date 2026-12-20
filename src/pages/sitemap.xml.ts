import type { APIRoute } from 'astro'

import { defaultLocale, locales } from '@/i18n/config'
import { projects } from '@/lib/data'
import { buildLocalizedUrl } from '@/lib/seo/metadata'

const staticRoutes = [
  { path: '', changeFrequency: 'monthly', priority: '1.0' },
  { path: '/sobre', changeFrequency: 'monthly', priority: '0.8' },
  { path: '/projetos', changeFrequency: 'monthly', priority: '0.9' },
  { path: '/contato', changeFrequency: 'yearly', priority: '0.6' },
  { path: '/como-ajudar/doar', changeFrequency: 'monthly', priority: '0.7' },
  { path: '/como-ajudar/voluntario', changeFrequency: 'monthly', priority: '0.7' },
  { path: '/como-ajudar/parceiros', changeFrequency: 'monthly', priority: '0.7' },
  { path: '/politica-de-privacidade', changeFrequency: 'yearly', priority: '0.3' },
  { path: '/termos', changeFrequency: 'yearly', priority: '0.3' },
  { path: '/cookies', changeFrequency: 'yearly', priority: '0.3' },
] as const

const escapeXml = (value: string): string =>
  value
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&apos;')

const renderAlternates = (path: string): string => {
  const links = locales.map(
    (locale) =>
      `    <xhtml:link rel="alternate" hreflang="${locale}" href="${escapeXml(buildLocalizedUrl(locale, path))}" />`,
  )
  links.push(
    `    <xhtml:link rel="alternate" hreflang="x-default" href="${escapeXml(buildLocalizedUrl(defaultLocale, path))}" />`,
  )
  return links.join('\n')
}

export const GET: APIRoute = () => {
  const lastModified = new Date().toISOString()

  const allRoutes = [
    ...staticRoutes,
    ...projects.map((project) => ({
      path: `/projetos/${project.slug}`,
      changeFrequency: 'monthly' as const,
      priority: '0.7',
    })),
  ]

  const entries = allRoutes.flatMap((route) =>
    locales.map((locale) => {
      const url = escapeXml(buildLocalizedUrl(locale, route.path))
      return [
        '  <url>',
        `    <loc>${url}</loc>`,
        `    <lastmod>${lastModified}</lastmod>`,
        `    <changefreq>${route.changeFrequency}</changefreq>`,
        `    <priority>${route.priority}</priority>`,
        renderAlternates(route.path),
        '  </url>',
      ].join('\n')
    }),
  )

  const xml = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ...entries,
    '</urlset>',
  ].join('\n')

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  })
}
