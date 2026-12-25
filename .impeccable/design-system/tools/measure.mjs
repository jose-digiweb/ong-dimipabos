// Measures what the browser really renders on every finished page: type, boxes, spacing, controls, motion.
// Usage: node .impeccable/design-system/tools/measure.mjs [out.json]   (all 22 pages, 3 widths, plus the form states and the open menu)
import { createRequire } from 'node:module'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'
const npx = path.join(os.homedir(), '.npm/_npx'); const dir = fs.readdirSync(npx).map(d => path.join(npx, d, 'node_modules')).filter(d => fs.existsSync(path.join(d, 'playwright')))
const { chromium } = createRequire(path.join(dir.at(-1), 'x.js'))('playwright')
const HERE = path.dirname(new URL(import.meta.url).pathname), SITE = path.join(HERE, '../../mocks/site'), OUT = process.argv[2] || path.join(HERE, '../measured.json')
const names = 'index sobre centro ajudar dar parceiros contacto 404 privacidade termos cookies'.split(' '), forms = ['dar', 'parceiros', 'contacto'], st = ['erros', 'spam', 'enviar', 'falhou', 'fim', 'semjs']
const jobs = []
for (const l of ['', 'en/']) for (const n of names) for (const w of [1440, 834, 390]) { jobs.push({ p: l + n, s: '', w }); if (w === 390) jobs.push({ p: l + n, s: 'menu', w }); if (forms.includes(n)) for (const s of st) jobs.push({ p: l + n, s, w }) }
const probe = () => {
  const vis = e => e.checkVisibility({ opacityProperty: true, visibilityProperty: true }), r1 = v => Math.round(v * 100) / 100
  const id = e => { const c = [...e.classList].join('.'); return e.tagName.toLowerCase() + (c ? '.' + c : '') }, where = e => { const s = e.closest('dialog,header,footer,.ls,section,form,.doc,.top,main'); return s ? id(s) : 'body' }
  const pathOf = e => { const a = []; for (let x = e; x && x !== document.body && a.length < 4; x = x.parentElement) a.unshift(id(x)); return a.join('>') }
  const text = [], box = [], ctl = [], w = document.createTreeWalker(document.body, 4); let n
  while ((n = w.nextNode())) { const t = n.data.trim(), e = n.parentElement; if (!t || e.closest('script,style,svg') || !vis(e)) continue; const g = document.createRange(); g.selectNodeContents(n); const b = g.getBoundingClientRect(); if (b.width < 3) continue
    const c = getComputedStyle(e), fs = parseFloat(c.fontSize); let op = 1; for (let x = e; x; x = x.parentElement) op *= +getComputedStyle(x).opacity
    text.push({ t: t.slice(0, 40), n: t.length, fs: r1(fs), fw: c.fontWeight, lh: c.lineHeight === 'normal' ? 0 : r1(parseFloat(c.lineHeight) / fs), ls: c.letterSpacing === 'normal' ? 0 : Math.round(parseFloat(c.letterSpacing) / fs * 1000) / 1000, ff: c.fontFamily.split(',')[0], co: c.color, op: r1(op), el: pathOf(e), in: where(e), x: r1(b.x), y: r1(b.y), w: r1(b.width), h: r1(b.height), hid: !!e.closest('[aria-hidden=true]') }) }
  for (const e of document.querySelectorAll('body *')) { if (e.closest('svg') && e.tagName !== 'svg' || e.closest('script,style')) continue; if (!vis(e)) continue; const b = e.getBoundingClientRect(); if (!b.width && !b.height) continue; const c = getComputedStyle(e)
    const o = { el: pathOf(e), in: where(e), x: r1(b.x), y: r1(b.y), w: r1(b.width), h: r1(b.height) }, px = v => r1(parseFloat(v) || 0)
    if (c.borderRadius !== '0px') o.rad = c.borderRadius; if (c.boxShadow !== 'none') o.sh = c.boxShadow; if (c.backgroundColor !== 'rgba(0, 0, 0, 0)') o.bg = c.backgroundColor; if (c.backgroundImage !== 'none') o.bi = c.backgroundImage.slice(0, 900)
    for (const s of ['Top', 'Right', 'Bottom', 'Left']) { if (px(c['border' + s + 'Width'])) (o.bd ??= {})[s] = [px(c['border' + s + 'Width']), c['border' + s + 'Style'], c['border' + s + 'Color']]; if (px(c['padding' + s])) (o.pad ??= {})[s] = px(c['padding' + s]); if (px(c['margin' + s])) (o.mar ??= {})[s] = px(c['margin' + s]) }
    if (/grid|flex/.test(c.display)) { if (px(c.rowGap)) o.rg = px(c.rowGap); if (px(c.columnGap)) o.cg = px(c.columnGap); if (c.display.includes('grid')) o.gt = c.gridTemplateColumns }
    if (c.transitionDuration !== '0s') o.tr = [c.transitionProperty, c.transitionDuration, c.transitionTimingFunction].join(' | '); if (c.animationName !== 'none') o.an = [c.animationName, c.animationDuration, c.animationTimingFunction, c.animationIterationCount].join(' | ')
    box.push(o); if (e.matches('a,button,input,textarea,select,label') ) ctl.push({ ...o, tag: e.tagName, ty: e.type || '', t: (e.getAttribute('aria-label') || e.textContent).trim().slice(0, 40), inp: !!e.closest('p') }) }
  return { h: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth, text, box, ctl, font: document.fonts.check('600 20px Rosario') }
}
const b = await chromium.launch({ channel: 'chrome' }), res = []; let k = 0
await Promise.all([...Array(8)].map(async () => { const c = await b.newContext({ deviceScaleFactor: 1, reducedMotion: 'reduce' }), g = await c.newPage(); while (k < jobs.length) { const j = jobs[k++]; await g.setViewportSize({ width: j.w, height: 900 }); await g.goto('about:blank'); await g.goto('file://' + path.join(SITE, j.p + '.html') + (j.s && j.s !== 'menu' ? '#' + j.s : '')); await g.evaluate(() => document.fonts.ready); await g.waitForTimeout(j.s === 'enviar' ? 250 : 500); if (j.s === 'menu') { await g.click('header .menu'); await g.waitForTimeout(150) } res.push({ ...j, ...(await g.evaluate(probe)) }) } await c.close() }))
await b.close(); fs.writeFileSync(OUT, JSON.stringify(res)); console.log(res.length, 'views;', res.filter(r => !r.font).length, 'without the typeface;', res.filter(r => r.sw > r.w).length, 'with sideways scroll')
