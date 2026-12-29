// Shoots the door of the landing three ways at four windows: as drawn, without the words, and the letters alone in white.
// test_glass_contrast.py land <names> reads them and reports the contrast of the letters against what they stand on.
// Also prints where the headline's lines break, and that the letters' picture lies exactly over the door's picture.
const { chromium } = require('playwright');
const W = [[1440, 900], [1920, 1080], [820, 1100], [390, 800]];
(async () => {
  const b = await chromium.launch();
  const css = { full: '/* as drawn */', back: '.glass-wall{visibility:hidden}',
    mask: '.door .pic,.door-say,.door .rb{visibility:hidden}.door .stage{background:#000 !important}.glass-wall{background:#fff !important;-webkit-background-clip:text !important;background-clip:text !important;filter:none !important}.glass-h{-webkit-text-stroke:0 !important}' };
  for (let i = 0; i < W.length; i++) {
    const [w, h] = W[i];
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.addStyleTag({ content: '.bar-at{visibility:hidden}' });
    for (const k of Object.keys(css)) {
      const tag = await p.addStyleTag({ content: css[k] });
      await p.locator('.door').screenshot({ path: `${__dirname}/_plain/land-${i}-${k}.png` });
      await tag.evaluate((e) => e.remove());
    }
    console.log(`${w} by ${h}:`, await p.evaluate(() => {
      const h1 = document.querySelector('.glass-h'), st = document.querySelector('.door .stage'), wall = document.querySelector('.glass-wall');
      const ys = [];
      h1.querySelectorAll('span').forEach((sp) => { const r = document.createRange(); r.selectNodeContents(sp.firstChild); [...r.getClientRects()].forEach((x) => { if (!ys.some((y) => Math.abs(y - x.top) < 8)) ys.push(x.top); }); });
      const tops = ys.length;
      const a = st.getBoundingClientRect(), c = wall.getBoundingClientRect(), pic = getComputedStyle(st.querySelector('.pic')), g = getComputedStyle(wall);
      const end = wall.querySelector('.rb').getBoundingClientRect().bottom;
      return `headline ${getComputedStyle(h1).fontSize} in ${tops} lines; door ${Math.round(a.width)} by ${Math.round(a.height)}, wall ${Math.round(c.width)} by ${Math.round(c.height)}; picture at ${pic.objectPosition}, glass at ${g.backgroundPosition.split(',').pop().trim()}; words end ${Math.round(a.bottom - end)} px above the foot of the door`;
    }));
    await p.close();
  }
  await b.close();
})();
