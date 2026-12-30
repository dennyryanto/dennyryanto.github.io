// The headline's parallax: the door at three scroll positions and three pointer positions, and what the browser computed.
// usage: node test_glass_parallax.js [width height]   writes _plain/par-<w>-<name>.png
const { chromium } = require('playwright');
(async () => {
  const w = +process.argv[2] || 1440, h = +process.argv[3] || 900;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: w, height: h } });
  await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1600);
  const read = () => p.evaluate(() => {
    const h1 = document.querySelector('.glass-h'), pic = document.querySelector('.door .stage .pic');
    const c = getComputedStyle(h1), r = h1.getBoundingClientRect(), q = pic.getBoundingClientRect();
    return { scroll: Math.round(scrollY), h1Top: Math.round(r.top), wallTop: Math.round(q.top), wallMoved: getComputedStyle(pic).translate, glass: c.backgroundPosition, shift: c.translate };
  });
  for (const y of [0, Math.round(h * .22), Math.round(h * .45)]) {
    await p.evaluate((y) => scrollTo(0, y), y); await p.waitForTimeout(250);
    await p.screenshot({ path: `${__dirname}/_plain/par-${w}-s${y}.png` });
    console.log(JSON.stringify(await read()));
  }
  await p.evaluate(() => scrollTo(0, 0));
  for (const [n, x, y] of [['left', .12, .4], ['mid', .5, .4], ['right', .88, .4]]) {
    await p.mouse.move(w * x, h * y); await p.waitForTimeout(250);
    await p.screenshot({ path: `${__dirname}/_plain/par-${w}-p${n}.png` });
    console.log(n, JSON.stringify(await read()));
  }
  console.log('sideways scroll', await p.evaluate(() => document.documentElement.scrollWidth - innerWidth));
  await b.close();
})();
