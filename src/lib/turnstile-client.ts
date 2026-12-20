/**
 * The {@link TURNSTILE_SCRIPT_SRC} constant
 * @description Cloudflare Turnstile JS API entry point (explicit render mode)
 */
const TURNSTILE_SCRIPT_SRC = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'

/**
 * The {@link TURNSTILE_SCRIPT_ID} constant
 * @description DOM id used to dedupe the Turnstile script tag
 */
const TURNSTILE_SCRIPT_ID = 'cf-turnstile-script'

type TurnstileRenderOptions = {
  sitekey: string
  callback: (token: string) => void
  'error-callback'?: () => void
  'expired-callback'?: () => void
  theme?: 'light' | 'dark' | 'auto'
  appearance?: 'always' | 'execute' | 'interaction-only'
}

type TurnstileApi = {
  render: (container: HTMLElement, options: TurnstileRenderOptions) => string
  reset: (widgetId?: string) => void
}

declare global {
  interface Window {
    turnstile?: TurnstileApi
    __turnstileScriptPromise?: Promise<void>
  }
}

/**
 * The {@link loadTurnstileScript} helper
 * @description Loads the Cloudflare Turnstile script once per page
 */
function loadTurnstileScript(): Promise<void> {
  // Reuse the pending or resolved promise when already requested
  if (window.__turnstileScriptPromise) {
    return window.__turnstileScriptPromise
  }

  window.__turnstileScriptPromise = new Promise((resolve, reject) => {
    if (window.turnstile) {
      resolve()
      return
    }

    const existing = document.getElementById(TURNSTILE_SCRIPT_ID)
    if (existing) {
      existing.addEventListener('load', () => resolve())
      existing.addEventListener('error', () => reject(new Error('turnstile_script_failed')))
      return
    }

    const script = document.createElement('script')
    script.id = TURNSTILE_SCRIPT_ID
    script.src = TURNSTILE_SCRIPT_SRC
    script.async = true
    script.defer = true
    script.addEventListener('load', () => resolve())
    script.addEventListener('error', () => reject(new Error('turnstile_script_failed')))
    document.head.appendChild(script)
  })

  return window.__turnstileScriptPromise
}

/**
 * The {@link TurnstileController} type
 * @description Imperative handle bound to a single Turnstile widget container
 */
export type TurnstileController = {
  getToken: () => string
  reset: () => void
}

/**
 * The {@link mountTurnstile} helper
 * @description Mounts a Turnstile widget inside the provided container element
 * @param {HTMLElement} container - Container carrying `data-sitekey`
 * @returns {TurnstileController} Controller providing token read and reset
 */
export function mountTurnstile(container: HTMLElement): TurnstileController {
  // Store active token and widget id scoped to this container
  let token = ''
  let widgetId: string | null = null
  const siteKey = container.dataset.sitekey ?? ''
  const target = container.querySelector<HTMLElement>('[data-turnstile-mount]') ?? container
  const hiddenInput = container.querySelector<HTMLInputElement>('input[name="turnstileToken"]')

  // Sync hidden input and local token value
  const setToken = (value: string) => {
    token = value
    if (hiddenInput) {
      hiddenInput.value = value
    }
  }

  // Load Turnstile and render explicitly when a site key is configured
  if (siteKey) {
    loadTurnstileScript()
      .then(() => {
        if (!window.turnstile || widgetId) {
          return
        }
        widgetId = window.turnstile.render(target, {
          sitekey: siteKey,
          theme: 'auto',
          appearance: 'interaction-only',
          callback: (nextToken) => setToken(nextToken),
          'expired-callback': () => setToken(''),
          'error-callback': () => setToken(''),
        })
      })
      .catch(() => setToken(''))
  }

  return {
    getToken: () => token,
    reset: () => {
      setToken('')
      if (widgetId && window.turnstile) {
        window.turnstile.reset(widgetId)
      }
    },
  }
}
