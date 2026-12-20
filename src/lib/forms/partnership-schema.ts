import { z } from 'astro/zod'

import { locales } from '@/i18n/config'

/**
 * The {@link PARTNERSHIP_LIMITS} constant
 * @description Length bounds for every partnership form field
 */
export const PARTNERSHIP_LIMITS = {
  COMPANY_MIN: 2,
  COMPANY_MAX: 120,
  CONTACT_MIN: 2,
  CONTACT_MAX: 120,
  EMAIL_MAX: 254,
  PHONE_MIN: 8,
  PHONE_MAX: 32,
  MESSAGE_MIN: 10,
  MESSAGE_MAX: 2000,
} as const

/**
 * The {@link partnershipPayloadSchema} constant
 * @description Validates partnership form fields using Zod 4 syntax
 */
export const partnershipPayloadSchema = z.object({
  companyName: z
    .string()
    .trim()
    .min(PARTNERSHIP_LIMITS.COMPANY_MIN)
    .max(PARTNERSHIP_LIMITS.COMPANY_MAX),
  contactName: z
    .string()
    .trim()
    .min(PARTNERSHIP_LIMITS.CONTACT_MIN)
    .max(PARTNERSHIP_LIMITS.CONTACT_MAX),
  email: z.email().max(PARTNERSHIP_LIMITS.EMAIL_MAX),
  phone: z.string().trim().min(PARTNERSHIP_LIMITS.PHONE_MIN).max(PARTNERSHIP_LIMITS.PHONE_MAX),
  message: z
    .string()
    .trim()
    .min(PARTNERSHIP_LIMITS.MESSAGE_MIN)
    .max(PARTNERSHIP_LIMITS.MESSAGE_MAX),
})

/**
 * The {@link partnershipRequestSchema} constant
 * @description Wire-level schema validated by the Astro Action handler
 */
export const partnershipRequestSchema = partnershipPayloadSchema.extend({
  turnstileToken: z.string().min(1),
  locale: z.enum(locales),
})

/**
 * The {@link PartnershipRequest} type
 * @description Validated partnership form action input
 */
export type PartnershipRequest = z.infer<typeof partnershipRequestSchema>

/**
 * The {@link partnershipErrorCode} constant
 * @description Stable error codes mapped to localized banners on the client
 */
export const partnershipErrorCode = {
  VALIDATION: 'validation',
  TURNSTILE: 'turnstile',
  RATE_LIMIT: 'rate_limit',
  EMAIL_FAILED: 'email_failed',
  STORAGE_FAILED: 'storage_failed',
  UNKNOWN: 'unknown',
} as const

/**
 * The {@link PartnershipErrorCode} type
 * @description Union of values from {@link partnershipErrorCode}
 */
export type PartnershipErrorCode = (typeof partnershipErrorCode)[keyof typeof partnershipErrorCode]

/**
 * The {@link PartnershipResponse} type
 * @description Discriminated response returned by the partnership action
 */
export type PartnershipResponse = { ok: true } | { ok: false; code: PartnershipErrorCode }
