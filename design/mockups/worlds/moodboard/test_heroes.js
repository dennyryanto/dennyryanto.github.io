// Runs the pages' own pointer handler (taken from the artboard file) against the plain copy, and reports what it changes.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const src = fs.readFileSync(__dirname + '/project/HeroFluted.dc.html', 'utf8');
  const logic = src.match(/<script type="text\/x-dc"[^>]*>([\s\S]*?)<\/script>/)[1];
  const holes = [...new Set([...src.matchAll(/\{\{\s*([\w.]+)\s*\}\}/g)].map(m => m[1]))];
  console.log('holes', holes.join(', '));
  const b = await chromium.launch();
  for (const reduce of [false, true]) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, reducedMotion: reduce ? 'reduce' : 'no-preference' });
    await p.goto('file://' + __dirname + '/_plain/HeroFluted.html', { waitUntil: 'networkidle' });
    await p.evaluate((logic) => {
      class DCLogic {}
      const C = new Function('DCLogic', logic + '; return Component;')(DCLogic);
      const vals = new C().renderVals();
      const root = document.querySelector('#top > div');
      root.addEventListener('pointermove', vals.move);
    }, logic);
    const read = () => p.evaluate(() => ({ band: document.querySelector('[data-band]').style.left, lx: document.querySelector('nav[data-glass]').style.getPropertyValue('--lx') }));
    const out = [];
    for (const x of [100, 720, 1400]) { await p.mouse.move(x, 400); await p.waitForTimeout(120); out.push(JSON.stringify(await read())); }
    console.log(reduce ? 'reduced motion' : 'motion allowed', out.join('  '));
    await p.close();
  }
  await b.close();
})();
