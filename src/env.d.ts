/// <reference types="astro/client" />
/// <reference types="@cloudflare/workers-types" />

/**
 * The {@link Env} interface
 * @description Runtime bindings declared in `cloudflare.config.ts`
 */
interface Env {
  ASSETS: Fetcher
  DB: D1Database
  EMAIL: SendEmail
  CONTACT_FROM_ADDRESS: string
  CONTACT_FROM_NAME: string
  CONTACT_TO_ADDRESS: string
  TURNSTILE_SECRET_KEY: string
}

declare namespace Cloudflare {
  interface Env {
    ASSETS: Fetcher
    DB: D1Database
    EMAIL: SendEmail
    CONTACT_FROM_ADDRESS: string
    CONTACT_FROM_NAME: string
    CONTACT_TO_ADDRESS: string
    TURNSTILE_SECRET_KEY: string
  }
}
