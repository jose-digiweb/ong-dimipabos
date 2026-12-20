import enMessages from '../../messages/en.json'
import ptMessages from '../../messages/pt.json'
import { defaultLocale, type Locale } from './config'

/**
 * The {@link Messages} type
 * @description Shape of a localized message catalog
 */
export type Messages = typeof ptMessages

/**
 * The {@link messageCatalogs} constant
 * @description Statically imported message catalogs bundled at build time
 */
const messageCatalogs: Record<Locale, Messages> = {
  pt: ptMessages,
  en: enMessages,
}

/**
 * The {@link Translator} type
 * @description Helper returned by {@link createTranslator} with string and raw accessors
 */
export type Translator = {
  (key: string): string
  raw: <T = unknown>(key: string) => T
}

/**
 * The {@link getMessages} helper
 * @description Returns the message catalog for the requested locale
 * @param {Locale} locale - The active locale
 * @returns {Messages} The locale message catalog
 */
export function getMessages(locale: Locale): Messages {
  // Return the catalog matching the active locale
  return messageCatalogs[locale]
}

/**
 * The {@link readByPath} helper
 * @description Walks a nested message object by dot-separated path
 * @param {object} root - The object to traverse
 * @param {string} path - Dot-separated property path
 * @returns The resolved value or undefined
 */
function readByPath(root: object, path: string): unknown {
  // Split the dot path and step through nested objects
  const segments = path.split('.')
  let current: unknown = root
  for (const segment of segments) {
    if (current === null || typeof current !== 'object' || !(segment in current)) {
      return undefined
    }
    current = (current as Record<string, unknown>)[segment]
  }
  return current
}

/**
 * The {@link createTranslator} helper
 * @description Builds a lightweight build-time translator scoped to an optional namespace
 * @param {Locale} locale - The active locale
 * @param {string} [namespace] - Optional dot-separated namespace prefix
 * @returns {Translator} Translator function with `.raw()` support
 */
export function createTranslator(locale: Locale, namespace?: string): Translator {
  // Pick the locale catalog and compute the base prefix
  const catalog = messageCatalogs[locale]
  const resolve = (key: string): unknown => {
    const fullPath = namespace ? `${namespace}.${key}` : key
    return readByPath(catalog, fullPath)
  }

  // String lookup that fails loudly at build time when a key is missing
  const t = ((key: string): string => {
    const value = resolve(key)
    if (typeof value === 'string') {
      return value
    }
    throw new Error(
      `Missing translation string for "${namespace ? `${namespace}.${key}` : key}" (${locale})`,
    )
  }) as Translator

  // Raw lookup for arrays and nested objects
  t.raw = <T = unknown>(key: string): T => {
    const value = resolve(key)
    if (value === undefined) {
      throw new Error(
        `Missing translation value for "${namespace ? `${namespace}.${key}` : key}" (${locale})`,
      )
    }
    return value as T
  }

  return t
}

/**
 * The {@link localizePath} helper
 * @description Formats an internal path for the requested locale while keeping default locale unprefixed
 * @param {Locale} locale - The target locale
 * @param {string} path - The locale-less path starting with `/` (may include `#hash`)
 * @returns {string} The localized relative path
 */
export function localizePath(locale: Locale, path: string): string {
  // Separate optional hash fragment so the prefix sits in front of the pathname
  const hashIndex = path.indexOf('#')
  const pathname = hashIndex === -1 ? path : path.slice(0, hashIndex)
  const hash = hashIndex === -1 ? '' : path.slice(hashIndex)
  const normalizedPath = pathname === '' ? '/' : pathname

  // Default locale (`pt`) stays unprefixed
  if (locale === defaultLocale) {
    return `${normalizedPath}${hash}`
  }

  // Prefixed locales omit the trailing slash on the homepage
  const suffix = normalizedPath === '/' ? '' : normalizedPath
  return `/${locale}${suffix}${hash}`
}

/**
 * The {@link getLocaleStaticPaths} helper
 * @description Generates static path entries for unprefixed `pt` and prefixed `/en` routes
 */
export function getLocaleStaticPaths() {
  return [
    { params: { locale: undefined }, props: { locale: 'pt' as const } },
    { params: { locale: 'en' }, props: { locale: 'en' as const } },
  ]
}
