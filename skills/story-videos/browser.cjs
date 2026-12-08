#!/usr/bin/env node
// Records a "browser" scenario: the guest shop (frontend.trybe.test), code pages from code-pages.py,
// or any page that needs no staff login. Usage: node browser.cjs <video-dir>   (record.sh calls it)
//
// <video-dir>/scenario.cjs exports async (page, ctx). ctx has:
//   say(id, action?, pad?)  narrate line `id` while running `action`
//   w(ms)                   wait
//   go(name)                open <video-dir>/site/<name>.html (from code-pages.py)
//   focus(from, to?)        on a code page: highlight the lines from the one containing `from` to the
//                           next one containing `to`, dim the rest, and scroll them to the middle
//   dir                     the video dir
// Optional exports: viewport ({ width, height }, default 1280x860).
const path = require('path'), fs = require('fs')
const TRYBE_ROOT = process.env.TRYBE_ROOT || '/home/user/trybe'
const { chromium } = (() => {
  try { return require('playwright') } catch { return require(require.resolve('playwright', { paths: [path.join(TRYBE_ROOT, 'packages/app')] })) }
})()
const dir = path.resolve(process.argv[2] || '.')
const scenario = require(path.join(dir, 'scenario.cjs'))
;(async () => {
  const env = { ...process.env }; for (const k of Object.keys(env)) if (/_proxy$/i.test(k)) delete env[k]
  const size = scenario.viewport || { width: 1280, height: 860 }
  const raw = path.join(dir, 'raw'); fs.rmSync(raw, { recursive: true, force: true })
  const browser = await chromium.launch({ env, args: ['--host-resolver-rules=MAP *.trybe.test 127.0.0.1', '--ignore-certificate-errors'] })
  const context = await browser.newContext({ ignoreHTTPSErrors: true, viewport: size, recordVideo: { dir: raw, size } })
  const page = await context.newPage()
  page.on('console', (m) => { if (m.type() === 'error') console.log('console error:', m.text().slice(0, 200)) })
  const n = require('./narrate.cjs')(dir)
  const ctx = {
    dir,
    say: (id, action, pad) => n.say(page, id, action, pad),
    w: (ms) => page.waitForTimeout(ms),
    go: async (name) => { await page.goto('file://' + path.join(dir, 'site', name + '.html')); await page.waitForTimeout(600) },
    focus: async (a, b) => { const r = await page.evaluate(([a, b]) => focusText(a, b), [a, b]); if (r !== 'ok') throw new Error(r) },
  }
  let failed
  try { await scenario(page, ctx) } catch (e) { failed = e }
  const vid = await page.video().path()
  await context.close(); await browser.close()
  if (failed) { console.error('scenario failed:', failed.message); process.exit(1) }
  fs.copyFileSync(vid, path.join(dir, 'silent.webm'))
  const unused = n.unused(); if (unused.length) console.log('lines never said:', unused.join(', '))
  console.log('silent', path.join(dir, 'silent.webm'))
})()
