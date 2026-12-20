import { PUBLIC_POSTHOG_HOST, PUBLIC_POSTHOG_KEY } from 'astro:env/client'
import posthog from 'posthog-js'

/**
 * The {@link initPostHog} helper
 * @description Initializes PostHog once in cookie-less memory mode
 */
export function initPostHog(): void {
  // Skip when the key is missing or PostHog is already initialized
  if (!PUBLIC_POSTHOG_KEY || posthog.__loaded) {
    return
  }

  posthog.init(PUBLIC_POSTHOG_KEY, {
    api_host: PUBLIC_POSTHOG_HOST,
    persistence: 'memory',
    person_profiles: 'identified_only',
    capture_pageview: true,
    capture_pageleave: true,
    ip: false,
    disable_session_recording: true,
    autocapture: false,
    disable_surveys: true,
    capture_dead_clicks: false,
    capture_performance: false,
    advanced_disable_flags: true,
  })
}

/**
 * The {@link captureEvent} helper
 * @description Sends a custom PostHog event when analytics is initialized
 * @param {string} event - Event name
 * @param {Record<string, string>} [properties] - Optional flat event properties
 */
export function captureEvent(event: string, properties?: Record<string, string>): void {
  // Skip silently when PostHog has not been loaded
  if (!posthog.__loaded) {
    return
  }

  posthog.capture(event, properties)
}
