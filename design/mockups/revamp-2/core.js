const L = window.LIB, {gsap} = L, REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const SCREENS = /*SCREENS*/{};
const MAIL = 'mailto:denny.ryanto@gmail.com', CV = 'https://dennyryanto.github.io/denny-ryanto-resume.pdf', LI = 'https://linkedin.com/in/denny-ryanto';
const contact = `<p class="cta"><a href="${MAIL}">Write to me</a><a href="${LI}">LinkedIn</a><a href="${CV}">Resume (PDF)</a></p>`;
const site = document.getElementById('site'), clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, ss = t => { t = clamp(t); return t * t * (3 - 2 * t); };
let bin = []; // everything to undo when a direction is left
const on = (t, e, f, o) => { t.addEventListener(e, f, o); bin.push(() => t.removeEventListener(e, f, o)); };
function stage(cv, dpr, make) {
 let gl; try { gl = new L.WebGLRenderer({canvas: cv, antialias: true, powerPreference: 'high-performance'}); } catch (e) { cv.hidden = true; document.body.classList.add('nogl'); return null; }
 let pr = Math.min(devicePixelRatio || 1, dpr), ema = 16, seen = 0; gl.setPixelRatio(pr); const s = make(gl); let w = 0, h = 0;
 const size = () => { const W = cv.parentElement.clientWidth, H = cv.parentElement.clientHeight; if (W && H && (W !== w || Math.abs(H - h) > 1)) { w = W; h = H; gl.setSize(w, h, false); s.size(w, h); if (REDUCE) s.frame(3, 1); } };
 const ro = new ResizeObserver(size); ro.observe(cv.parentElement); size();
 const tick = (t, dt) => { if (!document.hidden) s.frame(REDUCE ? 3 : t, Math.min(dt / 1000, .05)); // drop resolution, not smoothness, on slower machines
  if (!document.hidden && dt < 400 && !navigator.webdriver) { ema += (dt - ema) * .06; if (++seen > 60 && ema > 27 && pr > .7) { pr = Math.max(.7, pr * .78); seen = 0; ema = 16; gl.setPixelRatio(pr); w = 0; size(); } } }; gsap.ticker.add(tick);
 bin.push(() => { gsap.ticker.remove(tick); ro.disconnect(); s.end?.(); gl.dispose(); gl.forceContextLoss(); }); return s;
}
const NOISE = `float h(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int k=0;k<4;k++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}`;
const FULL = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy*2.,0.,1.);}';
const DIR = {};
