const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 1200 } });
  await p.goto('file://' + __dirname + '/_plain/Iteration.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const H = await p.evaluate(() => Math.ceil(document.body.scrollHeight));
  console.log('height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
  // one picture early in the loop and one late, to see both ends of each arrival
  await p.evaluate(() => document.getAnimations().forEach((a) => { a.pause(); a.currentTime = 600; }));
  await p.screenshot({ path: __dirname + '/_plain/Iteration-start.png', fullPage: true });
  await p.evaluate(() => document.getAnimations().forEach((a) => { a.currentTime = 2000; }));
  await p.screenshot({ path: __dirname + '/_plain/Iteration-mid.png', fullPage: true });
  await p.evaluate(() => document.getAnimations().forEach((a) => { a.currentTime = 5000; }));
  await p.screenshot({ path: __dirname + '/_plain/Iteration.png', fullPage: true });
  const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z['Iteration.dc.html'] = H; fs.writeFileSync(f, JSON.stringify(z));
  await b.close();
})();
