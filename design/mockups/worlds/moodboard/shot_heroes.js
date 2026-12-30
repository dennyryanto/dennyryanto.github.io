const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const f = __dirname + '/sizes.json'; const z = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f)) : {};
  for (const [n, W] of [['HeroWall', 1440], ['HeroFluted', 1440], ['HeroLabels', 1440], ['HeroColumn', 1440], ['GlassType', 2400]]) {
    for (const w of (W === 2400 ? [2400] : [1440, 390])) {
      const p = await b.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
      await p.goto('file://' + __dirname + '/_plain/' + n + '.html', { waitUntil: 'networkidle' }).catch(e => console.log('goto', e.message));
      await p.evaluate(() => document.fonts.ready);
      const H = await p.evaluate(() => Math.ceil(document.body.scrollHeight));
      console.log(n, w, 'height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
      await p.screenshot({ path: __dirname + '/_plain/' + n + '-' + w + '.png', fullPage: true });
      if (w === W) z[n + '.dc.html'] = H;
      await p.close();
    }
  }
  fs.writeFileSync(f, JSON.stringify(z));
  await b.close();
})();
