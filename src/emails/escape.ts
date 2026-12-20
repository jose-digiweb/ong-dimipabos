/**
 * The {@link escapeHtml} helper
 * @description Escapes untrusted user input before interpolating it into email HTML
 * @param {string} value - Raw text value
 * @returns {string} HTML-safe string
 */
export function escapeHtml(value: string): string {
  return value
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#39;')
}

/**
 * The {@link formatUtcTimestamp} helper
 * @description Formats a Date as `YYYY-MM-DD HH:MM:SS UTC`
 * @param {Date} date - Timestamp to format
 * @returns {string} Formatted UTC timestamp string
 */
export function formatUtcTimestamp(date: Date): string {
  return `${date.toISOString().replace('T', ' ').slice(0, 19)} UTC`
}

/**
 * The {@link EmailRow} type
 * @description Label/value row rendered inside the notification email summary box
 */
export type EmailRow = {
  label: string
  textValue: string
  htmlValue: string
}

/**
 * The {@link EmailBlock} type
 * @description Multiline labeled text block rendered in the notification email
 */
export type EmailBlock = {
  label: string
  body: string
}

/**
 * The {@link renderNotificationEmail} helper
 * @description Renders a styled inline-CSS HTML email plus a plain-text fallback
 */
export function renderNotificationEmail(params: {
  locale: string
  preview: string
  heading: string
  intro: string
  rows: readonly EmailRow[]
  blocks: readonly EmailBlock[]
  replyHint: string
  footer: string
}): { html: string; text: string } {
  const { locale, preview, heading, intro, rows, blocks, replyHint, footer } = params

  const htmlRows = rows
    .map(
      (row) =>
        `<p style="color:#0f172a;font-size:14px;line-height:22px;margin:0 0 6px;"><strong style="color:#475569;">${escapeHtml(row.label)}: </strong><span>${row.htmlValue}</span></p>`,
    )
    .join('')

  const htmlBlocks = blocks
    .map(
      (block) =>
        `<p style="color:#475569;font-size:12px;font-weight:600;letter-spacing:0.05em;margin:16px 0 8px;text-transform:uppercase;">${escapeHtml(block.label)}</p><p style="color:#0f172a;font-size:15px;line-height:24px;margin:0;white-space:pre-wrap;">${escapeHtml(block.body)}</p>`,
    )
    .join('')

  const html = `<!doctype html><html lang="${escapeHtml(locale)}"><head><meta charset="utf-8" /><title>${escapeHtml(preview)}</title></head><body style="background-color:#f5f5f4;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Oxygen,Ubuntu,sans-serif;margin:0;padding:32px 0;"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">${escapeHtml(preview)}</div><div style="background-color:#ffffff;border-radius:8px;margin:0 auto;max-width:560px;padding:32px;"><h1 style="color:#0f172a;font-size:20px;font-weight:600;margin:0 0 12px;">${escapeHtml(heading)}</h1><p style="color:#334155;font-size:14px;line-height:22px;margin:0 0 16px;">${escapeHtml(intro)}</p><div style="background-color:#f8fafc;border-radius:6px;padding:16px 20px;">${htmlRows}</div><hr style="border:none;border-top:1px solid #e2e8f0;margin:24px 0;" />${htmlBlocks}<hr style="border:none;border-top:1px solid #e2e8f0;margin:24px 0;" /><p style="color:#64748b;font-size:12px;line-height:18px;margin:0 0 8px;">${escapeHtml(replyHint)}</p><p style="color:#94a3b8;font-size:12px;margin:0;">${escapeHtml(footer)}</p></div></body></html>`

  const textLines = [
    heading,
    '',
    intro,
    '',
    ...rows.map((row) => `${row.label}: ${row.textValue}`),
    '',
    ...blocks.flatMap((block) => [block.label.toUpperCase(), block.body, '']),
    replyHint,
    footer,
  ]

  return { html, text: textLines.join('\n') }
}
