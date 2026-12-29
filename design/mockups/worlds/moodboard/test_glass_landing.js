// Shoots the door of the landing three ways at four windows: as drawn, without the words, and the letters alone in white.
// test_glass_contrast.py land <names> reads them and reports the contrast of the letters against what they stand on.
// Also prints where the headline's lines break, and how far the letters' picture is from lying exactly over the door's picture at rest.
const { chromium } = require('playwright');
const W = [[1440, 900], [1920, 1080], [820, 1100], [390, 800]];
(async () => {
  const b = await chromium.launch();
  const css = { full: '/* as drawn */', back: '.glass-wall{visibility:hidden}',
    mask: '.door .pic,.door-say,.door .rb{visibility:hidden}.door .stage{background:#000 !important}.glass-h{background:#fff !important;-webkit-background-clip:text !important;background-clip:text !important;filter:none !important;-webkit-text-stroke:0 !important}' };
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
      const a = st.getBoundingClientRect(), c = wall.getBoundingClientRect(), pic = getComputedStyle(st.querySelector('.pic')), g = getComputedStyle(h1), hr = h1.getBoundingClientRect();
      // where the door's picture is drawn (cover, 16 by 10), and where the picture inside the letters is drawn
      const f = parseFloat(pic.objectPosition) / 100, P = Math.max(a.height, a.width / 1.6), doorX = a.left + (a.width - P * 1.6) * f, doorY = a.bottom - P;
      const pos = g.backgroundPosition.split(',').pop().trim().split(' ').map(parseFloat), size = g.backgroundSize.split(',').pop().trim().split(' ').map(parseFloat);
      const off = [hr.left + pos[0] - doorX, hr.top + pos[1] - doorY, size[0] - P * 1.6, size[1] - P].map((v) => v.toFixed(1)).join(' ');
      const end = wall.querySelector('.rb').getBoundingClientRect().bottom;
      return `headline ${getComputedStyle(h1).fontSize} in ${tops} lines; door ${Math.round(a.width)} by ${Math.round(a.height)}, wall ${Math.round(c.width)} by ${Math.round(c.height)}; picture at ${pic.objectPosition}; the letters' picture is off the door's by (left top width height, px) ${off}; words end ${Math.round(a.bottom - end)} px above the foot of the door`;
    }));
    await p.close();
  }
  await b.close();
})();
