import type { Locale } from '@/i18n/config'
import type { VolunteerArea } from '@/lib/forms/volunteer-schema'

import { escapeHtml, formatUtcTimestamp, renderNotificationEmail } from './escape'

/**
 * The {@link VolunteerEmailInput} type
 * @description Payload rendered into the volunteer notification email
 */
export type VolunteerEmailInput = {
  name: string
  email: string
  phone: string
  area: VolunteerArea
  availability: string
  experience: string
  locale: Locale
  submittedAt: Date
}

const areaLabel: Record<Locale, Record<VolunteerArea, string>> = {
  pt: {
    construction: 'Construção',
    education: 'Educação',
    health: 'Saúde',
    social: 'Assistência Social',
    admin: 'Administrativo',
  },
  en: {
    construction: 'Construction',
    education: 'Education',
    health: 'Health',
    social: 'Social Assistance',
    admin: 'Administrative',
  },
}

const emailCopy = {
  pt: {
    subjectPrefix: 'Nova candidatura de voluntário',
    preview: (name: string) => `Nova candidatura de voluntário — ${name}`,
    heading: 'Nova candidatura de voluntário',
    intro: 'Foi recebida uma nova candidatura através do site DI MI PA BÔS.',
    nameLabel: 'Nome',
    emailLabel: 'Email',
    phoneLabel: 'Telefone',
    areaLabel: 'Área de interesse',
    availabilityLabel: 'Disponibilidade',
    experienceLabel: 'Experiência',
    submittedAtLabel: 'Recebida em',
    noExperience: '(Nenhuma experiência informada)',
    replyHint: 'Responder a este email envia uma resposta diretamente para o candidato.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
  en: {
    subjectPrefix: 'New volunteer application',
    preview: (name: string) => `New volunteer application — ${name}`,
    heading: 'New volunteer application',
    intro: 'A new volunteer application was received through the DI MI PA BÔS website.',
    nameLabel: 'Name',
    emailLabel: 'Email',
    phoneLabel: 'Phone',
    areaLabel: 'Area of interest',
    availabilityLabel: 'Availability',
    experienceLabel: 'Experience',
    submittedAtLabel: 'Received at',
    noExperience: '(No experience provided)',
    replyHint: 'Replying to this email sends a response directly to the applicant.',
    footer: 'DI MI PA BÔS · ongdimipabos.org',
  },
} as const

/**
 * The {@link buildVolunteerEmail} helper
 * @description Renders subject, HTML, and plain-text email for a volunteer application
 */
export function buildVolunteerEmail(input: VolunteerEmailInput): {
  subject: string
  html: string
  text: string
} {
  const copy = emailCopy[input.locale]
  const safeEmail = escapeHtml(input.email)
  const safePhone = escapeHtml(input.phone)
  const localizedArea = areaLabel[input.locale][input.area]
  const timestamp = formatUtcTimestamp(input.submittedAt)

  const rendered = renderNotificationEmail({
    locale: input.locale,
    preview: copy.preview(input.name),
    heading: copy.heading,
    intro: copy.intro,
    rows: [
      { label: copy.nameLabel, textValue: input.name, htmlValue: escapeHtml(input.name) },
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
      { label: copy.areaLabel, textValue: localizedArea, htmlValue: escapeHtml(localizedArea) },
      { label: copy.submittedAtLabel, textValue: timestamp, htmlValue: escapeHtml(timestamp) },
    ],
    blocks: [
      { label: copy.availabilityLabel, body: input.availability },
      { label: copy.experienceLabel, body: input.experience.trim() || copy.noExperience },
    ],
    replyHint: copy.replyHint,
    footer: copy.footer,
  })

  return {
    subject: `${copy.subjectPrefix} — ${input.name}`,
    ...rendered,
  }
}
