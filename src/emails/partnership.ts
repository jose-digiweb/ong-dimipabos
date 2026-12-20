import type { Locale } from '@/i18n/config'

import { escapeHtml, formatUtcTimestamp, renderNotificationEmail } from './escape'

/**
 * The {@link PartnershipEmailInput} type
 * @description Payload rendered into the partnership notification email
 */
export type PartnershipEmailInput = {
  companyName: string
  contactName: string
  email: string
  phone: string
  message: string
  locale: Locale
  submittedAt: Date
}

const emailCopy = {
  pt: {
    subjectPrefix: 'Nova proposta de parceria',
    preview: (company: string) => `Nova proposta de parceria — ${company}`,
    heading: 'Nova proposta de parceria',
    intro: 'Foi recebida uma nova proposta de parceria através do site DI MI PA BÔS.',
    companyLabel: 'Empresa',
    contactLabel: 'Contato',
    emailLabel: 'Email',
    phoneLabel: 'Telefone',
    messageLabel: 'Mensagem',
    submittedAtLabel: 'Recebida em',
    replyHint: 'Responder a este email envia uma resposta diretamente para o contato.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
  en: {
    subjectPrefix: 'New partnership inquiry',
    preview: (company: string) => `New partnership inquiry — ${company}`,
    heading: 'New partnership inquiry',
    intro: 'A new partnership inquiry was received through the DI MI PA BÔS website.',
    companyLabel: 'Company',
    contactLabel: 'Contact',
    emailLabel: 'Email',
    phoneLabel: 'Phone',
    messageLabel: 'Message',
    submittedAtLabel: 'Received at',
    replyHint: 'Replying to this email sends a response directly to the contact.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
} as const

/**
 * The {@link buildPartnershipEmail} helper
 * @description Renders subject, HTML, and plain-text email for a partnership inquiry
 */
export function buildPartnershipEmail(input: PartnershipEmailInput): {
  subject: string
  html: string
  text: string
} {
  const copy = emailCopy[input.locale]
  const safeEmail = escapeHtml(input.email)
  const safePhone = escapeHtml(input.phone)
  const timestamp = formatUtcTimestamp(input.submittedAt)

  const rendered = renderNotificationEmail({
    locale: input.locale,
    preview: copy.preview(input.companyName),
    heading: copy.heading,
    intro: copy.intro,
    rows: [
      {
        label: copy.companyLabel,
        textValue: input.companyName,
        htmlValue: escapeHtml(input.companyName),
      },
      {
        label: copy.contactLabel,
        textValue: input.contactName,
        htmlValue: escapeHtml(input.contactName),
      },
      {
        label: copy.emailLabel,
        textValue: input.email,
        htmlValue: `<a href="mailto:${safeEmail}" style="color:#2563eb;">${safeEmail}</a>`,
      },
      {
        label: copy.phoneLabel,
        textValue: input.phone,
        htmlValue: `<a href="tel:${safePhone}" style="color:#2563eb;">${safePhone}</a>`,
      },
      { label: copy.submittedAtLabel, textValue: timestamp, htmlValue: escapeHtml(timestamp) },
    ],
    blocks: [{ label: copy.messageLabel, body: input.message }],
    replyHint: copy.replyHint,
    footer: copy.footer,
  })

  return {
    subject: `${copy.subjectPrefix} — ${input.companyName}`,
    ...rendered,
  }
}
