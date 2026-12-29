// the list of parts: which pill is marked as the page scrolls, and that it stays at the foot of the window
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [390, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + __dirname + '/_plain/Room.html', { waitUntil: 'networkidle' });
    const out = [];
    for (const id of ['top', 'crew-wall', 'medic', 'fire-alarm', 'spacewalk', 'badge']) {
      await p.evaluate((i) => { const el = document.getElementById(i); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - (i === 'top' ? 0 : window.innerHeight * 0.3)); }, id);
      await p.waitForTimeout(250);
      out.push(id + ' -> ' + await p.evaluate(() => {
        const on = [...document.querySelectorAll('.spy a')].filter((a) => getComputedStyle(a).backgroundColor !== 'rgba(0, 0, 0, 0)').map((a) => a.textContent);
        const r = document.querySelector('.spy').getBoundingClientRect();
        return '[' + on.join(',') + '] pill ' + Math.round(r.top) + '..' + Math.round(r.bottom) + ' w' + Math.round(r.width);
      }));
      if (id === 'fire-alarm') await p.screenshot({ path: `${__dirname}/_plain/Room-${w}-fire.png` });
    }
    console.log(w, '\n  ' + out.join('\n  '));
    await p.close();
  }
  await b.close();
})();
