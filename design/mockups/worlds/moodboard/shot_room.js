const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [1920, 1080], [1024, 700], [820, 1100], [390, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });     // still pictures: a full-page shot does not scroll, so the arrival would be caught half way
    await p.goto('file://' + __dirname + '/_plain/Room.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const H = await p.evaluate(() => Math.ceil(document.body.scrollHeight));
    console.log(w, 'height', H, 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
    await p.screenshot({ path: `${__dirname}/_plain/Room-${w}.png`, fullPage: true });
    await p.screenshot({ path: `${__dirname}/_plain/Room-${w}-fold.png` });
    if (w === 1440 || w === 390) { const f = __dirname + '/sizes.json'; const z = JSON.parse(fs.readFileSync(f)); const k = w === 1440 ? 'Room' : 'RoomPhone'; z[k + '.dc.html'] = H; z[k + '.cut'] = await p.evaluate(() => { const t = [...document.querySelectorAll('.part')].map(e => Math.round(e.getBoundingClientRect().top + scrollY)).filter(y => y < 7800); return t[t.length - 1]; }); fs.writeFileSync(f, JSON.stringify(z)); }
    await p.close();
  }
  await b.close();
})();
