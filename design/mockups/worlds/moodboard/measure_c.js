const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 1000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/_plain/' + (process.argv[2] || 'Concrete') + '.html', { waitUntil: 'networkidle' }).catch(e => console.log('goto', e.message));
  await p.evaluate(() => document.fonts.ready); if (process.argv[3]) await p.screenshot({ path: __dirname + '/_plain/' + process.argv[2] + '.png', fullPage: true });
  const h = await p.evaluate(() => Math.ceil(document.body.firstElementChild.getBoundingClientRect().height));
  const fs = require('fs'); const f = __dirname + '/sizes.json'; const s = JSON.parse(fs.readFileSync(f)); s[(process.argv[2] || 'Concrete') + '.dc.html'] = h; fs.writeFileSync(f, JSON.stringify(s));
  console.log(process.argv[2] || 'Concrete', h, await p.evaluate(() => document.documentElement.scrollWidth));
  await b.close();
})();
