// Cuts single elements out of the lab's own pages, with nothing behind them, so the site can lay them on a page by themselves,
// and takes whole pages at twice their size.
// usage: node grab_parts.js <path to experiments-lab/crew-health> <out dir>
// It borrows the lab's stand-in for the canvas viewer (build/shot.js) to fill the page before the cut.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , LAB, OUT] = process.argv;
const src = fs.readFileSync(path.join(LAB, 'build/shot.js'), 'utf8');
const RT = (0, eval)(src.slice(src.indexOf('const RT=') + 9, src.indexOf('`;\n(async') + 1));
const JOBS = [['Badge-crew.dc.html', '.bd-body', 'badge']];     // page, what to cut, name
// the arm of the suit without the computer on it, so the page can lay the computer on the arm and put a shadow between them:
// page, what to hide, name, the part of the page to keep (the arm's own box)
const BARE = [['Wrist-arm.dc.html', '.wr-onarm', 'wrist-arm', { x: 0, y: 95, width: 1873, height: 900 }]];
// the computer by itself, once for each page the dial turns to. The first is cut from the page with the arm.
const UNITS = [['Wrist-arm.dc.html', 'wrist-time'], ['Wrist-body.dc.html', 'wrist-body'], ['Wrist-outside.dc.html', 'wrist-outside'], ['Wrist-job.dc.html', 'wrist-job'], ['Wrist-back.dc.html', 'wrist-back']];
// whole pages taken at twice their size, for the rows of the project page: page, name
const SHOTS = [['Crew-iPad-alarm.dc.html', 'd-fire1'], ['Crew-iPad-fire.dc.html', 'd-fire2'], ['Crew-iPad-safe.dc.html', 'd-fire3'], ['Crew-iPad-clear.dc.html', 'd-fire4'],
  ['Badge.dc.html', 'd-badge'], ['Badge-finger.dc.html', 'd-finger'], ['Badge-ways.dc.html', 'd-ways']];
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
  for (const [file, hide, name, clip] of BARE) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
    await p.route('**/support.js', (r) => r.fulfill({ contentType: 'text/javascript', body: RT }));
    await p.goto('file://' + path.join(LAB, 'project', file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.addStyleTag({ content: `html,body,.g-page{background:transparent !important}${hide}{visibility:hidden !important}` });
    await p.screenshot({ path: path.join(OUT, name + '.png'), omitBackground: true, clip });
    console.log(name, clip.width * 2, 'x', clip.height * 2);
    await p.close();
  }
  for (const [file, name] of UNITS) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
    await p.route('**/support.js', (r) => r.fulfill({ contentType: 'text/javascript', body: RT }));
    await p.goto('file://' + path.join(LAB, 'project', file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    const r = await p.locator('.wr-unit').first().boundingBox();
    await p.locator('.wr-unit').first().screenshot({ path: path.join(OUT, name + '.png') });
    console.log(name, r.width * 2, 'x', r.height * 2);
    await p.close();
  }
  for (const [file, name] of SHOTS) {
    const [, w, h] = fs.readFileSync(path.join(LAB, 'project', file), 'utf8').match(/"width":(\d+),"height":(\d+)/);
    const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 2 });
    await p.route('**/support.js', (r) => r.fulfill({ contentType: 'text/javascript', body: RT }));
    await p.goto('file://' + path.join(LAB, 'project', file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(OUT, name + '.png') });
    console.log(name, w * 2, 'x', h * 2);
    await p.close();
  }
  await b.close();
})();
