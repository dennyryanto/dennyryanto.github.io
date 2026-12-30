const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [820, 1100], [390, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(1500);     // the headline has come into focus
    const H = await p.evaluate(() => Math.ceil(document.body.scrollHeight));
    console.log(w, 'height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
    await p.screenshot({ path: `${__dirname}/_plain/Landing-${w}.png`, fullPage: true });
    await p.screenshot({ path: `${__dirname}/_plain/Landing-${w}-fold.png` });
    if (w === 1440 || w === 390) {     // the canvas shows the page in a frame as tall as the page, so that is the height it needs
      await p.setViewportSize({ width: w, height: 20000 });
      const T = await p.evaluate(() => Math.ceil(document.getElementById('top').getBoundingClientRect().height));
      const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z[w === 1440 ? 'Landing.dc.html' : 'LandingPhone.dc.html'] = T; fs.writeFileSync(f, JSON.stringify(z)); console.log('in a tall frame', T);
    }
    await p.close();
  }
  await b.close();
})();
