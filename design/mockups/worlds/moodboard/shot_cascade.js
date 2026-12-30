// the cascade seen in a window: screenshots at several scroll positions, with where each band sits
const { chromium } = require('playwright');
const dir = __dirname + '/_plain/';
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + dir + 'Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const top = await p.evaluate(() => document.querySelector('.cascade').getBoundingClientRect().top + scrollY);
    const B = await p.evaluate(() => document.querySelector('.band').getBoundingClientRect().height);
    const stops = process.argv[2] ? process.argv[2].split(',').map(Number) : [-0.9, 0.2, 1.1, 2.0, 2.6, 3.3, 3.9];
    for (const [i, f] of stops.entries()) {
      await p.evaluate((y) => scrollTo(0, y), top + f * B); await p.waitForTimeout(250);
      const tops = await p.evaluate(() => [...document.querySelectorAll('.band')].map(x => Math.round(x.getBoundingClientRect().top)).join(' '));
      console.log(w, f, 'band tops', tops);
      await p.screenshot({ path: `${dir}casc-${w}-${i}.png` });
    }
    await p.close();
  }
  await b.close();
})();
