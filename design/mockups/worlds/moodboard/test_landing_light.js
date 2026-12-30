// the pointer light: runs the artboard's own handler against the plain copy
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const src = fs.readFileSync(__dirname + '/project/Landing.dc.html', 'utf8');
  const logic = src.match(/data-dc-script[^>]*>([\s\S]*?)<\/script>/)[1];
  const b = await chromium.launch();
  for (const rm of ['no-preference', 'reduce']) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, reducedMotion: rm });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate((code) => {
      window.DCLogic = class {};
      const C = new Function(code + '; return Component;')();
      const v = new C().renderVals();
      document.querySelector('#top').addEventListener('pointermove', v.move);
    }, logic);
    await p.mouse.move(700, 40); await p.waitForTimeout(80); await p.mouse.move(720, 44); await p.waitForTimeout(120);
    console.log(rm, await p.evaluate(() => [...document.querySelectorAll('[data-glass]')].slice(0, 3).map((el) => el.style.getPropertyValue('--lx') + '/' + el.style.getPropertyValue('--ly')).join('  ')));
    await p.close();
  }
  await b.close();
})();
