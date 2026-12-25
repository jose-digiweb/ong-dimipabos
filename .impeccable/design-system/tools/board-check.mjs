// Renders the "Design system" boards and reports text that runs out of its box. Usage: node board-check.mjs <project folder> <out folder>
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'
const npx = path.join(os.homedir(), '.npm/_npx'); const dir = fs.readdirSync(npx).map(d => path.join(npx, d, 'node_modules')).filter(d => fs.existsSync(path.join(d, 'playwright')))
const { chromium } = createRequire(path.join(dir.at(-1), 'x.js'))('playwright')
const [P, O] = process.argv.slice(2); fs.mkdirSync(O, { recursive: true }); const b = await chromium.launch({ channel: 'chrome' })
await Promise.all(fs.readdirSync(P).filter(f => /^system-\d+\.dc\.html$/.test(f)).map(async f => { const g = await b.newPage({ viewport: { width: 2280, height: 1400 } })
  await g.goto('file://' + path.resolve(P, f)); await g.evaluate(() => document.fonts.ready); await g.waitForTimeout(300)
  const r = await g.evaluate(() => { const box = document.querySelector('x-dc > div'), B = box.getBoundingClientRect(), out = []; let low = 0
    for (const e of box.querySelectorAll('*')) { const q = e.getBoundingClientRect(); if (!q.width) continue; if (!e.closest('svg') || e.tagName === 'svg') low = Math.max(low, q.bottom); if (q.right > B.right - 40 || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline' && !e.closest('svg')) out.push(e.tagName + ' ' + Math.round(q.right) + ' ' + e.textContent.trim().slice(0, 40)) }
    let small = 99; const w = document.createTreeWalker(box, 4); while (w.nextNode()) if (w.currentNode.data.trim()) small = Math.min(small, parseFloat(getComputedStyle(w.currentNode.parentElement).fontSize))
    return { height: B.height, contentEnds: Math.round(low), smallest: small, font: document.fonts.check('500 20px Rosario'), broken: [...document.images].filter(i => !i.naturalWidth).length, out: out.slice(0, 6) } })
  console.log(f, JSON.stringify(r)); await (await g.$('x-dc > div')).screenshot({ path: path.join(O, f.replace('.dc.html', '.png')) }); await g.close() }))
await b.close()
