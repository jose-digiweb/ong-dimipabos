import { z } from 'astro/zod'

import { locales } from '@/i18n/config'

/**
 * The {@link CONTACT_LIMITS} constant
 * @description Length bounds for every contact form field
 */
export const CONTACT_LIMITS = {
  NAME_MIN: 2,
  NAME_MAX: 120,
  EMAIL_MAX: 254,
  SUBJECT_MIN: 2,
  SUBJECT_MAX: 120,
  MESSAGE_MIN: 10,
  MESSAGE_MAX: 2000,
} as const

/**
 * The {@link contactPayloadSchema} constant
 * @description Validates the contact form fields using Zod 4 syntax
 */
export const contactPayloadSchema = z.object({
  name: z.string().trim().min(CONTACT_LIMITS.NAME_MIN).max(CONTACT_LIMITS.NAME_MAX),
  email: z.email().max(CONTACT_LIMITS.EMAIL_MAX),
  subject: z.string().trim().min(CONTACT_LIMITS.SUBJECT_MIN).max(CONTACT_LIMITS.SUBJECT_MAX),
  message: z.string().trim().min(CONTACT_LIMITS.MESSAGE_MIN).max(CONTACT_LIMITS.MESSAGE_MAX),
  consent: z.boolean().refine((val) => val === true, { error: 'Consent required' }),
})

/**
 * The {@link contactRequestSchema} constant
 * @description Wire-level schema validated by the Astro Action handler
 */
export const contactRequestSchema = contactPayloadSchema.extend({
  turnstileToken: z.string().min(1),
  locale: z.enum(locales),
})

/**
 * The {@link ContactRequest} type
 * @description Validated contact form action input
 */
export type ContactRequest = z.infer<typeof contactRequestSchema>

/**
 * The {@link contactErrorCode} constant
 * @description Stable error codes mapped to localized banners on the client
 */
export const contactErrorCode = {
  VALIDATION: 'validation',
  TURNSTILE: 'turnstile',
  RATE_LIMIT: 'rate_limit',
  EMAIL_FAILED: 'email_failed',
  STORAGE_FAILED: 'storage_failed',
  UNKNOWN: 'unknown',
} as const

/**
 * The {@link ContactErrorCode} type
 * @description Union of values from {@link contactErrorCode}
 */
export type ContactErrorCode = (typeof contactErrorCode)[keyof typeof contactErrorCode]

/**
 * The {@link ContactResponse} type
 * @description Discriminated response returned by the contact action
 */
export type ContactResponse = { ok: true } | { ok: false; code: ContactErrorCode }
