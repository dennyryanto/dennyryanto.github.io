// the sweep: where the band is as a room scrolls in, with motion allowed and with reduced motion
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const rm of ['no-preference', 'reduce']) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, reducedMotion: rm });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    const top = await p.evaluate(() => document.querySelector('#linkaja').getBoundingClientRect().top + scrollY);
    const out = [];
    for (const d of [-900, -500, -300, -150, 0, 200]) {
      await p.evaluate((y) => scrollTo(0, y), top + d); await p.waitForTimeout(120);
      out.push(await p.evaluate(() => { const s = document.querySelector('#linkaja .sweep'), r = s.getBoundingClientRect(); return getComputedStyle(s).display === 'none' ? 'hidden' : Math.round(r.left) + '..' + Math.round(r.right); }));
      if (rm === 'no-preference' && d === -300) await p.screenshot({ path: __dirname + '/_plain/sweep.png' });
    }
    console.log(rm, out.join('  '));
    await p.close();
  }
  await b.close();
})();
