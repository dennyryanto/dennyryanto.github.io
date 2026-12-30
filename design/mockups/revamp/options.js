const rise = (el, o = {}) => { if (REDUCE) return; const s = L.SplitText.create(el, {type: 'lines,words', mask: 'lines', linesClass: 'ln'}); return gsap.from(s.words, {yPercent: 110, duration: .9, stagger: .035, ease: 'power4.out', ...o, onComplete() { s.revert(); }}); };
const OPT = {
/* ------------------------------------------------ 1 Signal ------------------------------------------------ */
signal: {name: 'Signal', pal: {ink: '#0a0a0a', line: '#ffffff', line2: '#8f8f8f', lime: '#ff2a12'}, font: ['400 40px Anton', '500 20px Archivo'],
 why: {text: 'One flat red, black type set to the full width of the screen, and the work as a hard-ruled table. A coarse dither rises out of the floor like ink, and one frosted plate sits in it. The loudest and the simplest of the six.', good: 'Unmistakable in one second. Only two colours to look after.', risk: 'Red is demanding across a long read, so case studies open on black.', type: 'Anton with Archivo', tech: 'three.js dither shader; GSAP line wipes and row slides', refs: [1, 3, 24]},
 html: () => `
 <header class="top"><b>Denny Ryanto</b><nav>${links()}</nav></header>
 <section class="hero"><div class="floor"><canvas class="fx"></canvas></div>
  <p class="name" data-fit aria-hidden="true"><span>Denny Ryanto</span></p>
  <div class="row"><p>Head / AVP,<br>Product Design</p><h1>${HEAD}</h1></div>
  <aside class="plate"><p>${INTRO}</p><dl><div><dt>Experience</dt><dd>15+ years</dd></div><div><dt>Now</dt><dd>Product and AI design consultant</dd></div><div><dt>Open to</dt><dd>Head / AVP roles in Jakarta</dd></div></dl></aside>
 </section>
 <section id="work">${CASES.map(c => `<article data-case><button class="open" aria-expanded="false" data-open="${c.id}"><b class="num">${c.num}</b><span class="tx"><i>${c.what}</i><strong>${c.name}</strong><span>${c.h}</span></span><span class="pm" aria-hidden="true"></span></button>${more(c, `<div class="in"><p class="lead">${c.sub}</p>${stats(c)}<div class="dr">${draw(c.draw)}</div></div>`)}</article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p><p class="big">${CLIENTS.join(', ')}</p></section>
 <section id="lab"><h2>Lab</h2><div class="g">${LAB.map(l => `<figure><div class="m ${l.img ? 'ph' : ''}">${media(l)}</div><figcaption><b>${l.name}</b><span>${l.h}</span></figcaption></figure>`).join('')}</div></section>
 <section id="contact"><h2 data-fit><span>Let’s talk</span></h2><div class="row"><p>${TALK}</p>${cta()}</div></section>`,
 start(r) { fx(r.querySelector('.floor canvas'), 'signal', {x: .3, y: .6});
  gsap.from('.name span', {yPercent: 105, duration: 1.1, ease: 'expo.out'}); rise(r.querySelector('h1'), {delay: .25}); gsap.from('.plate', {y: 60, opacity: 0, duration: .9, delay: .5, ease: 'power3.out'});
  gsap.utils.toArray('#work article').forEach(a => gsap.from(a.querySelector('.num'), {xPercent: -22, ease: 'none', scrollTrigger: {trigger: a, start: 'top bottom', end: 'top 45%', scrub: .4}}));
 }},
/* ------------------------------------------------ 2 Lens ------------------------------------------------ */
lens: {name: 'Lens', pal: {ink: '#ffffff', line: '#0a0a0a', line2: '#a3a3a3', lime: '#1b1bff'}, font: ['600 60px Geist'],
 why: {text: 'White, black, and almost nothing else. The headline fills the screen and real liquid glass rolls over it, bending the letters and splitting light into orange and blue at the rim. Below, names set as large as the page allows.', good: 'The most minimal, and the glass is the memorable part. Work pictures get all the attention.', risk: 'It leans on one effect. With motion turned off it is a very plain page, which may be fine.', type: 'Geist', tech: 'three.js liquid glass with real refraction and dispersion; GSAP pointer easing', refs: [10, 8, 9, 16]},
 html: () => `
 <header class="top"><b>Denny Ryanto</b><nav>${links()}</nav></header>
 <section class="hero"><div class="gl"><canvas class="fx"></canvas></div><h1>${HEAD}</h1><p class="a">Head / AVP, Product Design</p><p class="b">${INTRO}</p></section>
 <section id="work">${CASES.map(c => `<article data-case><button class="open" aria-expanded="false" data-open="${c.id}"><strong>${c.name}</strong><span><b>${c.num}</b> ${c.what}</span></button>${more(c, `<div class="in"><div class="dr">${draw(c.draw)}</div><div><h3>${c.h}</h3><p>${c.sub}</p>${stats(c)}</div></div>`)}</article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p><p>${CLIENTS.map(c => `<span>${c}</span>`).join('')}</p></section>
 <section id="lab"><h2>Lab</h2><div class="g">${LAB.map((l, i) => `<figure class="f${i}">${media(l)}<figcaption>${l.name}</figcaption><p>${l.h}</p></figure>`).join('')}</div></section>
 <section id="contact"><h2>Let’s talk.</h2><p>${TALK}</p>${cta()}</section>`,
 start(r) { const h1 = r.querySelector('h1');
  const st = stage(r.querySelector('.gl canvas'), {dpr: 2, x: .66, y: .52, setup(gl, m) {
   const sc = new L.Scene(), cam = new L.OrthographicCamera(-1, 1, 1, -1, 1, 4000), tx = new L.CanvasTexture(document.createElement('canvas')), bg = new L.Mesh(new L.PlaneGeometry(1, 1), mat('type', tx)); cam.position.z = 2000; bg.position.z = -300; tx.generateMipmaps = false; tx.minFilter = L.LinearFilter; sc.add(bg);
   sc.environment = studio(gl, ['#dfe3ea', '#ffffff', '#ff5a14', '#2436ff']);
   const gm = new L.MeshPhysicalMaterial({color: '#ffffff', transmission: 1, roughness: .02, ior: 1.32, thickness: .3, dispersion: 7, clearcoat: 1, clearcoatRoughness: .03, envMapIntensity: .55, specularIntensity: 1, iridescence: .5, iridescenceIOR: 1.25});
   const mc = new L.MarchingCubes(innerWidth < 700 ? 44 : 60, gm, false, false, 60000); mc.isolation = 60; sc.add(mc); let W = 1, H = 1;
   return {size(w, h, b) { W = w; H = h; cam.left = -w / 2; cam.right = w / 2; cam.top = h / 2; cam.bottom = -h / 2; cam.updateProjectionMatrix(); bg.scale.set(w, h, 1); const d = Math.min(2, gl.getPixelRatio()); tx.image = paintWords(h1, b, d); tx.dispose(); tx.needsUpdate = true; bg.material.uniforms.X.value = tx; const k = Math.min(w, h) * (w > 700 ? .62 : .7); mc.scale.set(k, k, k * .55); h1.classList.add('painted'); },
    frame(t, q) { if (!q.touched) { const ph = W < 700; q.x = (ph ? .6 : .52) + Math.sin(t * .31) * .2; q.y = (ph ? .7 : .55) + Math.cos(t * .43) * (ph ? .09 : .16); }
     mc.reset(); mc.addBall(.5 + Math.sin(t * .8) * .03, .5 + Math.cos(t * .7) * .03, .5, 1.5, 12); mc.addBall(.5 + Math.cos(t * .6) * .2, .5 + Math.sin(t * .52) * .22, .5, .55, 12); mc.addBall(.5 + Math.sin(t * .44 + 2) * .3, .5 + Math.cos(t * .37 + 1) * .27, .52, .22, 12); mc.update();
     mc.position.set((q.x - .5) * W, (q.y - .5) * H, 0); gl.render(sc, cam); }}; }});
  gsap.utils.toArray('#lab figure').forEach((f, i) => gsap.from(f, {y: 60 + i * 30, ease: 'none', scrollTrigger: {trigger: f, start: 'top bottom', end: 'top 40%', scrub: .5}}));
 }},
/* ------------------------------------------------ 3 Flute ------------------------------------------------ */
flute: {name: 'Flute', pal: {ink: '#0a1ff0', line: '#ffffff', line2: '#9fabff', lime: '#ffdc0d'}, font: ['600 60px "Instrument Sans"'],
 why: {text: 'Cobalt from edge to edge, seen through reeded glass. The ribs cut an orange sun into slices, and the page is built from the same idea: tall vertical panes that slide open sideways, one case at a time.', good: 'The layout, the glass and the shader are one idea. The sideways panes are a different way to read a portfolio.', risk: 'Vertical names are slower to read, so each pane also carries its number upright. On phones the panes stack.', type: 'Instrument Sans, condensed', tech: 'three.js reeded-glass shader fixed behind the page; GSAP pane widths', refs: [15, 21, 22, 9]},
 html: () => `
 <div class="fixed"><canvas class="fx"></canvas></div>
 <header class="top"><b>Denny Ryanto</b><nav>${links()}</nav></header>
 <section class="hero"><h1>${HEAD}</h1><div class="ft"><p>Head / AVP, Product Design</p><p>${INTRO}</p></div></section>
 <section id="work" class="panes">${CASES.map((c, i) => `<article data-case data-solo class="${i ? '' : 'on'}"><button class="open" aria-expanded="${!i}" data-open="${c.id}"><b>${c.num}</b><strong>${c.name}</strong></button><div class="body"><h3>${c.h}</h3><p>${c.sub}</p><div class="dr">${draw(c.draw)}</div>${stats(c)}</div></article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p>${CLIENTS.map(c => `<p>${c}</p>`).join('')}</section>
 <section id="lab"><h2>Lab</h2><div class="g">${LAB.map(l => `<figure><div class="m">${media(l)}</div><figcaption><b>${l.name}</b><span>${l.h}</span></figcaption></figure>`).join('')}</div></section>
 <section id="contact"><h2>Let’s talk.</h2><div><p>${TALK}</p>${cta()}</div></section>`,
 start(r) { fx(r.querySelector('.fixed canvas'), 'flute', {x: .5, y: .5}); rise(r.querySelector('h1'));
  gsap.from('.panes article', {yPercent: 14, stagger: .06, ease: 'none', scrollTrigger: {trigger: '.panes', start: 'top bottom', end: 'top 30%', scrub: .5}});
 }},
/* ------------------------------------------------ 4 Block ------------------------------------------------ */
block: {name: 'Block', pal: {ink: '#0b0b0b', line: '#ffffff', line2: '#8d8d8d', lime: '#ffd400'}, font: ['800 60px "Inter Tight"'],
 why: {text: 'A stack of posters. The opening is a wall of flat colour blocks with no gaps, one of them alive with grain. Each case is a full sheet in its own colour, with a number so large it runs off the edge and a frosted plate laid across it.', good: 'The strongest layout and the most colour. Every case is a picture you could post by itself.', risk: 'Four colours need discipline, or it starts to look like a brand kit.', type: 'Inter Tight, heavy', tech: 'three.js grain gradient; GSAP stacking sheets and number parallax', refs: [14, 18, 25, 2]},
 html: () => `
 <section class="wall"><div class="b1"><h1>${HEAD}</h1></div><div class="b2"><canvas class="fx"></canvas></div><div class="b3"><b>Denny Ryanto</b><span>Head / AVP, Product Design</span></div><div class="b4"><b>15+</b><span>years in digital product</span></div><nav class="b5">${links()}</nav><div class="b6"><p>${INTRO}</p></div></section>
 <section id="work">${CASES.map((c, i) => `<article data-case class="s${i}"><b class="num" aria-hidden="true">${c.num.replace(' pts', '')}</b><div class="plate"><p class="k"><b>${c.name}</b><span>${c.num} ${c.what}</span></p><h3>${c.h}</h3>${btn(c)}${more(c, `<div class="in"><div><p>${c.sub}</p>${stats(c)}</div><div class="dr">${draw(c.draw)}</div></div>`)}</div></article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p>${CLIENTS.map(c => `<p>${c}</p>`).join('')}</section>
 <section id="lab"><h2>Lab</h2>${LAB.map((l, i) => `<figure class="f${i}">${media(l)}<figcaption><b>${l.name}</b><span>${l.h}</span></figcaption></figure>`).join('')}</section>
 <section id="contact"><h2>Let’s<br>talk.</h2><div><p>${TALK}</p>${cta()}</div></section>`,
 start(r) { fx(r.querySelector('.b2 canvas'), 'grain', {dpr: 1.5});
  gsap.from('.wall>*', {clipPath: 'inset(0 0 100% 0)', duration: .9, stagger: .07, ease: 'expo.inOut', clearProps: 'clipPath'});
  gsap.utils.toArray('#work article').forEach(a => { gsap.fromTo(a.querySelector('.num'), {xPercent: 12}, {xPercent: -12, ease: 'none', scrollTrigger: {trigger: a, start: 'top bottom', end: 'bottom top', scrub: .4}}); });
 }},
/* ------------------------------------------------ 5 Burst ------------------------------------------------ */
burst: {name: 'Burst', pal: {ink: '#0a0a0a', line: '#ffffff', line2: '#8b8b8b', lime: '#c8f534'}, font: ['800 60px "Archivo Exp"'],
 why: {text: 'Black, with light pulled out from behind one word. The burst stays fixed behind the page, and each case you open becomes a pane of frosted glass that lets it through. It keeps your current wide headings and lime, so it is the closest to today’s site.', good: 'A clear step up without losing what people already know. The drawings look their best here.', risk: 'Dark with bright light is a familiar look in tech, so the type has to do the work.', type: 'Archivo expanded with Switzer', tech: 'three.js light-streak shader; GSAP pinned sideways lab', refs: [12, 11, 31]},
 html: () => `
 <div class="fixed"><canvas class="fx"></canvas></div>
 <nav class="pills"><a href="#top"><b>Denny Ryanto</b></a>${links()}</nav>
 <section class="hero" id="top"><h1><span class="s">Design leadership, measured in </span><span class="w" data-fit><span>outcomes</span></span></h1><p>${INTRO}</p></section>
 <section id="work">${CASES.map(c => `<article data-case><button class="open" aria-expanded="false" data-open="${c.id}"><strong>${c.name}</strong><span>${c.h}</span><b>${c.num}</b></button>${more(c, `<div class="in"><div class="dr">${draw(c.draw)}</div><div><p>${c.sub}</p>${stats(c)}</div></div>`)}</article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p><p>${CLIENTS.map(c => `<b>${c}</b>`).join('')}</p></section>
 <section id="lab"><h2>Lab</h2><div class="rail">${LAB.map(l => `<figure>${media(l)}<figcaption><b>${l.name}</b><span>${l.h}</span></figcaption></figure>`).join('')}</div></section>
 <section id="contact"><h2>Let’s talk</h2><p>${TALK}</p>${cta()}</section>`,
 start(r) { fx(r.querySelector('.fixed canvas'), 'burst', {x: .5, y: .5}); gsap.from('.w span', {scaleX: .2, opacity: 0, duration: 1.3, ease: 'expo.out', transformOrigin: '50% 50%'});
  gsap.to('.w', {scale: 1.25, opacity: 0, ease: 'none', scrollTrigger: {trigger: '.hero', start: 'top 48px', end: 'bottom 30%', scrub: .3}});
  if (innerWidth > 900 && !REDUCE) { const rail = r.querySelector('.rail'), far = () => rail.scrollWidth - innerWidth + 80; gsap.to(rail, {x: () => -far(), ease: 'none', scrollTrigger: {trigger: '#lab', start: 'top 48px', end: () => '+=' + far(), pin: true, scrub: .5, invalidateOnRefresh: true}}); }
 }},
/* ------------------------------------------------ 6 Plates ------------------------------------------------ */
plates: {name: 'Plates', pal: {ink: '#ff9edb', line: '#0a0a0a', line2: '#8a3f6e', lime: '#ff2e0a'}, font: ['500 60px Switzer', '400 60px Switzer'],
 why: {text: 'Bubblegum pink, a very large plain name, and four sheets of real frosted glass hanging in front of it. Ink and red drift behind and blur as they pass the glass. Each sheet is a case: tilt it with the pointer, press it to open.', good: 'The most playful, and the truest use of glass: the sheets need something behind them, and the page gives them that.', risk: 'Pink is a statement for a Head of Design. The same layout works in orange or a pale grey.', type: 'Switzer, regular weight', tech: 'three.js 3D glass sheets with transmission; GSAP tilt and drift', refs: [6, 31, 32, 16]},
 html: () => `
 <div class="fixed"><canvas class="fx"></canvas></div>
 <header class="top"><p>Head / AVP, Product Design</p><nav>${links()}</nav></header>
 <section class="hero"><p class="name" data-fit aria-hidden="true"><span>Denny Ryanto</span></p></section>
 <section class="say"><h1>${HEAD}</h1><p>${INTRO}</p></section>
 <section id="work">${CASES.map((c, i) => `<article data-case class="p${i}"><p class="k"><span>${c.name}</span><span>${c.what}</span></p><b class="num">${c.num}</b><h3>${c.h}</h3>${btn(c)}${more(c, `<div class="in"><div class="dr">${draw(c.draw)}</div><p>${c.sub}</p>${stats(c)}</div>`)}</article>`).join('')}</section>
 <section class="cl"><p>Clients and brands</p><p>${CLIENTS.join(', ')}</p></section>
 <section id="lab"><h2>Lab</h2>${LAB.map((l, i) => `<figure class="f${i}"><div>${media(l)}</div><figcaption><b>${l.name}</b><span>${l.h}</span></figcaption></figure>`).join('')}</section>
 <section id="contact"><h2>Let’s talk</h2><p>${TALK}</p>${cta()}</section>`,
 start(r) { const nm = r.querySelector('.name'), cv = r.querySelector('.fixed canvas');
  stage(cv, {dpr: 1.5, x: .5, y: .6, setup(gl) {
   const sc = new L.Scene(), cam = new L.PerspectiveCamera(30, 1, .1, 60), tx = new L.CanvasTexture(document.createElement('canvas')), bg = new L.Mesh(new L.PlaneGeometry(1, 1), mat('drops', tx)); cam.position.z = 12; bg.position.z = -2; tx.generateMipmaps = false; tx.minFilter = L.LinearFilter; sc.add(bg);
   sc.environment = studio(gl, ['#ffd3ee', '#ffffff', '#ff5a14', '#ffffff']);
   const all = new L.Group(); sc.add(all); const geo = new L.RoundedBoxGeometry(2.1, 2.7, .14, 5, .07);
   const gm = new L.MeshPhysicalMaterial({color: '#ffffff', transmission: 1, roughness: .3, ior: 1.45, thickness: 1.1, clearcoat: 1, clearcoatRoughness: .08, envMapIntensity: .3, attenuationColor: new L.Color('#ffe3f4'), attenuationDistance: 9});
   const face = c => { const k = document.createElement('canvas'); k.width = 630; k.height = 810; const g = k.getContext('2d'); g.fillStyle = 'rgba(255,236,248,.55)'; g.beginPath(); g.roundRect(8, 8, 614, 794, 18); g.fill(); g.fillStyle = '#0a0a0a'; g.font = '500 40px Switzer'; g.fillText(c.name, 44, 82); g.font = '400 ' + (c.num.length > 5 ? 150 : 196) + 'px Switzer'; g.letterSpacing = '-9px'; g.fillText(c.num, 34, 660); g.letterSpacing = '0px'; g.font = '400 36px Switzer'; g.fillText(c.what, 44, 746); const t = new L.CanvasTexture(k); t.colorSpace = L.SRGBColorSpace; t.anisotropy = 8; const p = new L.Mesh(new L.PlaneGeometry(2.1, 2.7), new L.MeshBasicMaterial({map: t, transparent: true})); p.position.z = .085; return p; };
   const sl = CASES.map((c, i) => { const s = new L.Mesh(geo, gm); s.add(face(c)); s.userData = {i, id: c.id, k: {v: 0}}; all.add(s); return s; }); let W = 1, H = 1, vw = 1, vh = 1, hot = -1, wide = true;
   const ray = new L.Raycaster(), p2 = new L.Vector2(), pick = e => { const b = cv.getBoundingClientRect(); if (scrollY > innerHeight * .7) return -1; p2.set((e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2); ray.setFromCamera(p2, cam); const h = ray.intersectObjects(sl, false)[0]; return h ? h.object.userData.i : -1; };
   const over = e => { const i = pick(e); if (i === hot) return; hot = i; r.style.cursor = i < 0 ? '' : 'pointer'; sl.forEach((s, j) => gsap.to(s.userData.k, {v: j === i ? 1 : 0, duration: .7, ease: 'power3.out', overwrite: true})); };
   const hit = e => { if (e.target.closest('a,button,article')) return; const i = pick(e); if (i >= 0) openCase(CASES[i].id, true); };
   r.addEventListener('pointermove', over); r.addEventListener('click', hit);
   gsap.from(all.position, {y: 7, duration: 1.6, ease: 'expo.out'});
   return {size(w, h, b) { W = w; H = h; wide = w > 760; cam.aspect = w / h; cam.updateProjectionMatrix(); vh = 2 * Math.tan(Math.PI / 12) * 12; vw = vh * w / h; const f = 14 / 12; bg.scale.set(vw * f, vh * f, 1); const y = scrollY; tx.image = paintWords(nm, {left: b.left, top: b.top - y, width: w, height: h}, Math.min(2, gl.getPixelRatio() * 1.2)); tx.dispose(); tx.needsUpdate = true; bg.material.uniforms.X.value = tx; nm.classList.add('painted'); },
    frame(t, m) { feed(bg.material.uniforms, gl, W, H, t, m); const up = scrollY / H * vh * 1.25;
     sl.forEach((s, i) => { const k = s.userData.k.v, x = wide ? [-.335, -.1, .13, .345][i] * vw : [-.24, .23, -.23, .24][i] * vw, y = wide ? [.1, .17, .06, .15][i] * vh : [.25, .2, -.07, -.12][i] * vh, z = [.2, -.5, .7, 0][i] * (wide ? 1 : .3), sc = wide ? Math.min(1.12, vw / 11.2) : Math.min(.8, vw / 5.1);
      s.scale.setScalar(sc); s.position.set(x, y + up * (1 + i * .12) + Math.sin(t * .5 + i * 1.7) * .09, z + k * .9); s.rotation.set((m.y - .5) * -.3 * (1 - k) + Math.sin(t * .4 + i) * .04, ((m.x - .5) * .5 + [.3, -.22, .2, -.34][i]) * (1 - k), [-.1, .06, -.05, .09][i] * (1 - k)); s.visible = up < vh * 1.3; });
     gl.render(sc, cam); }}; }});
  gsap.utils.toArray('#lab figure>div').forEach((f, i) => gsap.fromTo(f, {rotation: [-5, 4, 3, -4][i]}, {rotation: [2, -2, -3, 2][i], ease: 'none', scrollTrigger: {trigger: f, start: 'top bottom', end: 'bottom top', scrub: .5}}));
 }}
};
const REFS = /*REFS*/{};
