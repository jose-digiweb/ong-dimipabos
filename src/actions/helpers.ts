import { env } from 'cloudflare:workers'

import { logger } from '@/lib/logger'
import { verifyTurnstileToken } from '@/lib/security/turnstile'

/**
 * The {@link MAX_IP_HASH_HEX} constant
 * @description Hex characters of the SHA-256 hash kept for IP fingerprinting
 */
const MAX_IP_HASH_HEX = 32

/**
 * The {@link hashIp} helper
 * @description SHA-256 hashes the client IP for low-resolution fingerprinting
 */
export async function hashIp(ip: string): Promise<string> {
  const data = new TextEncoder().encode(ip)
  const buf = await crypto.subtle.digest('SHA-256', data)
  return Array.from(new Uint8Array(buf))
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('')
    .slice(0, MAX_IP_HASH_HEX)
}

/**
 * The {@link verifyRequestTurnstile} helper
 * @description Validates the Turnstile token against Cloudflare's siteverify endpoint
 */
export async function verifyRequestTurnstile(
  scope: string,
  token: string,
  remoteIp: string | null,
): Promise<{ ok: true } | { ok: false; code: 'turnstile' | 'unknown' }> {
  const secret = env.TURNSTILE_SECRET_KEY
  if (!secret) {
    logger.error(`${scope}: TURNSTILE_SECRET_KEY is not configured`, '')
    return { ok: false, code: 'unknown' }
  }

  const result = await verifyTurnstileToken({ token, secret, remoteIp })
  if (!result.ok) {
    logger.warn(`${scope}: turnstile failed (${result.errorCodes.join(',')})`, '')
    return { ok: false, code: 'turnstile' }
  }

  return { ok: true }
}

/**
 * The {@link dispatchSubmissionEmail} helper
 * @description Sends a notification email using the Cloudflare `EMAIL` binding
 */
export async function dispatchSubmissionEmail(params: {
  scope: string
  replyTo: string
  subject: string
  html: string
  text: string
  useFromNamePrefix?: boolean
}): Promise<{ ok: true } | { ok: false; code: 'rate_limit' | 'email_failed'; rawCode: string }> {
  const fromAddress = env.CONTACT_FROM_ADDRESS
  const fromName = env.CONTACT_FROM_NAME
  const toAddress = env.CONTACT_TO_ADDRESS
  const resolvedSubject = params.useFromNamePrefix
    ? `${fromName} — ${params.subject}`
    : params.subject

  try {
    await env.EMAIL.send({
      to: toAddress,
      from: { email: fromAddress, name: fromName },
      replyTo: params.replyTo,
      subject: resolvedSubject,
      html: params.html,
      text: params.text,
    })
    return { ok: true }
  } catch (error) {
    const rawCode = (error as { code?: string }).code ?? 'unknown'
    logger.error(`${params.scope}: email send failed (${rawCode})`, '', error as Error)
    if (rawCode === 'E_RATE_LIMIT_EXCEEDED') {
      return { ok: false, code: 'rate_limit', rawCode }
    }
    return { ok: false, code: 'email_failed', rawCode }
  }
}
