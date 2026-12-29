// The project page as it scrolls, at 1440 and 390: which part the bar marks, that the wall, the shell and the sentence move at
// different speeds, that the fire alarm line holds still and moves sideways, and that reduced motion turns all of it off.
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, rm] of [[1440, 900, 'no-preference'], [390, 800, 'no-preference'], [1440, 900, 'reduce']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, reducedMotion: rm });
    await p.goto('file://' + __dirname + '/_plain/Room.html', { waitUntil: 'networkidle' });
    const out = [];
    if (rm === 'no-preference') for (const id of ['top', 'crew-wall', 'medic', 'fire-alarm', 'spacewalk', 'badge']) {
      await p.evaluate((i) => { const el = document.getElementById(i); window.scrollTo(0, el.getBoundingClientRect().top + window.scrollY - (i === 'top' ? 0 : window.innerHeight * 0.3)); }, id);
      await p.waitForTimeout(250);
      out.push(id + ' -> ' + await p.evaluate(() => {
        const on = [...document.querySelectorAll('.bar-links a')].filter((a) => getComputedStyle(a).backgroundColor !== 'rgba(0, 0, 0, 0)').map((a) => a.textContent);
        const r = document.querySelector('.bar-links').getBoundingClientRect();
        return '[' + on.join(',') + '] links at ' + Math.round(r.top) + '..' + Math.round(r.bottom) + ', ' + Math.round(r.left) + '..' + Math.round(r.right);
      }));
    }
    const y = (e) => p.evaluate((s) => { const m = new DOMMatrix(getComputedStyle(document.querySelector(s)).transform); return Math.round(m.m42) + (Math.round(m.m41) ? ' x' + Math.round(m.m41) : ''); }, e);
    const top = await p.evaluate(() => document.querySelector('#medic .ex').getBoundingClientRect().top + scrollY);
    for (const d of [-h + 60, -h / 2, 0, h / 2]) {
      await p.evaluate((v) => scrollTo(0, v), top + d); await p.waitForTimeout(150);
      out.push('medic row at ' + Math.round(d) + ': wall ' + await y('#medic .par-far') + ', shell ' + await y('#medic .par-near') + ', sentence ' + await y('#medic .par-cap') + ', badge ' + await y('.bdg-box') + ', wrist ' + await y('.wst-box'));
    }
    const r = await p.evaluate(() => { const e = document.querySelector('.reel').getBoundingClientRect(); return [e.top + scrollY, e.height]; });
    for (const f of [0, 0.5, 1]) {
      await p.evaluate((v) => scrollTo(0, v), r[0] + f * (r[1] - h)); await p.waitForTimeout(150);
      out.push('fire line at ' + f + ': ' + await p.evaluate(() => getComputedStyle(document.querySelector('.reel-pin')).position + ', top ' + Math.round(document.querySelector('.reel-pin').getBoundingClientRect().top) + ', moved ' + Math.round(new DOMMatrix(getComputedStyle(document.querySelector('.reel-track')).transform).m41)));
    }
    await p.evaluate(() => scrollTo(0, 500)); await p.waitForTimeout(150);
    out.push('first picture after 500 px: ' + await y('.hero .pic'));
    // the badge: which screen is shown, the colour its light throws, whether the light moves and whether the key is lit,
    // before a choice and after each one
    const lit = () => p.evaluate(() => { const on = [...document.querySelectorAll('.bdg-scr')].map((e, i) => getComputedStyle(e).opacity === '1' ? i : '').join('');
      const cs = getComputedStyle(document.querySelector('.bdg')), dim = getComputedStyle(document.querySelector('.bdg-dim')).animationName, key = getComputedStyle(document.querySelector('.bdg-key')).backgroundImage;
      return 'screen ' + on + ' light ' + (cs.getPropertyValue('--lc').trim() || 'off') + (dim !== 'none' ? ' ' + dim : '') + (/255, 255, 255/.test(key) ? ' key lit' : ''); });
    await p.evaluate(() => document.querySelector('.bdg').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
    const states = ['no choice: ' + await lit()];
    for (let k = 0; k < 8; k++) { await p.locator('.st' + k).click(); states.push(k + ': ' + await lit()); }
    out.push('badge. ' + states.join('; '));
    await p.keyboard.press('ArrowUp'); out.push('badge, arrow up on the keyboard: ' + await lit());
    // the wrist computer: which page its screen shows and which sentence is under the dial, before a choice and after each one
    const shown = () => p.evaluate(() => { const on = [...document.querySelectorAll('.wst-face img')].map((e, i) => getComputedStyle(e).opacity === '1' ? i : '').join('');
      const d = [...document.querySelectorAll('.wst-d')].filter((e) => getComputedStyle(e).display !== 'none').map((e) => e.textContent.split(' ')[0]).join('+'); return on + ' "' + d + '"'; });
    await p.evaluate(() => document.querySelector('.wst').scrollIntoView({ block: 'center' })); await p.waitForTimeout(150);
    const pages = ['no choice: ' + await shown()];
    for (let k = 0; k < 5; k++) { await p.locator('.pg' + k).click(); await p.waitForTimeout(700); pages.push(k + ': ' + await shown()); }
    out.push('wrist page. ' + pages.join('; '));
    await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(700); out.push('wrist, arrow left on the keyboard: ' + await shown());
    out.push('wrist arm, left edge ' + await p.evaluate(() => Math.round(document.querySelector('.wst-arm').getBoundingClientRect().left)) + ', right edge ' + await p.evaluate(() => Math.round(document.querySelector('.wst-arm').getBoundingClientRect().right)) + ' of ' + w);
    // the talk screen: the voice graph steps to the left and the count of seconds follows; with reduced motion both hold still
    const voice = () => p.evaluate(() => { const m = (s) => new DOMMatrix(getComputedStyle(document.querySelector(s)).transform); const g = document.querySelector('.vox svg').getBoundingClientRect(), n = document.querySelector('.vox-n img').getBoundingClientRect();
      return 'graph ' + Math.round(-m('.vox svg').e / g.width * 343) + ' columns, count 0:0' + Math.round(-m('.vox-n img').f / n.height * 10); });
    await p.evaluate(() => document.querySelector('.vox').scrollIntoView({ block: 'center' })); await p.waitForTimeout(200);
    const v = [await voice()]; await p.waitForTimeout(2000); v.push(await voice());
    out.push('talk screen, two seconds apart: ' + v.join('; '));
    console.log(w, rm, '\n  ' + out.join('\n  '));
    await p.close();
  }
  await b.close();
})();
