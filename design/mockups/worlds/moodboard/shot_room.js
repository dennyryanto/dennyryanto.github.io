// The project page at five window sizes, and its height the way the canvas shows it: in a frame as tall as the page itself,
// where nothing scrolls and nothing moves. Writes the heights and where to cut the page into boards of at most 8,000 px.
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1440, 900], [1920, 1080], [1024, 700], [820, 1100], [390, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });
    await p.goto('file://' + __dirname + '/_plain/Room.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    console.log(w, 'height', await p.evaluate(() => Math.ceil(document.body.scrollHeight)), 'scrollW', await p.evaluate(() => document.documentElement.scrollWidth));
    await p.screenshot({ path: `${__dirname}/_plain/Room-${w}-fold.png` });
    await p.close();
  }
  for (const [w, k] of [[1440, 'Room'], [390, 'RoomPhone']]) {
    const p = await b.newPage({ viewport: { width: w, height: 30000 } });
    await p.goto('file://' + __dirname + '/_plain/Room.html', { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const [H, tops] = await p.evaluate(() => [Math.ceil(document.getElementById('top').getBoundingClientRect().height),
      [...document.querySelectorAll('.part, .ex, .after, footer')].map((e) => Math.round(e.getBoundingClientRect().top + scrollY))]);
    const n = Math.ceil(H / 7900), cuts = [];     // boards of about the same height, each cut where a row begins
    for (let i = 1; i < n; i++) { const t = i * H / n; cuts.push(tops.filter((y) => y - (cuts[i - 2] || 0) <= 7900).reduce((a, y) => Math.abs(y - t) < Math.abs(a - t) ? y : a)); }
    const f = __dirname + '/sizes.json', z = JSON.parse(fs.readFileSync(f)); z[k + '.dc.html'] = H; z[k + '.cuts'] = cuts; delete z[k + '.cut']; fs.writeFileSync(f, JSON.stringify(z));
    console.log(k, 'in a tall frame', H, 'cuts', cuts.join(' '));
    await p.setViewportSize({ width: w, height: H });
    await p.screenshot({ path: `${__dirname}/_plain/${k}-tall.png`, fullPage: true });
    await p.close();
  }
  await b.close();
})();
