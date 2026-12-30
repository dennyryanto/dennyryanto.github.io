const sw = document.querySelector('.sw'), dlg = document.getElementById('notes'), KEYS = Object.keys(DIR), NUM = {sentence: 7, size: 8, dial: 9}; let now, run = 0, ctx;
sw.innerHTML = KEYS.map(k => `<button data-k="${k}" aria-pressed="false">${NUM[k]} ${DIR[k].name}</button>`).join('') + '<button class="n">Notes</button>';
async function show(k) {
 const me = ++run; if (!DIR[k]) k = KEYS[0]; bin.reverse().forEach(f => { try { f(); } catch (e) { console.error(e); } }); bin = []; ctx?.revert(); ScrollTrigger.getAll().forEach(t => t.kill()); document.body.classList.remove('ready'); document.body.removeAttribute('style'); document.documentElement.removeAttribute('style'); site.removeAttribute('style'); now = k; sw.querySelectorAll('[data-k]').forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k));
 document.body.dataset.o = k; site.innerHTML = DIR[k].html(); scrollTo(0, 0); await Promise.all((DIR[k].font || []).map(f => document.fonts.load(f))).catch(() => {}); await document.fonts.ready; if (me !== run) return;
 ctx = gsap.context(() => DIR[k].start(site), site); document.body.classList.add('ready'); try { history.replaceState(null, '', '#' + k); } catch (e) {}
}
sw.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (e.detail) b.blur(); if (b.dataset.k) return show(b.dataset.k); const o = DIR[now], n = o.notes; dlg.innerHTML = `<h2 id="nt">${NUM[now]} ${o.name}</h2><p>${n.story}</p><p><b>How it is made:</b> ${n.build}</p><p><b>Watch for:</b> ${n.watch}</p><button class="x">Close</button>`; dlg.showModal(); });
dlg.addEventListener('click', e => { if (e.target === dlg || e.target.closest('.x')) dlg.close(); });
addEventListener('keydown', e => { if (e.metaKey || e.ctrlKey || e.altKey || dlg.open || /INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return; const k = KEYS.find(k => String(NUM[k]) === e.key); if (k) show(k); });
show(location.hash.slice(1));
