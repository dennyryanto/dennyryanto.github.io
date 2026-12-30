const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2904, height: 1000 } });
  await p.goto('file://' + __dirname + '/_plain/fonts.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  console.log(await p.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family).filter((v, i, a) => a.indexOf(v) === i).join(', ')));
  await p.screenshot({ path: __dirname + '/_plain/fonts.png', fullPage: true }); await b.close(); })();
