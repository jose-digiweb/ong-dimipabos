import { bindings, defineConfig } from 'cf/config'
import * as entrypoint from './src/worker.ts' with { type: 'cf-worker' }

export default defineConfig({
  accountId: 'f64d64019e54283038b8a4d52ef03185',
  worker: {
    name: 'ong-dimipabos',
    compatibilityDate: '2026-12-20',
    compatibilityFlags: ['nodejs_compat'],
    entrypoint,
    assets: {
      htmlHandling: 'auto-trailing-slash',
      notFoundHandling: '404-page',
    },
    observability: {
      enabled: true,
    },
    env: {
      ASSETS: bindings.assets(),
      DB: bindings.d1({
        name: 'dimipabos',
        id: 'a4e51623-0de3-4c5d-9cc5-d0b5ee4278d5',
      }),
      EMAIL: bindings.sendEmail({
        allowedDestinationAddresses: ['ongdimipabos8@gmail.com'],
      }),
      CONTACT_FROM_ADDRESS: bindings.text('noreply@ongdimipabos.org'),
      CONTACT_FROM_NAME: bindings.text('DI MI PA BÔS'),
      CONTACT_TO_ADDRESS: bindings.text('ongdimipabos8@gmail.com'),
      TURNSTILE_SECRET_KEY: bindings.secret(),
    },
  },
})
