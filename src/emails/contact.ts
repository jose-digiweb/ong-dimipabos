import type { Locale } from '@/i18n/config'

import { escapeHtml, formatUtcTimestamp, renderNotificationEmail } from './escape'

/**
 * The {@link ContactEmailInput} type
 * @description Payload rendered into the contact notification email
 */
export type ContactEmailInput = {
  name: string
  email: string
  subject: string
  message: string
  locale: Locale
  submittedAt: Date
}

const emailCopy = {
  pt: {
    preview: (subject: string) => `Nova mensagem do site — ${subject}`,
    heading: 'Nova mensagem do formulário de contato',
    intro: 'Foi recebida uma nova mensagem através do site DI MI PA BÔS.',
    nameLabel: 'Nome',
    emailLabel: 'Email',
    subjectLabel: 'Assunto',
    messageLabel: 'Mensagem',
    submittedAtLabel: 'Recebida em',
    replyHint: 'Responder diretamente a este email envia uma resposta para o remetente.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
  en: {
    preview: (subject: string) => `New message from site — ${subject}`,
    heading: 'New contact form message',
    intro: 'A new message was received through the DI MI PA BÔS website.',
    nameLabel: 'Name',
    emailLabel: 'Email',
    subjectLabel: 'Subject',
    messageLabel: 'Message',
    submittedAtLabel: 'Received at',
    replyHint: 'Replying to this email sends a response directly to the sender.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
} as const

/**
 * The {@link buildContactEmail} helper
 * @description Renders HTML and plain-text notification email for a contact submission
 */
export function buildContactEmail(input: ContactEmailInput): { html: string; text: string } {
  const copy = emailCopy[input.locale]
  const safeEmail = escapeHtml(input.email)
  const timestamp = formatUtcTimestamp(input.submittedAt)

  return renderNotificationEmail({
    locale: input.locale,
    preview: copy.preview(input.subject),
    heading: copy.heading,
    intro: copy.intro,
    rows: [
      { label: copy.nameLabel, textValue: input.name, htmlValue: escapeHtml(input.name) },
      {
        label: copy.emailLabel,
        textValue: input.email,
        htmlValue: `<a href="mailto:${safeEmail}" style="color:#2563eb;">${safeEmail}</a>`,
      },
      { label: copy.subjectLabel, textValue: input.subject, htmlValue: escapeHtml(input.subject) },
      { label: copy.submittedAtLabel, textValue: timestamp, htmlValue: escapeHtml(timestamp) },
    ],
    blocks: [{ label: copy.messageLabel, body: input.message }],
    replyHint: copy.replyHint,
    footer: copy.footer,
  })
}
