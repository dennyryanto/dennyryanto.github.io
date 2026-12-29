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

// the cascade: where each band sits when the last one has reached its place (the names should pile up one line apart under the
// bar), and that every button and every piece of the bar is 44 px high
(async () => {
  const { chromium } = require('playwright');
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [390, 844], [1440, 600]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    const at = await p.evaluate(() => { const c = document.querySelector('.cascade'), n = c.querySelectorAll('.band'); return c.getBoundingClientRect().top + scrollY + (n.length - 1) * n[0].offsetHeight; });
    await p.evaluate((y) => scrollTo(0, y), at - 320); await p.waitForTimeout(150);     // the last band is about to arrive under the pile
    const tops = await p.evaluate(() => [...document.querySelectorAll('.band')].map((x) => Math.round(x.getBoundingClientRect().top)));
    const hs = await p.evaluate(() => [...document.querySelectorAll('.bar-name, .bar-links, .rb, .wb')].filter((x) => x.offsetParent).map((x) => Math.round(x.getBoundingClientRect().height)));
    console.log(`${w} by ${h}: band tops ${tops.join(' ')}; heights of bar pieces and buttons ${[...new Set(hs)].join(' ')} (50 is the dock of links on a phone)`);
    await p.close();
  }
  await b.close();
})();
