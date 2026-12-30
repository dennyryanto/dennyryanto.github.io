const site = document.getElementById('site'), pick = document.querySelector('.pick'), why = document.getElementById('why'), keys = Object.keys(OPT);
let now, ctx, run = 0;
pick.innerHTML = keys.map((k, i) => `<button data-k="${k}" aria-pressed="false">${i + 1} ${OPT[k].name}</button>`).join('') + '<button class="why">About</button>';
function openCase(id, scroll) {
 const b = site.querySelector(`[data-open="${id}"]`); if (!b) return; const a = b.closest('[data-case]'), solo = a.hasAttribute('data-solo'), on = solo ? true : !a.classList.contains('on');
 if (scroll && a.classList.contains('on') && !solo) { b.scrollIntoView({behavior: 'smooth', block: 'start'}); return; }
 if (solo) site.querySelectorAll('[data-solo]').forEach(x => { const y = x === a; x.classList.toggle('on', y); x.querySelector('.open').setAttribute('aria-expanded', y); });
 else { a.classList.toggle('on', on); b.setAttribute('aria-expanded', on); const t = b.querySelector('.t0'); if (t) { t.hidden = on; b.querySelector('.t1').hidden = !on; } }
 if (on) mountDraws(a); setTimeout(() => { L.ScrollTrigger.refresh(); if (scroll) a.scrollIntoView({behavior: REDUCE ? 'auto' : 'smooth', block: 'start'}); }, 560);
}
function mountDraws(root) { root.querySelectorAll('canvas[data-stack]:not([data-on])').forEach(c => { c.dataset.on = 1; const p = OPT[now].pal; STACK.mount(c, {pad: [.04, .04], palette: () => p}); }); }
async function show(k, keep) {
 const me = ++run; if (!OPT[k]) k = keys[0]; if (ctx) ctx.revert(); live.forEach(f => f()); live = []; gsap.killTweensOf('*');
 now = k; pick.querySelectorAll('[data-k]').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k)); pick.querySelector(`[data-k=${k}]`).scrollIntoView({block: 'nearest', inline: 'center'});
 document.body.dataset.o = k; site.style.cursor = ''; site.innerHTML = OPT[k].html(); scrollTo(0, 0);
 await Promise.all(OPT[k].font.map(f => document.fonts.load(f))).catch(() => {}); await document.fonts.ready; if (me !== run) return;
 fitAll(site); ctx = gsap.context(() => OPT[k].start(site), site); lazy(); L.ScrollTrigger.refresh(); document.body.classList.add('ready');
 try { history.replaceState(null, '', '#' + k); } catch (e) {}
}
// drawings outside a closed case start when they come near
let io; function lazy() { io?.disconnect(); io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { io.unobserve(e.target); mountDraws(e.target.parentElement); } }), {rootMargin: '200px'}); site.querySelectorAll('canvas[data-stack]').forEach(c => { if (!c.closest('.more') && !c.closest('[data-solo]:not(.on)')) io.observe(c); }); }
pick.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.k) return show(b.dataset.k);
 const o = OPT[now], w = o.why; why.innerHTML = `<h2 id="why-t">${keys.indexOf(now) + 1} ${o.name}</h2><p>${w.text}</p><p><b>Works for you because:</b> ${w.good}</p><p><b>Watch for:</b> ${w.risk}</p><p><b>Type:</b> ${w.type}<br><b>Built with:</b> ${w.tech}</p><h3>From your catalogue</h3><ul>${w.refs.map(n => `<li><a href="${REFS[n].u}" target="_blank" rel="noopener">${REFS[n].t}</a>${REFS[n].c ? ', ' + REFS[n].c : ''}</li>`).join('')}</ul><button class="x">Close</button>`; why.showModal(); });
why.addEventListener('click', e => { if (e.target === why || e.target.closest('.x')) why.close(); });
site.addEventListener('click', e => { const b = e.target.closest('[data-open]'); if (b) return openCase(b.dataset.open); const a = e.target.closest('a[href^="#"]'); if (a) { e.preventDefault(); site.querySelector(a.getAttribute('href'))?.scrollIntoView({behavior: REDUCE ? 'auto' : 'smooth'}); } });
addEventListener('keydown', e => { if (!e.metaKey && !e.ctrlKey && !e.altKey && !why.open && e.key >= '1' && e.key <= '6') show(keys[e.key - 1]); });
let rz, lastW = innerWidth; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (innerWidth !== lastW) { lastW = innerWidth; fitAll(site); } }, 150); });
show(location.hash.slice(1));
