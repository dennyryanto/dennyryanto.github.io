// what is behind the words on each band: clips of the picture under each line, with the words hidden, and the colour of the
// words, written to _plain/ct.json and _plain/ct-*.png. Run after `python3 gen_landing.py plain`; the contrast is then worked out
// from the clips (5th or 95th percentile of the picture against the ink). Last run: every line 5.6:1 or better at 1440 and 390.
const { chromium } = require('playwright');
const fs = require('fs');
const dir = __dirname + '/_plain/';
(async () => {
  const b = await chromium.launch(); const out = [];
  for (const [w, h] of [[1440, 600], [390, 650]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });
    await p.goto('file://' + dir + 'Landing.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const n = await p.locator('.band').count();
    for (let i = 0; i < n; i++) {
      await p.evaluate((i) => document.querySelectorAll('.band')[i].scrollIntoView({ block: 'center' }), i); await p.waitForTimeout(200);
      const items = await p.evaluate((i) => { const bd = document.querySelectorAll('.band')[i];
        return [...bd.querySelectorAll('h2, .band-what, .band-who')].map(x => { const r = document.createRange(); r.selectNodeContents(x); const q = r.getBoundingClientRect();
          return { k: x.className || 'h2', color: getComputedStyle(x).color, size: getComputedStyle(x).fontSize, x: q.x, y: q.y, w: q.width, h: q.height }; }); }, i);
      await p.addStyleTag({ content: '.band-text{visibility:hidden}' });
      for (const [j, it] of items.entries()) { const f = `${dir}ct-${w}-${i}-${j}.png`;
        await p.screenshot({ path: f, clip: { x: it.x, y: it.y, width: it.w, height: it.h } }); out.push({ w, band: i, ...it, f }); }
      await p.evaluate(() => document.querySelectorAll('style').forEach(s => { if (s.textContent === '.band-text{visibility:hidden}') s.remove(); }));
    }
    await p.close();
  }
  fs.writeFileSync(dir + 'ct.json', JSON.stringify(out)); await b.close();
})();
