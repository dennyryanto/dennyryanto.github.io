DIR.size = {
 name: 'Size',
 font: ['800 40px "Anybody"', '400 16px "Anybody"'],
 html: () => html(),
 start: root => start(root),
 notes: {
  story: 'The screens stand on one studio floor, sized against each other. Sizes are close estimates, except the badge and the panel. Walking back from a badge to a billboard shows the argument: the further away a screen is read, the fewer words it can hold.',
  build: 'One three.js set in metres, with a GSAP timeline that moves the camera back in log space. The width of the Anybody typeface follows the size of the screen.',
  watch: 'Click any object. The camera flies at its screen until it fills the window, and the case starts from the same picture.'
 }
};

const contact = () => `<a href="${ABOUT.linkedin}" target="_blank" rel="noopener">LinkedIn</a><a href="${ABOUT.cv}" target="_blank" rel="noopener">Resume</a><a href="${ABOUT.mailto}">Write to me</a>`;
const byId = id => CASES.find(c => c.id === id);

/* ---------- the set, in metres ---------- */
const STOPS = [
 {k: 'intro', word: '', wd: 50, bg: '#ffd21a', c: [0, .03, 0], box: [.096, .066], az: -16, el: 17},
 {k: 'chest', word: 'Chest', wd: 50, bg: '#ffd21a', c: [0, .03, 0], box: [.1, .068], az: 9, el: 14, line: 'Worn on the body and read from a hand away. It has room for one name.'},
 {k: 'wrist', word: 'Wrist', wd: 62, bg: '#ff8f6b', c: [.19, .056, -.32], box: [.185, .12], az: -16, el: 15, line: 'Glanced at while both hands are working. One number has to be the biggest.'},
 {k: 'hand', word: 'Hand', wd: 76, bg: '#8fd0ff', c: [-.172, .088, -.93], box: [.285, .17], boxP: [.29, .2], az: 9, el: 10, line: 'Held close, by one person. There is room to read and to tap.'},
 {k: 'bedside', word: 'Bedside', wd: 88, bg: '#ffb45e', c: [.305, .064, -1.41], box: [.196, .13], boxP: [.235, .165], az: -14, el: 13, sun: {from: [-1.5, .5, .42], color: 0xffc48a, power: 2.3, floor: .42}, line: 'Seen from the pillow on waking. One look has to be enough.'},
 {k: 'desk', word: 'Desk', wd: 100, bg: '#e5e5e2', c: [-.38, .25, -2.4], box: [.94, .5], boxP: [1.04, .5], az: 10, el: 9, line: 'Sat in front of for an hour. It can hold a whole evening.'},
 {k: 'kitchen', word: 'Kitchen', wd: 116, bg: '#ff5a36', c: [.72, .62, -3.8], box: [1.02, .8], boxP: [1.02, 1.02], az: -15, el: 8, line: 'Read from a step away, with busy hands. Tickets, not sentences.'},
 {k: 'wall', word: 'Wall', wd: 132, bg: '#35c98f', c: [-.7, .93, -5.6], box: [1.3, 1.08], boxP: [1.37, 1.25], az: 12, el: 5, sun: {from: [-.3, .6, 1], color: 0xfff6ea, power: 1.5, floor: .3}, line: 'Read across a room by people who were not looking. A few words.'},
 {k: 'road', word: 'Road', wd: 150, bg: '#1c2a5e', c: [.9, 4.9, -9.5], box: [10.6, 10.2], az: -5, el: -1.5, line: 'Seen from a moving car. A name, and how to reach me.'}
];
/* w, h, t are true sizes; r = corner radius; y = height of the bottom edge above the floor */
const OBJS = [
 {k: 'badge', s: 1, cs: 'station', name: 'Crew badge', img: 'badge', w: .086, h: .055, t: .005, r: .004, x: 0, z: 0, ry: 4, tilt: -14, stand: 'block'},
 {k: 'wrist', s: 2, cs: 'station', name: 'Wrist display', img: 'wrist', w: .15, h: .066, t: .02, r: .008, x: .19, z: -.32, ry: -8, tilt: -16, y: .024, stand: 'arm'},
 {k: 'phone-la', s: 3, cs: 'linkaja', name: 'Phone, LinkAja', img: 'la-home', w: .071, h: .153, t: .008, r: .0085, x: -0.205, z: -0.79, ry: 17, tilt: -8},
 {k: 'phone-ko', s: 3, cs: 'komunal', name: 'Phone, Komunal', img: 'ko-done', w: .071, h: .153, t: .008, r: .0085, x: -0.152, z: -0.925, ry: -7, tilt: -6},
 {k: 'phone-ch', s: 3, cs: 'agents', name: 'Phone, Chrona', img: 'chronaPhone', w: .071, h: .153, t: .008, r: .0085, x: -0.268, z: -1.045, ry: 27, tilt: -5},
 {k: 'phone-os', s: 3, cs: 'os', name: 'Phone, guest menu', img: 'os-dish', w: .071, h: .153, t: .008, r: .0085, x: -0.078, z: -1.02, ry: -24, tilt: -7},
 {k: 'print', s: 3, cs: 'early', name: 'Queue kiosk picture', img: 'ap-genki', w: .108, h: .0605, t: .004, r: .002, x: -0.082, z: -0.868, ry: -19, tilt: -30, body: '#ffffff'},
 {k: 'panel', s: 4, cs: 'home', name: '7.5 inch panel', img: 'panel', w: .19, h: .125, t: .02, r: .004, sw: .163, sh: .098, x: .28, z: -1.44, ry: 8, tilt: -10, body: '#553420', stand: 'block'},
 {k: 'label', s: 4, cs: 'home', name: 'Shelf label', img: 'label', w: .082, h: .051, t: .01, r: .004, sw: .075, sh: .044, x: .362, z: -1.335, ry: -20, tilt: -16, body: '#f7f7f4', stand: 'block'},
 {k: 'desk-os', s: 5, cs: 'os', name: 'Owner’s desk screen', img: 'os-live', w: .624, h: .424, t: .022, r: .008, sw: .6, sh: .4, x: -.57, z: -2.46, ry: 13, y: .09, stand: 'foot'},
 {k: 'laptop', s: 5, cs: 'agents', name: 'Laptop', img: 'desk', w: .326, h: .216, t: .008, r: .007, sw: .31, sh: .2, x: -.13, z: -2.27, ry: -16, tilt: -13, y: .012, stand: 'base'},
 {k: 'pass', s: 6, cs: 'os', name: 'Kitchen display', img: 'pass', w: .94, h: .56, t: .045, r: .012, sw: .9, sh: .52, x: .72, z: -3.8, ry: -12, y: .36, body: '#8d9299', metal: .85, stand: 'legs'},
 {k: 'fire', s: 7, cs: 'station', name: 'Crew wall screen', img: 'st-fire2', w: .9, h: .622, t: .04, r: .02, sw: .86, sh: .5925, x: -.86, z: -5.5, ry: 4, y: .9, stand: 'bracket'},
 {k: 'medic', s: 7, cs: 'station', name: 'Medic’s tablet', img: 'st-medic', w: .42, h: .298, t: .025, r: .012, sw: .392, sh: .27, x: -.17, z: -5.985, ry: 0, y: .7},
 {k: 'transit', s: 7, cs: 'dash', name: 'Train screen', img: 'transit', w: 1.14, h: .66, t: .06, r: .012, sw: 1.1, sh: .62, x: -2.85, z: -8.3, ry: 10, y: .86, stand: 'post'},
 {k: 'board', s: 8, cs: null, name: 'Billboard', img: 'board', w: 10.24, h: 5.24, t: .4, r: .05, sw: 10, sh: 5, x: .9, z: -9.5, ry: -3, y: 4.6, stand: 'mast'}
];
/* only two sizes are facts: the badge and the panel. Everything else is named, not measured. */
const CAP = o => o.k === 'badge' ? `${o.name}, 86 by 55 by 5 mm` : o.name;
const WALL_Z = -6.02;
const objFor = id => OBJS.find(o => o.cs === id);
const stopOf = id => objFor(id).s;

/* ---------- pictures that have to be made ---------- */
const load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const canvas = (w, h) => Object.assign(document.createElement('canvas'), {width: w, height: h});
function rectify(img, quad, W, H) { // perspective-correct a quad of a photo onto a flat canvas
 const src = canvas(img.width, img.height), sc = src.getContext('2d', {willReadFrequently: true}); sc.drawImage(img, 0, 0);
 const S = sc.getImageData(0, 0, img.width, img.height).data, out = canvas(W, H), oc = out.getContext('2d', {willReadFrequently: true}), O = oc.createImageData(W, H), D = O.data;
 const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = quad, dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3;
 const den = dx1 * dy2 - dx2 * dy1, g = (dx3 * dy2 - dx2 * dy3) / den, h = (dx1 * dy3 - dx3 * dy1) / den;
 const a = x1 - x0 + g * x1, b = x3 - x0 + h * x3, d = y1 - y0 + g * y1, e = y3 - y0 + h * y3, iw = img.width;
 for (let j = 0, p = 0; j < H; j++) for (let i = 0; i < W; i++, p += 4) {
  const u = (i + .5) / W, v = (j + .5) / H, k = g * u + h * v + 1, x = (a * u + b * v + x0) / k - .5, y = (d * u + e * v + y0) / k - .5;
  const xi = x | 0, yi = y | 0, fx = x - xi, fy = y - yi, q = (yi * iw + xi) * 4, r = q + iw * 4;
  for (let c = 0; c < 3; c++) D[p + c] = (S[q + c] * (1 - fx) + S[q + 4 + c] * fx) * (1 - fy) + (S[r + c] * (1 - fx) + S[r + 4 + c] * fx) * fy;
  D[p + 3] = 255;
 }
 oc.putImageData(O, 0, 0); return out;
}
async function makePictures() {
 const [chr, pass, train] = await Promise.all(['chrona', 'os-pass', 'lu-train'].map(k => load(IMG[k].src)));
 // Chrona's capture has a foot but no top: give it the top of a phone.
 const ph = canvas(648, 1402), p = ph.getContext('2d');
 p.fillStyle = '#17171a'; p.beginPath(); p.roundRect(0, 0, 648, 1402, 80); p.fill();
 p.save(); p.beginPath(); p.roundRect(15, 15, 618, 1372, 66); p.clip();
 p.fillStyle = '#f7f5f3'; p.fillRect(0, 0, 648, 1402); p.drawImage(chr, -33, 1402 - chr.height * 714 / chr.width, 714, chr.height * 714 / chr.width); p.restore();
 p.fillStyle = '#0c0c0e'; p.beginPath(); p.arc(324, 54, 17, 0, 7); p.fill();
 const kitchen = rectify(pass, [[85, 114], [1346, 273], [1362, 994], [66, 1026]], 1560, 901);
 // The lit train screen is wider than the frame, so its own blue is carried above and below it.
 const lit = rectify(train, [[333, 49.5], [568.5, 49.5], [568.5, 138.5], [333, 138.5]], 1100, 424), tr = canvas(1100, 620), t = tr.getContext('2d');
 const lc = lit.getContext('2d'), blue = y => { const d = lc.getImageData(20, y, 120, 6).data; let r = 0, g = 0, b = 0; for (let i = 0; i < d.length; i += 4) { r += d[i]; g += d[i + 1]; b += d[i + 2]; } const n = d.length / 4; return `rgb(${r / n | 0},${g / n | 0},${b / n | 0})`; };
 const fill = t.createLinearGradient(0, 98, 0, 522); fill.addColorStop(0, blue(30)); fill.addColorStop(1, blue(388)); t.fillStyle = fill; t.fillRect(0, 0, 1100, 620);
 lc.globalCompositeOperation = 'destination-in'; const soft = lc.createLinearGradient(0, 0, 0, 424); soft.addColorStop(0, 'transparent'); soft.addColorStop(.14, '#000'); soft.addColorStop(.86, '#000'); soft.addColorStop(1, 'transparent'); lc.fillStyle = soft; lc.fillRect(0, 0, 1100, 424);
 t.drawImage(lit, 0, 98);
 const bb = canvas(2048, 1024), b = bb.getContext('2d');
 b.fillStyle = '#fffaf0'; b.fillRect(0, 0, 2048, 1024); b.fillStyle = '#0d0d0f'; b.textBaseline = 'alphabetic';
 const line = (text, y, width, weight) => { b.fontStretch = 'ultra-expanded'; b.font = `${weight} 300px Anybody`; const m = b.measureText(text).width, px = 300 * width / m; b.font = `${weight} ${px}px Anybody`; b.fillText(text, 1024 - width / 2, y); };
 line('Denny', 430, 1860, 800); line('Ryanto', 798, 1860, 800);
 b.fillStyle = '#ffd21a'; b.fillRect(0, 868, 2048, 156); b.fillStyle = '#0d0d0f'; line(ABOUT.mail, 980, 1660, 700);
 return {chronaPhone: ph, pass: kitchen, transit: tr, board: bb};
}
let MADE = null; // kept across visits to the route

/* ---------- markup ---------- */
function html() {
 const acts = i => {
  const ids = [...new Set(OBJS.filter(o => o.s === i && o.cs).map(o => o.cs))];
  return ids.length ? `<ul class="acts">${ids.map(id => `<li><button data-open="${id}"><span class="vh">Open </span>${byId(id).name}</button></li>`).join('')}</ul>` : '';
 };
 return `<div class="sz">
 <header class="top"><a class="me" href="#size" data-go="0">${ABOUT.name}</a><nav aria-label="Contact and index"><button data-all>All sizes</button>${contact()}</nav></header>
 <div class="stage">
  <div class="words" aria-hidden="true">${STOPS.map(s => `<p class="word">${[...s.word].map(l => `<span><i>${l}</i></span>`).join('')}</p>`).join('')}</div>
  <canvas class="gl" aria-hidden="true"></canvas>
  <div class="caps">
   <section class="cap intro" data-i="0"><h1><span>Same job,</span> <span>different</span> <span>distance.</span></h1><div class="sub"><p class="lead">Screens I have designed, from a badge to a billboard.</p><p>${ABOUT.name}. ${ABOUT.what}.</p></div></section>
   ${STOPS.slice(1, 8).map((s, i) => `<section class="cap" data-i="${i + 1}"><h2 class="vh">${s.word}</h2><p class="line">${s.line}</p>${acts(i + 1)}</section>`).join('')}
   <section class="cap end" data-i="8"><h2 class="vh">Road</h2><p class="line">${STOPS[8].line}</p>
    <a class="mail" href="${ABOUT.mailto}">${ABOUT.mail}</a>
    <p class="seek">${ABOUT.seek}</p>
    <p class="links"><a href="${ABOUT.linkedin}" target="_blank" rel="noopener">LinkedIn</a><a href="${ABOUT.cv}" target="_blank" rel="noopener">Resume, PDF</a><button data-about>About me</button></p>
   </section>
  </div>
 </div>
 <nav class="ruler" aria-label="Distance"><div class="ticks" aria-hidden="true"></div>${STOPS.slice(1).map((s, i) => `<button data-go="${i + 1}"><span>${s.word}</span></button>`).join('')}<i aria-hidden="true"></i></nav>
 <div class="track" aria-hidden="true"></div>
 <div class="layer" hidden role="dialog" aria-modal="true"></div>
</div>`;
}

/* ---------- case views ---------- */
const src = k => IMG[k] ? IMG[k].src : MADE[k].toDataURL('image/png');
const size = k => IMG[k] ? [IMG[k].w, IMG[k].h] : [MADE[k].width, MADE[k].height];
const ALT = {
 'la-home': 'LinkAja home screen', 'la-before': 'LinkAja home screen before the redesign', 'la-chat': 'LinkAja help chat that hands over to an agent', 'la-icons': 'The set of 53 LinkAja service icons',
 'ko-done': 'Komunal screen confirming a deposit placement', 'lu-road': 'A Lumio billboard over a road', 'lu-train': 'A Lumio screen inside a train', 'lu-market': 'A Lumio screen in a supermarket',
 'os-plan': 'The owner’s weekly checklist', 'os-insight': 'A suggestion beside the records that back it', 'os-live': 'The owner’s screen during dinner service', 'os-pass': 'The kitchen display at the pass', 'os-timing': 'Kitchen display with timing suggestions', 'os-allergy': 'Kitchen display holding an order for an allergy', 'os-dish': 'Guest menu showing a Margherita', 'os-ask': 'Guest menu answering a question about nuts',
 'st-wall': 'The crew wall screen in the galley', 'st-share': 'The captain’s page with a switch for each reading', 'st-fire1': 'Wall screen at the fire alarm', 'st-fire2': 'Wall screen giving the order to stay and mask on', 'st-fire3': 'Wall screen while the fire is fought', 'st-fire4': 'Wall screen at all clear', 'st-medic': 'The medic’s screen with three ways forward', 'st-suit': 'The suit screen showing when to turn back', wrist: 'The wrist display of the suit', badge: 'The crew badge',
 'ink-day': 'The e-ink panel by day', 'ink-night': 'The e-ink panel at night', 'ink-shoe': 'A shelf label under a running shoe', 'ga-recovery': 'Watch app recovery screen', 'ga-training': 'Watch app training screen', 'ga-load': 'Watch app training load screen',
 desk: 'The order desk with one decision to approve', chrona: 'Chrona drafting a birthday brunch invite', 'ap-genki': 'Genki Sushi queue kiosk', 'ap-foodhall': 'Foodhall self-service grocery app', 'ap-mall': 'Summarecon Malls receipt points app', 'ap-mata': 'MATA2 cinema ticket app',
 label: 'The shelf label screen', panel: 'The bedside panel screen', pass: 'The kitchen display screen', transit: 'A Lumio train screen', board: 'Billboard with the name Denny Ryanto and an email address'
};
const im = (k, cls = '', alt = ALT[k] || '') => { const [w, h] = size(k); return `<img class="${cls}" src="${src(k)}" width="${w}" height="${h}" alt="${alt}" decoding="async">`; };
const PHONES = ['la-home', 'la-before', 'ko-done', 'os-dish', 'os-ask'];
const shot = (k, cls = '') => `<div class="shot ${PHONES.includes(k) ? 'phone ' : ''}${cls}">${im(k)}</div>`;
const radius = o => `border-radius:${(o.r / o.w * 100).toFixed(2)}% / ${(o.r / o.h * 100).toFixed(2)}%`;
/* The device itself, drawn flat: its body with the screen set into it. Used wherever sizes are compared. */
const device = (o, cls = '') => `<span class="dev ${cls}" style="aspect-ratio:${o.w}/${o.h};${radius(o)};background:${o.body || '#141416'}"><img src="${src(o.img)}" alt="" style="width:${((o.sw || o.w) / o.w * 100).toFixed(2)}%;height:${((o.sh || o.h) / o.h * 100).toFixed(2)}%;${o.sw ? '' : radius(o)}"></span>`;
const detail = (k, fx, fy, say) => `<figure class="detail"><div class="loupe" style="background-image:url(${src(k)});background-position:${k === 'st-medic' ? 'max(-1048px, 100%)' : fx + '%'} ${fy}%" role="img" aria-label="Detail of ${ALT[k]}"></div><figcaption>${say}</figcaption></figure>`;
const DETAIL = {'os-live': [2, 17], desk: [86, 45], 'ink-shoe': [50, 62]};
/* after: the block it follows. c: crop in source pixels (t: the tighter crop for phones). bg: the screen's own ground, where the crop is a part of a phone screen.
   mm: estimated width of the whole screen (a size is only printed for the 7.5 inch panel). */
const MOMENT = {
 linkaja: {after: 2, k: 'la-home', c: [46, 238, 560, 166], bg: '#d8202f', mm: 71},
 komunal: {after: 1, k: 'ko-done', c: [56, 348, 536, 226], bg: '#ffffff', mm: 71},
 os: {after: 2, k: 'os-allergy', c: [0, 130, 900, 563], t: [30, 300, 470, 300], small: 'min(560px, 76vw)'},
 station: {after: 2, k: 'st-medic', c: [600, 20, 900, 563], t: [862, 90, 626, 470], small: 'min(680px, 76vw)'},
 home: {after: 0, k: 'panel', c: [0, 0, 900, 563], t: [0, 50, 470, 350], mm: 163},
 agents: {after: 1, k: 'chrona', c: [62, 992, 500, 120], bg: '#262629', whole: 'chronaPhone', mm: 71},
 early: {after: 0, k: 'ap-genki', c: [46, 0, 832, 518], small: 'min(320px, 70vw)', say: 'The same picture, small'}
};
function moment(m) {
 const [w, h] = size(m.k), whole = m.whole || m.k, phone = PHONES.includes(whole) || whole === 'chronaPhone';
 return `<section class="moment ${m.bg ? 'flat' : ''}" style="${m.bg ? `background:${m.bg}` : ''}"><div class="zoom" data-c="${m.c}" data-t="${m.t || m.c}">${im(m.k, '', `Detail: ${ALT[m.k]}`)}</div></section>
  <section class="actual"><figure style="width:${m.mm ? `min(${m.mm}mm, 100%)` : m.small}" data-mm="${m.mm || ''}"><div class="shot ${phone ? 'phone' : ''}">${im(whole, '', ALT[m.k])}</div><figcaption>${m.say || (m.mm ? 'About real size on most screens' : 'The whole screen')}</figcaption></figure></section>`;
}
const figure = (b, inner) => `<figure class="pics">${inner}${b.cap ? `<figcaption>${b.cap}${b.note ? `<span class="note">${b.note}</span>` : ''}</figcaption>` : ''}</figure>`;
const copy = b => `<div class="copy"><h2>${b.h}</h2><p>${b.p}</p></div>`;

const STEP = ['At the fire alarm', 'The order to stay and mask on', 'While the fire is fought', 'All clear'];
function block(c, b) {
 const imgs = c.id === 'dash' ? b.img.filter(k => k !== 'lu-road') : b.img, n = imgs.length, cap = figure.bind(null, b), k = imgs[0];
 if (!n) {
  if (c.id === 'linkaja') return `<section class="blk say">${copy(b)}</section>
   <figure class="waffle full"><div role="img" aria-label="A hundred squares. 72 are filled and 28 are empty.">${Array.from({length: 100}, (_, i) => `<i class="${i < 72 ? 'on' : ''}"></i>`).join('')}</div><figcaption><b>72</b><span>end in the app.<br>28 go to people.</span></figcaption></figure>
   <figure class="areas full"><p>Cost of customer service, as areas</p><div><span class="a100"><i></i><b>100</b><small>An index of 100 before</small></span><span class="a20"><i></i><b>about 20</b><small>Twelve months later</small></span></div></figure>`;
  return `<section class="blk say">${copy(b)}</section>`;
 }
 if (n === 1 && (k === 'ko-done' || k === 'la-chat')) return `<section class="blk tall">${cap(shot(k))}${copy(b)}</section>`;
 if (n === 1 && k === 'chrona') return `<section class="blk tall">${cap(`<div class="shot phone">${im('chronaPhone', '', ALT.chrona)}</div>`)}${copy(b)}</section>`;
 if (n === 1 && k === 'st-medic') return `<section class="blk say">${copy(b)}${b.cap ? `<p class="aside">${b.cap}</p>` : ''}</section>`;
 if (n === 1) {
  const d = DETAIL[k];
  if (k === 'la-icons') return `<section class="blk icons">${cap(shot(k))}${copy(b)}</section>`;
  return `<section class="blk wide">${cap(shot(k))}${copy(b)}${d ? detail(k, d[0], d[1], 'The same picture at full size') : ''}</section>`;
 }
 if (n === 2) {
  const phones = imgs.every(x => PHONES.includes(x));
  return `<section class="blk two ${phones ? 'phones' : ''} ${c.id}-${k}">${copy(b)}${cap(imgs.map(x => shot(x)).join(''))}</section>`;
 }
 if (k.startsWith('ga-')) return `<section class="blk triple">${copy(b)}${cap(imgs.map(x => shot(x)).join(''))}</section>`;
 if (n === 3) return `<section class="blk three">${cap(imgs.map(x => shot(x)).join(''))}${copy(b)}</section>`;
 if (k.startsWith('st-')) return `<section class="blk say">${copy(b)}${b.cap ? `<p class="aside">${b.cap}</p>` : ''}</section>
  <div class="seq">${imgs.map((x, i) => `<figure>${im(x)}<figcaption>${STEP[i]}</figcaption></figure>`).join('')}</div>`;
 return `<section class="blk four">${copy(b)}${cap(imgs.map(x => shot(x)).join(''))}</section>`;
}

function caseHTML(c, o) {
 const next = CASES[(CASES.indexOf(c) + 1) % CASES.length], no = objFor(next.id), stop = STOPS[o.s];
 const port = o.h > o.w, big = Math.max(o.w, no.w), m = MOMENT[c.id];
 const ratio = (no.sw || no.w) / (o.sw || o.w), times = r => r < 1.6 ? 'a little wider' : r < 2.5 ? 'about twice as wide' : `about ${r < 8 ? Math.round(r) : Math.round(r / 5) * 5} times as wide`;
 const rel = ratio > 1.15 ? `It is ${times(ratio)}.` : ratio < .87 ? `This one is ${times(1 / ratio)}.` : 'The two are about as wide as each other.';
 const facts = [['Product', c.kind], ['When', c.when], ['Role', c.role], ['Reach', c.reach]], road = c.id === 'dash';
 const real = o.w <= .09 && !MOMENT[c.id]?.mm ? `<figure class="real headreal"><div style="width:${o.w * 1000}mm">${device(o)}</div><figcaption>About real size on most screens</figcaption></figure>` : '';
 const hero = road ? `<figure class="hero hero-road"><span class="dev herodev">${im('lu-road')}</span><figcaption>A Lumio billboard over a road</figcaption></figure>`
  : `<figure class="hero hero-${o.k}" style="--bar:${o.w / o.h}">${device(o, 'herodev')}<figcaption>${CAP(o)}</figcaption></figure>`;
 const title = `<div class="title"><p class="name">${c.name}</p><h1 id="ct" tabindex="-1">${c.title}</h1></div>`;
 const body = c.blocks.map((b, n) => block(c, b) + (m && m.after === n ? moment(m) : '')).join('');
 return `<div class="case ${road ? 'road' : port ? 'port' : 'land'}" data-id="${c.id}" style="--wd:${stop.wd};--bg:${stop.bg}">
  <div class="cbar"><button data-close>Back to the floor</button><nav aria-label="Contact">${contact()}</nav></div>
  <article>
   <div class="head">
    ${road ? hero + title : title + hero}
    <div class="intro2"><p class="lead">${c.line}</p><dl>${facts.map(f => `<div><dt>${f[0]}</dt><dd>${f[1]}</dd></div>`).join('')}</dl>${real}</div>
   </div>
   ${road ? `<section class="actual"><figure style="width:min(340px, 80vw)"><div class="shot">${im('lu-road')}</div><figcaption>The same picture, small</figcaption></figure></section>` : ''}
   ${body}
   <section class="next" aria-label="Next case" style="--nbg:${STOPS[no.s].bg}">
    <h2>${next.title}</h2>
    <div class="pair" data-a="${o.w},${o.h}" data-b="${no.w},${no.h}">
     <figure>${device(o)}<figcaption>${c.name}<span>${CAP(o)}</span></figcaption></figure>
     <figure>${device(no, 'nextdev')}<figcaption>${next.name}<span>${CAP(no)}</span></figcaption></figure>
    </div>
    <div class="go"><p>${rel}</p><button class="btn" data-next="${next.id}">Next: ${next.name}</button><button data-close>Back to the floor</button></div>
   </section>
  </article></div>`;
}

/* sizes that depend on the window: the detail crops, the two objects on "next", the captions of screens that had to be shrunk */
function fit(layer) {
 const vw = layer.clientWidth, vh = layer.clientHeight, small = vw < 700;
 for (const z of layer.querySelectorAll('.zoom')) {
  const [cx, cy, cw, ch] = z.dataset[small ? 't' : 'c'].split(',').map(Number), img = z.firstElementChild, flat = z.parentElement.classList.contains('flat');
  const s = Math.min(1.6, vw / cw), w = flat ? cw * s : vw, h = ch * s;
  z.style.width = w + 'px'; z.style.height = h + 'px';
  img.style.width = img.getAttribute('width') * s + 'px'; img.style.transform = `translate(${-(cx * s) + (w - cw * s) / 2}px, ${-(cy * s) + (h - ch * s) / 2}px)`;
 }
 for (const f of layer.querySelectorAll('.actual figure[data-mm]')) if (f.dataset.mm) f.querySelector('figcaption').textContent = f.clientWidth < f.dataset.mm * 3.7795 - 2 ? 'The whole screen' : 'About real size on most screens';
 const pair = layer.querySelector('.pair');
 if (pair) {
  const [aw, ah] = pair.dataset.a.split(',').map(Number), [bw, bh] = pair.dataset.b.split(',').map(Number), pad = small ? 32 : 2 * Math.max(24, vw * .028);
  const next = pair.parentElement, other = next.querySelector('h2').offsetHeight + next.querySelector('.go').offsetHeight + (small ? 150 : 210);
  const room = Math.max(vh * .4, vh - other), W = vw - pad, stack = small;
  pair.classList.toggle('stack', stack);
  const k = stack ? Math.min(W / Math.max(aw, bw), Math.max(vh * .62, room) / (ah + bh)) : Math.min((W - 40) / (aw + bw), room / Math.max(ah, bh));
  [...pair.children].forEach((f, i) => f.firstElementChild.style.width = Math.max(6, (i ? bw : aw) * k) + 'px');
 }
}

function allHTML() {
 const list = OBJS.filter(o => o.cs), row = list.filter(o => o.k !== 'board').sort((a, b) => a.w - b.w);
 return `<div class="all"><div class="cbar"><button data-close>Back to the floor</button><nav aria-label="Contact">${contact()}</nav></div>
  <h1 id="ct" tabindex="-1">All sizes</h1><p class="lead">The objects on the floor, drawn to one scale.</p>
  <div class="lineup" aria-hidden="true">
   <figure class="bb" style="--m:${OBJS.at(-1).w}">${device(OBJS.at(-1))}<figcaption>Billboard</figcaption></figure>
   <div class="row">${row.map(o => `<span style="--m:${o.w}" title="${o.name}">${device(o)}</span>`).join('')}</div>
  </div>
  <table><caption class="vh">Objects, their sizes and the cases they open</caption><thead><tr><th scope="col">Object</th><th scope="col">Case</th></tr></thead>
   <tbody>${[...list].sort((a, b) => a.w - b.w).map(o => `<tr><th scope="row"><span class="th">${device(o)}</span>${CAP(o)}</th><td><button data-pick="${o.cs}" data-obj="${o.k}"><span class="vh">Open </span>${byId(o.cs).name}</button></td></tr>`).join('')}</tbody></table>
  <section class="about" id="about"><h2 tabindex="-1">${ABOUT.name}</h2><p class="lead">${ABOUT.what}. ${ABOUT.years}.</p><p>${ABOUT.seek}</p><p>${ABOUT.aside}</p>
   <dl><div><dt>Study</dt><dd>${ABOUT.study}</dd></div><div><dt>Award</dt><dd>${ABOUT.award}</dd></div><div><dt>Certificates</dt><dd>${ABOUT.certs}</dd></div></dl></section>
 </div>`;
}

/* ---------- the set ---------- */
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), RAD = Math.PI / 180;
function rrect(w, h, r) {
 const s = new THREE.Shape(), x = w / 2, y = h / 2;
 s.moveTo(-x + r, -y); s.lineTo(x - r, -y); s.absarc(x - r, -y + r, r, -Math.PI / 2, 0); s.lineTo(x, y - r); s.absarc(x - r, y - r, r, 0, Math.PI / 2);
 s.lineTo(-x + r, y); s.absarc(-x + r, y - r, r, Math.PI / 2, Math.PI); s.lineTo(-x, -y + r); s.absarc(-x + r, -y + r, r, Math.PI, Math.PI * 1.5);
 return s;
}
function slab(w, h, t, r) { // rounded slab with a fine bevel, front face at z = 0
 const b = Math.min(t * .16, r * .4), g = new THREE.ExtrudeGeometry(rrect(w - 2 * b, h - 2 * b, Math.max(r - b, .0002)), {depth: t - 2 * b, bevelThickness: b, bevelSize: b, bevelSegments: 3, curveSegments: 10});
 g.translate(0, 0, -t + b); return g;
}
function face(w, h, r) {
 const g = new THREE.ShapeGeometry(rrect(w, h, r), 10), p = g.attributes.position, uv = g.attributes.uv;
 for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) / w + .5, p.getY(i) / h + .5);
 return g;
}

function makeSet(cv, phone) {
 const renderer = new THREE.WebGLRenderer({canvas: cv, antialias: true, alpha: true, powerPreference: 'high-performance'});
 renderer.setClearColor(0x000000, 0); renderer.clippingPlanes = [new THREE.Plane(V(0, 1, 0), .0006)]; // nothing shows below the floor, so objects can leave and arrive through it
 renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
 const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(27, 1, .01, 100);
 const pm = new THREE.PMREMGenerator(renderer), room = new RoomEnvironment(), env = pm.fromScene(room, .04);
 scene.environment = env.texture; scene.environmentIntensity = .72; pm.dispose(); room.dispose?.();
 const sun = new THREE.DirectionalLight(0xfff6ea, 1.5); sun.castShadow = true; sun.shadow.mapSize.setScalar(phone ? 1024 : 2048); sun.shadow.radius = 4; scene.add(sun, sun.target);
 const rim = new THREE.DirectionalLight(0xffffff, 1.1); rim.target = sun.target; scene.add(rim);
 const spot = new THREE.PointLight(0xffdfae, 0, 16, 1.4); scene.add(spot);
 const black = [], glow = []; // black bodies that keep a rim of reflection; night-only light on the ground
 const floorMat = new THREE.ShadowMaterial({opacity: .32, depthWrite: false}), floor = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), floorMat);
 floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; floor.renderOrder = -2; scene.add(floor);

 const blobC = canvas(256, 256), bx = blobC.getContext('2d'), gr = bx.createRadialGradient(128, 128, 0, 128, 128, 128);
 gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.35, 'rgba(255,255,255,.62)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); bx.fillStyle = gr; bx.fillRect(0, 0, 256, 256);
 const blobTex = new THREE.CanvasTexture(blobC), tint = []; // materials that take the ground colour
 const shade = new THREE.Color(), ground = new THREE.Color();
 const groups = [], hits = [], textures = [blobTex];
 const aniso = renderer.capabilities.getMaxAnisotropy();

 for (const o of OBJS) {
  const g = new THREE.Group(), body = new THREE.Group();
  g.position.set(o.x, 0, o.z); g.rotation.y = o.ry * RAD; g.userData = {o, lift: 0, top: (o.y || 0) + o.h * 1.15};
  const std = (color, p = {}) => { const m = new THREE.MeshStandardMaterial({color, roughness: .42, metalness: .1, ...p}); return m; };
  const soil = (mul = 1) => { const m = std('#ffffff', {roughness: .9, metalness: 0}); tint.push([m, mul]); return m; };
  const mesh = (geo, mat, parent = g, cast = true) => { const m = new THREE.Mesh(geo, mat); m.castShadow = cast; m.receiveShadow = false; parent.add(m); return m; };
  const blob = (w, d, x = 0, z = 0, op = .5) => {
   const m = new THREE.MeshBasicMaterial({map: blobTex, transparent: true, opacity: op, depthWrite: false}); tint.push([m, 'shade']);
   const q = mesh(new THREE.PlaneGeometry(w, d), m, g, false); q.rotation.x = -Math.PI / 2; q.position.set(x, 0, z); q.renderOrder = -1;
  };
  const tilt = (o.tilt || 0) * RAD, y = o.y || 0, cos = Math.cos(tilt);
  body.position.set(0, y + o.h / 2 * cos, 0); body.rotation.x = tilt; g.add(body);
  const shell = mesh(slab(o.w, o.h, o.t, o.r), std(o.body || '#141416', {roughness: o.k === 'panel' ? .62 : .26, metalness: o.metal || (o.body ? .02 : .62)}), body);
  if (!o.body) { shell.material.envMap = env.texture; black.push(shell.material); }
  const sm = new THREE.MeshBasicMaterial({color: 0x16161a, toneMapped: false});
  const sw = o.sw || o.w - o.t * .1, sh = o.sh || o.h - o.t * .1;
  const screen = mesh(face(sw, sh, o.sw ? Math.min(o.r * .4, sw * .012) : o.r - o.t * .05), sm, body, false); screen.position.z = o.t * .012 + .00012;
  const gloss = new THREE.MeshStandardMaterial({color: 0, roughness: .16, metalness: 0, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, opacity: .2});
  if (o.k !== 'panel' && o.k !== 'label' && o.k !== 'board' && o.k !== 'print') { const gl = mesh(screen.geometry, gloss, body, false); gl.position.z = screen.position.z * 1.6; }
  shell.userData.g = screen.userData.g = g;

  if (o.stand === 'block') { const bh = o.h * .42, m = mesh(new RoundedBoxGeometry(o.w * .36, bh, o.h * .34, 2, o.h * .03), soil(.94)); m.position.set(0, bh / 2, -o.t - o.h * .22); }
  if (o.stand === 'arm') {
   const r = .031, cy = r + .003, cz = -o.t - r + .002, c = mesh(new THREE.CylinderGeometry(r, r, o.w * 1.16, 48), soil(.96)); c.rotation.z = Math.PI / 2; c.position.set(0, cy + .022, cz);
   const ring = new THREE.Shape(); ring.absarc(0, 0, r + .0045, 0, Math.PI * 2); const hole = new THREE.Path(); hole.absarc(0, 0, r + .001, 0, Math.PI * 2, true); ring.holes.push(hole);
   const geo = new THREE.ExtrudeGeometry(ring, {depth: .022, bevelEnabled: false, curveSegments: 48}); geo.translate(0, 0, -.011);
   for (const s of [-1, 1]) { const m = mesh(geo, std('#26272b', {roughness: .75})); m.rotation.y = Math.PI / 2; m.position.set(s * o.w * .3, cy + .022, cz); }
   for (const s of [-1, 1]) { const m = mesh(new THREE.BoxGeometry(.008, cy + .01, .03), soil(.92)); m.position.set(s * o.w * .5, (cy + .01) / 2, cz); }
  }
  if (o.stand === 'post') {
   const top = y + o.h * .4, r = o.w * .014 + .0012, p = mesh(new THREE.CylinderGeometry(r, r, top, 20), std('#b9bcc2', {metalness: .8, roughness: .35})); p.position.set(0, top / 2, -o.t - r);
   const f = mesh(new THREE.CylinderGeometry(o.w * .13, o.w * .14, o.w * .012, 40), soil(.9)); f.position.set(0, o.w * .006, -o.t - r);
  }
  if (o.stand === 'foot') {
   const metal = std('#c3c5ca', {metalness: .85, roughness: .32});
   const s = mesh(new RoundedBoxGeometry(.06, y + o.h * .45, .012, 2, .004), metal); s.position.set(0, (y + o.h * .45) / 2, -o.t - .008);
   const f = mesh(new RoundedBoxGeometry(.24, .01, .18, 2, .004), metal); f.position.set(0, .005, -o.t);
  }
  if (o.stand === 'base') { const f = mesh(new RoundedBoxGeometry(o.w, .013, .215, 3, .004), std('#c3c5ca', {metalness: .8, roughness: .34})); f.position.set(0, .0065, .104); const pad = mesh(new THREE.PlaneGeometry(o.w * .88, .1), std('#2a2b30', {roughness: .6}), g, false); pad.rotation.x = -Math.PI / 2; pad.position.set(0, .01315, .075); }
  if (o.stand === 'legs') for (const s of [-1, 1]) {
   const m = mesh(new THREE.CylinderGeometry(.014, .014, y + .1, 20), std('#8d9299', {metalness: .9, roughness: .35})); m.position.set(s * o.w * .36, (y + .1) / 2, -o.t - .016);
   const f = mesh(new RoundedBoxGeometry(.06, .018, .32, 2, .006), soil(.82)); f.position.set(s * o.w * .36, .009, -o.t);
  }
  if (o.stand === 'bracket') {
   const len = o.z - WALL_Z - o.t, m = mesh(new THREE.CylinderGeometry(.035, .035, len, 24), std('#2b2d31', {metalness: .7, roughness: .4})); m.rotation.x = Math.PI / 2; m.position.set(0, y + o.h * .5, -o.t - len / 2);
  }
  if (o.stand === 'mast') {
   const steel = std('#3b4470', {metalness: .6, roughness: .45});
   const m = mesh(new THREE.CylinderGeometry(.3, .36, y + .5, 32), steel); m.position.set(0, (y + .5) / 2, -o.t - .3);
   const cat = mesh(new THREE.BoxGeometry(o.w * .94, .12, .7), steel); cat.position.set(0, y - .18, -.15);
   const halo = new THREE.MeshBasicMaterial({map: blobTex, color: '#ffe9b0', transparent: true, opacity: .34, depthWrite: false, blending: THREE.AdditiveBlending}); 
   const h = mesh(new THREE.PlaneGeometry(o.w * 2.1, o.h * 2.5), halo, body, false); h.position.z = -o.t - .2; h.renderOrder = -1; glow.push(halo);
   const pool = halo.clone(); pool.opacity = .5;
   const f = mesh(new THREE.PlaneGeometry(13, 9), pool, g, false); f.rotation.x = -Math.PI / 2; f.position.set(0, .002, 2.6); glow.push(pool);
  }
  if (o.stand !== 'bracket' && o.k !== 'medic') {
   const wide = o.stand === 'post' ? o.w * .55 : o.stand === 'mast' ? 3 : o.w * 1.25, deep = o.stand === 'mast' ? 2.4 : Math.max(o.t * 6, o.w * .42);
   if (o.stand === 'legs') blob(o.w * 1.1, .5, 0, -o.t, .46); else blob(wide, deep, 0, o.stand === 'mast' ? -.5 : -o.t / 2, .66);
   if (!o.stand) blob(o.w * 1.02, o.t * 2.6, 0, -o.t / 2, .92);
   if (o.stand === 'block') blob(o.w * .5, o.h * .5, 0, -o.t - o.h * .2, .8);
  }
  g.userData.stands = g.children.filter(m => m !== body);
  groups.push(g); scene.add(g); hits.push(shell, screen);
  g.userData.screen = screen; g.userData.sm = sm; g.userData.body = body; g.userData.sw = sw; g.userData.sh = sh;
 }

 const wallMat = new THREE.MeshStandardMaterial({color: '#ffffff', roughness: .94, metalness: 0}); tint.push([wallMat, .5]);
 const wall = new THREE.Mesh(new THREE.BoxGeometry(7, 6, .08), wallMat); wall.receiveShadow = true; wall.visible = false; wall.position.z = WALL_Z - .04; scene.add(wall);

 const lit = new THREE.MeshBasicMaterial({map: blobTex, color: '#ffd9a0', transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending});
 const apron = new THREE.Mesh(new THREE.PlaneGeometry(10, 3.4), lit); apron.rotation.x = -Math.PI / 2; apron.position.y = .004; scene.add(apron);
 const shelf = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshBasicMaterial({color: 0xf6e7c6, toneMapped: false})); shelf.visible = false; scene.add(shelf);

 const pictures = async () => {
  MADE ||= await makePictures();
  await Promise.all(groups.map(async g => {
   const o = g.userData.o, t = IMG[o.img] ? new THREE.Texture(await load(IMG[o.img].src)) : new THREE.CanvasTexture(MADE[o.img]);
   t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso; t.needsUpdate = true; textures.push(t);
   if (o.k === 'laptop') { // letterbox the wide desk capture on black
    const c = canvas(1800, 1161), x = c.getContext('2d'); x.fillStyle = '#000'; x.fillRect(0, 0, 1800, 1161); x.drawImage(t.image, 0, (1161 - 880) / 2); t.image = c;
   }
   g.userData.sm.map = t; g.userData.sm.color.set(0xffffff); g.userData.sm.needsUpdate = true;
  }));
 };

 const paint = (bg, night) => {
  ground.set(bg); const hsl = {}; ground.getHSL(hsl, THREE.SRGBColorSpace);
  shade.setHSL(hsl.h, Math.min(1, hsl.s * 1.05 + .08), hsl.l * .34, THREE.SRGBColorSpace);
  floorMat.color.copy(shade);
  for (const [m, mul] of tint) if (mul === 'shade') m.color.copy(shade); else m.color.copy(ground).multiplyScalar(mul);
  scene.environmentIntensity = mix(.72, .42, night); if (night > .5) sun.color.set(0x9fb4ff);
  for (const m of black) m.envMapIntensity = mix(1.7, .9, night);
  glow.forEach((m, n) => { m.opacity = (n ? .5 : .34) * night; m.visible = night > .01; });
 };
 const dispose = () => {
  scene.traverse(n => { n.geometry?.dispose(); [].concat(n.material || []).forEach(m => m.dispose()); });
  textures.forEach(t => t.dispose()); env.dispose(); sun.shadow.map?.dispose(); renderer.dispose(); renderer.forceContextLoss();
 };
 return {renderer, scene, camera, sun, rim, spot, floorMat, wall, apron, shelf, groups, hits, paint, pictures, dispose};
}

/* ---------- the walk ---------- */
function start(root) {
 const $ = s => root.querySelector(s), $$ = s => [...root.querySelectorAll(s)];
 const el = $('.sz'), stage = $('.stage'), cv = $('.gl'), track = $('.track'), layer = $('.layer'), words = $$('.word'), caps = $$('.cap'), ruler = $('.ruler'), header = $('.top');
 const phoneMQ = () => innerWidth < 700, tall = () => innerWidth < innerHeight * .9;
 let W = innerWidth, H = innerHeight, dead = false, dirty = true, idle = false;
 let set = null;
 try { set = makeSet(cv, phoneMQ()); } catch (e) { console.warn('WebGL is not available', e); el.classList.add('nogl'); }
 CustomEase.create('szWalk', 'M0,0 C0.6,0 0.18,1 1,1'); CustomEase.create('szFly', 'M0,0 C0.7,0 0.14,1 1,1');
 const walk = gsap.parseEase('szWalk');
 const st = {u: 0, intro: REDUCE ? 1 : 0, fly: 0, px: 0, py: 0, tx: 0, ty: 0, hover: null};
 const LAST = STOPS.length - 1, HOLD = .42, END = LAST + .3;
 const toS = u => { const i = Math.min(LAST, Math.floor(u)), f = u - i; return i >= LAST ? LAST : i + (f < HOLD ? 0 : walk((f - HOLD) / (1 - HOLD))); };
 const inkOf = i => i === LAST ? '#ffffff' : '#0d0d0f';

 /* framing: where on screen each stop's group should sit, as fractions of the window */
 let poses = [], wordW = [], head = {};
 const rectFor = i => {
  if (W < 700) {
   const top = i === 0 ? clamp((head.intro + 8) / H, .3, .5) : clamp((head.bar + 4) / H, .1, .24);
   const bottom = i === 0 ? 1 - (head.sub + 175) / H : i === LAST ? 1 - (head.end + 130) / H : 1 - (head.cap[i] + head.word + 130) / H;
   return [.05, top, .95, Math.max(top + .16, bottom)];
  }
  if (tall()) { if (i !== 0) return i === LAST ? [.08, .2, .92, .66] : i === 3 ? [.08, .27, .86, .66] : [.08, .32, .86, .7]; const top = (head.intro + 16) / H; return [.3, top, .9, Math.max(top + .14, 1 - (head.sub + 104) / H)]; }
  if (i === 0) return [.56, .2, .9, Math.min(.82, 1 - (head.sub + 178) / H)];
  if (i === LAST) return [.4, .25, .93, .84];
  if (i === 3) return [.42, .31, .88, .82];
  if (i === 1) return [.47, .42, .84, .84];
  if (i === 7) return [.46, .3, .9, .82];
  return [.42, .34, .88, .88];
 };
 function measure() {
  W = document.documentElement.clientWidth; H = innerHeight;
  const small = W < 700;
  head = {bar: header.offsetHeight, intro: caps[0].querySelector('h1').offsetTop + caps[0].querySelector('h1').offsetHeight, sub: caps[0].querySelector('.sub').offsetHeight, end: caps[LAST].offsetHeight, cap: caps.map(c => c.offsetHeight)};
  // giant words: size each to the measure at its own width
  wordW = words.map((w, i) => { if (!STOPS[i].word) return 0; w.style.fontSize = '100px'; w.style.fontStretch = STOPS[i].wd + '%'; return w.getBoundingClientRect().width || 100; });
  head.word = small ? Math.min(H * .13, 104) : 0;
  const tan = Math.tan(13.5 * RAD), aspect = W / H;
  poses = STOPS.map((s, i) => {
   const r = rectFor(i), rw = r[2] - r[0], rh = r[3] - r[1];
   const box = (W < 700 && s.boxP) || s.box;
   let d = Math.max(box[1] / (rh * 2 * tan), box[0] / (rw * 2 * tan * aspect));
   return {d, c: V(...s.c), az: s.az, el: s.el, fx: (r[0] + r[2]) / 2, fy: (r[1] + r[3]) / 2, box: Math.max(...s.box)};
  });
  // on a phone the wall ends above the word, and the train screen hangs on it under the station screen
  if (set) {
   const p = poses[7], word = 1 - (head.cap[7] + head.word / .84 + 134) / H;
   wallBase = small ? Math.max(0, p.c.y - (word - p.fy) * p.d * 2 * tan) : 0;
   const hang = (k, y, z, ry, wx) => {
    const n = OBJS.findIndex(o => o.k === k), o = OBJS[n], g = set.groups[n];
    o.y = y; o.z = z; o.ry = ry; BASE[n] = wx; g.userData.body.position.y = y + o.h / 2; g.userData.top = y + o.h * 1.15; g.position.z = z; g.rotation.y = ry * RAD; g.userData.stands.forEach(m => m.visible = !small && !(tall() && k === 'transit'));
   };
   const rel = (sx, z, y) => worldX(p, sx, z, y) - p.c.x + BASEC[7];
   if (small) {
    p.d = Math.max(p.d, 1.36 / (Math.max(.2, word - head.bar / H - .015) * 2 * tan));
    wallBase = Math.max(0, p.c.y - (word - p.fy) * p.d * 2 * tan);
    hang('transit', wallBase + .02, -5.95, 0, rel(.45, -5.95, wallBase + .4));
    hang('fire', wallBase + .71, -5.5, 4, rel(.5, -5.5, wallBase + 1));
    hang('medic', wallBase + .5, -5.985, 0, rel(.99, -5.985, wallBase + .6));
   } else if (tall()) { hang('transit', .14, -5.95, 0, rel(.55, -5.95, .5)); hang('fire', .9, -5.5, 4, rel(.66, -5.5, 1.2)); hang('medic', .45, -5.985, 0, rel(.84, -5.985, .6)); }
   else { hang('transit', .86, -8.3, 10, -2.85); hang('fire', .9, -5.5, 4, -.86); hang('medic', .7, -5.985, 0, -.17); }
  }
  arrange(tan);
  // the wall starts just right of centre and runs out of the window
  if (set) set.wall.position.set(worldX(poses[7], small ? .13 : .495, WALL_Z, poses[7].c.y) + 3.5, wallBase + 3, WALL_Z - .04);
  capBox = caps.map((c, i) => { const r = [...c.querySelectorAll('.line, .acts, .mail, .seek, .links, .sub')].map(e => [e.offsetLeft, e.offsetTop, e.offsetWidth, e.offsetHeight]); if (!r.length) return null; const x = c.offsetLeft, y = c.offsetTop; return {left: x + Math.min(...r.map(v => v[0])), top: y + Math.min(...r.map(v => v[1])), right: x + Math.max(...r.map(v => v[0] + v[2])), bottom: y + Math.max(...r.map(v => v[1] + v[3]))}; });
  set?.renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.5 : 2) * quality); set?.renderer.setSize(W, H, false);
  layoutRuler(); dirty = true;
 }
 let quality = 1;

 function layoutRuler() {
  const small = W < 700, btns = $$('.ruler button'), ds = poses.slice(1).map(p => Math.log(p.d)), lo = ds[0], hi = ds.at(-1);
  if (small) { btns.forEach(b => b.removeAttribute('style')); $('.ticks').innerHTML = ''; return; }
  const len = ruler.clientHeight, gap = Math.min(44, len / 8);
  let y = ds.map(v => (v - lo) / (hi - lo) * len);
  for (let i = 1; i < y.length; i++) y[i] = Math.max(y[i], y[i - 1] + gap);
  if (y.at(-1) > len) { y[y.length - 1] = len; for (let i = y.length - 2; i >= 0; i--) y[i] = Math.min(y[i], y[i + 1] - gap); }
  btns.forEach((b, i) => b.style.top = y[i] + 'px'); rulerY = y;
  // minor ticks sit at every tenth of a metre, then every metre, then every ten, on the same log scale
  const at = d => { const v = Math.log(d); let i = 0; while (i < ds.length - 2 && v > ds[i + 1]) i++; return mix(y[i], y[i + 1], (v - ds[i]) / (ds[i + 1] - ds[i])); };
  const marks = []; for (let dec = .1; dec <= 10; dec *= 10) for (let n = 1; n < 10; n++) { const v = n * dec; if (v > Math.exp(lo) && v < Math.exp(hi)) marks.push(`<b style="top:${at(v).toFixed(1)}px" class="${n === 1 ? 'dec' : ''}"></b>`); }
  $('.ticks').innerHTML = marks.join('');
 }
 let rulerY = [];
 /* The next, bigger group is placed from the current camera: its left edge sits just inside the right edge of the window. */
 const BASE = OBJS.map(o => o.x), BASEC = STOPS.map(s => s.c[0]);
 function arrange(tan) {
  let shift = 0;
  const move = (s, dx) => { OBJS.forEach((o, n) => { if (o.s !== s) return; o.x = BASE[n] + dx; set?.groups[n].position.setX(o.x); }); STOPS.forEach((st, i) => { if (Math.max(i, 1) === s) { st.c[0] = BASEC[i] + dx; poses[i].c.x = st.c[0]; } }); };
  move(1, 0);
  for (let k = 1; k < LAST; k++) {
   const p = poses[k], az = p.az * RAD, e = p.el * RAD, fwd = V(-Math.sin(az) * Math.cos(e), -Math.sin(e), -Math.cos(az) * Math.cos(e)), right = V(Math.cos(az), 0, -Math.sin(az));
   const pos = p.c.clone().addScaledVector(fwd, -p.d), edge = W < 700 ? .9 : tall() ? .945 : k === 4 ? .9 : .915, m = (edge - p.fx) * 2 * tan * (W / H);
   let dx = -Infinity;
   OBJS.forEach((o, n) => {
    if (o.s !== k + 1) return;
    const rel = V(BASE[n] - (o.stand === 'mast' ? .35 : o.w / 2), (o.y || 0) + o.h / 2, o.z).sub(pos);
    if (o.stand === 'mast') rel.y = p.c.y - pos.y;
    dx = Math.max(dx, (m * rel.dot(fwd) - rel.dot(right)) / (right.x - m * fwd.x));
   });
   move(k + 1, dx);
  }
 }

 function worldX(p, sx, z, y) {
  const tan = Math.tan(13.5 * RAD), az = p.az * RAD, e = p.el * RAD, fwd = V(-Math.sin(az) * Math.cos(e), -Math.sin(e), -Math.cos(az) * Math.cos(e)), right = V(Math.cos(az), 0, -Math.sin(az));
  const pos = p.c.clone().addScaledVector(fwd, -p.d), m = (sx - p.fx) * 2 * tan * (W / H), rel = V(0, y, z).sub(pos); rel.x = -pos.x;
  return (m * rel.dot(fwd) - rel.dot(right)) / (right.x - m * fwd.x);
 }

 /* camera pose for a continuous stop value s */
 const P = {d: 1, c: V(), az: 0, el: 0, fx: .5, fy: .5, box: 1};
 function poseAt(s, drift) {
  const i = Math.min(LAST - 1, Math.floor(s)), t = s - i, a = poses[i], b = poses[i + 1];
  P.d = Math.exp(mix(Math.log(a.d), Math.log(b.d), t));
  const w = Math.abs(b.d - a.d) > a.d * .05 ? mix(t, clamp((P.d - a.d) / (b.d - a.d)), .65) : t;
  P.c.lerpVectors(a.c, b.c, w);
  P.az = mix(a.az, b.az, t) + drift; P.el = mix(a.el, b.el, t); P.fx = mix(a.fx, b.fx, w); P.fy = mix(a.fy, b.fy, w);
  P.box = Math.exp(mix(Math.log(a.box), Math.log(b.box), t));
  return P;
 }
 const camPos = V(), q = new THREE.Quaternion(), up = V(0, 1, 0), m4 = new THREE.Matrix4();
 let flight = null; // {pos, quat, d, fx, fy, centre}
 function placeCamera(p) {
  const az = (p.az + st.px * 3) * RAD, elv = (p.el + st.py * 1.8) * RAD;
  camPos.set(Math.sin(az) * Math.cos(elv), Math.sin(elv), Math.cos(az) * Math.cos(elv)).multiplyScalar(p.d).add(p.c);
  q.setFromRotationMatrix(m4.lookAt(camPos, p.c, up));
  let fx = p.fx, fy = p.fy, d = p.d;
  const cam = set.camera;
  if (flight && st.fly > 0) {
   // travel on a straight line to the screen, with the distance to it shrinking in log space
   const t = st.fly, c = flight.centre, from = camPos.distanceTo(c), k = Math.exp(mix(Math.log(from), Math.log(flight.d), t));
   const dir = camPos.clone().sub(c).normalize().lerp(flight.n, gsap.parseEase('power2.out')(t)).normalize();
   camPos.copy(c).addScaledVector(dir, k);
   const look = p.c.clone().lerp(c, gsap.parseEase('power3.out')(t));
   q.setFromRotationMatrix(m4.lookAt(camPos, look, up)); q.slerp(flight.quat, t * t);
   fx = mix(fx, flight.fx, t); fy = mix(fy, flight.fy, t); d = k;
  }
  cam.position.copy(camPos); cam.quaternion.copy(q); cam.aspect = W / H;
  cam.near = d * .05; cam.far = d * 14 + 40;
  cam.setViewOffset(W, H, (.5 - fx) * W, (.5 - fy) * H, W, H); cam.updateProjectionMatrix();
 }

 /* opening: very close on the name on the badge, then back */
 function openingPose(p) {
  if (st.intro >= 1) return p;
  const g = set.groups[0]; g.updateWorldMatrix(true, true);
  const name = g.userData.screen.localToWorld(V((.523 - .5) * g.userData.sw, (.5 - .245) * g.userData.sh, 0));
  const t = st.intro, d0 = .051 / (.92 * 2 * Math.tan(13.5 * RAD) * (W / H));
  const d = Math.exp(mix(Math.log(d0), Math.log(p.d), t)), w = clamp((d - d0) / (p.d - d0));
  return {d, c: name.lerp(p.c, mix(t * t, w, .5)), az: mix(g.userData.o.ry, p.az, t), el: mix(14, p.el, t), fx: mix(.5, p.fx, t), fy: mix(.5, p.fy, t), box: p.box};
 }

 const bgA = new THREE.Color(), bgB = new THREE.Color();
 const SUN = {from: [-.55, 1, .62], color: 0xfff6ea, power: 1.55, floor: .32}, sunDir = V(), sunTo = V(), lightTo = new THREE.Color();
 let lastCur = -1, capBox = [], wallBase = 0;
 const probe = V();
 function frame(s) {
  const i = Math.min(LAST - 1, Math.floor(s)), t = s - i;
  bgA.set(STOPS[i].bg); bgB.set(STOPS[i + 1].bg); bgA.lerp(bgB, clamp((t - .12) / .76));
  const bg = '#' + bgA.getHexString(), night = i === LAST - 1 ? clamp((t - .12) / .76) : 0;
  el.style.setProperty('--bg', bg); document.body.style.background = bg;
  el.style.setProperty('--ink', night > .45 ? '#ffffff' : '#0d0d0f');
  // words: each letter rolls out upwards as the next rolls in, both at the width of the moment
  const wd = mix(STOPS[i].wd, STOPS[i + 1].wd, t);
  words.forEach((w, k) => {
   const dlt = s - k, show = Math.abs(dlt) < .999 && STOPS[k].word;
   w.style.visibility = show ? 'visible' : 'hidden'; if (!show) return;
   const small = W < 700, nat = wordW[k] * wordAt(k, wd);
   const room = k === 7 && !small ? (tall() ? .45 : .43) : small || tall() ? .97 : .86;
   const fs = Math.min((W - (small ? 32 : 2 * Math.max(24, W * .028))) * room / nat * 100, small ? head.word / .84 : H * (tall() ? .26 : .5));
   w.style.fontSize = fs + 'px'; w.style.fontStretch = wd + '%';
   w.style.top = small ? (H - 128 - head.cap[k] - fs * .98) + 'px' : '';
   if (small && k === LAST) w.style.visibility = 'hidden';
   [...w.children].forEach((l, n) => {
    const e = clamp((Math.abs(dlt) - .16 - (dlt > 0 ? n : w.children.length - 1 - n) * .035) / .56);
    l.firstChild.style.transform = `translate3d(0,${(dlt > 0 ? -1 : 1) * e * e * (3 - 2 * e) * 106}%,0)`;
   });
  });
  const cur = Math.round(s);
  caps.forEach((c, k) => {
   const a = clamp(1 - Math.abs(s - k) * 2.6);
   c.style.opacity = a; c.style.visibility = a > .01 ? 'visible' : 'hidden'; c.style.transform = `translate3d(0,${REDUCE ? 0 : (k - s) * 46}px,0)`;
   c.inert = k !== cur;
  });
  if (cur !== lastCur) { lastCur = cur; $$('.ruler button').forEach((b, k) => b.setAttribute('aria-current', k + 1 === Math.max(1, cur) ? 'step' : 'false')); }
  if (W >= 700 && rulerY.length) { const k = clamp(s - 1, 0, LAST - 1), a = Math.floor(k), b = Math.min(LAST - 1, a + 1); ruler.lastElementChild.style.transform = `translate3d(0,${mix(rulerY[a], rulerY[b], k - a)}px,0)`; }
  if (!set) return;
  const hold = st.u - Math.floor(st.u), drift = REDUCE ? 0 : (Math.min(hold, HOLD) / HOLD - .5) * 3.2 * (s % 1 === 0 ? 1 : 1 - Math.sin(Math.PI * t));
  set.paint(bg, night);
  // only the current group, what came before it, and the next one are on the floor
  el.classList.toggle('night', night > .2); el.classList.toggle('flying', !!flight && st.fly > 0 || st.intro < 1);
  const p = openingPose(poseAt(s, drift));
  placeCamera(p);
  set.camera.updateMatrixWorld();
  const limit = header.offsetHeight + 14, mv = i === LAST - 1 ? clamp((t - .1) / .75) : 0, tanH = 2 * Math.tan(13.5 * RAD);
  // the line-up: every earlier object on one lit shelf, at one scale, between the words and the foot of the mast
  const small = W < 700, road = poses[LAST], az = road.az * RAD, rowDepth = road.d * .54;
  const axisH = road.c.y + (road.d - rowDepth) * Math.sin(road.el * RAD), rowY = Math.max(.1, axisH - ((small || tall() ? 1 - (head.end + 140) / H : .83) - road.fy) * rowDepth * tanH);
  const camZ = road.c.z + Math.cos(az) * road.d, rowZ = camZ - rowDepth, list = set.groups.filter(g => g.userData.o.s < LAST).sort((a, b) => a.userData.o.w - b.userData.o.w);
  const gap = .1, rowW = list.reduce((n, g) => n + g.userData.o.w + gap, -gap), fit = Math.min(1, (small ? .92 : .47) * rowDepth * tanH * (W / H) / rowW);
  const mid = worldX(road, small ? .5 : tall() ? .58 : .735, rowZ, rowY);
  let rowX = mid - rowW / 2;
  const place = {};
  list.forEach(g => { const w = g.userData.o.w; place[g.userData.o.k] = mid + (rowX + w / 2 - mid) * fit; rowX += w + gap; });
  set.shelf.visible = mv >= .5; set.shelf.scale.set((rowW + .3) * fit * clamp(mv * 2 - 1), .035, .4); set.shelf.position.set(mid, rowY - .018, rowZ);
  set.apron.position.set(mid, .004, rowZ); set.apron.material.opacity = .3 * night; set.apron.visible = night > .01;
  set.spot.position.set(mid, rowY + 2.2, rowZ + 2.4); set.spot.intensity = 30 * night;
  set.groups.forEach(g => {
   const o = g.userData.o, lined = mv >= .5 && o.s < LAST;
   let an = o.s === LAST ? clamp((s - 7.08) / .6) : clamp((s + 1.65 - o.s) / .6);
   // an earlier object stays only while it really is small next to the current one, and clear of the words that describe this stop
   g.position.set(lined ? place[o.k] : o.x, 0, lined ? rowZ : o.z); g.rotation.y = (lined ? 0 : o.ry) * RAD; g.scale.setScalar(lined ? fit : 1);
   if (o.s < s - .02 && i < LAST - 1) {
    g.updateWorldMatrix(true, true);
    const at = g.userData.body.getWorldPosition(probe), depth = at.distanceTo(set.camera.position) / p.d; at.project(set.camera);
    const sx = (at.x + 1) / 2 * W, sy = (1 - at.y) / 2 * H, c = capBox[Math.round(s)], half = o.w / 2 / (depth * p.d * tanH) * H;
    const clear = c ? clamp(Math.max(c.left - sx - half, sx - half - c.right, c.top - sy - half * 1.4, sy - half - c.bottom) / 40) : 1;
    an *= mix(1, clamp((depth - .8) / .05) * clear, clamp((s - o.s - .25) / .6));
   }
   if (mv && o.s < LAST) an = lined ? clamp(mv * 2 - 1) : an * clamp(1 - mv * 2);
   // leaving and arriving are a drop into the floor and a rise out of it, never a see-through fade
   const e = an * an * (3 - 2 * an), drop = lined && (o.stand === 'bracket' || o.k === 'medic' || o.k === 'transit' && (W < 700 || tall())) ? o.y : 0;
   g.visible = e > .002; g.position.y = lined ? rowY - drop * fit - (1 - e) * .02 + g.userData.lift : g.userData.lift - (1 - e) * g.userData.top;
   if (lined) g.visible = e > .3;
   // what is coming next enters low, so it never stands behind the links at the top
   if (g.visible && o.s > s + .02) {
    g.updateWorldMatrix(true, true);
    const top = g.userData.body.localToWorld(probe.set(0, o.h / 2, 0)), d = top.distanceTo(set.camera.position); top.project(set.camera);
    const sy = (1 - top.y) / 2 * H;
    if (sy < limit) g.position.y -= (limit - sy) * d * tanH / H * clamp((o.s - s) * 1.6);
   }
  });
  {
   const up = clamp((s - 6.3) / .55) * (1 - clamp((s - 7.08) / .4)), e = up * up * (3 - 2 * up);
   set.wall.visible = e > .002; set.wall.position.y = wallBase + 3 - (1 - e) * (6.05 + wallBase);
  }
  // the light and its shadow box follow the scale of the stop
  const R = P.box * 1.5, sun = set.sun;
  const la = STOPS[i].sun || SUN, lb = STOPS[i + 1].sun || SUN, lt = clamp((t - .12) / .76);
  sunDir.fromArray(la.from).normalize().lerp(sunTo.fromArray(lb.from).normalize(), lt).normalize();
  if (night <= .5) sun.color.set(la.color).lerp(lightTo.set(lb.color), lt);
  sun.intensity = mix(mix(la.power, lb.power, lt), .7, night); set.floorMat.opacity = mix(W < 700 && i === 7 ? 0 : la.floor, W < 700 && i === 6 ? 0 : lb.floor, lt);
  sun.target.position.copy(P.c); sun.position.copy(sunDir).multiplyScalar(R * 5).add(P.c); sun.target.updateMatrixWorld();
  set.rim.position.set(.8, .55, -.9).multiplyScalar(R * 5).add(P.c);
  const sc = sun.shadow.camera; sc.left = sc.bottom = -R; sc.right = sc.top = R; sc.near = R * 1.5; sc.far = R * 11; sc.updateProjectionMatrix();
  sun.shadow.bias = -.0004; sun.shadow.normalBias = R * .002;
  set.renderer.render(set.scene, set.camera);
 }
 // width of a word at any width setting, relative to its own stop: measured once, then scaled
 const wordAt = (k, wd) => (wd * .0086 + .36) / (STOPS[k].wd * .0086 + .36);

 let slow = 0;
 const tick = () => {
  if (dead) return;
  const dx = st.tx - st.px, dy = st.ty - st.py;
  if (Math.abs(dx) + Math.abs(dy) > .002) { st.px += dx * .07; st.py += dy * .07; dirty = true; }
  if (!dirty || idle || document.hidden) return;
  dirty = false;
  const t0 = performance.now();
  frame(REDUCE ? Math.round(toS(st.u)) : toS(st.u));
  if (!navigator.webdriver && quality > .6) { slow = gsap.ticker.deltaRatio() * 16.7 > 26 && performance.now() - t0 < 500 ? slow + 1 : 0; if (slow > 30) { quality = .7; measure(); } }
 };

 /* scroll drives u */
 const setTrack = () => track.style.height = `calc(${END * (REDUCE ? 70 : 105)}vh + 100vh)`;
 setTrack();
 const walkTween = gsap.to(st, {u: END, ease: 'none', onUpdate: () => dirty = true, scrollTrigger: {trigger: track, start: 0, end: 'max', scrub: REDUCE ? true : .8}});
 const yOf = i => (i === LAST ? END : i + (i ? .16 : 0)) / END * (document.documentElement.scrollHeight - innerHeight);
 let travel = null;
 const go = (i, instant) => {
  travel?.kill(); skip();
  if (instant || REDUCE) { scrollTo(0, yOf(i)); ScrollTrigger.update(); walkTween.progress(yOf(i) / (document.documentElement.scrollHeight - innerHeight)); dirty = true; return; }
  const o = {y: scrollY};
  travel = gsap.to(o, {y: yOf(i), duration: clamp(.5 + Math.abs(yOf(i) - scrollY) / H * .16, .6, 1.6), ease: 'power2.inOut', onUpdate: () => scrollTo(0, o.y)});
 };
 const stopTravel = () => travel?.kill();
 on(window, 'wheel', () => { stopTravel(); skip(); }, {passive: true});
 on(window, 'touchstart', () => { stopTravel(); skip(); }, {passive: true});

 /* opening */
 let introTl = null;
 const h1 = caps[0].querySelector('h1');
 function skip() { if (introTl && introTl.progress() < 1) introTl.progress(1); }
 function opening() {
  if (REDUCE || scrollY > 20) { st.intro = 1; dirty = true; return; }
  introTl = gsap.timeline({onUpdate: () => dirty = true});
  introTl.to(st, {intro: 1, duration: 1.6, ease: 'szWalk'}, .15)
   .fromTo(h1.children, {yPercent: 40, opacity: 0, fontStretch: '50%'}, {yPercent: 0, opacity: 1, fontStretch: '150%', duration: .75, stagger: .09, ease: 'power3.out'}, .35)
   .to(h1.children, {fontStretch: '50%', duration: .7, stagger: .09, ease: 'szWalk'}, 1.05)
   .fromTo([header, ruler], {opacity: 0}, {opacity: 1, duration: .5}, 1.1)
   .fromTo(caps[0].querySelector('.sub'), {opacity: 0}, {opacity: 1, duration: .4}, 1.5);
 }
 on(window, 'pointerdown', skip); on(window, 'keydown', skip);

 /* pointer: parallax, hover, click */
 const ray = new THREE.Raycaster(), mouse = new THREE.Vector2();
 const pick = e => {
  if (!set || layer.hidden === false || e.target.closest('a,button,.top,.ruler')) return null;
  mouse.set(e.clientX / W * 2 - 1, -(e.clientY / H) * 2 + 1); ray.setFromCamera(mouse, set.camera);
  const h = ray.intersectObjects(set.hits, false).find(h => h.object.userData.g.visible && h.object.userData.g.position.y > -.001);
  return h ? h.object.userData.g : null;
 };
 const groupFor = id => set?.groups.find(x => x.userData.o.cs === id && x.userData.o.s === Math.round(toS(st.u))) || null;
 const hover = g => {
  if (g === st.hover) return;
  const lift = (grp, v) => grp && gsap.to(grp.userData, {lift: v, duration: .45, ease: 'power3.out', overwrite: true, onUpdate: () => dirty = true});
  lift(st.hover, 0); st.hover = g; lift(g, g ? g.userData.o.h * (g.userData.o.stand === 'mast' ? 0 : .1) : 0);
  stage.style.cursor = g ? 'pointer' : '';
 };
 on(window, 'pointermove', e => {
  if (REDUCE || e.pointerType === 'touch') return;
  st.tx = e.clientX / W * 2 - 1; st.ty = e.clientY / H * 2 - 1;
  const b = e.target.closest?.('[data-open]');
  hover(flight ? null : b ? groupFor(b.dataset.open) : pick(e));
 });
 on(el, 'click', e => {
  const t = e.target.closest('button,a');
  if (!t) { const g = pick(e); if (g && g.userData.o.cs) open(g.userData.o.cs, g); else if (g) go(LAST); return; }
  if (t.dataset.go !== undefined) { e.preventDefault(); if (mode) close(); go(+t.dataset.go); return; }
  if (t.dataset.open) return open(t.dataset.open, null, t);
  if (t.dataset.all !== undefined) return openAll(t);
  if (t.dataset.about !== undefined) return openAll(t, true);
  if (t.dataset.close !== undefined) return requestClose();
  if (t.dataset.next) return swap(t.dataset.next, objFor(t.dataset.next), layer.querySelector('.nextdev'));
  if (t.dataset.pick) return swap(t.dataset.pick, OBJS.find(o => o.k === t.dataset.obj), t.closest('tr').querySelector('.dev'));
 });

 on(el, 'focusin', e => { const b = e.target.closest('.acts [data-open]'); if (b && !mode) hover(groupFor(b.dataset.open)); });
 on(el, 'focusout', e => { if (e.target.closest('.acts [data-open]')) hover(null); });

 /* ---------- into a case and back ---------- */
 let mode = null, opener = null, tl = null, pushed = false, current = null, ghost = null;
 const lock = v => { document.documentElement.style.overflow = v ? 'hidden' : ''; stage.inert = header.inert = ruler.inert = v; };
 const hist = (kind, hash) => { try { history[kind]({size: hash}, '', '#size' + (hash ? '/' + hash : '')); return true; } catch (e) { return false; } };
 const clearGhost = () => { ghost?.remove(); ghost = null; };
 function show(markup) {
  layer.innerHTML = markup; layer.hidden = false; layer.scrollTop = 0; layer.setAttribute('aria-labelledby', 'ct'); fit(layer);
 }
 // where the camera has to end up so that the screen lands exactly on the picture in the case view
 function aim(g, rect) {
  const s = g.userData.screen; gsap.killTweensOf(g.userData); g.userData.lift = 0; g.position.y = 0; g.updateWorldMatrix(true, true);
  const centre = s.getWorldPosition(V()), quat = s.getWorldQuaternion(new THREE.Quaternion()), n = V(0, 0, 1).applyQuaternion(quat);
  const d = g.userData.sh * H / (rect.height * 2 * Math.tan(13.5 * RAD));
  return {centre, quat, n, d, fx: (rect.left + rect.width / 2) / W, fy: (rect.top + rect.height / 2) / H};
 }
 function reveal(box, tline, at) {
  if (REDUCE) return;
  tline.fromTo(box.querySelectorAll('.title > *, .head .lead, .head dl > div, .headreal, .cbar, .hero figcaption'), {y: 40, opacity: 0}, {y: 0, opacity: 1, duration: .6, stagger: .05, ease: 'power3.out'}, at);
  const h = box.querySelector('h1'); if (h && box.querySelector('.title')) tline.fromTo(h, {fontStretch: '50%'}, {fontStretch: `${parseFloat(box.style.getPropertyValue('--wd'))}%`, duration: .8, ease: 'szWalk'}, at);
 }
 function open(id, g, from) {
  const c = byId(id); if (!c || !MADE && set) return;
  stopTravel(); skip(); tl?.kill(); clearGhost();
  g ||= set?.groups.find(x => x.userData.o.cs === id && x.userData.o.s === Math.round(toS(st.u))) || set?.groups.find(x => x.userData.o.cs === id);
  const o = g ? g.userData.o : objFor(id);
  opener = from || document.activeElement; mode = 'case'; current = id; idle = false;
  show(caseHTML(c, o)); lock(true); hover(null); st.tx = st.ty = st.px = st.py = 0;
  pushed = hist(pushed ? 'replaceState' : 'pushState', id) || pushed;
  const box = layer.firstElementChild, shotEl = box.querySelector('.herodev img'), done = () => { idle = true; box.querySelector('h1').focus({preventScroll: true}); };
  if (REDUCE || !set) return done();
  if (id === 'dash') { flight = null; st.fly = 0; tl = gsap.timeline({onComplete: done}).fromTo(layer, {opacity: 0, clipPath: 'inset(100% 0 0 0)'}, {opacity: 1, clipPath: 'inset(0% 0 0 0)', duration: .7, ease: 'szFly', clearProps: 'clipPath'}); return reveal(box, tl, .4); }
  gsap.set(layer, {opacity: 0});
  flight = aim(g, shotEl.getBoundingClientRect());
  tl = gsap.timeline({onUpdate: () => dirty = true, onComplete: done});
  tl.fromTo(st, {fly: st.fly}, {fly: 1, duration: 1.05, ease: 'szFly'}, 0)
   .to([$('.words'), $('.caps'), header, ruler], {opacity: 0, duration: .35}, 0)
   .to(layer, {opacity: 1, duration: .22, ease: 'none'}, .92);
  reveal(box, tl, .92);
 }
 function openAll(from, about) {
  if (set && !MADE) return;
  stopTravel(); skip(); tl?.kill(); opener = from; mode = 'all'; current = null; flight = null; st.fly = 0;
  show(allHTML()); lock(true); pushed = hist(pushed ? 'replaceState' : 'pushState', about ? 'about' : 'all') || pushed;
  if (about) { $('#about').scrollIntoView(); $('#about h2').focus({preventScroll: true}); } else $('#ct').focus({preventScroll: true});
  gsap.set(layer, {opacity: 1}); idle = true;
  if (!REDUCE) tl = gsap.timeline().fromTo(layer, {clipPath: 'inset(100% 0 0 0)'}, {clipPath: 'inset(0% 0 0 0)', duration: .7, ease: 'szFly', clearProps: 'clipPath'});
 }
 /* from one case to the next, or from the index to a case: the small picture grows into the new hero */
 function swap(id, o, fromEl) {
  const c = byId(id); tl?.kill(); clearGhost();
  const from = fromEl?.getBoundingClientRect(), copyEl = fromEl?.cloneNode(true);
  mode = 'case'; current = id; flight = null; st.fly = 0;
  go(o.s, true);
  show(caseHTML(c, o)); gsap.set(layer, {opacity: 1}); pushed = hist('replaceState', id) || pushed;
  const box = layer.firstElementChild, hero = box.querySelector('.herodev'), to = hero.getBoundingClientRect();
  box.querySelector('h1').focus({preventScroll: true}); idle = true;
  if (REDUCE || !from || !from.width) return;
  ghost = copyEl; ghost.classList.add('ghost'); ghost.style.cssText += `;left:${from.left}px;top:${from.top}px;width:${from.width}px;height:${from.height}px`; el.append(ghost);
  gsap.set(hero, {opacity: 0});
  tl = gsap.timeline();
  tl.to(ghost, {left: to.left, top: to.top, width: to.width, height: to.height, duration: .9, ease: 'szFly'}, 0).set(hero, {opacity: 1}, .9).add(clearGhost, .92);
  reveal(box, tl, .45);
 }
 function close() {
  if (!mode) return;
  tl?.kill(); clearGhost();
  const was = mode, id = current; mode = null; current = null; idle = false; dirty = true;
  const back = () => {
   layer.hidden = true; layer.innerHTML = ''; lock(false); flight = null; st.fly = 0; dirty = true;
   gsap.set([$('.words'), $('.caps'), header, ruler], {clearProps: 'opacity'});
   let f = opener?.isConnected && opener !== document.body && !opener.closest('.layer, .ruler') ? opener : null;
   const at = was === 'case' && id ? caps[stopOf(id)] : caps[Math.round(toS(st.u))];
   if (was === 'case' && f?.dataset.open !== id) f = at.querySelector(`[data-open="${id}"]`) || f;
   f ||= at.querySelector('button, a'); at.inert = false; at.style.visibility = 'visible'; f?.focus({preventScroll: true}); opener = null; dirty = true;
  };
  if (REDUCE || !set) return back();
  layer.scrollTop = 0;
  if (was === 'all') { tl = gsap.timeline({onComplete: back}).to(layer, {clipPath: 'inset(100% 0 0 0)', duration: .55, ease: 'szFly'}).set(layer, {clearProps: 'clipPath'}); return; }
  const hero = current !== 'dash' && id !== 'dash' && layer.querySelector('.herodev img'), g = set.groups.find(x => x.userData.o.k === OBJS.find(o => o.cs === id && o.s === Math.round(toS(st.u)))?.k) || set.groups.find(x => x.userData.o.cs === id);
  if (hero && g) { flight = aim(g, hero.getBoundingClientRect()); st.fly = 1; }
  tl = gsap.timeline({onUpdate: () => dirty = true, onComplete: back});
  tl.to(layer, {opacity: 0, duration: .24, ease: 'none'}, 0)
   .to(st, {fly: 0, duration: .9, ease: 'szFly'}, .12)
   .to([$('.words'), $('.caps'), header, ruler], {opacity: 1, duration: .4}, .6);
 }
 function requestClose() {
  if (pushed) { try { history.back(); return; } catch (e) { pushed = false; } }
  close();
 }
 on(window, 'popstate', () => {
  const id = location.hash.split('/')[1];
  if (!id) { pushed = false; return close(); }
  pushed = true; // forward again
  if (byId(id)) { if (current !== id) open(id); } else if (mode !== 'all') openAll(null, id === 'about');
 });
 on(window, 'keydown', e => {
  if (e.key === 'Escape' && mode && !document.getElementById('notes').open) requestClose();
  if (!mode && ['ArrowRight', 'ArrowLeft'].includes(e.key) && !e.altKey && !e.metaKey) go(clamp(Math.round(toS(st.u)) + (e.key === 'ArrowRight' ? 1 : -1), 0, LAST));
 });

 let resizeT;
 on(window, 'resize', () => { clearTimeout(resizeT); resizeT = setTimeout(() => { if (dead) return; const w = document.documentElement.clientWidth; if (!layer.hidden) fit(layer); if (w === W && Math.abs(innerHeight - H) < 90 && w < 700) return; measure(); ScrollTrigger.refresh(); }, 120); });
 on(document, 'visibilitychange', () => dirty = true);

 history.scrollRestoration = 'manual';
 measure();
 if (!REDUCE && scrollY < 20) { gsap.set([h1.children, caps[0].querySelector('.sub'), header, ruler], {opacity: 0}); }
 gsap.ticker.add(tick);

 (set ? set.pictures() : makePictures().then(m => MADE = m)).then(() => { if (dead) return; dirty = true; el.classList.add('lit'); opening(); });

 bin.push(() => {
  dead = true; gsap.ticker.remove(tick); clearTimeout(resizeT); tl?.kill(); introTl?.kill(); travel?.kill(); walkTween.scrollTrigger?.kill(); walkTween.kill();
  set?.groups.forEach(g => gsap.killTweensOf(g.userData)); gsap.killTweensOf(st); set?.dispose();
  document.documentElement.style.overflow = ''; document.body.style.background = ''; history.scrollRestoration = 'auto';
 });
}
