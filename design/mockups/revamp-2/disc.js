const Y0 = 2011, Y1 = 2027, LANES = [ // role, from, to
 ['Lead designer, Appsindo', 2011.5, 2016.72], ['Founder, Dash', 2016.84, 2024.8], ['VP of Design, Lumio', 2016.84, 2024.8], ['On the boards of Dash and Lumio', 2021, 2026.98], ['Product Design Lead, LinkAja', 2021.67, 2023.48], ['Senior Manager, Komunal', 2024.42, 2025.86], ['Independent, with AI agents', 2025.86, 2026.98]];
const STOPS = [
 [2011.7, 'I led design for other people’s products.', 'At Appsindo I took projects from the first idea to delivery.'],
 [2016.95, 'I founded one company and led design at another.', 'Dash takes orders in restaurants. Lumio runs digital signs. I did both for eight years.'],
 [2021.15, 'I joined both boards.', 'Strategy, risk and investors, while I was still running the company.'],
 [2021.9, 'Then I also led design for 70 million people.', 'LinkAja is an Indonesian e-wallet. Once the app could answer people itself, customer service cost up to 80% less.'],
 [2024.6, 'I took on a regulated fintech.', 'At Komunal, three departments moved to one design system and one sprint. Out of every 100 people who start a deposit, 12 more now finish.'],
 [2024.95, 'I stopped running the companies and stayed on their boards.', 'That left more room for design work, and for what came next.'],
 [2025.95, 'I started building alone, with a team of AI agents.', 'I take products from an idea to working software, and coach designers who want to do the same.'],
 [2026.45, 'I designed a restaurant and a space station.', 'Two explorations of one question: how much should the screen decide, and how much should the person?', 'suit'],
 [2026.93, 'Founder, designer and board member, often in the same year.', 'I am Denny Ryanto. I am looking for a Head or AVP of Product Design role in Jakarta. Turn the disc to read the fifteen years behind it.', 0, 1]];
DIR.disc = {name: 'Disc', font: ['400 60px Unbounded', '400 17px Onest'],
 html: () => `<div class="one"><div class="plate"><canvas></canvas></div><header><b>Denny Ryanto</b></header>
  <div class="yr" aria-hidden="true"><span>2026</span></div><div class="rod"><span></span></div>
  <div class="say" aria-live="polite"></div><ul class="roles">${LANES.map(l => `<li>${l[0]}</li>`).join('')}</ul>
  <div class="ctl"><button data-d="-1" aria-label="Earlier">Earlier</button><input type="range" min="2011.5" max="2026.95" step="0.01" value="2026.93" aria-label="Year"><button data-d="1" aria-label="Later">Later</button></div></div>`,
 start: startDisc,
 notes: {story: 'Your career told by its overlaps. Each ring is a role, and its length is how long you held it. Turn the disc and the rings that cross the glass bar light up, so a visitor sees at once that you ran a company, sat on two boards and led design for an e-wallet in the same year.', build: 'One three.js shader draws the disc as light, with colour splitting at the edges. The page does not scroll: drag, scroll, arrow keys or the slider turn it.', watch: 'It sells range and seniority better than craft. The case studies would open from the rings, and that part is not built yet.', refs: ['g1', 'g5', 5, 4, 35, 16, 2]}};
function startDisc(root) {
 const say = root.querySelector('.say'), yr = root.querySelector('.yr span'), rod = root.querySelector('.rod span'), rng = root.querySelector('input'), li = [...root.querySelectorAll('.roles li')], box = root.querySelector('.one'), st = {y: REDUCE ? 2026.93 : 2011.5}; let cur = -1, go = 2026.93, tw;
 const MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
 const paint = () => { const y = st.y, now = y > 2026.9; yr.textContent = Math.floor(y); rod.textContent = now ? 'Now' : MON[Math.floor((y % 1) * 12)] + ' ' + Math.floor(y); li.forEach((e, i) => e.classList.toggle('on', y >= LANES[i][1] && y <= LANES[i][2])); if (document.activeElement !== rng || Math.abs(rng.value - y) > .02) rng.value = y; rng.setAttribute('aria-valuetext', rod.textContent);
  let k = 0; STOPS.forEach((s, i) => { if (y >= s[0] - .16) k = i; }); if (k !== cur) { cur = k; const s = STOPS[k]; say.innerHTML = `${s[4] ? '<h1>' : '<h2>'}${s[1]}${s[4] ? '</h1>' : '</h2>'}<p>${s[2]}</p>${s[3] ? `<img src="${SCREENS[s[3]]}" alt="The suit display for a spacewalk: turn back in 3 hours 6 minutes">` : ''}${s[4] ? contact : ''}`; if (!REDUCE) gsap.fromTo(say.children, {opacity: 0, y: 16}, {opacity: 1, y: 0, duration: .55, stagger: .06, ease: 'power3.out'}); } };
 const to = (y, d = 1.1) => { go = clamp(y, 2011.5, 2026.95); tw?.kill(); if (REDUCE || !d) { st.y = go; paint(); } else tw = gsap.to(st, {y: go, duration: d, ease: 'power3.out', onUpdate: paint}); };
 bin.push(() => tw?.kill()); if (!REDUCE) tw = gsap.to(st, {y: 2026.93, duration: 3.6, delay: .3, ease: 'power3.inOut', onUpdate: paint});
 const step = d => { const b = d > 0 ? STOPS.find(s => s[0] > go + .02) : [...STOPS].reverse().find(s => s[0] < go - .02); if (b) to(b[0], 1.4); };
 root.querySelectorAll('[data-d]').forEach(b => on(b, 'click', () => step(+b.dataset.d))); on(rng, 'input', () => to(+rng.value, .4));
 on(window, 'keydown', e => { if (document.querySelector('dialog[open]') || e.target === rng) return; if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); step(1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); step(-1); } });
 on(box, 'wheel', e => { e.preventDefault(); to(go + clamp(e.deltaY, -90, 90) * .0045, .7); }, {passive: false});
 const plate = root.querySelector('.plate'); let g = null, C = [0, 0]; const ang = e => { const r = plate.getBoundingClientRect(); return Math.atan2(e.clientY - r.top - C[1], e.clientX - r.left - C[0]); };
 on(plate, 'pointerdown', e => { g = ang(e); plate.setPointerCapture(e.pointerId); box.classList.add('drag'); }); on(plate, 'pointermove', e => { if (g === null) return; const a = ang(e); let d = a - g; if (d > Math.PI) d -= 6.2832; if (d < -Math.PI) d += 6.2832; g = a; to(go - d / 5.76 * 16, .35); }); ['pointerup', 'pointercancel'].forEach(k => on(plate, k, () => { g = null; box.classList.remove('drag'); }));
 stage(plate.querySelector('canvas'), 1.75, gl => {
  const u = {R: {value: new L.Vector2()}, c: {value: new L.Vector2()}, y: {value: 2011}, T: {value: 0}, s: {value: 1}, A: {value: LANES.map(l => new L.Vector2(l[1], l[2]))}, on: {value: LANES.map(() => 0)}, tl: {value: new L.Vector2(.5, .1)}, dir: {value: 0}}, sc = new L.Scene(), cam = new L.OrthographicCamera(-.5, .5, .5, -.5, 0, 1), me = new L.Mesh(new L.PlaneGeometry(1, 1), new L.ShaderMaterial({uniforms: u, vertexShader: FULL, depthTest: false, fragmentShader: 'varying vec2 v;' + NOISE + `
   uniform vec2 R,c,tl;uniform float y,T,s,dir;uniform vec2 A[7];uniform float on[7];const float K=.36;
   float arc(vec2 p,float r,float a0,float a1,float w){float a=atan(p.y,p.x),m=(a0+a1)*.5,d=mod(a-m+3.14159,6.28318)-3.14159,e=max(abs(d)-(a1-a0)*.5,0.);return length(vec2(e*r,length(p)-r))-w;}
   void main(){vec2 q=(v*R-c)/s;vec3 col=vec3(.655,.672,.68);col+=(.07*(v.y-.5));vec3 glow=vec3(0),core=vec3(0);float dark=0.;
   float sx=1./cos(tl.x),px=1./s;
   for(int i=0;i<7;i++){float f=float(i),o=on[i],z=(f-3.)*.035+o*.09;vec2 p=q;p.y-=z*sin(tl.x);p.y*=sx;p.x-=z*tl.y;
    float r=.27+f*.122,a0=3.14159+(A[i].x-y)*-K,a1=3.14159+(A[i].y-y)*-K,lo=min(a0,a1),hi=max(a0,a1),w=mix(.0085,.019,o);
    float e=.008+.012*o;vec2 n=normalize(p+1e-5);float dr=arc(p-n*e,r,lo,hi,w),dg=arc(p,r,lo,hi,w),db=arc(p+n*e,r,lo,hi,w);vec3 d=vec3(dr,dg,db);
    core+=(1.-smoothstep(-px*2.,px*2.,d))*mix(.0,1.,o);vec3 hu=i==1?vec3(1.3,.42,.05):i==2?vec3(1.25,.1,.62):i==3?vec3(.18,.42,1.4):i==4?vec3(1.35,.16,.12):i==5?vec3(.1,.9,1.1):i==6?vec3(1.35,.5,.08):vec3(.5,.3,1.3);glow+=(exp(-max(d,0.)*30.)*.85+exp(-max(d,0.)*7.)*.14)*o*hu;dark=max(dark,(1.-smoothstep(0.,px*1.6,abs(length(p)-r)))*.3);dark=max(dark,(1.-smoothstep(-px,px*1.5,dg))*(1.-o));}
   vec2 p=q;p.y*=sx;float a=atan(p.y,p.x),l=length(p);float k=(3.14159-a)/K+y,yy=k;k=mod(k-2011.,17.453)+2011.;float ti=abs(fract(k+.5)-.5)*K*l;float tk=step(2010.9,k)*step(k,2027.1)*smoothstep(px*1.6,0.,ti-.0012)*smoothstep(.004,.0,abs(l-1.1)-.02);
   col=mix(col,vec3(.12,.125,.13),dark*.82);tk=max(tk,(1.-smoothstep(0.,px*1.8,abs(l-1.12)))*.55);col=mix(col,vec3(.1),tk*.9);
   vec3 g=glow;float gm=max(g.r,max(g.g,g.b));vec3 gh=g/max(gm,1e-4);col=mix(col,gh*1.02+.06,clamp(1.-exp(-gm*1.35),0.,.93));col=mix(col,vec3(1.),clamp(core,0.,1.));
   col+=(h(gl_FragCoord.xy+floor(T*20.)*1.7)-.5)*.03;gl_FragColor=vec4(col,1.);}`})); me.frustumCulled = false; sc.add(me); let W = 1, H = 1; const pt = {x: 0, y: 0}; on(window, 'pointermove', e => { pt.x = e.clientX / innerWidth - .5; pt.y = e.clientY / innerHeight - .5; }, {passive: true});
  return {size(w, h) { W = w; H = h; const d = gl.getPixelRatio(), tall = w < 820; u.R.value.set(w * d, h * d); const s = tall ? Math.min(w * .52, h * .27) : Math.min(w * .3, h * .5), cx = tall ? w * .78 : w * .68, cy = tall ? h * .25 : h * .49; C = [cx, cy]; u.s.value = s * d; u.c.value.set(cx * d, (h - cy) * d); box.style.setProperty('--cx', cx + 'px'); box.style.setProperty('--cy', cy + 'px'); box.style.setProperty('--b', cy + s * .95 + 'px'); },
   frame(t, dt) { const e = REDUCE ? 1 : 1 - Math.exp(-dt * 7); u.y.value = st.y; u.T.value = t; LANES.forEach((l, i) => { u.on.value[i] = mix(u.on.value[i], st.y >= l[1] && st.y <= l[2] ? 1 : 0, e); }); u.tl.value.x = mix(u.tl.value.x, .62 + pt.y * .18, e * .4); u.tl.value.y = mix(u.tl.value.y, .1 + pt.x * .6, e * .4); gl.render(sc, cam); }}; });
 paint();
}
