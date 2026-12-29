// the arrival: how blurred the whole picture is as a room scrolls in, with motion allowed and with reduced motion
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const rm of ['no-preference', 'reduce']) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, reducedMotion: rm });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    const top = await p.evaluate(() => document.querySelector('#linkaja').getBoundingClientRect().top + scrollY);
    const out = [];
    for (const d of [-900, -700, -450, -250, -150, 0, 200]) {
      await p.evaluate((y) => scrollTo(0, y), top + d); await p.waitForTimeout(120);
      out.push(await p.evaluate(() => { const s = getComputedStyle(document.querySelector('#linkaja .pic')); return (s.filter.match(/blur\(([\d.]+)px\)/) || [0, '0'])[1] + 'px'; }));
      if (rm === 'no-preference' && (d === -450 || d === -250)) await p.screenshot({ path: __dirname + '/_plain/arrive' + d + '.png' });
    }
    console.log(rm, out.join('  '));
    await p.close();
  }
  await b.close();
})();
