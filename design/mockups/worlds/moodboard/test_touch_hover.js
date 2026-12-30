// On a phone a tap leaves :hover on what was tapped, and the room's round button stayed solid black or white after it.
// A headless tap does not leave :hover, so this forces it on the first room in a phone context (hover: none) and reads the
// button: it must stay glass. In a desktop context the same force must turn it solid. usage: node test_touch_hover.js
const { chromium, devices } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [name, opt] of [['phone', devices['Pixel 7']], ['desktop', { viewport: { width: 1440, height: 900 } }]]) {
    const ctx = await b.newContext(opt), p = await ctx.newPage();
    await p.goto('file://' + __dirname + '/_plain/Landing.html', { waitUntil: 'networkidle' });
    await p.locator('#linkaja').scrollIntoViewIfNeeded(); await p.waitForTimeout(300);
    const read = () => p.locator('#linkaja .rb').evaluate((e) => getComputedStyle(e).backgroundColor);
    const before = await read();
    const c = await ctx.newCDPSession(p);
    await c.send('DOM.enable'); await c.send('CSS.enable');
    const { root } = await c.send('DOM.getDocument');
    const { nodeId } = await c.send('DOM.querySelector', { nodeId: root.nodeId, selector: '#linkaja' });
    await c.send('CSS.forcePseudoState', { nodeId, forcedPseudoClasses: ['hover'] });
    await p.waitForTimeout(400);
    const after = await read();
    console.log(name, '| can hover:', await p.evaluate(() => matchMedia('(hover: hover)').matches), '| button', before, '| with :hover forced', after, '|', before === after ? 'stays glass' : 'turns solid');
    await ctx.close();
  }
  await b.close();
})();
