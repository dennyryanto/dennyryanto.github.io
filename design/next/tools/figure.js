// node el.js <page> <width> <selector> <out prefix> : a picture of each figure that holds the selector, after its build-in
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..', 'site');
const [pg, w, sel, out] = process.argv.slice(2);
const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); } else { r.end(d); } }); }).listen(0, async () => {
  fs.mkdirSync(require('os').tmpdir() + '/next-look', { recursive: true }); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1 });
  await p.goto(`http://localhost:${srv.address().port}/${pg}`); await p.waitForTimeout(600);
  const n = await p.locator(sel).count();
  for (let i = 0; i < n; i++) { const fig = p.locator(sel).nth(i).locator('xpath=ancestor-or-self::figure[1]'); await fig.scrollIntoViewIfNeeded(); await p.waitForTimeout(3200); await fig.screenshot({ path: `${require('os').tmpdir()}/next-look/${out}-${i}.png` }); console.log(`${require('os').tmpdir()}/next-look/${out}-${i}.png`, JSON.stringify(await fig.boundingBox())); }
  await b.close(); srv.close(); });
