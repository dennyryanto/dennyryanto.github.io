// Cuts single elements out of the lab's own pages, with nothing behind them, so the site can lay them on a page by themselves.
// usage: node grab_parts.js <path to experiments-lab/crew-health> <out dir>
// It borrows the lab's stand-in for the canvas viewer (build/shot.js) to fill the page before the cut.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , LAB, OUT] = process.argv;
const src = fs.readFileSync(path.join(LAB, 'build/shot.js'), 'utf8');
const RT = (0, eval)(src.slice(src.indexOf('const RT=') + 9, src.indexOf('`;\n(async') + 1));
const JOBS = [['Badge-crew.dc.html', '.bd-body', 'badge']];     // page, what to cut, name
(async () => {
  const b = await chromium.launch();
  for (const [file, sel, name] of JOBS) {
    const p = await b.newPage({ viewport: { width: 1240, height: 1800 }, deviceScaleFactor: 8 });
    await p.route('**/support.js', (r) => r.fulfill({ contentType: 'text/javascript', body: RT }));
    await p.goto('file://' + path.join(LAB, 'project', file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.addStyleTag({ content: 'html,body{background:transparent !important}' });
    const n = await p.evaluate((s) => { const l = [...document.querySelectorAll(s)]; l.forEach((e) => { for (let q = e.parentElement; q; q = q.parentElement) { q.style.background = 'transparent'; q.style.borderColor = 'transparent'; } }); return l.length; }, sel);
    for (let i = 0; i < n; i++) {
      const el = p.locator(sel).nth(i), r = await el.boundingBox();
      await el.screenshot({ path: path.join(OUT, `${name}-${i}.png`), omitBackground: true });
      console.log(name, i, Math.round(r.width), 'x', Math.round(r.height), (await el.innerText()).split('\n')[0]);
    }
    await p.close();
  }
  await b.close();
})();
