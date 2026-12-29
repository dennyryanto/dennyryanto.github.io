const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 1000 }, deviceScaleFactor: 1 });
  await p.goto('file://' + __dirname + '/_plain/Concrete.html', { waitUntil: 'networkidle' }).catch(e => console.log('goto', e.message));
  await p.evaluate(() => document.fonts.ready);
  const h = await p.evaluate(() => Math.ceil(document.body.firstElementChild.getBoundingClientRect().height));
  const fs = require('fs'); const f = __dirname + '/sizes.json'; const s = JSON.parse(fs.readFileSync(f)); s['Concrete.dc.html'] = h; fs.writeFileSync(f, JSON.stringify(s));
  console.log('Concrete', h, await p.evaluate(() => document.documentElement.scrollWidth));
  await b.close();
})();
