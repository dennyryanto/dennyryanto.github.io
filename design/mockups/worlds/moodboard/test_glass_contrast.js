// Shoots each hero of the glass board three ways: as drawn, without the headline, and the letters alone in white.
// test_glass_contrast.py glass <names> reads the three and reports the contrast of the letters against what they stand on.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2400, height: 1400 } });
  await p.goto('file://' + __dirname + '/_plain/GlassHero.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const n = await p.evaluate(() => document.querySelectorAll('.gh').length);
  const css = { full: '/* as drawn */', back: '.gh-glass,.gh-over,.gh-under{visibility:hidden}',
    mask: '.gh img,.gh-under,.gh>div,.gh>.bar-at{visibility:hidden}.gh{background:#000 !important}.gh-over g{fill:#fff !important;stroke:none !important}' };
  for (const k of Object.keys(css)) {
    const tag = await p.addStyleTag({ content: css[k] });
    for (let i = 0; i < n; i++) await p.locator('.gh').nth(i).screenshot({ path: `${__dirname}/_plain/glass-${i}-${k}.png` });
    await tag.evaluate(e => e.remove());
  }
  console.log('heroes', n);
  await b.close();
})();
