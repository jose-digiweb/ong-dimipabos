import type { TurnstileController } from '@/lib/turnstile-client'

/**
 * The {@link FormUiConfig} type
 * @description Serialized per-form localization and validation config embedded in HTML
 */
export type FormUiConfig = {
  locale: 'pt' | 'en'
  submittingLabel: string
  submitLabel: string
  errorNetwork: string
  errors: Record<string, string>
}

/**
 * The {@link readFormConfig} helper
 * @description Parses the embedded JSON config script inside a form container
 */
export function readFormConfig(form: HTMLFormElement): FormUiConfig {
  const script = form.querySelector<HTMLScriptElement>('script[data-form-config]')
  if (!script?.textContent) {
    throw new Error('Missing form configuration script')
  }
  return JSON.parse(script.textContent) as FormUiConfig
}

/**
 * The {@link clearFormFeedback} helper
 * @description Hides status banners and resets field error messages
 */
export function clearFormFeedback(form: HTMLFormElement): void {
  const successBanner = form.querySelector<HTMLElement>('[data-form-success]')
  const errorBanner = form.querySelector<HTMLElement>('[data-form-error]')
  if (successBanner) successBanner.hidden = true
  if (errorBanner) {
    errorBanner.hidden = true
    errorBanner.textContent = ''
  }

  form.querySelectorAll<HTMLElement>('[data-error-for]').forEach((el) => {
    el.hidden = true
    el.textContent = ''
  })

  form.querySelectorAll<HTMLElement>('[aria-invalid="true"]').forEach((el) => {
    el.removeAttribute('aria-invalid')
  })
}

/**
 * The {@link showFieldErrors} helper
 * @description Displays localized inline errors below matching fields and focuses the first invalid control
 */
export function showFieldErrors(form: HTMLFormElement, fieldErrors: Record<string, string>): void {
  let firstInvalid: HTMLElement | null = null
  for (const [name, message] of Object.entries(fieldErrors)) {
    const errorEl = form.querySelector<HTMLElement>(`[data-error-for="${name}"]`)
    if (errorEl) {
      errorEl.textContent = message
      errorEl.hidden = false
    }

    const inputEl = form.querySelector<HTMLElement>(`[name="${name}"]`)
    if (inputEl) {
      inputEl.setAttribute('aria-invalid', 'true')
      if (!firstInvalid) firstInvalid = inputEl
    }
  }
  firstInvalid?.focus()
}

/**
 * The {@link showServerError} helper
 * @description Displays the form-level alert banner
 */
export function showServerError(form: HTMLFormElement, message: string): void {
  const errorBanner = form.querySelector<HTMLElement>('[data-form-error]')
  if (errorBanner) {
    errorBanner.textContent = message
    errorBanner.hidden = false
    errorBanner.scrollIntoView({ behavior: 'smooth', block: 'nearest' })
  }
}

/**
 * The {@link showSuccessBanner} helper
 * @description Displays the emerald confirmation banner
 */
export function showSuccessBanner(form: HTMLFormElement): void {
  const successBanner = form.querySelector<HTMLElement>('[data-form-success]')
  if (successBanner) {
    successBanner.hidden = false
    successBanner.scrollIntoView({ behavior: 'smooth', block: 'nearest' })
  }
}

/**
 * The {@link setSubmittingState} helper
 * @description Disables/enables the submit button and swaps its text label
 */
export function setSubmittingState(
  form: HTMLFormElement,
  isSubmitting: boolean,
  config: FormUiConfig,
): void {
  const submitButton = form.querySelector<HTMLButtonElement>('button[type="submit"]')
  if (!submitButton) return
  submitButton.disabled = isSubmitting
  submitButton.textContent = isSubmitting ? config.submittingLabel : config.submitLabel
}

/**
 * The {@link resolveEmailValid} helper
 * @description Simple RFC-friendly email check matching browser/Zod semantics on the client
 */
export function isValidEmail(value: string): boolean {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)
}

/**
 * The {@link ensureTurnstileToken} helper
 * @description Reads the active Turnstile token or shows the localized Turnstile error
 */
export function ensureTurnstileToken(
  form: HTMLFormElement,
  turnstile: TurnstileController | null,
  config: FormUiConfig,
): string | null {
  const hasWidget = Boolean(form.querySelector('[data-turnstile-widget]'))
  if (!hasWidget) return ''
  const token = turnstile?.getToken() ?? ''
  if (!token) {
    showServerError(form, config.errors.turnstile ?? config.errorNetwork)
    return null
  }
  return token
}

/**
 * The {@link mapServerErrorMessage} helper
 * @description Maps an action error code to its localized message
 */
export function mapServerErrorMessage(code: string, config: FormUiConfig): string {
  return config.errors[code] ?? config.errors.unknown ?? config.errorNetwork
}
