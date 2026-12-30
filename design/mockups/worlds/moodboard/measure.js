const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const out = {};
  for (const [f, w] of [['Main', 2400], ['Daylight', 1600], ['DarkGlass', 1600], ['Greenhouse', 1600]]) {
    const p = await b.newPage({ viewport: { width: w, height: 1000 }, deviceScaleFactor: 1 });
    await p.goto('file://' + __dirname + '/_plain/' + f + '.html', { waitUntil: 'networkidle' }).catch(e => console.log('goto', e.message));
    await p.evaluate(() => document.fonts.ready);
    const fonts = await p.evaluate(() => [...document.fonts].filter(x => x.status === 'loaded').map(x => x.family).filter((v, i, a) => a.indexOf(v) === i));
    const h = await p.evaluate(() => Math.ceil(document.body.firstElementChild.getBoundingClientRect().height));
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    out[f + '.dc.html'] = h; console.log(f, h, sw, fonts.join(','));
    await p.screenshot({ path: __dirname + '/_plain/' + f + '.png', fullPage: true });
    await p.close();
  }
  require('fs').writeFileSync(__dirname + '/sizes.json', JSON.stringify(out));
  await b.close();
})();
