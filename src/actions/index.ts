import { defineAction } from 'astro:actions'

import { buildContactEmail } from '@/emails/contact'
import { buildPartnershipEmail } from '@/emails/partnership'
import { buildVolunteerEmail } from '@/emails/volunteer'
import {
  contactSubmissionRepository,
  partnershipSubmissionRepository,
  volunteerSubmissionRepository,
} from '@/lib/db'
import {
  type ContactResponse,
  contactErrorCode,
  contactRequestSchema,
} from '@/lib/forms/contact-schema'
import {
  type PartnershipResponse,
  partnershipErrorCode,
  partnershipRequestSchema,
} from '@/lib/forms/partnership-schema'
import {
  type VolunteerResponse,
  volunteerErrorCode,
  volunteerRequestSchema,
} from '@/lib/forms/volunteer-schema'
import { logger } from '@/lib/logger'

import { dispatchSubmissionEmail, hashIp, verifyRequestTurnstile } from './helpers'

/**
 * The {@link server} export
 * @description Astro Actions handling the three public forms with Zod 4 validation,
 * Turnstile verification, D1 persistence, and Cloudflare Send Email dispatch.
 */
export const server = {
  forms: {
    contact: defineAction({
      accept: 'json',
      input: contactRequestSchema,
      handler: async (payload, context): Promise<ContactResponse> => {
        // Verify the Turnstile token before writing to D1 or sending email
        const remoteIp = context.request.headers.get('cf-connecting-ip')
        const turnstile = await verifyRequestTurnstile(
          'Contact form',
          payload.turnstileToken,
          remoteIp,
        )
        if (!turnstile.ok) {
          return {
            ok: false,
            code:
              turnstile.code === 'turnstile'
                ? contactErrorCode.TURNSTILE
                : contactErrorCode.UNKNOWN,
          }
        }

        // Persist the submission with status `received`
        const userAgent = context.request.headers.get('user-agent')
        const ipHash = remoteIp ? await hashIp(remoteIp) : null
        let submissionId: string
        try {
          const row = await contactSubmissionRepository.create({
            name: payload.name,
            email: payload.email,
            subject: payload.subject,
            message: payload.message,
            locale: payload.locale,
            ipHash,
            userAgent,
          })
          submissionId = row.id
        } catch (error) {
          logger.error('Contact form: failed to persist submission', '', error as Error)
          return { ok: false, code: contactErrorCode.STORAGE_FAILED }
        }

        // Build plain HTML + text email and dispatch via Cloudflare EMAIL binding
        const { html, text } = buildContactEmail({
          name: payload.name,
          email: payload.email,
          subject: payload.subject,
          message: payload.message,
          locale: payload.locale,
          submittedAt: new Date(),
        })
        const emailResult = await dispatchSubmissionEmail({
          scope: 'Contact form',
          replyTo: payload.email,
          subject: payload.subject,
          html,
          text,
          useFromNamePrefix: true,
        })
        if (!emailResult.ok) {
          await contactSubmissionRepository
            .markFailed(submissionId, emailResult.rawCode)
            .catch(() => undefined)
          return {
            ok: false,
            code:
              emailResult.code === 'rate_limit'
                ? contactErrorCode.RATE_LIMIT
                : contactErrorCode.EMAIL_FAILED,
          }
        }

        // Mark submission as sent without blocking the success response
        await contactSubmissionRepository.markSent(submissionId).catch((error) => {
          logger.warn('Contact form: markSent failed (non-blocking)', '', {
            message: (error as Error).message,
          })
        })

        return { ok: true }
      },
    }),

    volunteer: defineAction({
      accept: 'json',
      input: volunteerRequestSchema,
      handler: async (payload, context): Promise<VolunteerResponse> => {
        // Verify the Turnstile token before writing to D1 or sending email
        const remoteIp = context.request.headers.get('cf-connecting-ip')
        const turnstile = await verifyRequestTurnstile(
          'Volunteer form',
          payload.turnstileToken,
          remoteIp,
        )
        if (!turnstile.ok) {
          return {
            ok: false,
            code:
              turnstile.code === 'turnstile'
                ? volunteerErrorCode.TURNSTILE
                : volunteerErrorCode.UNKNOWN,
          }
        }

        // Persist the submission with status `received`
        const userAgent = context.request.headers.get('user-agent')
        const ipHash = remoteIp ? await hashIp(remoteIp) : null
        let submissionId: string
        try {
          const row = await volunteerSubmissionRepository.create({
            name: payload.name,
            email: payload.email,
            phone: payload.phone,
            area: payload.area,
            availability: payload.availability,
            experience: payload.experience,
            locale: payload.locale,
            ipHash,
            userAgent,
          })
          submissionId = row.id
        } catch (error) {
          logger.error('Volunteer form: failed to persist submission', '', error as Error)
          return { ok: false, code: volunteerErrorCode.STORAGE_FAILED }
        }

        // Build plain HTML + text email and dispatch via Cloudflare EMAIL binding
        const { subject, html, text } = buildVolunteerEmail({
          name: payload.name,
          email: payload.email,
          phone: payload.phone,
          area: payload.area,
          availability: payload.availability,
          experience: payload.experience,
          locale: payload.locale,
          submittedAt: new Date(),
        })
        const emailResult = await dispatchSubmissionEmail({
          scope: 'Volunteer form',
          replyTo: payload.email,
          subject,
          html,
          text,
        })
        if (!emailResult.ok) {
          await volunteerSubmissionRepository
            .markFailed(submissionId, emailResult.rawCode)
            .catch(() => undefined)
          return {
            ok: false,
            code:
              emailResult.code === 'rate_limit'
                ? volunteerErrorCode.RATE_LIMIT
                : volunteerErrorCode.EMAIL_FAILED,
          }
        }

        // Mark submission as sent without blocking the success response
        await volunteerSubmissionRepository.markSent(submissionId).catch((error) => {
          logger.warn('Volunteer form: markSent failed (non-blocking)', '', {
            message: (error as Error).message,
          })
        })

        return { ok: true }
      },
    }),

    partnership: defineAction({
      accept: 'json',
      input: partnershipRequestSchema,
      handler: async (payload, context): Promise<PartnershipResponse> => {
        // Verify the Turnstile token before writing to D1 or sending email
        const remoteIp = context.request.headers.get('cf-connecting-ip')
        const turnstile = await verifyRequestTurnstile(
          'Partnership form',
          payload.turnstileToken,
          remoteIp,
        )
        if (!turnstile.ok) {
          return {
            ok: false,
            code:
              turnstile.code === 'turnstile'
                ? partnershipErrorCode.TURNSTILE
                : partnershipErrorCode.UNKNOWN,
          }
        }

        // Persist the submission with status `received`
        const userAgent = context.request.headers.get('user-agent')
        const ipHash = remoteIp ? await hashIp(remoteIp) : null
        let submissionId: string
        try {
          const row = await partnershipSubmissionRepository.create({
            companyName: payload.companyName,
            contactName: payload.contactName,
            email: payload.email,
            phone: payload.phone,
            message: payload.message,
            locale: payload.locale,
            ipHash,
            userAgent,
          })
          submissionId = row.id
        } catch (error) {
          logger.error('Partnership form: failed to persist submission', '', error as Error)
          return { ok: false, code: partnershipErrorCode.STORAGE_FAILED }
        }

        // Build plain HTML + text email and dispatch via Cloudflare EMAIL binding
        const { subject, html, text } = buildPartnershipEmail({
          companyName: payload.companyName,
          contactName: payload.contactName,
          email: payload.email,
          phone: payload.phone,
          message: payload.message,
          locale: payload.locale,
          submittedAt: new Date(),
        })
        const emailResult = await dispatchSubmissionEmail({
          scope: 'Partnership form',
          replyTo: payload.email,
          subject,
          html,
          text,
        })
        if (!emailResult.ok) {
          await partnershipSubmissionRepository
            .markFailed(submissionId, emailResult.rawCode)
            .catch(() => undefined)
          return {
            ok: false,
            code:
              emailResult.code === 'rate_limit'
                ? partnershipErrorCode.RATE_LIMIT
                : partnershipErrorCode.EMAIL_FAILED,
          }
        }

        // Mark submission as sent without blocking the success response
        await partnershipSubmissionRepository.markSent(submissionId).catch((error) => {
          logger.warn('Partnership form: markSent failed (non-blocking)', '', {
            message: (error as Error).message,
          })
        })

        return { ok: true }
      },
    }),
  },
}
