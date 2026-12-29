const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [820, 1100], [390, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const H = await p.evaluate(() => Math.ceil(document.body.scrollHeight));
    console.log(w, 'height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
    await p.screenshot({ path: `${__dirname}/_plain/Landing-${w}.png`, fullPage: true });
    await p.screenshot({ path: `${__dirname}/_plain/Landing-${w}-fold.png` });
    if (w === 1440) { const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z['Landing.dc.html'] = H; fs.writeFileSync(f, JSON.stringify(z)); }
    await p.close();
  }
  await b.close();
})();
