// Cuts single elements out of the lab's own pages, with nothing behind them, so the site can lay them on a page by themselves,
// and takes whole pages at twice their size.
// usage: node grab_parts.js <path to experiments-lab/crew-health> <out dir>
// It borrows the lab's stand-in for the canvas viewer (build/shot.js) to fill the page before the cut.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const [, , LAB, OUT] = process.argv;
const src = fs.readFileSync(path.join(LAB, 'build/shot.js'), 'utf8');
const RT = (0, eval)(src.slice(src.indexOf('const RT=') + 9, src.indexOf('`;\n(async') + 1));
// the badge is all screen now, so each state is a picture of its own: the eight of the lab's "what the screen shows" page
const JOBS = [['Badge-screens.dc.html', '.bf-body', 'badge', 1960, 6]];     // page, what to cut, name, the page's width, how many times its size
// the arm of the suit without the computer on it, so the page can lay the computer on the arm and put a shadow between them:
// page, what to hide, name, the part of the page to keep (the arm's own box)
const BARE = [['Wrist-arm.dc.html', '.wr-onarm', 'wrist-arm', { x: 0, y: 95, width: 1873, height: 900 }]];
// the computer by itself, once for each page the dial turns to. The first is cut from the page with the arm.
const UNITS = [['Wrist-arm.dc.html', 'wrist-time'], ['Wrist-body.dc.html', 'wrist-body'], ['Wrist-outside.dc.html', 'wrist-outside'], ['Wrist-job.dc.html', 'wrist-job'], ['Wrist-back.dc.html', 'wrist-back']];
// a screen with a voice on it, taken without the voice graph so the page can draw the graph moving, and the count of seconds
// from 0:00 to 0:09 as one tall strip that the page steps through: page, what to hide, what to stack, name
const VOICE = [['Crew-iPad-talk.dc.html', 'svg.voice', '.talk__count', 'd-talk']];
// whole pages taken at twice their size, for the rows of the project page: page, name
const SHOTS = [['Crew-iPad-alarm.dc.html', 'd-fire1'], ['Crew-iPad-fire.dc.html', 'd-fire2'], ['Crew-iPad-safe.dc.html', 'd-fire3'], ['Crew-iPad-clear.dc.html', 'd-fire4'],
  ['Badge.dc.html', 'd-badge'], ['Badge-yes.dc.html', 'd-yes'], ['Badge-finger.dc.html', 'd-finger'], ['Badge-ways.dc.html', 'd-ways']];
(async () => {
  const b = await chromium.launch();
  for (const [file, sel, name, pw, times] of JOBS) {
    const p = await b.newPage({ viewport: { width: pw, height: 1800 }, deviceScaleFactor: times, reducedMotion: 'reduce' });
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
  for (const [file, hide, count, name] of VOICE) {
    const [, w, h] = fs.readFileSync(path.join(LAB, 'project', file), 'utf8').match(/"width":(\d+),"height":(\d+)/);
    const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
    await p.route('**/support.js', (r) => r.fulfill({ contentType: 'text/javascript', body: RT }));
    await p.goto('file://' + path.join(LAB, 'project', file));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    const box = (s) => p.evaluate((s) => { const r = document.querySelector(s).getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; }, s);
    console.log(name, w * 2, 'x', h * 2, 'graph at', JSON.stringify(await box(hide)), 'count at', JSON.stringify(await box(count)),
      'graph', await p.evaluate((s) => document.querySelector(s).getAttribute('viewBox') + ' ' + getComputedStyle(document.querySelector(s)).fill, hide));
    await p.addStyleTag({ content: hide + '{visibility:hidden !important}' });
    await p.screenshot({ path: path.join(OUT, name + '.png') });
    // ten copies of the count, one under the other, on the panel's own ground. The strip is taller than the screen, so the
    // window is made taller first, and the copies stand on the body, where the page's own frame cannot cut them
    const H = Math.round((await box(count))[3]);
    await p.setViewportSize({ width: +w, height: Math.max(+h, H * 10) }); await p.waitForTimeout(400);
    const size = await p.evaluate(([s, H]) => {
      const el = document.querySelector(s), W = 360;
      let bg = 'transparent'; for (let q = el; q && /transparent|rgba\(0, 0, 0, 0\)/.test(bg); q = q.parentElement) bg = getComputedStyle(q).backgroundColor;
      const box = document.createElement('div'); box.className = el.closest('.g-page').className;
      box.style.cssText = `position:absolute;left:0;top:0;z-index:99999;width:${W}px;height:${H * 10}px;background:${bg}`;
      for (let i = 0; i < 10; i++) { const c = el.cloneNode(true); c.textContent = '0:0' + i; c.style.cssText = `margin:0;width:${W}px;height:${H}px;overflow:hidden`; box.appendChild(c); }
      document.body.appendChild(box); return [W, H * 10];
    }, [count, H]);
    await p.screenshot({ path: path.join(OUT, name + '-count.png'), clip: { x: 0, y: 0, width: size[0], height: size[1] } });
    console.log(name + '-count', size[0] * 2, 'x', size[1] * 2);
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
