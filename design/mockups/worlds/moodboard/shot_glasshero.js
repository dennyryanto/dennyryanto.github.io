const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 1400 } });
  await p.goto('file://' + __dirname + '/_plain/GlassHero.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const H = await p.evaluate(() => Math.ceil(document.querySelector('.mock').getBoundingClientRect().height));
  console.log('height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
  const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z['GlassHero.dc.html'] = H; fs.writeFileSync(f, JSON.stringify(z));
  await p.screenshot({ path: __dirname + '/_plain/GlassHero.png', fullPage: true });
  await b.close();
})();
