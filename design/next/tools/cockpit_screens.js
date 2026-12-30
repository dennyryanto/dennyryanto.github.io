// The four cockpit screens as a phone shows them: a status bar, the screen, and the design's own tab bar.
//   node tools/cockpit_screens.js <path to the garmin-connect-mono checkout>
// The screens are that repo's 3x viewport renders and the tab bar is the markup of its mockup/screens/R2-Home.html, with the
// tab of the screen marked. The design never drew a status bar (phone chrome was left for a later round), so the one here is
// a plain one in the design's own type and ink. Writes shots/cockpit/ck-*.png at 1170 by 2532; then run pics.py with any argument.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const SRC = process.argv[2], OUT = path.join(__dirname, '..', 'shots', 'cockpit');
const A = path.join(SRC, 'showcase', 'linkedin', 'assets');
const SCREENS = { 'ck-home': ['r2-home-viewport@3x.png', 0], 'ck-dense': ['r2-dense-viewport@3x.png', 0], 'ck-hard': ['r2-hardday-viewport@3x.png', 0], 'ck-plan': ['r3-training-viewport@3x.png', 1],
  // the same screens further down: a third value is how far the screen is scrolled, in its own pixels
  'ck-ready': ['r2-home-full@3x.png', 0, 414], 'ck-status': ['r2-home-full@3x.png', 0, 1067], 'ck-load': ['r3-trainingload-full@3x.png', 1, 0] };
const home = fs.readFileSync(path.join(SRC, 'mockup', 'screens', 'R2-Home.html'), 'utf8');
const nav = home.slice(home.lastIndexOf('<nav'), home.lastIndexOf('</nav>') + 6);
const head = (home.match(/<link[^>]+>/g) || []).join('');
const INK = 'oklch(0.95 0.01 250)', BG = 'oklch(0.16 0.028 250)';
const bar = `<div style="position:absolute;left:0;right:0;top:0;height:47px;background:${BG};display:flex;align-items:flex-end;justify-content:space-between;padding:0 26px 9px 30px;box-sizing:border-box;color:${INK}">
<span style="font-family:'Mona Sans',sans-serif;font-size:16px;font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums">9:41</span>
<span style="display:flex;gap:6px;align-items:center">
<svg width="18" height="12" viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx=".8"/><rect x="5" y="5.5" width="3" height="6.5" rx=".8"/><rect x="10" y="3" width="3" height="9" rx=".8"/><rect x="15" y="0" width="3" height="12" rx=".8"/></svg>
<svg width="16" height="12" viewBox="0 0 16 12" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M1.2 4.4a9.6 9.6 0 0 1 13.6 0M3.6 6.9a6.2 6.2 0 0 1 8.8 0"/><circle cx="8" cy="9.9" r="1.2" fill="currentColor" stroke="none"/></svg>
<svg width="27" height="13" viewBox="0 0 27 13" fill="none"><rect x=".5" y=".5" width="22" height="12" rx="3.5" stroke="currentColor" opacity=".45"/><rect x="2" y="2" width="19" height="9" rx="2.2" fill="currentColor"/><path d="M24.5 4.5v4a2 2 0 0 0 0-4Z" fill="currentColor" opacity=".5"/></svg>
</span></div>`;
(async () => {
  const b = await chromium.launch();
  for (const [key, [file, tab, down = 0]] of Object.entries(SCREENS)) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
    const img = 'data:image/png;base64,' + fs.readFileSync(path.join(A, file)).toString('base64');
    await p.setContent(`<!doctype html><html><head>${head}<style>html,body{margin:0;background:${BG}}</style></head><body>
<div style="position:relative;width:390px;height:844px;overflow:hidden;background:${BG};color:${INK}">
<img src="${img}" style="position:absolute;left:0;top:${47 - down}px;width:390px;display:block">${bar}
<div id="tabs" style="position:absolute;left:0;right:0;bottom:0;background:${BG};padding-bottom:20px">${nav}
<i style="position:absolute;left:50%;bottom:7px;width:134px;height:5px;margin-left:-67px;border-radius:3px;background:${INK};opacity:.9"></i></div></div></body></html>`, { waitUntil: 'networkidle' });
    await p.evaluate((tab) => { const as = [...document.querySelectorAll('#tabs nav a')]; const on = as[0], mark = on.querySelector('span'); const quiet = as[1].style.color, lit = on.style.color;
      if (tab) { on.style.color = quiet; on.removeAttribute('aria-current'); as[tab].style.color = lit; as[tab].setAttribute('aria-current', 'page'); as[tab].prepend(mark); } }, tab);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    console.log(key, await p.evaluate(() => document.fonts.check("600 12px 'Mona Sans'")));
    await p.screenshot({ path: path.join(OUT, key + '.png') }); await p.close();
  }
  await b.close();
})();
