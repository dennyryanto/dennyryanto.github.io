// The picture shown when a link to the site is shared: the landing's first view at 1200 x 630 without its menu and arrow.
// node tools/share.js   (after build.py; writes shots/share.jpg and site/img/share.jpg; run again when the headline or the scene changes)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs'), root = path.join(__dirname, '..');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto('file://' + path.join(root, 'site/index.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(5000);
  await p.evaluate(() => { for (const a of document.querySelectorAll('a,nav')) { const r = a.getBoundingClientRect(); if (r.top < 630 && !a.matches('.bar-name') && !a.querySelector('.bar-name')) a.style.visibility = 'hidden'; } });
  await p.screenshot({ path: path.join(root, 'shots/share.jpg'), type: 'jpeg', quality: 90 }); fs.copyFileSync(path.join(root, 'shots/share.jpg'), path.join(root, 'site/img/share.jpg')); await b.close();
})();
