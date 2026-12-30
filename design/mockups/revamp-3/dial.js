const STOPS = ['You decide', 'I sort, you choose', 'I suggest, you say yes', 'I decide, you can stop me', 'I decide'];
// line breaks for a wide page and for a narrow one
const HEADS = [['You decide.', 'You decide.'], ['I sort, you choose.', 'I sort,\nyou choose.'], ['I suggest, you say yes.', 'I suggest,\nyou say yes.'], ['I decide,\nyou can\nstop me.', 'I decide,\nyou can stop me.'], ['You should\ntalk to\nDenny.', 'You should\ntalk to\nDenny.']];
const SHORT = ['You', 'Sort', 'Yes', 'Stop', 'Me'];
const SUBS = ['Here is everything. Nothing is recommended.', 'I have put eight pieces of work into four groups. What you open is up to you.', 'One at a time, with a reason. Nothing opens until you agree. This is usually my answer.', 'Sit back. Press Stop whenever you like.', ''];
// the room: white, light grey, orange where a person is asked, near black, black
const WHITE = [255, 255, 255], GREY = [220, 220, 218], ORANGE = [255, 59, 20], DARK = [22, 22, 23], BLACK = [0, 0, 0];
const BY = Object.fromEntries(CASES.map(c => [c.id, c])), IDS = CASES.map(c => c.id);
const PHONE = id => IMG[id].h > IMG[id].w * 1.2;
const GROUPS = [['a', 'A lot of people', 'At this scale a small step is paid many times over.', ['linkaja', 'dash']], ['b', 'Money and rules', 'A bank limit and compliance shape the screen.', ['komunal']], ['c', 'What should the machine do', 'Software warns or proposes. Somebody answers.', ['os', 'station', 'agents', 'home']], ['d', 'Where it started', 'Client apps, 2011 to 2016.', ['early']]];
const NEXT = {linkaja: 'it is also about money.', komunal: 'I founded one and led design at the other.', dash: 'there the AI drafts and a person says yes.', os: 'the kitchen screen is where it came from.', station: 'it is also read at a glance.', home: 'it is built with the same kind of help.', agents: 'it shows where I started.', early: 'it reaches the most people here.'};
// reel shots, composed for whatever the picture area is, never enlarged much past their own size
const cover = (img, a, b) => ({t: 'cover', img, a, b}), duo = (...imgs) => ({t: 'duo', imgs}), stack = (...imgs) => ({t: 'stack', imgs}), tall = (img, a, b) => ({t: 'tall', img, a, b});
const SHOTS = {
 linkaja: [duo('la-before', 'la-home'), duo('la-chat', 'la-home')],
 komunal: [tall('ko-done', .5, .16), tall('ko-done', .34, .62)],
 dash: [stack('lu-train', 'lu-road', 'lu-market')],
 os: [cover('os-live', [.5, .5, 1], [.3, .35, 1.2]), cover('os-pass', [.3, .4, 1.25], [.7, .55, 1.25])],
 station: [cover('st-wall', [.5, .5, 1], [.34, .45, 1.2]), cover('st-fire1', [.5, .5, 1], [.5, .5, 1.08]), cover('st-fire4', [.3, .3, 1.15], [.5, .5, 1])],
 home: [cover('ink-day', [.5, .5, 1], [.6, .45, 1.2]), duo('ga-recovery', 'ga-training')],
 agents: [cover('desk', [.5, .5, 1], [.85, .5, 1.12]), duo('desk-m', 'chrona')],
 early: [stack('ap-foodhall', 'ap-genki', 'ap-mall'), stack('ap-mall', 'ap-mata', 'ap-foodhall')]};
function compose(k, W, H) {
 const out = [], G = 14;
 if (k.t === 'cover') {
  const {w, h} = IMG[k.img], base = Math.max(W / w, H / h);
  const at = ([fx, fy, z]) => { const a = w * base * z, b = h * base * z; return {x: clamp(W / 2 - fx * a, W - a, 0), y: clamp(H / 2 - fy * b, H - b, 0), scale: z}; };
  out.push({img: k.img, w: w * base, h: h * base, from: at(k.a), to: at(k.b)});
 } else if (k.t === 'duo') {
  k.imgs.forEach((img, i) => {
   const s = Math.min((W - 3 * G) / 2 / IMG[img].w, 1.3), w = IMG[img].w * s, h = IMG[img].h * s, x = i ? W / 2 + G / 2 : W / 2 - G / 2 - w, y = (H - h) / 2;
   const end = h > H ? (i ? H - h : 0) : y + (i ? -24 : 24);
   out.push({img, w, h, from: {x, y, scale: 1}, to: {x, y: end, scale: 1}});
  });
 } else if (k.t === 'stack') {
  const size = k.imgs.map(img => { const s = Math.min(W / IMG[img].w, 1.3); return {img, w: IMG[img].w * s, h: IMG[img].h * s}; });
  let top = (H - size[1 % size.length].h) / 2 - size[0].h - (size.length > 1 ? G : -size[0].h);
  size.forEach(o => { const x = (W - o.w) / 2; out.push({...o, from: {x, y: top, scale: 1}, to: {x, y: top - H * .22, scale: 1}}); top += o.h + G; });
 } else {
  const s = Math.min(W / IMG[k.img].w, 1.3), w = IMG[k.img].w * s, h = IMG[k.img].h * s, at = f => ({x: (W - w) / 2, y: h > H ? clamp(H / 2 - f * h, H - h, 0) : (H - h) / 2, scale: 1});
  out.push({img: k.img, w, h, from: at(k.a), to: at(k.b)});
 }
 return out;
}
CustomEase.create('dial', 'M0,0 C0.6,0 0.12,1 1,1');
CustomEase.create('weight', 'M0,0 C0.22,0.9 0.28,1.075 0.52,1.035 0.72,1.006 0.82,1 1,1');

// The instrument: a ruled scale drawn into a texture, and a thick glass lens that refracts the scale, the ground and the pictures under it.
function Lens(box, o) {
 let gone = false, W = 0, H = 0, pad = 0, hw = 0, hh = 0, mag = 1.6, gl, mat, tex, utex, scene, cam, drag = false, moved = false, x0 = 0, tw, active = Math.round(o.value), hasUnder = false;
 let col = {bg: WHITE, ink: BLACK, band: [-9, -9]};
 const n = o.labels.length - 1, st = {v: o.value, stretch: 0}, cv = document.createElement('canvas'), paint = document.createElement('canvas'), below = document.createElement('canvas'), words = [];
 cv.setAttribute('aria-hidden', 'true'); box.append(cv);
 box.setAttribute('role', 'slider'); box.tabIndex = 0; box.setAttribute('aria-label', o.name); box.setAttribute('aria-valuemin', 1); box.setAttribute('aria-valuemax', n + 1);
 try {
  gl = new THREE.WebGLRenderer({canvas: cv, alpha: true, antialias: false});
  const make = c => { const t = new THREE.CanvasTexture(c); t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; return t; };
  tex = make(paint); utex = make(below);
  const u = {map: {value: tex}, under: {value: utex}};
  for (const k of ['size', 'c', 'hs', 'band']) u[k] = {value: new THREE.Vector2()};
  for (const k of ['bg', 'ink', 'hot']) u[k] = {value: new THREE.Vector3()};
  for (const k of ['dpr', 'mag', 'anchor']) u[k] = {value: 1};
  mat = new THREE.ShaderMaterial({transparent: true, blending: THREE.NoBlending, uniforms: u,
   vertexShader: 'void main(){gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader: `uniform sampler2D map,under;uniform vec2 size,c,hs,band;uniform vec3 bg,ink,hot;uniform float dpr,mag,anchor;
float cap(vec2 p,out vec2 n){float r=hs.y;vec2 q=vec2(sign(p.x)*max(abs(p.x)-(hs.x-r),0.),p.y);float l=length(q);n=l>0.?q/l:vec2(0.,-1.);return l-r;}
vec2 uv(vec2 s){return vec2(s.x/size.x,1.-s.y/size.y);}
float m(vec2 s){return texture2D(map,uv(s)).a;}
float inb(vec2 s){return step(band.x,s.x)*step(s.x,band.y);}
vec3 inkAt(vec2 s){return mix(ink,vec3(0.),inb(s));}
float halo(vec2 s){float h=0.;for(int i=0;i<8;i++){float a=float(i)*.785;h=max(h,m(s+3.*vec2(cos(a),sin(a))));}return h;}
vec3 see(vec2 s){vec3 g=mix(bg,hot,inb(s));vec4 q=texture2D(under,uv(s));g=mix(g,mix(q.rgb,g,halo(s)),q.a);return mix(g,inkAt(s),m(s));}
void main(){
 vec2 px=vec2(gl_FragCoord.x/dpr,size.y-gl_FragCoord.y/dpr),p=px-c,n,n2;float d=cap(p,n),aa=1./dpr;
 vec3 g0=mix(bg,hot,inb(c));float dark=step(dot(g0,vec3(.299,.587,.114)),.3);
 if(d>aa){float a=m(px),s=cap(p-vec2(0.,8.),n2),sh=(.3+.25*dark)*exp(-max(s,0.)/7.)*smoothstep(0.,2.,d)*smoothstep(0.,12.,size.y-px.y);
  float al=a+sh*(1.-a);gl_FragColor=vec4(inkAt(px)*a,al);return;}
 float e=clamp(-d/(hs.y*.56),0.,1.),b=pow(1.-e,2.4);
 vec2 s=vec2(c.x,anchor)+(p-vec2(0.,6.))/mag,off=n*b*hs.y*.72*vec2(.7,1.);
 vec3 col=vec3(see(s+off*.82).r,see(s+off).g,see(s+off*1.2).b);
 col=mix(col,vec3(1.),mix(.1,.05,dark));
 col*=1.-b*mix(.16,0.,dark);
 col+=b*dark*.09;
 float top=max(0.,dot(n,normalize(vec2(-.45,-.9)))),low=max(0.,dot(n,normalize(vec2(.4,.92))));
 float rim=smoothstep(4.,0.,abs(d+3.4));
 col=mix(col,vec3(1.),clamp(rim*(pow(top,3.)+.8*pow(low,5.))+.26*pow(low,2.)*smoothstep(.0,.5,b)*(1.-b),0.,1.));
 float edge=smoothstep(1.8,0.,abs(d+.9));
 col=mix(col,mix(vec3(0.),vec3(1.),dark),edge*mix(.5,.5,dark));
 float al=smoothstep(aa,-aa,d);gl_FragColor=vec4(col*al,al);}`});
  scene = new THREE.Scene(); cam = new THREE.Camera(); const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat); quad.frustumCulled = false; scene.add(quad);
 } catch (e) { gl = null; box.classList.add('nogl'); }
 const xOf = v => pad + v / n * (W - 2 * pad);
 // the lens is as wide as the word under it
 const wide = v => { v = clamp(v, 0, n); const i = Math.min(n - 1, Math.floor(v)), t = v - i; return Math.max(hw, mix(words[i] || 0, words[i + 1] || 0, t) * mag / 2 + hh * .6); };
 const draw = () => {
  if (!W || gone) return;
  const half = wide(st.v), x = xOf(st.v), left = box.getBoundingClientRect().left;
  box.style.setProperty('--x', x + 'px'); box.style.setProperty('--hw', half * 2 + 'px');
  if (!gl) return;
  const u = mat.uniforms; u.c.value.set(x, o.cy(H)); u.hs.value.set(half * (1 + st.stretch), hh * (1 - st.stretch * .24)); u.band.value.set(col.band[0] - left, col.band[1] - left);
  u.bg.value.set(...col.bg.map(c => c / 255)); u.ink.value.set(...col.ink.map(c => c / 255)); u.hot.value.set(...ORANGE.map(c => c / 255)); u.mag.value = mag;
  gl.render(scene, cam);
 };
 const scale = () => {
  if (!W) return;
  const d = Math.min(devicePixelRatio || 1, 2), g = paint.getContext('2d'), span = W - 2 * pad, one = span / n >= o.room, two = !one && !!o.wrap && W >= 700, ly = o.line(H);
  paint.width = W * d; paint.height = H * d; g.setTransform(d, 0, 0, d, 0, 0); g.fillStyle = '#000';
  g.fillRect(0, ly, W, 1.5);
  const per = span / n > 150 ? 20 : 10, step = span / n / per, spare = Math.floor(pad / step);
  for (let i = -spare; i <= n * per + spare; i++) {
   const x = pad + i * step, major = i % per === 0 && i >= 0 && i <= n * per, mid = i % (per / 2) === 0;
   g.globalAlpha = major ? 1 : mid ? .75 : .45; g.fillRect(x - (major ? 1.5 : .5), ly - (major ? 19 : mid ? 11 : 6), major ? 3 : 1, major ? 19 : mid ? 11 : 6);
  }
  g.globalAlpha = 1; g.textBaseline = 'middle';
  o.labels.forEach((t, i) => {
   g.font = `${i === active ? 700 : 400} ${o.size(two)}px "Hanken Grotesk"`;
   words[i] = 0;
   (two && t.includes(', ') ? t.split(/(?<=,) /) : [t]).forEach((part, k, all) => {
    const w = g.measureText(part).width; words[i] = Math.max(words[i], w);
    g.fillText(part, clamp(xOf(i) - w / 2, 4, W - w - 4), o.text(H) + (k - (all.length - 1) / 2) * (o.size(two) + 3));
   });
  });
  if (tex) tex.needsUpdate = true;
 };
 const size = () => {
  W = box.clientWidth; H = box.clientHeight; if (!W || !H) return;
  ({pad, hw, hh, mag} = o.shape(W));
  if (gl) { const d = Math.min(devicePixelRatio || 1, 2); gl.setPixelRatio(d); gl.setSize(W, H, false); mat.uniforms.size.value.set(W, H); mat.uniforms.dpr.value = d; mat.uniforms.anchor.value = o.text(H); below.width = W; below.height = H; hasUnder = false; tex.dispose(); utex.dispose(); }
  box.style.setProperty('--hh', hh * 2 + 'px'); box.style.setProperty('--cy', o.cy(H) + 'px');
  scale(); draw(); o.onSize?.();
 };
 // pictures that sit behind the instrument, redrawn so the glass can bend them
 const under = items => {
  if (!gl || !W || gone) return;
  const box0 = box.getBoundingClientRect(), list = items.filter(i => i.r.bottom > box0.top && i.r.top < box0.bottom);
  if (!list.length && !hasUnder) return;
  const g = below.getContext('2d'); g.clearRect(0, 0, W, H);
  for (const {img, r, clip, top} of list) {
   if (!img.complete || !r.width) continue;
   const k = Math.max(r.width / img.naturalWidth, r.height / img.naturalHeight), sw = r.width / k, sh = r.height / k;
   g.save(); g.beginPath(); g.rect(clip.left - box0.left, clip.top - box0.top, clip.width, clip.height); g.clip();
   g.drawImage(img, (img.naturalWidth - sw) / 2, top ? 0 : (img.naturalHeight - sh) / 2, sw, sh, r.left - box0.left, r.top - box0.top, r.width, r.height); g.restore();
  }
  hasUnder = !!list.length; utex.needsUpdate = true; draw();
 };
 const mark = i => { box.setAttribute('aria-valuenow', i + 1); box.setAttribute('aria-valuetext', o.full?.[i] || o.labels[i]); if (i !== active) { active = i; scale(); } };
 const near = v => { const i = clamp(Math.round(v), 0, n); mark(i); o.onStop(i); };
 const to = (v, dur = .7, ease = 'weight', quiet) => {
  tw?.kill();
  if (REDUCE) { st.v = v; st.stretch = 0; o.onValue?.(v); draw(); if (!quiet) near(v); return; }
  let last = st.v;
  tw = gsap.to(st, {v, duration: dur, ease, onUpdate: () => { st.stretch = clamp(Math.abs(st.v - last) * (drag ? .5 : .9), 0, .18); last = st.v; o.onValue?.(st.v); draw(); if (!quiet) near(st.v); }, onComplete: () => { st.stretch = 0; draw(); }});
  return tw;
 };
 const set = i => { mark(i); o.onStop(i); to(i, .8, 'weight', true); };
 const at = e => clamp((e.clientX - box.getBoundingClientRect().left - pad) / (W - 2 * pad) * n, 0, n);
 box.addEventListener('pointerdown', e => { if (e.button) return; drag = true; moved = false; x0 = e.clientX; o.onDrag?.(true); box.classList.add('held'); try { box.setPointerCapture(e.pointerId); } catch (err) {} });
 box.addEventListener('pointermove', e => { if (!drag) return; if (Math.abs(e.clientX - x0) > 4) moved = true; if (moved) to(at(e), .22, 'power3.out'); });
 const up = e => { if (!drag) return; drag = false; box.classList.remove('held'); const i = Math.round(e.type === 'pointercancel' ? st.v : at(e)); o.onDrag?.(false); set(i); };
 box.addEventListener('pointerup', up); box.addEventListener('pointercancel', up);
 box.addEventListener('keydown', e => {
  const k = {ArrowLeft: active - 1, ArrowDown: active - 1, ArrowRight: active + 1, ArrowUp: active + 1, Home: 0, End: n, PageDown: active - 1, PageUp: active + 1}[e.key];
  if (k === undefined) return; e.preventDefault(); set(clamp(k, 0, n));
 });
 const ro = new ResizeObserver(size); ro.observe(box);
 mark(active); size();
 return {st, set, to, mark, draw, under, x: () => box.getBoundingClientRect().left + xOf(st.v), xAt: v => box.getBoundingClientRect().left + xOf(v),
  color(bg, ink, band = [-9, -9]) { col = {bg, ink, band}; draw(); },
  dispose() { gone = true; tw?.kill(); ro.disconnect(); tex?.dispose(); utex?.dispose(); mat?.dispose(); if (gl) { gl.dispose(); gl.forceContextLoss(); } cv.remove(); }};
}

const rgb = a => `rgb(${a.map(Math.round)})`;
const tint = (a, b, t) => a.map((c, k) => mix(c, b[k], t));

const alt = id => ({'la-before': 'The old LinkAja home screen', 'la-home': 'The LinkAja home screen', 'la-chat': 'LinkAja help chat that routes a transaction complaint to an agent', 'la-icons': 'The set of 53 service icons', 'ko-done': 'Komunal screen confirming a deposit placed', 'lu-road': 'A Lumio screen above a Jakarta road', 'lu-train': 'A Lumio screen inside a train', 'lu-market': 'A Lumio screen in a supermarket', 'os-live': 'Restaurant OS live view of the evening', 'os-plan': 'Restaurant OS plan for the holiday week', 'os-insight': 'An AI suggestion beside the records that back it', 'os-pass': 'The kitchen pass screen', 'os-timing': 'Timing suggestions on the kitchen screen', 'os-allergy': 'An allergy holding an order', 'os-dish': 'A dish page on the guest menu', 'os-ask': 'The menu answering a question about nuts', 'st-wall': 'The crew wall in the station', 'st-share': 'The captain choosing what the crew sees', 'st-fire1': 'Wall showing: fire in the gym', 'st-fire2': 'Wall ordering crew to stay and mask up, three of seven safe', 'st-fire3': 'All seven safe, one person sent to put the fire out', 'st-fire4': 'All clear, with the timeline', 'st-medic': 'The medic screen with three ways forward', 'st-suit': 'The suit screen showing time to turn back', 'wrist': 'The same reading on the wrist', 'ink-day': 'E-ink panel on a nightstand by day', 'ink-night': 'E-ink panel at night', 'ink-shoe': 'A shelf label showing shoe distance', 'ga-recovery': 'Watch companion recovery screen', 'ga-training': 'Watch companion training screen', 'ga-load': 'Watch companion training load screen', 'desk': 'An order desk flow ending in a decision to approve', 'desk-m': 'The order desk decision on a phone', 'chrona': 'Chrona calendar suggesting a birthday brunch', 'ap-genki': 'Queue app for Genki Sushi', 'ap-foodhall': 'Self-service grocery app for Foodhall', 'ap-mall': 'Receipt points app for Summarecon Malls', 'ap-mata': 'MATA2 cinema ticket app'}[id] || '');
const fig = (ids, cls, cap) => `<figure class="fg ${cls}">${ids.map(i => `<div class="sh ${PHONE(i) ? 'ph' : ''} s-${i}" data-flip-id="f-${i}">${pic(i, alt(i))}</div>`).join('')}${cap ? `<figcaption class="cap${/illustrative|not affiliated/i.test(cap) ? ' keep' : ''}">${cap}</figcaption>` : ''}</figure>`;
// every section has a ground; orange is kept for the moment in each case where a person decides
const TONES = {linkaja: 'wkgw', komunal: 'wok', dash: 'wgk', os: 'okgw', station: 'wkog', home: 'kow', agents: 'og', early: 'g'};
const pictures = c => [...new Set(c.blocks.flatMap(b => b.img))].filter(i => i !== c.hero);
function blocks(c, heroTone) {
 const b = c.blocks, tone = k => { const t = TONES[c.id][k]; return k === 0 && t === heroTone ? 'g' : t; };
 const t = k => `<div class="tx"><h2>${b[k].h}</h2><p>${b[k].p}</p>${b[k].note ? `<p class="nt">${b[k].note}</p>` : ''}</div>`;
 const s = (type, k, body = '') => `<section class="bk ${type} t-${tone(k)}">${t(k)}${body}</section>`;
 const dots = () => `<div class="dots" role="img" aria-label="A field of 100 squares. 72 are cases that end in the app, 28 go to people.">${Array.from({length: 100}, (_, i) => `<i${i >= 72 ? ' class="p"' : ''}></i>`).join('')}</div>`;
 const routes = () => `<div class="routes" role="img" aria-label="Four payment routes. Three stop at a limit and one gets through.">${[0, 0, 1, 0].map((ok, i) => `<div class="${ok ? 'ok' : ''}" style="--l:${[58, 71, 100, 44][i]}%"><i></i><span>${ok ? 'Gets through' : 'Stops at a limit'}</span></div>`).join('')}</div>
 <dl class="track">${[['Completion before', 43], ['Completion now', 55]].map(([k, v]) => `<div style="--v:${v}%"><dt>${k}</dt><dd>About ${v}%</dd></div>`).join('')}</dl>`;
 const compare = () => `<figure class="fg cmp"><div class="cmp-in" style="--c:50%"><div class="sh ph" data-flip-id="f-la-home">${pic('la-home', alt('la-home'))}</div><div class="sh ph was" data-flip-id="f-la-before">${pic('la-before', alt('la-before'))}</div><i class="cut" aria-hidden="true"></i><input type="range" min="0" max="100" value="50" aria-label="Compare before and now"></div><div class="cmp-k" aria-hidden="true"><span>Before</span><span>The live app</span></div><figcaption class="cap">${b[2].cap}</figcaption></figure>`;
 const seq = () => `<div class="seq"><div class="seq-pin"><div class="seq-st">${[1, 2, 3, 4].map(i => `<div class="sh" data-flip-id="f-st-fire${i}">${pic('st-fire' + i, alt('st-fire' + i))}</div>`).join('')}</div><div class="seq-k">${['Alarm', 'Muster', 'Fire', 'All clear'].map((x, i) => `<button data-seq="${i}">${x}</button>`).join('')}</div><p class="cap">${b[1].cap}</p></div></div>`;
 // the sheet is cut into its own cells at their own size
 const icons = () => `<figure class="fg"><div class="icons" role="img" aria-label="All 53 service icons" style="--sheet:url(${IMG['la-icons'].src})">${Array.from({length: 53}, (_, i) => `<i style="--x:${i % 8};--y:${Math.floor(i / 8)}"></i>`).join('')}</div><figcaption class="cap">${b[3].cap}</figcaption></figure>`;
 return ({
  linkaja: () => s('side', 0, fig(['la-chat'], 'one', b[0].cap)) + s('field', 1, dots()) + s('versus', 2, compare()) + s('sheet', 3, icons()),
  komunal: () => s('say', 0) + s('check', 1, routes()) + s('say right', 2),
  dash: () => s('say', 0) + s('pair', 1, fig(['lu-train', 'lu-market'], 'two', b[1].cap)) + s('say right', 2),
  os: () => s('stair', 0, fig(['os-plan', 'os-insight'], 'two', b[0].cap)) + s('detail', 1, fig(['os-live'], 'one', b[1].cap)) + s('mosaic', 2, fig(['os-pass', 'os-timing', 'os-allergy'], 'three', b[2].cap)) + s('devices', 3, fig(['os-dish', 'os-ask'], 'two', b[3].cap)),
  station: () => s('wide', 0, fig(['st-share'], 'one', b[0].cap)) + s('fire', 1, seq()) + s('wide flip', 2, fig(['st-medic'], 'one', b[2].cap)) + s('wrist', 3, fig(['st-suit', 'wrist'], 'two', b[3].cap)),
  home: () => s('wide', 0, fig(['ink-night'], 'one', b[0].cap)) + s('wide flip', 1, fig(['ink-shoe'], 'one', b[1].cap)) + s('trio', 2, fig(['ga-recovery', 'ga-training', 'ga-load'], 'three', b[2].cap)),
  agents: () => s('side', 0, fig(['desk-m'], 'one', b[0].cap)) + s('side flip', 1, fig(['chrona'], 'one', b[1].cap)),
  early: () => s('quad', 0, fig(['ap-genki', 'ap-foodhall', 'ap-mall', 'ap-mata'], 'four', b[0].cap))})[c.id]();
}

const who = () => `${ABOUT.what}. ${ABOUT.seek}`;
const obj = c => `<div class="pic ${PHONE(c.hero) ? 'ph' : ''}" data-flip-id="${c.id}" data-id="${c.id}">${pic(c.hero, alt(c.hero))}</div><button class="nm" data-flip-id="n-${c.id}" data-id="${c.id}">${c.name}</button>`;
const slots = (id, p = '', n = '') => `<span class="slot sp ${PHONE(BY[id].hero) ? 'ph' : ''} ${p}" data-pic="${id}"></span><span class="slot sn ${n}" data-name="${id}"></span>`;

DIR.dial = {
 name: 'Dial',
 font: ['400 16px "Hanken Grotesk"', '700 40px "Hanken Grotesk"', '900 80px "Hanken Grotesk"'],
 html() {
  const kinds = [...new Set(CASES.map(c => c.kind))];
  return `<div class="dl" data-s="2">
<div class="flood" aria-hidden="true"></div>
<header class="top"><a class="me" href="#dial">${ABOUT.name}</a><p class="who">${who()}</p><nav aria-label="Contact"><a href="${ABOUT.cv}" target="_blank" rel="noopener">Resume</a><a href="${ABOUT.linkedin}" target="_blank" rel="noopener">LinkedIn</a><a class="wr" href="${ABOUT.mailto}">Write to me</a></nav></header>
<div class="head"><h1><span></span></h1><p class="sub"></p><p class="who">${who()}</p></div>
<main class="stage">
 <section class="view v0" aria-label="All work in a table">
  <div class="tb" role="table" aria-label="All eight pieces of work">
   <div class="tr th" role="row">${[['name', 'Name'], ['title', 'Title'], ['kind', 'Kind'], ['role', 'Role'], ['when', 'Years'], ['reach', 'Reach']].map(([k, l]) => `<div class="c-${k}" role="columnheader" aria-sort="none"><button data-sort="${k}">${l}<i aria-hidden="true"></i></button>${k === 'kind' ? `<label class="filter"><span class="vh">Filter by kind</span><select><option value="">All kinds</option>${kinds.map(x => `<option>${x}</option>`).join('')}</select></label>` : ''}</div>`).join('')}</div>
   <div class="tbody" role="rowgroup">${CASES.map(c => `<div class="tr" role="row" data-row="${c.id}"><div class="c-name" role="cell">${slots(c.id)}</div><div class="c-title" role="cell">${c.title}</div><div class="c-kind" role="cell">${c.kind}</div><div class="c-role" role="cell">${c.role}</div><div class="c-when" role="cell">${c.when}</div><div class="c-reach" role="cell">${c.reach}</div></div>`).join('')}</div>
  </div>
  <div class="peek" aria-hidden="true"><img alt="" src="${IMG['os-live'].src}"></div>
 </section>
 <section class="view v1" aria-label="Work in groups">${GROUPS.map(([k, h, p, ids], n) => `<div class="gp g-${k}"><div class="gh"><h2>${h}</h2><p>${p}</p></div><ul>${ids.map(id => `<li class="cd cd-${id}">${slots(id)}</li>`).join('')}</ul><button class="gnext">${GROUPS[(n + 1) % GROUPS.length][1]}</button></div>`).join('')}</section>
 <section class="view v2" aria-label="One suggestion at a time">
  <div class="pr-pic"><div class="pr-set"></div></div>
  <div class="pr-tx">
   <div class="pr-body"><div class="pr-nm"></div><h2 class="pr-title"></h2><p class="pr-line"></p></div>
   <div class="pr-act"><button class="yes sig">Yes, show me</button><button class="no line">Not this one</button></div>
   <div class="pr-end"><h2>That was everything.</h2><p>You were in charge the whole time.</p><button class="line again">Start again</button></div>
  </div>
  <aside class="pr-side"><div class="log"><h3>Your answers</h3><ol></ol></div><div class="queue"><h3></h3><ul></ul></div></aside>
  <p class="vh" aria-live="polite"></p>
 </section>
 <section class="view v3" aria-label="The reel">
  <div class="rl-area" aria-hidden="true"></div><div class="rl-slot"></div>
  <div class="rl-bar"><div class="rl-tx"><div class="rl-nm"></div><h2></h2></div>
   <div class="rl-act"><button class="stop sig">Stop</button><button class="open sig">Open this</button><button class="carry line">Carry on</button></div></div>
  <ul class="strip">${CASES.map(c => `<li data-strip="${c.id}"><button aria-label="Play ${c.name}"><img alt="" src="${IMG[c.hero].src}"></button><i aria-hidden="true"><b></b></i></li>`).join('')}</ul>
 </section>
 <section class="view v4" aria-label="Contact">
  <a class="sig big" href="${ABOUT.mailto}">Write to him</a>
  <div class="after"><p class="still">You still have to press it. I would keep it that way.</p>
  <p class="quiet"><a href="${ABOUT.linkedin}" target="_blank" rel="noopener">LinkedIn</a><a href="${ABOUT.cv}" target="_blank" rel="noopener">Resume</a></p></div>
  <div class="sink" aria-hidden="true">${CASES.map(c => `<span class="slot sp" data-pic="${c.id}"></span><span class="slot sn" data-name="${c.id}"></span>`).join('')}</div>
 </section>
</main>
<div class="cam" aria-hidden="true"></div><div class="scrim" aria-hidden="true"></div>
<div class="inst"><div class="scale"></div></div>
<div class="op" aria-hidden="true"><p>How much should the screen decide?</p></div>
<div class="park" hidden>${CASES.map(obj).join('')}</div>
</div><div class="cs-root"></div>`;
 },

 start(root) {
  const $ = (s, e = root) => e.querySelector(s), $$ = (s, e = root) => [...e.querySelectorAll(s)];
  const dl = $('.dl'), views = $$('.view'), pics = Object.fromEntries($$('.pic').map(e => [e.dataset.id, e])), names = Object.fromEntries($$('.nm').map(e => [e.dataset.id, e]));
  const h1 = $('.head h1 span'), sub = $('.head .sub'), cam = $('.cam'), live = $('[aria-live]');
  let stop = 2, lens, flips = [], dragging = false, answers = [], open = null, alive = true, reelId = 'linkaja', reelTl, held = false;
  const later = []; const wait = (s, f) => { const t = gsap.delayedCall(s, f); later.push(t); return t; };

  // ---------- light ----------
  const flood = $('.flood');
  let starting = false;
  const light = v => {
   if (!alive) return;
   // the ground belongs to the stance; orange is a hard-edged band that opens from under the lens
   const night = starting ? v > 2.5 : stop >= 3, base = night ? tint(DARK, BLACK, clamp(v - 3)) : tint(WHITE, GREY, clamp(v)), W = innerWidth;
   const f = clamp(1 - Math.abs(v - 2)), x = lens ? lens.xAt(v) : W / 2, L = f >= .999 ? 0 : x * (1 - f), R = f >= .999 ? W : x + (W - x) * f, ink = night ? WHITE : BLACK;
   flood.style.visibility = f > .001 ? 'visible' : 'hidden'; flood.style.clipPath = `inset(0 ${W - R}px 0 ${L}px)`;
   dl.style.setProperty('--bg', rgb(f >= .999 ? ORANGE : base)); dl.style.setProperty('--ink', rgb(ink)); dl.style.setProperty('--ink2', night ? '#cfcfcf' : f > .001 ? '#000' : '#333');
   document.body.style.background = rgb(f >= .999 ? ORANGE : base); lens?.color(base, ink, f > .001 ? [L, R] : [-9, -9]);
  };

  // ---------- the glass sees what is under it ----------
  const seen = (a, b) => { const left = Math.max(a.left, b.left), top = Math.max(a.top, b.top); return {left, top, width: Math.min(a.right, b.right) - left, height: Math.min(a.bottom, b.bottom) - top}; };
  function refreshUnder() {
   if (!lens || !alive) return;
   let items = [];
   if (stop === 3) { const area = cam.getBoundingClientRect(); if (cam.classList.contains('on')) items = [...cam.children].filter(i => i.style.visibility !== 'hidden').map(img => ({img, r: img.getBoundingClientRect(), clip: area})); }
   else if (stop === 1 || stop === 2) items = $$('.pic, .co', views[stop]).filter(e => e.getClientRects().length && !e.closest('.pr-side')).map(e => ({img: $('img', e), r: e.getBoundingClientRect(), clip: seen(e.getBoundingClientRect(), $(stop === 1 ? '.v1' : '.pr-pic').getBoundingClientRect()), top: e.classList.contains('ph')})).filter(i => i.clip.width > 0 && i.clip.height > 0);
   lens.under(items);
  }
  let settle;
  const settled = (t = 1.15) => { lens?.under([]); settle?.kill(); settle = wait(REDUCE ? .05 : t, refreshUnder); };

  // ---------- headlines are fitted to the page ----------
  const narrow = () => innerWidth < 900;
  function fit() {
   const probe = document.createElement('span'); probe.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;font:900 100px "Hanken Grotesk";letter-spacing:-.05em'; dl.append(probe);
   const em = t => { probe.textContent = t; return probe.getBoundingClientRect().width / 100; };
   const W = innerWidth, H = innerHeight, m = W < 700 ? 16 : clamp(W * .028, 16, 48), set = (k, v) => dl.style.setProperty(k, Math.floor(v) + 'px');
   const hs = narrow() ? Math.min((W - 2 * m) / em('you say yes.'), H * (W < 700 ? (H < 700 ? .086 : .096) : .1)) : Math.min((W - 2 * m) / em('I suggest, you say yes.'), H * (H < 820 ? .136 : .17));
   const col = clamp(W * .345, 340, 660);
   set('--hs', hs); set('--col', narrow() ? W : col); dl.dataset.h3 = 0;
   set('--h3', narrow() ? Math.min((W - 2 * m) / em('you can stop me.'), H * (H < 720 ? .056 : .074)) : Math.min((col - m - 24) / em('I decide,'), H * .17));
   set('--h4', narrow() ? Math.min((W - 2 * m) / em('You should'), H * .12) : Math.min(W * .158, (H - 64 - 60 - 128 - 32) / 2.62));
   probe.remove();
   layout();
  }
  // things that need a measured element: the phone's row height, the reel's split and the big button
  function layout() {
   if (!alive) return;
   const W = innerWidth, H = innerHeight, m = W < 700 ? 16 : clamp(W * .028, 16, 48);
   if (stop === 0 && W < 700) {
    const head = $('.tr.th').getBoundingClientRect(), room = $('.stage').getBoundingClientRect().bottom - 6 - head.bottom;
    const n = Math.min(Math.max(1, Math.floor(room / 48)), CASES.length), row = Math.min(Math.floor(room / n), 66);
    dl.style.setProperty('--row', row + 'px'); dl.style.setProperty('--tbh', row * n + 'px');
   }
   if (stop === 3) {
    if (!narrow()) {
     // the three lines have to end above the title block
     if (!+dl.dataset.h3) dl.dataset.h3 = parseFloat(dl.style.getPropertyValue('--h3'));
     const sub = $('.head .sub'), room = $('.rl-bar').offsetTop - $('.head').offsetTop - 24 - (sub.offsetHeight ? sub.offsetHeight + 30 : 0);
     dl.style.setProperty('--h3', Math.floor(Math.min(+dl.dataset.h3, room / 2.72)) + 'px');
    }
    dl.style.setProperty('--rlb', H - $('.rl-bar').offsetTop + 'px');
    if (narrow()) dl.style.setProperty('--rlh', H - $('.head').offsetTop + 8 + 'px');
   }
   if (stop === 4) {
    const h = parseFloat(dl.style.getPropertyValue('--h4')), probe = document.createElement('span');
    probe.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;font:900 100px "Hanken Grotesk";letter-spacing:-.05em'; dl.append(probe);
    const em = t => { probe.textContent = t; return probe.getBoundingClientRect().width / 100; };
    const sq = Math.floor(Math.max(220, Math.min(W - 2 * m - em('talk to') * h - 36, h * 1.68))), tw = W - 2 * m - sq - 28 - em('Denny.') * h - 32;
    probe.remove();
    dl.classList.toggle('under', tw < 200);
    dl.style.setProperty('--sq', sq + 'px'); dl.style.setProperty('--tw', Math.min(300, tw) + 'px');
    dl.style.setProperty('--v4t', $('.head').getBoundingClientRect().bottom + 8 + 'px');
   }
  }

  // ---------- where the eight objects live ----------
  const queue = () => IDS.filter(id => !answers.some(a => a.id === id));
  const slotFor = id => {
   const v = views[stop];
   if (stop === 3) return id === reelId ? {p: $('.rl-slot', v), n: $('.rl-nm', v)} : {p: $(`[data-strip=${id}] button`, v), n: $(`[data-strip=${id}]`, v)};
   return {p: $(`[data-pic=${id}]`, v), n: $(`[data-name=${id}]`, v)};
  };
  function place() {
   if (stop === 2) buildProposal();
   if (stop === 3) reelSlot();
   for (const id of IDS) { const s = slotFor(id); if (open !== id) s.p?.append(pics[id]); s.n?.append(names[id]); pics[id].classList.toggle('full', stop === 3 && id === reelId); }
  }

  // Every change of layout goes through here: remember where the objects are now (even mid-flight), move them, fly.
  function arrange(change, dur = .95) {
   const ps = IDS.filter(id => id !== open).map(id => pics[id]), ns = IDS.map(id => names[id]);
   const seen = e => e.isConnected && e.getClientRects().length;
   const s1 = Flip.getState(ps.filter(seen), {props: 'opacity,borderRadius'}), s2 = Flip.getState(ns.filter(seen), {props: 'opacity'});
   flips.forEach(f => f.kill()); flips = [];
   gsap.set([...ps, ...ns], {clearProps: 'all'});
   change();
   if (REDUCE) return;
   const lx = lens ? lens.x() : innerWidth / 2, ly = innerHeight - 100;
   const far = id => { const r = pics[id].getBoundingClientRect(); return Math.hypot(r.left + r.width / 2 - lx, r.top + r.height / 2 - ly); };
   const rank = new Map([...IDS].sort((a, b) => far(a) - far(b)).map((id, i) => [id, i]));
   const stagger = (i, el) => (rank.get(el.dataset.id) || 0) * .028;
   flips = [
    Flip.from(s1, {targets: ps.filter(seen), duration: dur, ease: 'dial', stagger, prune: false}),
    Flip.from(s2, {targets: ns.filter(seen), duration: dur, ease: 'dial', scale: true, stagger})];
  }

  // ---------- stances ----------
  function headline(i) {
   h1.textContent = HEADS[i][narrow() ? 1 : 0]; sub.textContent = SUBS[i];
   if (!REDUCE) gsap.fromTo(h1, {yPercent: 105}, {yPercent: 0, duration: .75, ease: 'dial', overwrite: true, clearProps: 'transform'});
  }
  function go(i, force) {
   if (i === stop && !force) return;
   const from = stop; hidePeek(); if (from === 3) endReel();
   arrange(() => { stop = i; dl.dataset.s = i; if (i === 0) resetTable(); headline(i); layout(); place(); });
   light(lens.st.v); settled();
   if (!REDUCE) {
    const bits = {0: '.v0 .tr > div:not(.c-name)', 1: '.v1 .gh', 2: '.pr-body > :not(.pr-nm), .pr-act', 3: '.rl-tx h2, .rl-act', 4: '.v4 > :not(.sink)'}[i];
    const els = $$(bits); if (els.length) gsap.fromTo(els, {clipPath: 'inset(0 0 100% 0)', y: 14}, {clipPath: 'inset(-20% -20% -20% -20%)', y: 0, duration: .7, delay: .25, ease: 'dial', stagger: {amount: .25}, overwrite: true, clearProps: 'clipPath,transform'});
   }
   if (i === 3 && !dragging) startReel();
  }

  $('.v1').addEventListener('click', e => {
   const b = e.target.closest('.gnext'); if (!b) return;
   const all = $$('.gp'), next = all[(all.indexOf(b.parentNode) + 1) % all.length];
   $('.v1').scrollTo({top: next.offsetTop - all[0].offsetTop, behavior: REDUCE ? 'auto' : 'smooth'});
   $('.gnext', next).focus({preventScroll: true});
  });

  // ---------- table ----------
  const tbody = $('.tbody'), rows = $$('.tbody .tr'), filter = $('.filter select');
  let sort = {k: null, d: 1};
  const reachN = s => { const m = s.match(/^([\d,]+)( million)?/); return m ? +m[1].replace(/,/g, '') * (m[2] ? 1e6 : 1) : 0; };
  function resetTable() { sort = {k: null, d: 1}; filter.value = ''; rows.forEach(r => r.hidden = false); IDS.forEach(id => tbody.append(rows.find(r => r.dataset.row === id))); $$('[aria-sort]').forEach(e => e.setAttribute('aria-sort', 'none')); }
  function flipRows(fn) {
   const st = Flip.getState(rows); fn();
   if (!REDUCE) Flip.from(st, {duration: .7, ease: 'dial', absolute: false, simple: true});
  }
  $$('[data-sort]').forEach(b => b.addEventListener('click', () => {
   const k = b.dataset.sort; sort = {k, d: sort.k === k ? -sort.d : k === 'reach' ? -1 : 1};
   const val = id => k === 'reach' ? reachN(BY[id].reach) : k === 'when' ? parseInt(BY[id].when) : BY[id][k].toLowerCase();
   const order = [...IDS].sort((a, b) => { const x = val(a), y = val(b); return (x > y ? 1 : x < y ? -1 : 0) * sort.d; });
   $$('[aria-sort]').forEach(e => e.setAttribute('aria-sort', e.contains(b) ? sort.d > 0 ? 'ascending' : 'descending' : 'none'));
   hidePeek(); flipRows(() => order.forEach(id => tbody.append(rows.find(r => r.dataset.row === id))));
  }));
  filter.addEventListener('change', () => { hidePeek(); flipRows(() => rows.forEach(r => r.hidden = !!filter.value && BY[r.dataset.row].kind !== filter.value)); });
  const peek = $('.peek'), peekImg = $('img', peek);
  let peekId = null;
  function hidePeek() { peekId = null; peek.classList.remove('on'); }
  function showPeek(row, cell) {
   const id = row.dataset.row, c = BY[id], r = row.getBoundingClientRect(), k = cell.getBoundingClientRect(), ph = PHONE(c.hero);
   const w = ph ? 190 : 360, h = w * IMG[c.hero].h / IMG[c.hero].w, hh = Math.min(h, ph ? 411 : 270);
   const x = clamp(k.left, 16, innerWidth - w - 16), limit = $('.inst').getBoundingClientRect().top;
   const y = r.bottom + 6 + hh < limit + 40 ? r.bottom + 6 : r.top - hh - 6;
   const first = !peekId; peekId = id; peekImg.src = IMG[c.hero].src; peek.classList.toggle('ph', ph); peek.classList.add('on');
   gsap[first || REDUCE ? 'set' : 'to'](peek, {x, y, width: w, height: hh, duration: .35, ease: 'power3.out', overwrite: true});
  }
  tbody.addEventListener('pointermove', e => { if (e.pointerType !== 'mouse' || open) return; const row = e.target.closest('.tr'); if (!row) return; const cell = e.target.closest('[role=cell]'); if (cell) showPeek(row, cell); });
  tbody.addEventListener('pointerleave', hidePeek);
  tbody.addEventListener('focusin', e => { if (e.target.matches(':focus-visible')) { const row = e.target.closest('.tr'); showPeek(row, $('.c-title', row)); } });
  tbody.addEventListener('focusout', hidePeek);
  tbody.addEventListener('click', e => { const row = e.target.closest('.tr'); if (row && !e.target.closest('[data-id]')) openCase(row.dataset.row); });

  // ---------- proposals ----------
  const v2 = views[2], prSet = $('.pr-set'), log = $('.log ol'), qul = $('.queue ul');
  const COMPANY = {linkaja: ['la-before', 'la-chat']};
  function buildProposal() {
   const q = queue(), id = q[0], c = BY[id];
   v2.classList.toggle('done', !id);
   log.innerHTML = [...answers].reverse().map(a => `<li class="${a.yes ? 'y' : 'n'}">${slots(a.id)}<em>${a.yes ? 'Yes' : 'No'}</em><button class="undo" data-undo="${a.id}" aria-label="Undo ${a.yes ? 'yes' : 'no'} for ${BY[a.id].name}">Undo</button></li>`).join('');
   $('.log', v2).classList.toggle('empty', !answers.length);
   qul.innerHTML = q.slice(1).map(x => `<li><button data-next="${x}" aria-label="Show ${BY[x].name} now">${slots(x)}</button></li>`).join('');
   $('.queue h3').textContent = q.length > 1 ? `${q.length - 1} more waiting` : '';
   prSet.dataset.kind = id ? COMPANY[id] ? 'trio' : PHONE(c.hero) ? 'one' : 'wide' : '';
   prSet.innerHTML = id ? `${(COMPANY[id] || []).map((x, i) => `<div class="co co-${i} ${PHONE(x) ? 'ph' : ''}">${pic(x)}</div>`).join('')}<span class="slot sp main ${PHONE(c.hero) ? 'ph' : ''}" data-pic="${id}"></span>` : '';
   $('.pr-nm').innerHTML = id ? `<span class="slot sn" data-name="${id}"></span>` : '';
   $('.pr-title').textContent = c ? c.title : ''; $('.pr-line').textContent = c ? c.line : '';
  }
  function proposalIn() {
   if (REDUCE) return;
   gsap.fromTo($$('.pr-title, .pr-line', v2), {clipPath: 'inset(0 0 100% 0)', y: 18}, {clipPath: 'inset(-20% -20% -20% -20%)', y: 0, duration: .7, delay: .2, ease: 'dial', stagger: .07, overwrite: true, clearProps: 'clipPath,transform'});
   const co = $$('.co', v2); if (co.length) gsap.fromTo(co, {autoAlpha: 0, x: i => i ? -90 : 90}, {autoAlpha: 1, x: 0, duration: .9, delay: .3, ease: 'dial', overwrite: true});
  }
  function redo(fn, said) {
   arrange(() => { fn(); place(); }, .85); proposalIn(); settled();
   const c = BY[queue()[0]]; live.textContent = said + ' ' + (c ? `Next suggestion: ${c.name}. ${c.title}` : 'That was everything. You were in charge the whole time.');
  }
  const answer = (id, yes) => { if (!answers.some(a => a.id === id)) redo(() => answers.push({id, yes}), `You said ${yes ? 'yes' : 'no'} to ${BY[id].name}.`); };
  $('.pr-act .no').addEventListener('click', () => { const id = queue()[0]; if (!id) return; answer(id, false); if (!queue().length) $('.again').focus({preventScroll: true}); });
  $('.pr-act .yes').addEventListener('click', () => { const id = queue()[0]; if (id) openCase(id, {yes: true}); });
  $('.again').addEventListener('click', () => { redo(() => answers = [], 'Cleared.'); $('.pr-act .yes').focus({preventScroll: true}); });
  v2.addEventListener('click', e => {
   const u = e.target.closest('[data-undo]'), n = e.target.closest('[data-next]');
   if (u) { redo(() => answers = answers.filter(a => a.id !== u.dataset.undo), 'Answer undone.'); $('.pr-act .yes').focus({preventScroll: true}); }
   else if (n) { redo(() => { const id = n.dataset.next; IDS.splice(IDS.indexOf(id), 1); IDS.splice(IDS.indexOf(queue()[0]), 0, id); }, ''); $('.pr-act .yes').focus({preventScroll: true}); }
   else if (e.target.closest('.main .pic, .pr-nm .nm')) openCase(queue()[0], {yes: true});
  });
  // swipe the card: right is yes, left is not this one
  let sw = null;
  const prPic = $('.pr-pic');
  prPic.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse' || !queue()[0]) return; sw = {x: e.clientX, y: e.clientY, dx: 0}; });
  prPic.addEventListener('pointermove', e => { if (!sw) return; sw.dx = e.clientX - sw.x; if (Math.abs(sw.dx) > Math.abs(e.clientY - sw.y)) gsap.set(prSet, {x: sw.dx * .8, rotation: sw.dx / 40}); });
  const swEnd = e => {
   if (!sw) return; const dx = e.type === 'pointerup' ? sw.dx : 0; sw = null; const id = queue()[0];
   if (Math.abs(dx) > 8) prPic.dataset.swiped = 1;
   if (dx < -70) { answer(id, false); gsap.set(prSet, {clearProps: 'transform'}); }
   else { gsap.to(prSet, {x: 0, rotation: 0, duration: .5, ease: 'weight'}); if (dx > 70) openCase(id, {yes: true}); }
  };
  prPic.addEventListener('pointerup', swEnd); prPic.addEventListener('pointercancel', swEnd);
  prPic.addEventListener('click', e => { if (prPic.dataset.swiped) { delete prPic.dataset.swiped; e.stopPropagation(); } });

  // ---------- reel ----------
  // the flying object lands exactly where the first shot shows it
  function reelSlot() {
   $('.rl-tx h2').textContent = BY[reelId].title; layout();
   const c = BY[reelId], A = $('.rl-area').getBoundingClientRect(), first = compose(SHOTS[reelId][0], A.width, A.height), h = first.find(i => i.img === c.hero) || first[0];
   const x = A.left + Math.max(0, h.from.x), y = A.top + Math.max(0, h.from.y);
   Object.assign($('.rl-slot').style, {left: x + 'px', top: y + 'px', width: Math.min(A.right, A.left + h.from.x + h.w * h.from.scale) - x + 'px', height: Math.min(A.bottom, A.top + h.from.y + h.h * h.from.scale) - y + 'px'});
   Object.assign(cam.style, {left: A.left + 'px', top: A.top + 'px', width: A.width + 'px', height: A.height + 'px'});
   $$('.strip li').forEach(li => li.classList.toggle('on', li.dataset.strip === reelId));
  }
  const barOf = id => $(`[data-strip=${id}] b`);
  function playItem(delay) {
   reelTl?.kill(); cam.textContent = ''; cam.classList.remove('on'); held = false; dl.classList.remove('held');
   $$('.strip b').forEach(b => gsap.set(b, {scaleX: 0}));
   if (REDUCE) {
    const A = $('.rl-area').getBoundingClientRect();
    compose(SHOTS[reelId][0], A.width, A.height).forEach(p => {
     const el = document.createElement('img'); el.src = IMG[p.img].src; el.alt = ''; el.style.width = p.w + 'px'; el.style.height = p.h + 'px'; if (PHONE(p.img)) el.className = 'ph';
     cam.append(el); gsap.set(el, p.from);
    });
    cam.classList.add('on'); gsap.set(barOf(reelId), {scaleX: 1}); return;
   }
   const list = SHOTS[reelId], len = (5 - delay) / list.length, A = $('.rl-area').getBoundingClientRect();
   reelTl = gsap.timeline({onComplete: () => step(1), onUpdate: refreshUnder});
   reelTl.fromTo(barOf(reelId), {scaleX: 0}, {scaleX: 1, duration: 5, ease: 'none'}, 0);
   list.forEach((spec, i) => {
    const els = compose(spec, A.width, A.height).map(p => {
     const el = document.createElement('img'); el.src = IMG[p.img].src; el.alt = ''; el.style.width = p.w + 'px'; el.style.height = p.h + 'px'; if (PHONE(p.img)) el.className = 'ph';
     el.dataset.shot = i; cam.append(el); gsap.set(el, {...p.from, autoAlpha: 0});
     reelTl.fromTo(el, {...p.from}, {...p.to, duration: len, ease: 'sine.inOut', immediateRender: false}, delay + i * len);
     return el;
    });
    reelTl.call(() => { cam.classList.add('on'); [...cam.children].forEach(x => gsap.set(x, {autoAlpha: els.includes(x) ? 1 : 0})); }, null, delay + i * len + .001);
   });
   if (document.hidden || open) reelTl.pause();
  }
  function step(d, to) {
   if (stop !== 3) return;
   const next = to || IDS[(IDS.indexOf(reelId) + d + IDS.length) % IDS.length];
   if (next === reelId) return;
   // the old object leaves from where the camera left it
   const last = [...cam.children].find(x => x.style.visibility !== 'hidden' && x.src === IMG[BY[reelId].hero].src);
   if (last) { const r = last.getBoundingClientRect(), A = cam.getBoundingClientRect(), x = Math.max(r.left, A.left), y = Math.max(r.top, A.top); Object.assign($('.rl-slot').style, {left: x + 'px', top: y + 'px', width: Math.min(r.right, A.right) - x + 'px', height: Math.min(r.bottom, A.bottom) - y + 'px'}); }
   cam.classList.remove('on'); lens.under([]);
   arrange(() => { reelId = next; place(); }, .9);
   if (!REDUCE) gsap.fromTo($('.rl-tx h2'), {clipPath: 'inset(0 0 100% 0)', y: 18}, {clipPath: 'inset(-20% -20% -20% -20%)', y: 0, duration: .7, delay: .2, ease: 'dial', overwrite: true, clearProps: 'clipPath,transform'});
   playItem(.9);
  }
  function startReel() { if (stop !== 3) return; if (reelTl) return; playItem(REDUCE ? 0 : 1.05); $('.stop').textContent = REDUCE ? 'Next one' : 'Stop'; dl.classList.toggle('calm', REDUCE); }
  function endReel() { reelTl?.kill(); reelTl = null; cam.classList.remove('on'); cam.textContent = ''; held = false; dl.classList.remove('held'); }
  $('.stop').addEventListener('click', () => {
   if (REDUCE) return step(1);
   held = true; reelTl?.pause(); dl.classList.add('held'); $('.rl-act .open').focus({preventScroll: true});
  });
  $('.carry').addEventListener('click', () => { held = false; dl.classList.remove('held'); reelTl?.resume(); $('.stop').focus({preventScroll: true}); });
  $('.rl-act .open').addEventListener('click', () => openCase(reelId));
  $('.strip').addEventListener('click', e => { const li = e.target.closest('li'); if (li && !e.target.closest('.nm')) step(0, li.dataset.strip); });
  on(document, 'visibilitychange', () => { if (!reelTl) return; document.hidden ? reelTl.pause() : !held && !open && reelTl.resume(); });

  // ---------- instrument ----------
  const small = () => innerWidth < 700, low = () => innerHeight <= 820;
  lens = Lens($('.scale'), {labels: small() ? SHORT : STOPS, full: STOPS, value: 2, name: 'How much should the screen decide', room: 200, wrap: true,
   size: () => small() ? 16 : low() ? 17 : 18,
   shape: W => small() ? {pad: 40, hw: 38, hh: 34, mag: 1.55} : {pad: clamp(W * .1, 100, 156), hw: 96, hh: low() ? 52 : 58, mag: W < 1100 ? 1.45 : 1.6},
   cy: H => small() ? 42 : low() ? 56 : 62, line: () => small() ? 30 : low() ? 30 : 34, text: H => small() ? 60 : low() ? 74 : 82,
   onStop: i => go(i), onValue: v => { if (!open) light(v); }, onSize: () => { if (alive && lens) { light(lens.st.v); settled(.2); } },
   onDrag: d => { dragging = d; if (d) { endOpening(); hidePeek(); lens.under([]); if (stop === 3) reelTl?.pause(); } else { settled(); if (stop === 3) wait(.05, () => { if (reelTl) { if (!held) reelTl.resume(); } else startReel(); }); } }});

  // ---------- case view ----------
  const csRoot = $('.cs-root');
  let backT, cs = null, small3 = null, lv = 1, pushed = false, opener = null, yesOnClose = null, csTl;
  const tone = () => stop < 3 ? 'night' : 'day';
  function caseHTML(c) {
   const next = BY[CASES[(CASES.indexOf(c) + 1) % CASES.length].id], hero = tone() === 'night' ? 'k' : 'w';
   return `<article class="cs-in" data-case="${c.id}">
<header class="hero t-${hero} ${PHONE(c.hero) ? 'tall' : 'wide'}" style="--ar:${IMG[c.hero].w / IMG[c.hero].h};--nw:${IMG[c.hero].w}px">
 <p class="kicker">${c.name}</p><h1 tabindex="-1" data-flip-id="h-t">${c.title}</h1><p class="lede" data-flip-id="h-l">${c.line}</p>
 <p class="by">${c.role}, ${c.when}</p>
 <dl class="facts">${[['Kind', c.kind], ['Role', c.role], ['Years', c.when], ['Reach', c.reach]].map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')}</dl>
 <div class="hero-slot" data-flip-id="h-p"></div>
 <button class="poster-next solid" data-go="${next.id}">Next: ${next.name}</button>
 ${c.id === 'komunal' ? `<p class="cap">${c.blocks[1].cap}</p>` : ''}
</header>
<div class="bks">${blocks(c, hero)}${pictures(c).length ? `<section class="index t-g"><h2>Every picture</h2><ul>${pictures(c).map(i => `<li><figure><div class="sh s-${i} ${PHONE(i) ? 'ph' : ''}">${pic(i, alt(i))}</div><figcaption>${alt(i)}</figcaption></figure></li>`).join('')}</ul></section>` : ''}</div>
<footer class="next t-o">
 <h2>Next, I suggest ${({agents: 'my work with AI agents', station: 'the space station', os: 'the restaurant OS', home: 'the things at home'})[next.id] || next.name}, because ${NEXT[c.id]}</h2>
 <div class="next-pic ${PHONE(next.hero) ? 'ph' : ''}">${pic(next.hero)}</div>
 <div class="next-act"><button class="solid" data-go="${next.id}">Yes</button><button class="line pick" aria-expanded="false">Pick another</button></div>
 <ul class="others" hidden>${CASES.filter(x => x !== c && x !== next).map(x => `<li><button data-go="${x.id}">${pic(x.hero)}<span>${x.name}</span></button></li>`).join('')}</ul>
</footer></article>`;
  }
  function fill(id) {
   const c = BY[id], sc = $('.cs-scroll', cs);
   sc.innerHTML = caseHTML(c); sc.scrollTop = 0; cs.setAttribute('aria-label', c.name);
   $('.hero-slot', cs).append(pics[id]); pics[id].classList.add('inhero');
   const range = $('.cmp input', cs); range?.addEventListener('input', () => range.parentNode.style.setProperty('--c', range.value + '%'));
   seqUpdate();
  }
  function seqUpdate() {
   const seq = cs && $('.seq', cs); if (!seq || lv === 0) return;
   const sc = $('.cs-scroll', cs), r = seq.getBoundingClientRect(), pin = $('.seq-pin', seq);
   const p = clamp((sc.getBoundingClientRect().top + parseFloat(getComputedStyle(pin).top) - r.top) / Math.max(1, r.height - pin.offsetHeight));
   const i = Math.min(3, Math.floor(p * 4));
   $$('.seq-st .sh', seq).forEach((e, k) => e.classList.toggle('on', k <= i));
   $$('[data-seq]', seq).forEach((e, k) => e.setAttribute('aria-current', k === i));
  }
  function level(i) {
   if (!cs || i === lv) return;
   const sel = '.hero h1, .hero .lede, .hero .pic, .bk .sh', st = Flip.getState($$(sel, cs).filter(e => e.getClientRects().length));
   csTl?.kill(); gsap.set($$(sel, cs), {clearProps: 'transform,width,height,opacity'});
   lv = i; cs.dataset.lv = i; $('.cs-scroll', cs).scrollTop = 0; seqUpdate();
   if (!REDUCE) csTl = Flip.from(st, {targets: $$(sel, cs).filter(e => e.getClientRects().length), duration: .85, ease: 'dial', stagger: .02,
    onEnter: els => gsap.fromTo(els, {clipPath: 'inset(100% 0 0 0)', y: 40}, {clipPath: 'inset(0% 0 0 0)', y: 0, duration: .8, ease: 'dial', clearProps: 'clipPath,transform'})});
  }
  function openCase(id, opt = {}) {
   if (open || !id) return;
   backT?.kill();
   endOpening(); hidePeek();
   opener = opt.from || document.activeElement; yesOnClose = opt.yes ? id : null;
   if (stop === 3) { reelTl?.pause(); cam.classList.remove('on'); }
   const st = pics[id].getClientRects().length ? Flip.getState(pics[id], {props: 'borderRadius'}) : null;
   flips.forEach(f => f.progress(1)); gsap.set(pics[id], {clearProps: 'all'});
   open = id; lv = 1;
   csRoot.innerHTML = `<div class="cs ${tone()}" data-lv="1" role="dialog" aria-modal="true"><div class="cs-bg"></div>
<div class="cs-bar"><button class="back">Back</button><div class="cs-ctl"><div class="cs-scale"></div></div><a class="wr" href="${ABOUT.mailto}">Write to me</a></div><div class="cs-scroll"></div></div>`;
   cs = csRoot.firstElementChild; dl.inert = true;
   fill(id);
   $('.back', cs).addEventListener('click', back);
   const sc = $('.cs-scroll', cs);
   sc.addEventListener('scroll', seqUpdate, {passive: true});
   cs.addEventListener('click', e => {
    const g = e.target.closest('[data-go]'), p = e.target.closest('.pick'), q = e.target.closest('[data-seq]');
    if (g) nextCase(g.dataset.go, g);
    else if (p) { const ul = $('.others', cs); ul.hidden = !ul.hidden; p.setAttribute('aria-expanded', !ul.hidden); if (!ul.hidden) sc.scrollBy({top: ul.getBoundingClientRect().height + 40, behavior: REDUCE ? 'auto' : 'smooth'}); }
    else if (q) { const seq = $('.seq', cs), pin = $('.seq-pin', seq), r = seq.getBoundingClientRect(); sc.scrollBy({top: r.top - sc.getBoundingClientRect().top - parseFloat(getComputedStyle(pin).top) + (r.height - pin.offsetHeight) * (+q.dataset.seq + .5) / 4, behavior: REDUCE ? 'auto' : 'smooth'}); }
   });
   small3 = Lens($('.cs-scale', cs), {labels: ['Short', 'Normal', 'All'], value: 1, name: 'How much to read', room: 0,
    size: () => 16, shape: () => ({pad: 56, hw: 50, hh: 36, mag: 1.55}), cy: H => H / 2, line: H => H / 2 - 16, text: H => H / 2 + 12, onStop: level});
   const night = tone() === 'night'; small3.color(night ? BLACK : WHITE, night ? WHITE : BLACK);
   if (!REDUCE) {
    // a yes: the orange room folds into the picture you agreed to
    if (stop === 2) {
     const flo = document.createElement('div'), t = pics[id].getBoundingClientRect(), W = innerWidth, H = innerHeight;
     flo.className = 'cs-flood'; $('.cs-bg', cs).after(flo);
     const hero = $('.hero', cs); hero.style.background = 'transparent';
     gsap.fromTo(flo, {clipPath: 'inset(0px 0px 0px 0px)'}, {clipPath: `inset(${clamp(t.top, 0, H)}px ${clamp(W - t.right, 0, W)}px ${clamp(H - t.bottom, 0, H)}px ${clamp(t.left, 0, W)}px)`, duration: .95, ease: 'dial', onComplete: () => { flo.remove(); hero.style.background = ''; }});
    } else gsap.fromTo($('.cs-bg', cs), {opacity: 0}, {opacity: 1, duration: .55, ease: 'power2.inOut'});
    if (st) Flip.from(st, {targets: pics[id], duration: .95, ease: 'dial'});
    gsap.fromTo($$('.cs-bar, .kicker, .hero h1, .lede, .by, .bks', cs), {opacity: 0, y: 36}, {opacity: 1, y: 0, duration: .8, delay: stop === 2 ? .5 : .3, ease: 'dial', stagger: .06, clearProps: 'all'});
   }
   try { history.pushState({dial: id}, '', '#dial/' + id); pushed = true; } catch (e) { pushed = false; }
   wait(REDUCE ? 0 : .35, () => cs && $('h1', cs).focus({preventScroll: true}));
  }
  function nextCase(id, btn) {
   const src = btn.closest('.others') ? $('img', btn) : $('.next-pic', cs), from = src.getBoundingClientRect(), old = open;
   pics[old].classList.remove('inhero'); $('.park').append(pics[old]);
   open = id; fill(id); lv = +cs.dataset.lv;
   try { history.replaceState({dial: id}, '', '#dial/' + id); } catch (e) {}
   $('h1', cs).focus({preventScroll: true});
   if (REDUCE) return;
   const to = pics[id].getBoundingClientRect();
   gsap.fromTo(pics[id], {x: from.left - to.left, y: from.top - to.top, width: from.width, height: from.height}, {x: 0, y: 0, width: to.width, height: to.height, duration: .95, ease: 'dial', clearProps: 'all'});
   gsap.fromTo($$('.kicker, .hero h1, .lede, .by', cs), {opacity: 0, y: 36}, {opacity: 1, y: 0, duration: .8, delay: .25, ease: 'dial', stagger: .07, clearProps: 'all'});
  }
  function closeCase() {
   if (!open) return;
   const id = open, el = pics[id], box = cs, r = el.getBoundingClientRect(), onScreen = r.bottom > 60 && r.top < innerHeight;
   csTl?.kill(); gsap.set(el, {clearProps: 'all'});
   const st = onScreen ? Flip.getState(el, {props: 'borderRadius'}) : null;
   try { if (location.hash.includes('/')) history.replaceState(null, '', '#dial'); } catch (e) {}
   el.classList.remove('inhero'); open = null; small3.dispose(); small3 = null; cs = null; dl.inert = false;
   const said = yesOnClose; yesOnClose = null;
   if (said && !answers.some(a => a.id === said)) answers.push({id: said, yes: true});
   $('.park').append(el); place();
   box.classList.add('leaving');
   const done = () => { box.remove(); gsap.set(el, {clearProps: 'all'}); };
   if (REDUCE) done();
   else {
    gsap.to(box, {opacity: 0, duration: .5, ease: 'power2.inOut', onComplete: done});
    if (st && el.getClientRects().length) flips.push(Flip.from(st, {targets: el, duration: .9, ease: 'dial', zIndex: 60}));
    if (said) proposalIn();
   }
   if (stop === 3 && reelTl && !held) reelTl.resume(); else if (stop === 3 && REDUCE) cam.classList.add('on');
   const back = stop === 2 ? (queue().length ? $('.pr-act .yes') : $('.again')) : stop === 3 ? $(held ? '.rl-act .open' : '.stop') : opener?.isConnected && opener !== document.body ? opener : names[id];
   back.focus({preventScroll: true});
  }
  function back() { if (pushed) { pushed = false; history.back(); backT = wait(.4, () => open && closeCase()); } else closeCase(); }
  on(window, 'popstate', () => { backT?.kill(); const id = location.hash.split('/')[1]; if (!id) { pushed = false; closeCase(); } else if (BY[id] && !open) openCase(id); });
  on(window, 'keydown', e => {
   if (e.key === 'Escape' && open) back();
   if (e.key === 'Tab' && open) { const f = $$('button, a[href], input, [tabindex="0"]', cs).filter(x => x.getClientRects().length), a = f[0], z = f.at(-1); if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
  });
  // objects open their case wherever they are, except where they mean something else
  $('.stage').addEventListener('click', e => { const t = e.target.closest('[data-id]'); if (t && (stop === 0 || stop === 1)) openCase(t.dataset.id, {from: names[t.dataset.id]}); else if (t && stop === 3 && t.dataset.id === reelId) openCase(reelId); });
  $('.me').addEventListener('click', e => { e.preventDefault(); lens.set(2); });

  // ---------- resize ----------
  let rt;
  on(window, 'resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (!alive) return; flips.forEach(f => f.progress(1)); headline(stop); fit(); place(); light(lens.st.v); if (stop === 3 && !open) { endReel(); reelSlot(); startReel(); } settled(.3); }, 150); });

  // ---------- opening ----------
  const op = $('.op');
  let opening, opened = false;
  const skip = () => endOpening();
  function endOpening() {
   if (opened) return; opened = true;
   ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(t => removeEventListener(t, skip, true));
   if (opening) { opening.progress(1); opening.kill(); }
   starting = false; dl.classList.remove('opening'); op.remove(); lens.st.v = stop; light(stop); lens.draw(); settled(.2);
  }
  headline(2); fit(); place(); light(2);
  if (REDUCE) { opened = true; op.remove(); settled(.2); }
  else {
   starting = true; dl.classList.add('opening'); lens.st.v = 4; light(4); lens.draw();
   ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(t => addEventListener(t, skip, {capture: true, passive: true}));
   const main = () => $$('.pr-pic, .pr-tx, .pr-side, .head, .top');
   opening = gsap.timeline({onComplete: () => { opening = null; endOpening(); }});
   opening.fromTo($('p', op), {clipPath: 'inset(0 0 100% 0)', y: 60}, {clipPath: 'inset(-10% -10% -10% -10%)', y: 0, duration: .5, ease: 'dial'}, 0)
    .to(lens.st, {v: 2, duration: .9, ease: 'dial', onUpdate: () => { light(lens.st.v); lens.draw(); }}, .72)
    .to($('p', op), {y: -70, autoAlpha: 0, duration: .4, ease: 'power2.in'}, .72)
    .call(() => dl.classList.remove('opening'), null, 1.08)
    .fromTo(main(), {autoAlpha: 0}, {autoAlpha: 1, duration: .3, clearProps: 'opacity,visibility'}, 1.09)
    .fromTo($$('.pr-set'), {y: 160, scale: .93}, {y: 0, scale: 1, duration: .72, ease: 'weight', clearProps: 'transform'}, 1.09);
  }

  bin.push(() => { alive = false; opened || ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(t => removeEventListener(t, skip, true)); clearTimeout(rt); opening?.kill(); reelTl?.kill(); csTl?.kill(); flips.forEach(f => f.kill()); later.forEach(t => t.kill()); gsap.killTweensOf([...$$('*'), lens.st]); lens.dispose(); small3?.dispose(); document.body.style.background = ''; });
 },

 notes: {
  story: 'One question runs through my work with AI: how much should the screen decide. So the site asks it about itself. One control changes the whole page, from a raw table to a single button. Orange means something is waiting for a person, so when the site only suggests, the whole room is orange.',
  build: 'The eight pieces of work are the same eight objects in every layout, moved with GSAP Flip. The control is a small WebGL pass that bends the scale, the ground and the pictures under it. The orange has a hard edge that opens from wherever the lens is.',
  watch: 'Drag the lens slowly from one end to the other. Say no to a suggestion and then undo it. Press Stop in the fourth position. Open a case and move its small dial to Short and to All.'}};
