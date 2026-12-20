import { defaultLocale, type Locale, localeOgCodes, locales } from '@/i18n/config'

import { SITE_DESCRIPTION, SITE_NAME, SITE_OG_IMAGE, SITE_URL } from './constants'

/**
 * The {@link BuildMetadataParams} type
 * @description Inputs for the {@link buildMetadata} helper
 */
export type BuildMetadataParams = {
  title: string
  description?: string
  path: string
  locale: Locale
  image?: string
  ogType?: 'website' | 'article'
}

/**
 * The {@link PageMetadata} type
 * @description Plain SEO metadata consumed by `BaseLayout.astro`
 */
export type PageMetadata = {
  title: string
  fullTitle: string
  description: string
  canonicalUrl: string
  alternates: { hreflang: string; href: string }[]
  openGraph: {
    type: 'website' | 'article'
    locale: string
    url: string
    siteName: string
    title: string
    description: string
    image: string
    imageWidth?: number
    imageHeight?: number
    imageAlt?: string
  }
  twitter: {
    card: 'summary_large_image'
    title: string
    description: string
    image: string
  }
}

/**
 * The {@link buildLocalizedUrl} helper
 * @description Builds the absolute URL for a given locale and route path
 * @param {Locale} locale - The locale code to prefix
 * @param {string} path - The route path starting with a slash
 * @returns {string} The absolute, locale-prefixed URL
 */
export const buildLocalizedUrl = (locale: Locale, path: string): string => {
  // Normalise the home path so it yields the bare origin (no trailing slash)
  const normalisedPath = path === '/' ? '' : path

  // Default locale (`pt`) is served unprefixed; other locales keep their `/<locale>` prefix
  return locale === defaultLocale
    ? `${SITE_URL}${normalisedPath}`
    : `${SITE_URL}/${locale}${normalisedPath}`
}

/**
 * The {@link buildMetadata} helper
 * @description Builds per-route SEO metadata with canonical URL, hreflang alternates, OG, and Twitter cards
 * @param {BuildMetadataParams} params - The metadata inputs
 * @returns {PageMetadata} The resolved metadata object
 */
export function buildMetadata({
  title,
  description,
  path,
  locale,
  image,
  ogType,
}: BuildMetadataParams): PageMetadata {
  // Resolve canonical URL, description, and OG type
  const canonicalUrl = buildLocalizedUrl(locale, path)
  const resolvedDescription = description ?? SITE_DESCRIPTION
  const resolvedType = ogType ?? 'website'

  // Build hreflang alternate links including x-default pointing at unprefixed default locale
  const alternates = [
    ...locales.map((entry) => ({
      hreflang: entry,
      href: buildLocalizedUrl(entry, path),
    })),
    {
      hreflang: 'x-default',
      href: buildLocalizedUrl(defaultLocale, path),
    },
  ]

  // Resolve absolute social card image URL
  const absoluteFallbackOg = `${SITE_URL}${SITE_OG_IMAGE.URL}`
  const absoluteFallbackTwitter = `${SITE_URL}${SITE_OG_IMAGE.TWITTER_URL}`
  const resolvedOgImage = image ?? absoluteFallbackOg
  const resolvedTwitterImage = image ?? absoluteFallbackTwitter

  return {
    title,
    fullTitle: `${title} · ${SITE_NAME}`,
    description: resolvedDescription,
    canonicalUrl,
    alternates,
    openGraph: {
      type: resolvedType,
      locale: localeOgCodes[locale],
      url: canonicalUrl,
      siteName: SITE_NAME,
      title,
      description: resolvedDescription,
      image: resolvedOgImage,
      imageWidth: image ? undefined : SITE_OG_IMAGE.WIDTH,
      imageHeight: image ? undefined : SITE_OG_IMAGE.HEIGHT,
      imageAlt: image ? undefined : SITE_OG_IMAGE.ALT,
    },
    twitter: {
      card: 'summary_large_image',
      title,
      description: resolvedDescription,
      image: resolvedTwitterImage,
    },
  }
}
