// Pictures the drawn pages. Usage: node shots.mjs <out folder> <ratio> [page[#state][:selector]@width ...]
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'
const npx = path.join(os.homedir(), '.npm/_npx'); const dir = fs.readdirSync(npx).map(d => path.join(npx, d, 'node_modules')).filter(d => fs.existsSync(path.join(d, 'playwright')))
const { chromium } = createRequire(path.join(dir.at(-1), 'x.js'))('playwright')
const HERE = path.dirname(new URL(import.meta.url).pathname), SITE = process.env.SITE || path.join(HERE, '../../mocks/site'), [out, ratio, ...js] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true })
const b = await chromium.launch({ channel: 'chrome' }); let k = 0
await Promise.all([...Array(6)].map(async () => { const c = await b.newContext({ deviceScaleFactor: +ratio, reducedMotion: 'reduce' }), g = await c.newPage(); while (k < js.length) { const j = js[k++], m = j.match(/^([^#:@]+)(?:#(\w+))?(?::(.+))?@(\d+)$/); await g.setViewportSize({ width: +m[4], height: 900 }); await g.goto('about:blank'); await g.goto('file://' + path.join(SITE, m[1] + '.html') + (m[2] ? '#' + m[2] : '')); await g.evaluate(() => document.fonts.ready); await g.waitForTimeout(400); const f = path.join(out, j.replace(/[^\w@.-]+/g, '-') + '.png'); if (m[3]) await g.locator(m[3]).first().screenshot({ path: f }); else await g.screenshot({ path: f, fullPage: true }) } }))
await b.close()
