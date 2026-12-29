// node look.js <page> <width> [height] [full|n screens] -> shots of the built site served from design/next/site
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path');
const ROOT = require('path').join(__dirname, '..', 'site');
const MIME = { html: 'text/html', js: 'text/javascript', css: 'text/css', webp: 'image/webp', jpg: 'image/jpeg', png: 'image/png', svg: 'image/svg+xml' };
(async () => {
  const [page_, w, h, mode, out] = [process.argv[2] || 'index.html', +(process.argv[3] || 1440), +(process.argv[4] || 900), process.argv[5] || 'full', process.argv[6] || require('os').tmpdir() + '/next-look/'];
  const srv = http.createServer((q, s) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { s.writeHead(404); s.end(); } else { s.writeHead(200, { 'content-type': MIME[f.split('.').pop()] || 'application/octet-stream' }); s.end(d); } }); }).listen(0);
  const port = srv.address().port;
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const p = await c.newPage(); const errs = [];
  p.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', (e) => errs.push(String(e)));
  p.on('response', (r) => { if (r.status() >= 400 && !r.url().includes('fonts.g')) errs.push(r.status() + ' ' + r.url()); });
  await p.goto(`http://localhost:${port}/${page_}`, { waitUntil: 'load' });
  await p.waitForTimeout(600);
  const H = await p.evaluate(() => document.documentElement.scrollHeight);
  const over = await p.evaluate(() => { const W = document.documentElement.clientWidth; return [...document.querySelectorAll('main *, header *, footer *')].filter((el) => { const r = el.getBoundingClientRect(); return r.width && r.right > W + 2 && !el.closest('.strip-row, .ds-three, .bdg, .wst, .reel, .stage, .ex-wall, .frame, .hero, .band, .door, .zoom, .ss-mount, .ex-col'); }).slice(0, 8).map((el) => el.className + ' ' + Math.round(el.getBoundingClientRect().right)); });
  fs.mkdirSync(out, { recursive: true });
  const name = page_.replace('.html', '') + '-' + w;
  const n = mode === 'full' ? Math.ceil(H / h) : +mode;
  for (let i = 0; i < n; i++) { await p.evaluate((y) => window.scrollTo(0, y), i * h); await p.waitForTimeout(1900); await p.screenshot({ path: `${out}/${name}-${String(i).padStart(2, '0')}.png` }); }
  console.log(page_, w, 'height', H, 'screens', n, 'sideways', await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth), 'over', JSON.stringify(over), 'errors', JSON.stringify(errs.slice(0, 6)));
  await b.close(); srv.close();
})();
