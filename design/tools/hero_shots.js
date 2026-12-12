// Captures the real product screens shown in each case hero's "peek" strip (the PEEK table in build_hifi.py) from the BUILT page.
//   1. rebuild the site (build_hifi.py, then build_site.py), so the page and its demos are current
//   2. serve the repo root:        python3 -m http.server 8813 --directory .
//   3. node design/tools/hero_shots.js [base url, default http://localhost:8813]
// Writes design/images/hero/<case>-<n>.webp: each screen alone (no device bezel, stage or overlay cards), 400px tall (2x the largest
// height it is shown at), WebP quality ~82 (stepped down if a file passes 30 KB), rounded corners kept as transparency.
// Needs Playwright and Python 3 with Pillow (the same as the site build). Commit the images; build_hifi.py reads them.
// Re-run when a screen changes: a stageshow demo, a product screen in a drawer, a photo or a concept screen. Then rebuild.
// How each one is reached:
//   - the demos (linkaja-home, linkaja-routing, ai-decision-desk, ai-chrona) are shot at their finished frame (reduced motion);
//   - the Komunal flow is a loop, so its three steps are reached on a fake clock (page.clock): the clock runs in 100ms steps
//     until the step's own state shows in the DOM (detail page; amount with the rail recommended; the success cover), then
//     it stops (the clock is paused, so nothing moves while it is shot) and the screen is shot once its CSS transitions have settled;
//   - the drawer screens (MyPaylater, Dash tablets) are shot where they are laid out; the photos and concept screens are
//     the image files themselves, resized.
const { chromium } = require('playwright')
const { execFileSync } = require('node:child_process')
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')

const BASE = process.argv[2] || 'http://localhost:8813'
const OUT = path.join(__dirname, '..', 'images', 'hero')
const H = 400
const TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'hero-'))

// resize to H tall, mask the corners (radius in source px) and write WebP; steps the quality down if the file is over the budget
const PY = `
import sys, io
from PIL import Image, ImageDraw
src, dst, r, budget, bottom = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), sys.argv[5] == '1'
im = Image.open(src).convert('RGB')
sc = ${H} / im.height
w, h = round(im.width * sc), ${H}
im = im.resize((w, h), Image.LANCZOS)
if r > 0:
    S = 4
    m = Image.new('L', (w * S, h * S), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * S - 1, h * S - 1), radius=r * sc * S, fill=255)
    if bottom: ImageDraw.Draw(m).rectangle((0, 0, w * S, r * sc * S * 2), fill=255)
    im = im.convert('RGBA'); im.putalpha(m.resize((w, h), Image.LANCZOS))
for q in (82, 78, 74, 70, 66, 62, 58):
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6)
    if b.tell() <= budget: break
open(dst, 'wb').write(b.getvalue())
print(w, h, q, b.tell())
`
function encode(pngPath, name, radius, bottomOnly = false) {
  const dst = path.join(OUT, name + '.webp')
  const [w, h, q, bytes] = execFileSync('python3', ['-I', '-c', PY, pngPath, dst, String(radius), String(30 * 1024), bottomOnly ? '1' : '']).toString().trim().split(' ')
  console.log(name.padEnd(12), w + 'x' + h, 'q' + q, (bytes / 1024).toFixed(1) + ' KB')
}

// an element's screenshot plus the radius of its corners as drawn (computed radius x the stage's scale x deviceScaleFactor).
// clipTo: the stage clips this screen (the LinkAja chat phone runs off the top of its stage), so only the part inside the stage is
// shot, and only its bottom corners are rounded.
async function shoot(loc, name, clipTo) {
  await loc.scrollIntoViewIfNeeded()
  const r = await loc.evaluate((e, clipSel) => {
    const box = e.getBoundingClientRect()
    let top = box.top, bottom = box.bottom
    if (clipSel) { const c = e.closest(clipSel).getBoundingClientRect(); top = Math.max(top, c.top); bottom = Math.min(bottom, c.bottom) }
    return { radius: parseFloat(getComputedStyle(e).borderTopLeftRadius) * (e.offsetWidth ? box.width / e.offsetWidth : 1), x: box.left + scrollX, y: top + scrollY, w: box.width, h: bottom - top }
  }, clipTo)
  const png = path.join(TMP, name + '.png')
  if (clipTo) await loc.page().screenshot({ path: png, fullPage: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h } })
  else await loc.screenshot({ path: png })
  encode(png, name, (r.radius || 0) * 2, !!clipTo)
}

async function open(page, id) {
  await page.goto(`${BASE}/#${id}`, { waitUntil: 'load' })
  await page.waitForSelector(`#${id}`)
  if ((await page.getAttribute(`#${id} .mk-toggle`, 'aria-expanded')) !== 'true') await page.click(`#${id} .mk-toggle`)
  await page.waitForTimeout(1200)
  await page.addStyleTag({ content: '.ss-cursor, .ss-keys, .ss-connector { display: none !important }' })
}

// a product screen (a container-type: size box) inside the drawer block with this heading
const screenIn = (page, id, heading, n = 0) =>
  page.locator(`#${id} .mk-block:has(.mk-lt:text-is("${heading}")) div[style*="container-type: size"]`).nth(n)

async function ready(page, demo) {
  const m = page.locator(`.ss-mount[data-ss="${demo}"]`)
  await m.scrollIntoViewIfNeeded()
  await page.waitForSelector(`.ss-mount[data-ss="${demo}"].ss-ready`, { timeout: 15000 })
  await page.waitForTimeout(600)
  return m
}

;(async () => {
  fs.mkdirSync(OUT, { recursive: true })
  const b = await chromium.launch()
  const still = await b.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2, reducedMotion: 'reduce' })
  const p = await still.newPage()

  // linkaja: home, support chat (finished frame), first MyPaylater screen
  await open(p, 'linkaja')
  await shoot((await ready(p, 'linkaja-home')).locator('.ss-phone__screen'), 'linkaja-1')
  // the chat fades out under its top edge, to whatever is behind the phone: give the screen its own ground (the app's #f3f4fa) so it fades to that
  await p.addStyleTag({ content: '.ss-mount[data-ss="linkaja-routing"] .ss-phone__screen { background: #f3f4fa !important }' })
  await shoot((await ready(p, 'linkaja-routing')).locator('.ss-phone__screen'), 'linkaja-2', '.ss-stage')
  await shoot(screenIn(p, 'linkaja', 'Self-service screens that absorb the volume'), 'linkaja-3')

  // board: Dash ordering tablet, Dash captain tablet
  await open(p, 'board')
  await shoot(screenIn(p, 'board', 'Dash ordering platform'), 'board-1')
  await shoot(screenIn(p, 'board', 'Dash captain app and back office'), 'board-2')

  // ai: decision desk (its window), Chrona (its phone screen)
  await open(p, 'ai')
  await shoot((await ready(p, 'ai-decision-desk')).locator('.dd-win'), 'ai-1')
  await shoot((await ready(p, 'ai-chrona')).locator('.ss-phone__screen'), 'ai-2')

  // lab: the two nightstand photos; lab-ui: the four concept screens (the image files, resized)
  const files = async (sel) => {
    const srcs = await p.locator(sel).evaluateAll((els) => els.map((e) => e.getAttribute('src')))
    return Promise.all(srcs.map(async (s) => (await p.context().request.get(new URL(s, BASE + '/').href)).body()))
  }
  const save = (buf, name) => { const f = path.join(TMP, name + '.src'); fs.writeFileSync(f, buf); encode(f, name, 0) }
  await open(p, 'lab')
  ;(await files('#lab img[alt^="Garmin Daily Brief e-ink panel showing"]')).slice(0, 2).forEach((buf, i) => save(buf, `lab-${i + 1}`))
  await open(p, 'lab-ui')
  ;(await files('#lab-ui img[alt^="Concept screen:"]')).slice(0, 4).forEach((buf, i) => save(buf, `lab-ui-${i + 1}`))
  await still.close()

  // komunal: the loop on a fake clock, stepped until each screen's own state shows
  const live = await b.newContext({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2 })
  const k = await live.newPage()
  await k.clock.install()
  await k.goto(`${BASE}/#komunal`, { waitUntil: 'load' })
  await k.clock.pauseAt(Date.now() + 1500)                      // time then stands still until runFor moves it
  await k.waitForTimeout(2000)
  await k.addStyleTag({ content: '.ss-cursor, .ss-keys, .ss-connector { display: none !important }' })
  const root = '.ss-mount[data-ss="komunal-shipped-flow"]'
  const screen = (await ready(k, 'komunal-shipped-flow')).locator('.ss-phone__screen')
  const reach = async (name, test, extra = 0) => {
    for (let t = 0; ; t++) {
      if (t === 600) throw new Error('never reached ' + name)   // 60s of loop time
      await k.clock.runFor(100); await k.waitForTimeout(25)
      if (await k.evaluate(test, root)) break
    }
    if (extra) { await k.clock.runFor(extra); await k.waitForTimeout(25) }
    await k.waitForTimeout(900)                                  // the clock is stopped: only CSS transitions settle
    await shoot(screen, name)
  }
  // 1 the BPR detail page: every pushed screen parked at the right and the success cover down
  await reach('komunal-1', (r) => [...document.querySelectorAll(r + ' .kd-push')].every((e) => e.dataset.at === 'right') && !document.querySelector(r + ' .kd-cover[data-up]'), 350)
  // 2 the amount step: pushed in, the warning up, the rail recommended and the button live
  await reach('komunal-2', (r) => !!document.querySelector(r + ' .kd-cta[data-ready]') && document.querySelector(r + ' .kd-push').dataset.at === 'in' && !!document.querySelector(r + ' .kd-opt[data-on]'))
  // 3 the success cover, 1.7s after it comes up: its total is a roll of digit reels that has landed, and the loop has not yet dismissed it (2.8s)
  await reach('komunal-3', (r) => !!document.querySelector(r + ' .kd-cover[data-up]'), 1700)
  await b.close()
  fs.rmSync(TMP, { recursive: true, force: true })
})()
