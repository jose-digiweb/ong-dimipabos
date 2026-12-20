import { z } from 'astro/zod'

import { locales } from '@/i18n/config'

/**
 * The {@link volunteerArea} constant
 * @description Canonical values stored for `volunteer_submissions.area`
 */
export const volunteerArea = {
  CONSTRUCTION: 'construction',
  EDUCATION: 'education',
  HEALTH: 'health',
  SOCIAL: 'social',
  ADMIN: 'admin',
} as const

/**
 * The {@link VolunteerArea} type
 * @description Union of values from {@link volunteerArea}
 */
export type VolunteerArea = (typeof volunteerArea)[keyof typeof volunteerArea]

/**
 * The {@link volunteerAreaKeys} constant
 * @description Ordered list of area keys used by the schema enum and UI select
 */
export const volunteerAreaKeys = [
  volunteerArea.CONSTRUCTION,
  volunteerArea.EDUCATION,
  volunteerArea.HEALTH,
  volunteerArea.SOCIAL,
  volunteerArea.ADMIN,
] as const

/**
 * The {@link VOLUNTEER_LIMITS} constant
 * @description Length bounds for every volunteer form field
 */
export const VOLUNTEER_LIMITS = {
  NAME_MIN: 2,
  NAME_MAX: 120,
  EMAIL_MAX: 254,
  PHONE_MIN: 8,
  PHONE_MAX: 32,
  AVAILABILITY_MIN: 2,
  AVAILABILITY_MAX: 500,
  EXPERIENCE_MAX: 1500,
} as const

/**
 * The {@link volunteerPayloadSchema} constant
 * @description Validates volunteer form fields using Zod 4 syntax
 */
export const volunteerPayloadSchema = z.object({
  name: z.string().trim().min(VOLUNTEER_LIMITS.NAME_MIN).max(VOLUNTEER_LIMITS.NAME_MAX),
  email: z.email().max(VOLUNTEER_LIMITS.EMAIL_MAX),
  phone: z.string().trim().min(VOLUNTEER_LIMITS.PHONE_MIN).max(VOLUNTEER_LIMITS.PHONE_MAX),
  area: z.enum(volunteerAreaKeys),
  availability: z
    .string()
    .trim()
    .min(VOLUNTEER_LIMITS.AVAILABILITY_MIN)
    .max(VOLUNTEER_LIMITS.AVAILABILITY_MAX),
  experience: z.string().trim().max(VOLUNTEER_LIMITS.EXPERIENCE_MAX),
  terms: z.boolean().refine((val) => val === true, { error: 'Terms required' }),
})

/**
 * The {@link volunteerRequestSchema} constant
 * @description Wire-level schema validated by the Astro Action handler
 */
export const volunteerRequestSchema = volunteerPayloadSchema.extend({
  turnstileToken: z.string().min(1),
  locale: z.enum(locales),
})

/**
 * The {@link VolunteerRequest} type
 * @description Validated volunteer form action input
 */
export type VolunteerRequest = z.infer<typeof volunteerRequestSchema>

/**
 * The {@link volunteerErrorCode} constant
 * @description Stable error codes mapped to localized banners on the client
 */
export const volunteerErrorCode = {
  VALIDATION: 'validation',
  TURNSTILE: 'turnstile',
  RATE_LIMIT: 'rate_limit',
  EMAIL_FAILED: 'email_failed',
  STORAGE_FAILED: 'storage_failed',
  UNKNOWN: 'unknown',
} as const

/**
 * The {@link VolunteerErrorCode} type
 * @description Union of values from {@link volunteerErrorCode}
 */
export type VolunteerErrorCode = (typeof volunteerErrorCode)[keyof typeof volunteerErrorCode]

/**
 * The {@link VolunteerResponse} type
 * @description Discriminated response returned by the volunteer action
 */
export type VolunteerResponse = { ok: true } | { ok: false; code: VolunteerErrorCode }
