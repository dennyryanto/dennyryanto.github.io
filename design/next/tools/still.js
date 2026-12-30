// node still.js : every page with reduced motion asked for, and with scripts off: nothing may stay invisible
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', 'site');
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.end(d); } }); }).listen(0, async () => {
  const b = await chromium.launch();
  for (const pg of ['index', 'linkaja', 'komunal', 'dash-lumio', 'ai', 'restaurant-os', 'space-station', 'acme-deposito', 'lab', 'about']) {
    for (const js of [true, false]) {
      const c = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce', javaScriptEnabled: js }); const p = await c.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 80)));
      await p.goto(`http://localhost:${srv.address().port}/${pg}.html`); await p.waitForTimeout(500);
      // the button that enlarges a screen shows on hover, focus and touch, and the space station's pickers stack their
      // pages with one showing: neither counts. Without scrolling: anything else in the page that stays invisible would be content lost to someone who asked for no motion or has no scripts
      const hid = await p.evaluate(() => [...document.querySelectorAll('main *, header *')].filter((el) => { const s = getComputedStyle(el); return el.getBoundingClientRect().width > 0 && (+s.opacity < .05) && !el.closest('[aria-hidden="true"], dialog, .ss-mount, .zoom-b') && el.tagName !== 'INPUT' && !/^(p\d|bdg-scr)/.test(el.className) ; }).length);
      const anim = await p.evaluate(() => document.getAnimations().filter((a) => a.playState === 'running').length);
      console.log(pg, js ? 'reduced motion' : 'no scripts   ', 'invisible', hid, 'running animations', anim, 'errors', errs.length);
      await c.close();
    }
  }
  await b.close(); srv.close(); });
