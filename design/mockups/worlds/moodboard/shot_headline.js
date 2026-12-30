const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1990, height: 1400 }, reducedMotion: 'reduce' });
  await p.goto('file://' + __dirname + '/_plain/Headline.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const H = await p.evaluate(() => Math.ceil(document.querySelector('.mock').getBoundingClientRect().height));
  console.log('height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
  console.log(JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('.glass-h')].map((h) => { const lh = parseFloat(getComputedStyle(h).lineHeight); const d = h.closest('.door').getBoundingClientRect(); return Math.round(d.width) + 'x' + Math.round(d.height) + ' ' + getComputedStyle(h).fontSize + ' ' + [...h.querySelectorAll('span')].map((s) => Math.round(s.getBoundingClientRect().height / lh) + 'l/' + Math.round((() => { const r = document.createRange(); r.selectNodeContents(s); return r.getBoundingClientRect().width; })())).join(' '); }))));
  const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); z['Headline.dc.html'] = H; fs.writeFileSync(f, JSON.stringify(z));
  await p.screenshot({ path: __dirname + '/_plain/Headline.png', fullPage: true });
  await b.close();
})();
