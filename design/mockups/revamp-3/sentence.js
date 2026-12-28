const liquid = CustomEase.create('sn-liquid', 'M0,0 C0.18,0.82 0.12,1 1,1');
const grow = CustomEase.create('sn-grow', 'M0,0 C0.7,0 0.12,1 1,1');

/* ground, ink */
const THEMES = {root: ['#0b3b2e', '#d7ffe4'], red: ['#e2231a', '#ffffff'], blue: ['#1457ff', '#ffffff'], pink: ['#ffb8d2', '#2a0714'], eink: ['#dcdad3', '#0e0e0e'], space: ['#0c0c0e', '#ffffff'], lilac: ['#c5b6ff', '#17092e'], white: ['#ffffff', '#0e0e0e']};
const THEME_OF = {who: 'root', screens: 'root', wallet: 'red', wait: 'red', savings: 'blue', stuck: 'blue', food: 'pink', company: 'pink', ai: 'pink', night: 'eink', space: 'space', build: 'lilac', contact: 'white'};
const CASE_THEME = {linkaja: 'red', komunal: 'blue', dash: 'pink', os: 'pink', station: 'space', home: 'eink', agents: 'lilac', early: 'root'};
const PARENT = {wallet: 'screens', wait: 'wallet', savings: 'screens', stuck: 'savings', food: 'screens', company: 'food', ai: 'food', night: 'screens', space: 'screens'};
const ORDER = ['who', 'screens', 'wallet', 'wait', 'savings', 'stuck', 'food', 'company', 'ai', 'night', 'space', 'build', 'contact'];

/* inline pictures, 1.7em by .86em: the crop (x, y, width) in picture pixels, chosen to read at 40px */
const TILES = {
  'la-home': [36, 230, 380, 'The LinkAja balance cards'], 'la-chat': [222, 372, 384, 'The LinkAja help chat'],
  'ko-done': [182, 90, 280, 'The deposit marked as placed'], 'os-plan': [1255, 524, 200, 'The approve button on the owner’s plan'],
  panel: [22, 148, 180, 'A reading on the e-ink panel'], 'st-fire1': [20, 110, 960, 'The fire alarm on the station wall'],
  desk: [1378, 493, 146, 'The approve button on the order desk'], chrona: [185, 842, 270, 'The invite sent from Chrona']};
const tile = (id, go) => {
  const [x, y, cw, alt] = TILES[id], k = 1.7 / cw;
  return `<span class="tile" role="img" aria-label="${alt}" data-case="${go}" style="background:#fff url(${IMG[id].src}) ${-x * k}em ${-y * k}em / ${IMG[id].w * k}em auto no-repeat"></span>`;
};

const ARROW = '<svg class="ar" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 8.5 8 2M2.6 1.6h5.8v5.8"/></svg>';

/* The sentence for a given set of open phrases: a list of groups of word units. */
function sentence(open) {
  const G = [];
  let cur = null, last = null;
  const group = (g, fn) => { const prev = cur; cur = {...g, words: []}; G.push(cur); fn(); cur = prev ? {...prev, words: []} : null; if (cur) G.push(cur); };
  const plain = () => { if (!cur) { cur = {words: []}; G.push(cur); } return cur; };
  const w = (key, text, more) => text.split(' ').forEach((t, i) => plain().words.push(last = {k: key + i, t, p: '', ...more}));
  const t = (key, text) => { if (!cur || cur.kind) { cur = {words: []}; G.push(cur); } w(key, text); };
  const punct = c => { last.p += c; };
  const img = (id, door) => { if (!cur || cur.kind) { cur = {words: []}; G.push(cur); } cur.words.push(last = {k: 'img-' + id, t: '', p: '', img: id, go: door}); };
  const door = (kind, id, key, text, extra = {}) => { cur = {kind, id, words: [], ...extra}; G.push(cur); w(key, text); cur = null; };
  /* a phrase that either offers to open (door) or has opened and can fold */
  const phrase = (id, key, text) => door(open.has(id) ? 'fold' : 'open', id, key, text);
  const kase = (id, key, text) => door('case', id, key, text);
  const unfolded = () => [...open].some(i => PARENT[i] === 'screens');

  phrase('who', 'i', 'I');
  if (open.has('who')) {
    punct(',');
    door('fold', 'who', 'name', 'Denny Ryanto'); punct(',');
    kase('early', 'yrs', '15 years');
    t('job', 'a product designer in Jakarta'); punct(',');
  }
  t('design', 'design');
  phrase('screens', 'screens', 'screens');
  if (open.has('screens')) {
    t('for1', 'for');
    phrase('wallet', 'wallet', '70 million people');
    if (open.has('wallet')) {
      t('with', 'with an e-wallet'); img('la-home', 'linkaja'); punct(','); t('who1', 'who');
      phrase('wait', 'wait', 'used to wait for customer service');
      if (open.has('wait')) {
        punct(','); t('until1', 'until the app'); img('la-chat', 'linkaja'); t('learn', 'learned to solve about 72 of every 100 cases itself');
        kase('linkaja', 'cost', 'and the cost fell by up to 80%');
      }
    }
    punct(','); t('for2', 'for');
    phrase('savings', 'savings', 'people with savings');
    if (open.has('savings')) {
      punct(','); t('who2', 'who');
      phrase('stuck', 'stuck', 'kept getting stuck');
      t('step', 'at the last step');
      if (open.has('stuck')) {
        punct(','); t('until2', 'until the app checked every route first'); img('ko-done', 'komunal');
        kase('komunal', 'more', 'and 12 more in every 100 got through');
      }
    }
    punct(','); t('for3', 'for');
    phrase('food', 'food', 'restaurants');
    if (open.has('food')) {
      punct(','); t('through', 'through');
      phrase('company', 'company', 'a company I founded');
      if (open.has('company')) {
        t('since', 'in 2016'); punct(','); t('where', 'where 200,000 people now order every month'); punct(',');
        kase('dash', 'board', 'and whose board I sit on'); punct(',');
      }
      t('and1', 'and');
      phrase('ai', 'ai', open.has('ai') ? 'an AI' : 'an AI that asks before it acts');
      if (open.has('ai')) {
        img('os-plan', 'os'); t('prop', 'that proposes'); punct(','); t('shows', 'shows why'); punct(',');
        kase('os', 'yes', 'and waits for a yes');
      }
    }
    punct(','); t('for4', 'for');
    phrase('night', 'night', 'my nightstand');
    if (open.has('night')) {
      img('panel', 'home'); punct(','); t('panel', 'where a panel reads my watch');
      kase('home', 'day', 'and tells me what kind of day it is');
    }
    punct(unfolded() ? ',' : ''); t('and2', 'and'); t('for5', 'for');
    phrase('space', 'space', 'seven people in space');
    if (open.has('space')) {
      img('st-fire1', 'station'); punct(','); t('who3', 'who');
      kase('station', 'see', 'choose what the others see'); punct(',');
      t('fire', 'and in a fire get');
      kase('station', 'order', 'one order at a time');
    }
    punct(',');
  }
  t('and3', 'and'); punct(','); t('lately', 'lately'); punct(','); t('I2', 'I');
  phrase('build', 'build', 'build them');
  if (open.has('build')) {
    t('team', 'with a team of AI agents'); punct(','); t('such', 'such as');
    kase('agents', 'desk', 'an order desk that asks before it buys'); img('desk', 'agents');
    t('and4', 'and');
    kase('agents', 'cal', 'a calendar that remembers your friends'); img('chrona', 'agents'); punct(',');
  }
  t('too', 'too');
  last.dot = !open.has('contact');
  if (!last.dot) {
    punct('.');
    door('fold', 'contact', 'am', 'I am looking');
    t('seek', 'for a Head or AVP of Product Design role in Jakarta'); punct(','); t('so', 'so write to');
    cur = {kind: 'link', href: ABOUT.mailto, words: []}; G.push(cur); w('mail', innerWidth < 600 ? ABOUT.mail.replace('@', '@ ') : ABOUT.mail); if (cur.words[1]) cur.words[0].glue = true; cur = null; punct(',');
    t('find', 'find me on'); cur = {kind: 'link', href: ABOUT.linkedin, ext: true, words: []}; G.push(cur); w('li', 'LinkedIn'); cur = null; punct(',');
    t('take', 'or take'); cur = {kind: 'link', href: ABOUT.cv, ext: true, words: []}; G.push(cur); w('cv', 'the resume'); cur = null; punct('.');
  }
  return G.filter(g => g.words.length);
}

/* ---------- case pages ---------- */
/* a case is a stack of full-bleed sections; 'on' is the topic's ground, 'off' is the same two colours turned over */
const sec = (tone, cls, inner) => `<section class="${tone} ${cls}">${inner}</section>`;
const H = (text, cls = '') => `<h2 class="set ${cls}">${text}</h2>`;
const P = b => `<p class="body">${b.p}</p>`;
const cap = b => b.cap ? `<p class="cap">${b.cap}</p>` : '';
const note = b => b.note ? `<p class="note">${b.note}</p>` : '';
const ph = (id, alt, cls = '') => pic(id, alt, 'phone ' + cls);
const meta = c => `<ul class="meta g"><li>${c.name}</li><li>${c.kind}</li><li>${c.when}</li><li>${c.role}</li><li>${c.reach}</li></ul>`;
const title = (c, h) => `<div class="g"><h1 class="title" tabindex="-1"${h ? ` data-h="${h}"` : ''}>${c.title}</h1></div>`;
const opener = c => `<header class="hero">${title(c)}<div class="g lead-row"><p class="lead">${c.line}</p></div>${meta(c)}</header>`;
const bleed = (id, alt, caption = '', cls = '') => `<figure class="bleed ${cls}">${pic(id, alt)}${caption ? `<figcaption class="g"><p class="cap">${caption}</p></figcaption>` : ''}</figure>`;
/* heading with its paragraph directly under it */
const statement = (tone, b, extra = '') => sec(tone, 'g statement', `${H(b.h)}${P(b)}${extra}${note(b)}`);
/* sticky heading beside screens that scroll past */
const sticky = (tone, b, media, cls = '') => sec(tone, 'g sticky ' + cls, `<div class="side">${H(b.h)}${P(b)}${cap(b)}${note(b)}</div><div class="media">${media}</div>`);

/* the icon sheet is 8 by 7 cells of 96px; these are the colour families, in cells */
const FAMILIES = [5, 15, 8, 4, 3, 8, 10];
const icons = () => {
  let i = 0;
  return FAMILIES.flatMap((n, f) => Array.from({length: n}, () => {
    const c = i % 8, r = Math.floor(i++ / 8);
    return `<i data-f="${f}" style="background-image:url(${IMG['la-icons'].src});background-position:${c / 7 * 100}% ${r / 6 * 100}%"></i>`;
  })).join('');
};
const route = stop => `<div class="lane${stop === 1 ? ' through' : ''}" style="--stop:${stop}"><b></b><i></i></div>`;

const LAYOUT = {
  linkaja(c) {
    const [a, b, d, e] = c.blocks;
    return `<header class="hero split">${title(c, .4)}<div class="g hero-split"><div><p class="lead">${c.line}</p>${meta(c)}</div>${ph('la-home', 'The LinkAja home screen', 'peek')}</div></header>`
      + sticky('off', a, pic('la-chat', 'Help chat listing the kinds of problem, then handing over to an agent', 'phone short'))
      + sec('on', 'count', `<div class="pin"><div class="hundred" role="img" aria-label="100 squares, 72 filled">${'<i></i>'.repeat(100)}</div><div class="g">${H(b.h)}${P(b)}</div></div>`)
      + sec('off', 'g sticky flip', `<div class="side">${H(d.h)}${P(d)}${cap(d)}<p class="note">Drag to compare.</p></div><div class="media"><div class="drag">${ph('la-home', 'The live home screen')}<div class="top">${ph('la-before', 'The home screen before')}</div><i></i><input type="range" min="0" max="100" value="50" aria-label="Compare before and the live app"></div><div class="ends"><span>Before</span><span>Live app</span></div></div>`)
      + sec('on', 'icons', `<div class="g">${H(e.h)}${P(e)}</div><div class="field" role="img" aria-label="The 53 service icons, coloured by family">${icons()}</div><div class="g">${cap(e)}</div>`);
  },
  komunal(c) {
    const [a, b, d] = c.blocks;
    return opener(c)
      + statement('off', a)
      + sec('on', 'routes', `<div class="pin"><div class="g">${H('Three stop at a limit. One gets through.')}</div><div class="lanes" role="img" aria-label="Four routes. Three stop at a wall, one runs through to the end.">${[.38, .66, 1, .52].map(route).join('')}</div></div>`)
      + sticky('off', b, ph('ko-done', 'The deposit placed successfully'), 'flip')
      + sec('on', 'bars', [[43, 'Completion before'], [55, 'Completion now']].map(([v, label]) => `<div class="bar43" style="--v:${v}%"><p class="g"><span>${label}</span><strong>About ${v}%</strong></p><div class="rail"><i></i></div></div>`).join(''))
      + statement('off', d);
  },
  dash(c) {
    const [a, b, d] = c.blocks;
    return opener(c)
      + sec('off', 'g statement', `${H(a.h)}${P(a)}<p class="giant" aria-hidden="true">200,000 people a month</p>`)
      + bleed('lu-road', 'A Lumio billboard over a Jakarta road at dusk')
      + sec('on', 'lumio', `<div class="g statement">${H(b.h)}${P(b)}</div><div class="strip">${pic('lu-train', 'A Lumio screen inside a train carriage')}${pic('lu-market', 'A Lumio screen in a supermarket')}${pic('lu-street', 'Lumio screens along a street')}</div><div class="g">${cap(b)}</div>`)
      + statement('off', d);
  },
  os(c) {
    const [a, b, d, e] = c.blocks;
    return opener(c)
      + sec('paper', 'week', `<div class="g statement">${H(a.h)}${P(a)}</div><div class="g overlap">${pic('os-plan', 'The week drafted for the owner', 'one')}${pic('os-insight', 'A suggestion beside the records behind it', 'two')}${cap(a)}</div>`)
      + sec('night', '', `<div class="g statement">${H(b.h)}${P(b)}</div><figure>${pic('os-live', 'The same page in dark, showing the evening so far')}<figcaption class="cap">${b.cap}</figcaption></figure>`)
      + sticky('on', d, pic('os-pass', 'The kitchen screen with every table') + pic('os-timing', 'Timing suggestions beside the tickets') + pic('os-allergy', 'A ticket held for an allergy'))
      + sec('off', 'g phones', `${H(e.h)}${P(e)}${ph('os-dish', 'A dish on the guest menu', 'one')}${ph('os-ask', 'The menu answering a question about nuts', 'two')}${cap(e)}`);
  },
  station(c) {
    const [a, b, d, e] = c.blocks, alt = ['Fire in the gym', 'Stay here, mask on, with who is missing', 'All 7 safe, one person to put it out', 'All clear'];
    return opener(c)
      + bleed('st-wall', 'The crew wall on a station bulkhead')
      + sec('off', 'g statement', `${H(a.h)}${P(a)}<div class="wide">${pic('st-share', 'The captain’s page, with a switch for each reading')}${cap(a)}</div>`)
      + sec('alarm', 'g statement', `${H(b.h)}${P(b)}`)
      + `<div class="track"><div class="reel"><div class="frames">${[1, 2, 3, 4].map((n, i) => pic('st-fire' + n, alt[i])).join('')}</div><p class="cap">${b.cap}</p></div></div>`
      + sticky('off', d, pic('st-medic', 'The medic’s screen with readings and three ways forward'), 'wide')
      + sec('on', 'g statement suit', `${H(e.h)}${P(e)}${pic('st-suit', 'The suit screen with the time to turn back', 'one')}${pic('wrist', 'The same time on the arm of the suit', 'two')}${cap(e)}${note(e)}`);
  },
  home(c) {
    const [a, b, d] = c.blocks;
    return opener(c)
      + bleed('ink-day', 'The e-ink panel on the nightstand by day')
      + statement('off', a)
      + bleed('ink-night', 'The panel at night', a.cap, 'off')
      + sticky('on', b, pic('ink-shoe', 'A shelf label beside a running shoe') + pic('label', 'The label: 342 km total, 457 km left'), 'wide')
      + sec('off', 'g statement watch', `${H(d.h)}${P(d)}${pic('ga-recovery', 'Recovery screen')}${pic('ga-training', 'Training screen')}${pic('ga-load', 'Training load screen')}${cap(d)}`);
  },
  agents(c) {
    const [a, b] = c.blocks;
    return opener(c)
      + sec('off', 'g statement desk', `${H(a.h)}${P(a)}<picture>${pic('desk', 'The order desk: sources, checks and one decision to approve', 'wide-only')}${pic('desk-m', 'The order desk on a phone', 'phone-only')}</picture>${cap(a)}`)
      + sticky('on', b, pic('chrona', 'Chrona suggests a birthday brunch and sends the invite', 'card'), 'flip');
  },
  early(c) {
    const b = c.blocks[0];
    return opener(c)
      + statement('off', b)
      + [['Genki Sushi', 'ap-genki', 'queue'], ['Foodhall', 'ap-foodhall', 'self-service grocery'], ['Summarecon Malls', 'ap-mall', 'points'], ['MATA2', 'ap-mata', 'cinema ticket']]
        .map(([name, id, what], i) => sec(i % 2 ? 'off' : 'on', 'g app', `${H(name)}${pic(id, `${name} ${what} screens`)}${i === 3 ? cap(b) : ''}`)).join('');
  }
};

DIR.sentence = {
  name: 'Sentence',
  font: ['500 40px "Familjen Grotesk"', '600 40px "Familjen Grotesk"'],
  html: () => `<div class="sn">
    <div class="bg"></div>
    <header class="line"><p class="me">Denny Ryanto</p><div class="acts"><button class="all">Unfold everything</button><button class="again" disabled>Start again</button><button class="write">Write to me</button></div></header>
    <main class="stage"><h1 class="s"></h1></main>
    <div class="ghosts" aria-hidden="true"></div>
    <p class="vh" role="status"></p>
  </div>`,

  start(root) {
    const sn = root.querySelector('.sn'), s = sn.querySelector('.s'), bg = sn.querySelector('.bg'), ghosts = sn.querySelector('.ghosts'),
      again = sn.querySelector('.again'), all = sn.querySelector('.all'), stage = sn.querySelector('.stage'), line = sn.querySelector('.line');
    const units = new Map(), calls = new Set();
    let open = new Set(), stack = [], theme = 'root', F = 100, limit = Infinity, opening = null, view = null, afterClose = null;
    const later = (t, fn) => { const c = gsap.delayedCall(t, () => { calls.delete(c); fn(); }); calls.add(c); };
    bin.push(() => { calls.forEach(c => c.kill()); gsap.killTweensOf([...root.querySelectorAll('*')]); });

    const paint = (el, name) => { el.style.setProperty('--g', THEMES[name][0]); el.style.setProperty('--i', THEMES[name][1]); };
    paint(sn, theme); bg.style.background = document.body.style.background = THEMES.root[0];

    /* ----- building the DOM from the model, reusing word elements ----- */
    function unit(u) {
      let el = units.get(u.k);
      if (!el) { el = document.createElement('span'); el.dataset.k = u.k; el.className = 'w'; units.set(u.k, el); el._new = true; }
      el.classList.toggle('pic', !!u.img);
      let html;
      if (u.img) {
        html = tile(u.img, u.go);
      } else html = `<span class="t">${u.t}${u.arrow ? ARROW : ''}</span>${u.p ? `<span class="p">${u.p}</span>` : ''}${u.dot ? '<button class="dot" data-open="contact" aria-label="Contact" aria-expanded="false"><i></i></button>' : ''}`;
      if (el._html !== html) { el.innerHTML = html; el._html = html; }
      return el;
    }
    function render() {
      const groups = sentence(open), frag = document.createDocumentFragment(), keep = new Set();
      let n = 0;
      groups.forEach(g => {
        const words = g.words.filter(() => n++ < limit);
        if (!words.length) return;
        let box = frag;
        if (g.kind) {
          box = document.createElement(g.kind === 'link' ? 'a' : 'span');
          box.className = 'door ' + g.kind;
          if (g.kind === 'link') { box.href = g.href; if (g.ext) { box.target = '_blank'; box.rel = 'noopener'; } }
          else {
            box.tabIndex = 0; box.setAttribute('role', 'button');
            if (g.kind === 'case') box.dataset.case = g.id;
            else { box.dataset[g.kind] = g.id; box.setAttribute('aria-expanded', g.kind === 'fold'); }
          }
          frag.append(box);
        }
        words.forEach((u, i) => {
          if (g.kind === 'case') u.arrow = i === words.length - 1;
          const el = unit(u); keep.add(u.k);
          el.classList.toggle('j', !!g.kind && i < words.length - 1 && !u.p && !u.glue);
          box.append(el);
          const gap = u.glue ? document.createElement('wbr') : ' ';
          (i < words.length - 1 ? box : frag).append(gap);
        });
      });
      s.replaceChildren(frag);
      units.forEach((el, k) => { if (!keep.has(k)) units.delete(k); });
    }

    /* ----- fit: the largest size at which the text stays inside the window ----- */
    function fit() {
      const cs = getComputedStyle(stage), avail = innerHeight - parseFloat(cs.paddingTop) - parseFloat(cs.paddingBottom),
        min = innerWidth < 600 ? 22 : 26, max = innerWidth * .24;
      const fits = (f, lh, ls) => { s.style.cssText = `font-size:${f}px;line-height:${lh};letter-spacing:${ls}em`; return s.offsetHeight <= avail + 1 && s.scrollWidth <= s.clientWidth + 1; };
      let best = {f: 0};
      for (const ls of [-.042, -.032, -.022]) {
        const lh = 1.04;
        let lo = min, hi = max;
        for (let i = 0; i < 11; i++) { const m = (lo + hi) / 2; fits(m, lh, ls) ? lo = m : hi = m; }
        if (lo > best.f + .5) best = {f: lo, ls, lh};
      }
      F = Math.floor(best.f * 10) / 10;
      let lh = F <= min + .2 ? 1.16 : best.lh;
      const fitted = fits(F, lh, best.ls);
      if (fitted) {
        /* take up what is left of the height with a little more leading */
        const lines = Math.round(s.offsetHeight / (F * lh)), want = Math.min(avail / (lines * F), lh + .1);
        if (want > lh && fits(F, want, best.ls)) lh = want; else fits(F, lh, best.ls);
      }
      /* an underline bridges the space to the next word, except where the line breaks */
      s.querySelectorAll('.w.j').forEach(el => el.classList.toggle('eol', el.nextElementSibling?.offsetTop > el.offsetTop + el.offsetHeight / 2));
    }

    const topic = () => stack.length ? THEME_OF[stack[stack.length - 1]] : 'root';

    /* ----- the reflow ----- */
    function apply({from = null, anchor = null, animate = true, dur = .9} = {}) {
      animate = animate && !REDUCE;
      const next = topic(), was = theme, turn = next !== was;
      const first = new Map();
      units.forEach((el, k) => { if (el.isConnected) first.set(k, {r: el.getBoundingClientRect(), h: el.offsetHeight, f: F, o: +getComputedStyle(el).opacity, el}); });
      const origin = from || {x: innerWidth / 2, y: innerHeight / 2};
      const els = () => [...units.values()];
      gsap.killTweensOf(els()); gsap.set(els(), {clearProps: 'transform,opacity'});
      const oldF = F;
      render(); fit();
      if (anchor && units.has(anchor) && first.has(anchor)) scrollBy(0, units.get(anchor).getBoundingClientRect().top - first.get(anchor).r.top);
      else if (!anchor) scrollTo(0, 0);
      theme = next;
      if (turn) flood(was, next, origin, animate);
      if (!animate) { ghosts.replaceChildren(); return state(); }

      /* words that leave fall back into the phrase that was clicked */
      first.forEach((o, k) => {
        if (units.has(k)) return;
        const g = o.el; g.removeAttribute('data-k'); paint(g, was);
        g.style.cssText += `;position:fixed;left:${o.r.left}px;top:${o.r.top}px;margin:0;font-size:${oldF}px;line-height:${o.h}px;height:${o.h}px;letter-spacing:-.032em`;
        ghosts.append(g);
        if (o.r.bottom < 0 || o.r.top > innerHeight) return g.remove();
        gsap.to(g, {x: origin.x - o.r.left - o.r.width / 2, y: origin.y - o.r.top - o.r.height / 2, scale: .05, opacity: 0, duration: .42, ease: 'power3.in', overwrite: true, onComplete: () => g.remove()});
      });
      /* a wave: lines further from the clicked phrase start later, and all finish together */
      const lh = parseFloat(s.style.lineHeight) * F, rects = new Map([...units].map(([k, el]) => [k, el.getBoundingClientRect()]));
      const far = r => Math.round(Math.abs(r.top + r.height / 2 - origin.y) / lh);
      const most = Math.max(1, ...[...rects.values()].filter(r => r.bottom > 0 && r.top < innerHeight).map(far));
      const spread = Math.min(dur * .38, most * .07), span = dur - spread;
      let fresh = 0;
      units.forEach((el, k) => {
        const r = rects.get(k), o = first.get(k), delay = Math.min(far(r), most) / most * spread;
        if (o) {
          const sc = (o.r.height / o.h) * o.f / F || 1;
          gsap.fromTo(el, {x: o.r.left - r.left, y: o.r.top - r.top, scale: sc, opacity: o.o, transformOrigin: '0 0'}, {x: 0, y: 0, scale: 1, opacity: 1, duration: span, delay, ease: liquid, clearProps: 'transform,opacity'});
        } else {
          gsap.fromTo(el, {x: origin.x - r.left - r.width * .08, y: origin.y - r.top - r.height * .08, scale: .16, opacity: 0, transformOrigin: '0 0'},
            {x: 0, y: 0, scale: 1, opacity: 1, duration: span, delay: delay + Math.min(.06, fresh++ * .004), ease: liquid, clearProps: 'transform,opacity'});
        }
      });
      state();
    }

    /* the new ground grows from the clicked phrase; each word changes ink as the edge reaches it */
    function flood(was, next, o, animate) {
      const [g] = THEMES[next];
      paint(sn, next);
      if (!animate) { sn.querySelectorAll('.flood').forEach(e => e.remove()); bg.style.background = document.body.style.background = g; units.forEach(el => { el.style.removeProperty('--g'); el.style.removeProperty('--i'); }); return; }
      const R = Math.hypot(Math.max(o.x, innerWidth - o.x), Math.max(o.y, innerHeight - o.y)) + 4, D = .8, ease = gsap.parseEase('power2.inOut');
      const f = document.createElement('div'); f.className = 'flood'; f.style.background = g;
      sn.insertBefore(f, line);
      const at = d => { const t = clamp(d / R); let lo = 0, hi = 1; for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2; ease(m) < t ? lo = m : hi = m; } return lo * D; };
      const targets = [...units.values(), ...line.querySelectorAll('.me, button'), line];
      targets.forEach(el => {
        const old = el.style.getPropertyValue('--i') ? null : was;
        if (old) paint(el, old);
        const r = el.getBoundingClientRect(), tr = el === line ? {left: 0, top: 0, width: innerWidth, height: 56} : r;
        el._flip?.kill();
        el._flip = gsap.delayedCall(at(Math.hypot(tr.left + tr.width / 2 - o.x, tr.top + tr.height / 2 - o.y)), () => { el.style.removeProperty('--g'); el.style.removeProperty('--i'); });
        calls.add(el._flip);
      });
      gsap.fromTo(f, {clipPath: `circle(0px at ${o.x}px ${o.y}px)`}, {clipPath: `circle(${R}px at ${o.x}px ${o.y}px)`, duration: D, ease: 'power2.inOut', onComplete: () => {
        if (theme === next) { bg.style.background = document.body.style.background = g; }
        let p = f.previousElementSibling; while (p && p.classList.contains('flood')) { const q = p.previousElementSibling; p.remove(); p = q; }
        f.remove();
      }});
    }

    function state() {
      again.disabled = !open.size;
      all.disabled = ORDER.every(i => open.has(i));
      sn.classList.toggle('long', s.offsetHeight + parseFloat(getComputedStyle(stage).paddingTop) + parseFloat(getComputedStyle(stage).paddingBottom) > innerHeight + 4);
    }

    function toggle(id, el, keyboard) {
      skip();
      const r = el.getClientRects()[0] || el.getBoundingClientRect(), unitEl = el.closest('.w') || el.querySelector('.w'), key = unitEl?.dataset.k;
      const from = {x: r.left + Math.min(r.width / 2, 60), y: r.top + r.height / 2};
      const unfold = !open.has(id);
      if (unfold) { open.add(id); stack.push(id); }
      else {
        const gone = new Set([id]);
        ORDER.forEach(k => { if (gone.has(PARENT[k])) gone.add(k); });
        gone.forEach(k => open.delete(k)); stack = stack.filter(k => !gone.has(k));
      }
      apply({from, anchor: id === 'contact' ? null : key});
      if (id === 'contact' && unfold && sn.classList.contains('long')) units.get('am0').scrollIntoView({block: 'center'});
      if (keyboard) (s.querySelector(`[data-${unfold ? 'fold' : 'open'}="${id}"]`))?.focus({preventScroll: true});
      sn.querySelector('[role=status]').textContent = s.textContent.replace(/\s+/g, ' ');
    }

    function everything(state_, el) {
      skip();
      const r = el.getBoundingClientRect(), from = {x: r.left + r.width / 2, y: r.top + r.height / 2};
      open = new Set(state_ ? ORDER : []); stack = [];
      apply({from, dur: .9});
      sn.querySelector('[role=status]').textContent = s.textContent.replace(/\s+/g, ' ');
    }

    /* ----- opening: the sentence sets itself, word by word ----- */
    function intro() {
      if (REDUCE) { render(); fit(); return state(); }
      limit = 1; render(); fit();
      const first = units.get('i0');
      gsap.fromTo(first, {scale: .06, transformOrigin: '0 100%'}, {scale: 1, duration: .42, ease: liquid});
      const total = sentence(open).reduce((n, g) => n + g.words.length, 0);
      opening = gsap.timeline({delay: .3});
      for (let n = 2; n <= total; n++) opening.call(() => { limit = n; const k = sentence(open).flatMap(g => g.words)[n - 2].k, r = units.get(k).getBoundingClientRect(); apply({from: {x: r.right, y: r.top + r.height / 2}, dur: .6}); if (n === total) { limit = Infinity; opening = null; } }, null, (n - 2) * .12);
    }
    function skip() {
      if (!opening && limit === Infinity) return;
      opening?.kill(); opening = null; limit = Infinity; ghosts.replaceChildren();
      apply({animate: false});
    }
    let skipped = false;
    ['pointerdown', 'keydown', 'wheel', 'touchstart'].forEach(t => on(window, t, () => { skipped = limit !== Infinity; if (skipped) skip(); }, {capture: true, passive: true}));
    bin.push(() => opening?.kill());

    /* ----- case view ----- */
    const fitTitle = el => {
      const box = el.parentElement, cs = getComputedStyle(box), w = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight),
        maxH = innerHeight * (el.dataset.h || (innerWidth < 800 ? .44 : .5));
      let lo = 30, hi = Math.min(innerWidth * .19, 300);
      el.style.width = w + 'px';
      for (let i = 0; i < 11; i++) { const m = (lo + hi) / 2; el.style.fontSize = m + 'px'; el.offsetHeight <= maxH && el.scrollWidth <= w + 1 ? lo = m : hi = m; }
      el.style.fontSize = Math.floor(lo) + 'px';
    };
    const splitWords = el => { el.innerHTML = el.textContent.split(/(?<!\bA) /).map(t => `<span class="x">${t}</span>`).join(' '); return [...el.children]; };
    const rectOf = el => {
      if (!el) return null;
      const list = el.classList.contains('door') ? [...el.querySelectorAll('.t')] : [el], rs = list.map(x => x.getBoundingClientRect()).filter(r => r.width);
      if (!rs.length) return null;
      const l = Math.min(...rs.map(r => r.left)), t = Math.min(...rs.map(r => r.top));
      return {left: l, top: t, right: Math.max(...rs.map(r => r.right)), bottom: Math.max(...rs.map(r => r.bottom)), words: rs};
    };
    const inset = r => `inset(${r.top}px ${Math.max(0, innerWidth - r.right)}px ${Math.max(0, innerHeight - r.bottom)}px ${r.left}px)`;

    const miniature = (title, words, to) => {
      const rs = words.map(w => w.getBoundingClientRect()), l = Math.min(...rs.map(r => r.left)), t = Math.min(...rs.map(r => r.top)),
        W = Math.max(...rs.map(r => r.right)) - l, H = Math.max(...rs.map(r => r.bottom)) - t,
        k = Math.min((to.right - to.left) / W, (to.bottom - to.top) / H),
        x = (to.left + to.right - W * k) / 2, y = (to.top + to.bottom - H * k) / 2;
      return rs.map(r => ({x: x + (r.left - l) * k - r.left, y: y + (r.top - t) * k - r.top, scale: k}));
    };

    function buildCase(id) {
      const i = CASES.findIndex(c => c.id === id), c = CASES[i], n = CASES[(i + 1) % CASES.length], t = THEMES[CASE_THEME[id]], nt = THEMES[CASE_THEME[n.id]];
      const el = document.createElement('div');
      el.className = 'sheet sheet-' + id;
      el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true'); el.setAttribute('aria-label', c.name);
      el.style.setProperty('--a', t[0]); el.style.setProperty('--b', t[1]);
      el.innerHTML = `<div class="bar"><button class="back">Back to the sentence</button><p>${c.name}</p><button class="talk">Write to me</button></div>
        <article>${LAYOUT[id](c)}</article>
        <button class="next" data-next="${n.id}" style="--ng:${nt[0]};--ni:${nt[1]}"><span class="small">Next: ${n.name}</span><span class="title" data-h=".46">${n.title}</span></button>
        <footer class="g contact"><p class="lead">${ABOUT.seek}</p><a class="mail" href="${ABOUT.mailto}">Write to me</a><div class="more"><a href="${ABOUT.linkedin}" target="_blank" rel="noopener">LinkedIn</a><a href="${ABOUT.cv}" target="_blank" rel="noopener">Resume</a></div><a class="addr" href="${ABOUT.mailto}">${ABOUT.mail}</a><button class="back">Back to the sentence</button></footer>`;
      return el;
    }

    /* headings and pictures inside a case come together as they arrive, the same way the sentence does */
    function wire(el) {
      const offs = [], listen = (t, e, f, o) => { t.addEventListener(e, f, o); offs.push(() => t.removeEventListener(e, f, o)); };
      const drag = el.querySelector('.drag');
      if (drag) listen(drag.querySelector('input'), 'input', e => drag.style.setProperty('--x', e.target.value + '%'));

      /* the bar takes the colours of whatever section is under it */
      const bar = el.querySelector('.bar'), bands = [...el.querySelectorAll('article > :is(section, header), .track, .next, .contact')];
      const tint = () => {
        const under = el.scrollTop > 4 && bands.filter(b => b.getBoundingClientRect().top <= 56).pop();
        const cs = under && getComputedStyle(under);
        bar.style.background = cs ? (cs.backgroundColor === 'rgba(0, 0, 0, 0)' ? getComputedStyle(el).backgroundColor : cs.backgroundColor) : '';
        bar.style.color = cs ? cs.color : '';
      };

      /* everything driven by scroll, each with its own progress from 0 to 1 */
      const scrubs = [tint];
      const scrub = (sel, fn) => el.querySelectorAll(sel).forEach(n => scrubs.push(() => {
        const r = n.getBoundingClientRect(), from = innerHeight * .55, to = Math.min(56 - (r.height - innerHeight) * .7, innerHeight * .2);
        fn(REDUCE ? 1 : clamp((from - r.top) / (from - to)), n);
      }));
      scrub('.count', (p, n) => n.querySelectorAll('.hundred i').forEach((c, i) => c.classList.toggle('on', i < Math.round(p * 72))));
      scrub('.routes', (p, n) => n.querySelectorAll('.lane').forEach(l => {
        const stop = +l.style.getPropertyValue('--stop'), run = Math.min(clamp(p / .75), stop);
        l.style.setProperty('--run', run);
        l.style.setProperty('--fill', stop === 1 ? clamp((p - .75) / .25) : 0);
        l.classList.toggle('hit', stop < 1 && run >= stop);
      }));
      const track = el.querySelector('.track');
      if (track && !REDUCE) {
        const frames = [...track.querySelectorAll('img')];
        scrubs.push(() => {
          const r = track.getBoundingClientRect(), p = clamp(-r.top / (r.height - innerHeight)) * 3;
          frames.forEach((f, i) => { const k = i ? clamp((p - i + 1) * 1.6 - .3) : 1; f.style.clipPath = `inset(${(1 - k) * 100}% 0 0 0)`; });
        });
      }
      const run = () => scrubs.forEach(f => f());
      listen(el, 'scroll', run, {passive: true}); run();

      const field = el.querySelector('.field');
      if (field && !REDUCE) {
        const cells = [...field.children];
        gsap.set(cells, {scale: 0});
        const seen = new IntersectionObserver(es => {
          if (!es.some(e => e.isIntersecting)) return;
          seen.disconnect();
          gsap.to(cells, {scale: 1, duration: .8, ease: liquid, delay: i => cells[i].dataset.f * .16 + i * .006, clearProps: 'transform'});
        }, {root: el, rootMargin: '0px 0px -20% 0px'});
        seen.observe(field);
        offs.push(() => seen.disconnect());
      }
      if (!REDUCE) {
        const io = new IntersectionObserver(es => es.forEach(e => {
          if (!e.isIntersecting) return;
          io.unobserve(e.target);
          const words = e.target._words, box = e.target.getBoundingClientRect();
          words.forEach((w, i) => gsap.fromTo(w, {x: box.left - w.getBoundingClientRect().left, y: box.top - w.getBoundingClientRect().top, scale: .18, opacity: 0, transformOrigin: '0 0'}, {x: 0, y: 0, scale: 1, opacity: 1, duration: 1, delay: i * .035, ease: liquid, clearProps: 'all'}));
        }), {root: el, rootMargin: '0px 0px -12% 0px'});
        el.querySelectorAll('.set').forEach(h => { h._words = splitWords(h); h._words.forEach(w => w.style.opacity = 0); io.observe(h); });
        offs.push(() => io.disconnect());
      }
      return () => { offs.forEach(f => f()); gsap.killTweensOf(el.querySelectorAll('*')); };
    }

    const lock = v => {
      document.documentElement.style.overflow = v ? 'hidden' : '';
      [stage, line].forEach(e => e.inert = v);
    };

    /* door: the element the case grows out of */
    function openCase(id, door, {push = true} = {}) {
      skip();
      const prev = view, from = rectOf(door);
      const fromDoor = !door?.classList.contains('next');
      const el = buildCase(id);
      sn.append(el);
      lock(true);
      if (prev) { prev.el.inert = true; prev.off(); }
      view = {id, el, off: () => {}, door: prev ? prev.door : door, back: prev ? prev.back : door?.classList.contains('door') ? door : s.querySelector(`.door[data-case="${id}"]`), pushed: prev ? prev.pushed : false, y: prev ? prev.y : scrollY};
      try {
        if (push && !view.pushed) { history.pushState({sn: id}, '', '#sentence/' + id); view.pushed = true; }
        else history.replaceState({sn: id}, '', '#sentence/' + id);
      } catch (e) {}
      const title = el.querySelector('.hero .title');
      const words = splitWords(title);
      fitTitle(title); fitTitle(el.querySelector('.next .title'));
      const v = view;
      const settle = () => { prev?.el.remove(); if (view === v) v.off = wire(el); };
      title.focus({preventScroll: true});
      if (REDUCE || !from) return settle();
      gsap.fromTo(el, {clipPath: inset(from)}, {clipPath: 'inset(0px 0px 0px 0px)', duration: .9, ease: grow, clearProps: 'clipPath', onComplete: settle});
      if (fromDoor) {
        el.classList.add('pre');
        later(.5, () => el.classList.remove('pre'));
      }
      /* the headline starts as a miniature inside the door, lines intact, and unrolls from there */
      miniature(title, words, from).forEach((m, i) => gsap.fromTo(words[i], {...m, transformOrigin: '0 0'}, {x: 0, y: 0, scale: 1, duration: 1.05, delay: .06 + i * .03, ease: liquid, clearProps: 'transform'}));
      gsap.from(el.querySelectorAll('.hero .lead, .hero .meta li, .hero .phone'), {y: innerHeight * .35, duration: 1.1, delay: .22, stagger: .03, ease: liquid, clearProps: 'transform'});
    }

    const inViewOf = el => el.scrollTop < innerHeight * .6;
    function closeCase() {
      const v = view;
      if (!v) return;
      view = null;
      v.off();
      if (afterClose) { const then = afterClose; afterClose = null; later(REDUCE ? .02 : .75, then); }
      lock(false);
      scrollTo(0, v.y);
      /* return to the door of the case being read, if it is in the sentence */
      const door = s.querySelector(`.door[data-case="${v.id}"]`) || (v.back?.isConnected ? v.back : null);
      const el = v.el;
      el.inert = true;
      const focus = () => (door || s.querySelector('.door'))?.focus({preventScroll: true});
      if (door) door.scrollIntoView({block: 'nearest'});
      const to = rectOf(door);
      if (REDUCE || !to) { el.remove(); return focus(); }
      el.querySelectorAll('.bar, .next').forEach(e => e.style.visibility = 'hidden');
      if (inViewOf(el)) el.classList.add('pre');
      const title = el.querySelector('.hero .title'), words = [...title.children], inView = inViewOf(el);
      gsap.killTweensOf([el, ...words]);
      if (inView) {
        gsap.set(words, {x: 0, y: 0, scale: 1, transformOrigin: '0 0'});
        miniature(title, words, to).forEach((m, i) => gsap.to(words[i], {...m, duration: .75, ease: grow}));
      }
      else gsap.to(el.querySelector('article'), {opacity: 0, duration: .3});
      gsap.fromTo(el, {clipPath: 'inset(0px 0px 0px 0px)'}, {clipPath: inset(to), duration: .8, ease: grow, onComplete: () => el.remove()});
      gsap.to(el, {opacity: 0, duration: .18, delay: .62});
      focus();
    }
    function leave() {
      if (!view) return;
      if (view.pushed && history.state?.sn) history.back();
      else { closeCase(); try { history.replaceState(null, '', '#sentence'); } catch (e) {} }
    }
    on(window, 'popstate', () => {
      const id = history.state?.sn;
      if (!id) { closeCase(); try { history.replaceState(null, '', '#sentence'); } catch (e) {} }
      else if (!view) openCase(id, s.querySelector(`.door[data-case="${id}"]`), {push: false});
    });
    bin.push(() => view?.off());

    /* ----- input ----- */
    const act = (t, keyboard) => {
      const c = t.closest('[data-case]');
      if (c) return openCase(c.dataset.case, c.classList.contains('tile') ? c.closest('.w') : c), true;
      const o = t.closest('[data-open], [data-fold]');
      if (o) return toggle(o.dataset.open || o.dataset.fold, o, keyboard), true;
      return false;
    };
    /* what the pointer meant: while words are moving, the door drawn under it, or the nearest within 40px */
    function aim(e) {
      const flying = [...units.values()].some(u => gsap.isTweening(u));
      const faint = n => { const w = n.closest('.w'); return !!w && +getComputedStyle(w).opacity < .6; };
      let direct = e.target.closest('.door, .dot, .tile');
      if (direct && flying && faint(e.target)) direct = null;
      if (!flying) return direct;
      let best = null, min = 40;
      s.querySelectorAll('.door .w, .dot, .tile').forEach(n => {
        if (faint(n)) return;
        const r = n.getBoundingClientRect(), d = Math.hypot(Math.max(r.left - e.clientX, 0, e.clientX - r.right), Math.max(r.top - e.clientY, 0, e.clientY - r.bottom));
        if (d < min || (!d && !min)) { min = d; best = n; }
      });
      return best && (best.matches('.dot, .tile') ? best : best.closest('.door'));
    }
    let held = null, swallow = false;
    const fire = hit => {
      swallow = true;
      if (hit.matches('a')) hit.click(), swallow = true;
      else act(hit, false);
    };
    /* a swallowed click may never arrive (the word has moved), so every new press starts clean */
    on(window, 'pointerdown', () => { swallow = false; held = null; }, {capture: true});
    on(s, 'pointerdown', e => {
      if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || skipped) return;
      const hit = aim(e);
      if (!hit || (hit.matches('a') && hit.contains(e.target))) return;
      /* a finger may be starting a scroll, so touch acts on release */
      if (e.pointerType === 'mouse') { e.preventDefault(); fire(hit); }
      else held = {hit, x: e.clientX, y: e.clientY, id: e.pointerId};
    });
    on(window, 'pointerup', e => {
      const h = held; held = null;
      if (h && h.id === e.pointerId && Math.hypot(e.clientX - h.x, e.clientY - h.y) < 10) fire(h.hit);
    });
    on(window, 'pointercancel', () => held = null);
    on(window, 'click', e => {
      if (swallow && e.isTrusted && e.detail) { swallow = false; e.preventDefault(); e.stopPropagation(); }
    }, {capture: true});
    on(sn, 'click', e => {
      const t = e.target, key = e.detail === 0;
      if (t.closest('.sheet')) {
        if (t.closest('.back')) return leave();
        const n = t.closest('.next'); if (n) return openCase(n.dataset.next, n);
        if (t.closest('.talk')) {
          /* close first, then unfold the contact phrase where all three ways to reach him are */
          afterClose = () => {
            if (!open.has('contact')) toggle('contact', sn.querySelector('.write'), false);
            else units.get('am0').scrollIntoView({block: 'center'});
            s.querySelector('.door.link')?.focus({preventScroll: true});
          };
          leave();
        }
        return;
      }
      if (act(t, key)) return;
      if (t.closest('.all')) return everything(true, all);
      if (t.closest('.again')) return everything(false, again);
      const w = t.closest('.write');
      if (w) {
        if (!open.has('contact')) return toggle('contact', w, key);
        const am = units.get('am0'); am.scrollIntoView({block: 'center', behavior: REDUCE ? 'auto' : 'smooth'}); s.querySelector('.door.link')?.focus({preventScroll: true});
      }
    });
    on(window, 'keydown', e => {
      if (e.key === 'Escape') return leave();
      const d = e.target.closest?.('.s [role=button]');
      if (d && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); d.click(); }
    });
    /* one door lights as a whole, across all its words and lines */
    const hot = (e, v) => e.target.closest?.('.door')?.classList.toggle('hot', v);
    on(s, 'pointerover', e => hot(e, true));
    on(s, 'pointerout', e => { if (e.relatedTarget?.closest?.('.door') !== e.target.closest('.door')) hot(e, false); });

    let raf = 0, size = innerWidth + 'x' + innerHeight;
    on(window, 'resize', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => {
      const now = innerWidth + 'x' + innerHeight;
      if (now === size) return;
      size = now; skip(); apply({animate: false, anchor: 'none'});
      view?.el.querySelectorAll('.title').forEach(fitTitle);
    }); });
    bin.push(() => cancelAnimationFrame(raf));

    intro();
  },

  notes: {
    story: 'The whole portfolio is one sentence that always fills the window. A visitor reads as much of it as they ask for: underlined phrases unfold into more words, solid phrases open a case.',
    build: 'Every word is its own element. On each change the type size is searched again to fit the window, and each word travels from where it was to where it now belongs. The ground colour follows the last phrase opened, taken from that product.',
    watch: 'Open a few phrases, then use Unfold everything. Open a solid phrase and see its words become the headline.'
  }
};
