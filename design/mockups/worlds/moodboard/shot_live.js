const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [390, 844], [820, 900]]) for (const s of ['night', 'day']) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + __dirname + '/_plain/Live-' + s + '.html', { waitUntil: 'networkidle' }).catch(e => console.log('goto', e.message));
    await p.evaluate(() => document.fonts.ready);
    const H = await p.evaluate(() => Math.ceil(document.body.firstElementChild.getBoundingClientRect().height));
    console.log(w, s, 'height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
    await p.screenshot({ path: __dirname + '/_plain/live-' + s + '-' + w + '.png', fullPage: true });
    if (w === 1440 && s === 'night') { const fs = require('fs'); const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z['LiveGlass.dc.html'] = H; fs.writeFileSync(f, JSON.stringify(z)); }
    await p.close();
  }
  await b.close();
})();
