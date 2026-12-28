const sw = document.querySelector('.sw'), dlg = document.getElementById('notes'), KEYS = Object.keys(DIR); let now, run = 0, ctx;
sw.innerHTML = KEYS.map((k, i) => `<button data-k="${k}" aria-pressed="false" aria-label="${DIR[k].name}">${i + 1}<i> ${DIR[k].name}</i></button>`).join('') + `<select aria-label="Direction">${KEYS.map((k, i) => `<option value="${k}">${i + 1} ${DIR[k].name}</option>`).join('')}</select><button class="n">Notes</button>`;
async function show(k) {
 const me = ++run; if (!DIR[k]) k = KEYS[0]; bin.reverse().forEach(f => f()); bin = []; ctx?.revert(); document.body.classList.remove('ready'); now = k; sw.querySelectorAll('[data-k]').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k));
 document.body.dataset.o = k; sw.querySelector('select').value = k; site.removeAttribute('style'); site.innerHTML = DIR[k].html(); scrollTo(0, 0); await Promise.all(DIR[k].font.map(f => document.fonts.load(f))).catch(() => {}); await document.fonts.ready; if (me !== run) return;
 ctx = gsap.context(() => {}, site); ctx.add(() => DIR[k].start(site)); L.ScrollTrigger.refresh(); document.body.classList.add('ready'); try { history.replaceState(null, '', '#' + k); } catch (e) {}
}
const REFS = /*REFS*/{};
sw.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (e.detail) b.blur(); if (b.dataset.k) return show(b.dataset.k); const o = DIR[now], n = o.notes, l = r => `<li><a href="${REFS[r].u}" target="_blank" rel="noopener">${REFS[r].t}</a>${REFS[r].c ? ', ' + REFS[r].c : ''}</li>`;
 dlg.innerHTML = `<h2 id="nt">${KEYS.indexOf(now) + 1} ${o.name}</h2><p>${n.story}</p><p><b>How it is made:</b> ${n.build}</p><p><b>Watch for:</b> ${n.watch}</p><h3>Ideas taken from GMUNK</h3><ul>${n.refs.filter(r => r[0] === 'g').map(l).join('')}</ul><h3>From your ui-catalogue</h3><ul>${n.refs.filter(r => r[0] !== 'g').map(l).join('')}</ul><button class="x">Close</button>`; dlg.showModal(); });
sw.querySelector('select').addEventListener('change', e => { show(e.target.value); e.target.blur(); });
dlg.addEventListener('click', e => { if (e.target === dlg || e.target.closest('.x')) dlg.close(); });
addEventListener('keydown', e => { if (!e.metaKey && !e.ctrlKey && !e.altKey && !dlg.open && KEYS[e.key - 1]) show(KEYS[e.key - 1]); });
show(location.hash.slice(1));
