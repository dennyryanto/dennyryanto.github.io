"""The clear lens: the profile card on the landing and the plate at the foot of every page, each a thick plate of clear glass (chosen by the owner). Its edge bends the folds of
   light behind it. That is real refraction and works in every browser, because the folds are drawn by our own shader (folds.py): this one works them out
   again at the bent place. The words are plain HTML on top. It draws with the folds, so only while they can be seen. The card fades in once and the
   bend swings into place; people who turn motion off get one still picture, and without WebGL the card keeps the glass of the rest of the page."""
import folds

NOISE = folds.FRAG[folds.FRAG.index("float h1"):folds.FRAG.index("void main")].rstrip()
FRAG = """precision highp float;
uniform vec2 S, O, R, m, L; uniform vec4 A; uniform float t, v, on, bend, D, keep;
NOISE_HERE
// the sheet of folded metal behind the card, worked out again at any point: q is in the pixels of its own canvas, soft blurs it
vec3 folds(vec2 q, float soft){
  vec2 g = vec2(q.x, R.y - q.y), u = g / R, p = (g - .5 * R) / R.y; p += (m - .5) * .12;
  vec2 k = mat2(.83, -.56, .56, .83) * p * vec2(1.5, .62); float d = mix(.006, .05, soft), a = H(k), dx = (H(k + vec2(d, 0)) - a) / d, dy = (H(k + vec2(0, d)) - a) / d;
  vec3 n = normalize(vec3(-dx * .34, -dy * .34, 1.)), l = normalize(vec3(.55, .5, .62)), h = normalize(l + vec3(0, 0, 1));
  vec3 c = vec3(.055, .053, .05) * (.4 + max(dot(n, l), 0.));
  float e1 = mix(1., .26, soft);
  c += vec3(pow(max(dot(n, h), 0.), 34. * e1), pow(max(dot(n, normalize(h + vec3(.03, 0, 0))), 0.), 38. * e1), pow(max(dot(n, normalize(h + vec3(.065, 0, 0))), 0.), 44. * e1)) * vec3(.78, .66, .55) * mix(1., .5, soft);
  c += pow(1. - n.z, 2.2) * vec3(.20, .16, .12);
  float wide = step(1.2, R.x / R.y), e = smoothstep(0., .24, u.y) * smoothstep(1., .8, u.y);
  float w = mix(mix(.42, .75, smoothstep(.62, .46, u.y)), mix(.30, 1., smoothstep(.40, .72, u.x)), wide);
  return vec3(.051) + max(c - .03, 0.) * e * w * v; }
float box(vec2 p, vec4 b, float r){ r = min(r, min(b.z, b.w)); vec2 q = abs(p - b.xy) - b.zw + r; return length(max(q, 0.)) + min(max(q.x, q.y), 0.) - r; }
float field(vec2 p){ return box(p, A, 34.); }
void main(){
  vec2 p = vec2(gl_FragCoord.x, S.y * D - gl_FragCoord.y) / D; float d = field(p);
  float sh = .5 * exp(-max(field(p - vec2(0., 16.)), 0.) / 15.) * on;
  if (d > 1.5) { vec2 fe = min(p, S - p); sh *= smoothstep(0., 26., min(fe.x, fe.y)); gl_FragColor = vec4(0., 0., 0., sh); return; }
  vec2 n = normalize(vec2(field(p + vec2(1., 0.)) - field(p - vec2(1., 0.)), field(p + vec2(0., 1.)) - field(p - vec2(0., 1.))) + 1e-5);
  float in1 = smoothstep(.7, -.7, d), x = clamp(-d / 46., 0., 1.), s = pow(1. - x, 2.4);
  // thick at the edge, flat in the middle: the edge bends what is behind it, each colour a little differently
  vec2 q = p + O; float soft = mix(.55, .14, smoothstep(.0, .55, s)); vec3 c;
  if (s > .03) c = vec3(folds(q - n * s * bend * .945, soft).r, folds(q - n * s * bend, soft).g, folds(q - n * s * bend * 1.06, soft).b);
  else c = folds(q - n * s * bend, soft);
  float kp = mix(keep, 1.35, s);
  float y = clamp((p.y - A.y + A.w) / (2. * A.w + 1.), 0., 1.);
  c = c * kp + .025 * mix(1.35, .75, y);
  // the rim, lit and split by colour like the drop in the bar
  float lit = max(dot(n, L), 0.), back = max(dot(n, -L), 0.), edge = .16 + 1.0 * pow(lit, 1.4) + .5 * pow(back, 2.5), k = .42;
  c += vec3(smoothstep(1.7, 0., abs(d + 1.3 - k)), smoothstep(1.7, 0., abs(d + 1.3)), smoothstep(1.7, 0., abs(d + 1.3 + k))) * edge * .8;
  c += .13 * s * s * (pow(lit, 2.) + .5 * pow(back, 3.));
  c += (h1(gl_FragCoord.xy + fract(t)) - .5) / 150.;
  float al = in1 * on; gl_FragColor = vec4(c * al, al + (1. - al) * sh);
}""".replace("NOISE_HERE", NOISE)
CSS = """.me-gl{position:absolute;left:-56px;top:-56px;width:calc(100% + 112px);height:calc(100% + 112px);pointer-events:none}
.lens > :is(.me-card,.fc-plate){background:none !important;border-color:transparent !important;border-radius:34px !important;box-shadow:none !important;-webkit-backdrop-filter:none !important;backdrop-filter:none !important}
.closing:has(> canvas.folds) .fc-at:not(.lens) > .fc-plate{background:rgba(16,15,15,.86)}
.lens > .fc-plate :is(.ft-cols p,.fc-why,.fc-note){color:#C8C0B4}
@media (prefers-reduced-motion: no-preference){
html.js .me-badge.lens,html.js .fc-at.lens > .fc-plate{opacity:1;transform:none;transition:none}
.lens .me-top > *,.lens dl > div,.lens > .fc-plate > *{opacity:0;translate:0 10px}
.lens.there .me-top > *,.lens.there dl > div,.lens.there > .fc-plate > *{opacity:1;translate:0 0;transition:opacity .55s ease var(--w),translate .7s cubic-bezier(.2,.7,.2,1) var(--w)}
.fc-say{--w:.16s}.fc-nav{--w:.28s}.fc-ways{--w:.4s}.me-top > img{--w:.12s}.me-top > p{--w:.2s}.me-card dl > div{--w:.42s}.me-card dl > div:nth-child(2){--w:.5s}.me-card dl > div:nth-child(3){--w:.58s}.me-card dl > div:nth-child(4){--w:.66s}
}
"""
JS = "<script>\n" + """// what it is drawn behind, the plate itself, the light it bends, and how much of that light the flat middle lets through
[['.me-badge', '.me-card', '.home-top > canvas.folds', .45], ['.fc-at', '.fc-plate', '.closing > canvas.folds', .27]].forEach(([at0, at1, at2, keep]) => {
const badge = document.querySelector(at0), fold = document.querySelector(at2), card = badge && badge.querySelector(at1), still = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(hover: none)').matches;
if (!card || !fold) return;
const cv = document.createElement('canvas'), g = cv.getContext('webgl', { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'low-power' }); if (!g) return;
cv.className = 'me-gl'; cv.setAttribute('aria-hidden', 'true');
const p = g.createProgram(), U = {};
[[g.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'], [g.FRAGMENT_SHADER, `FRAG_HERE`]].forEach(([y, x]) => { const s = g.createShader(y); g.shaderSource(s, x); g.compileShader(s); g.attachShader(p, s); });
g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) { console.error('card', g.getProgramInfoLog(p)); return; }
g.useProgram(p); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW); const at = g.getAttribLocation(p, 'a'); g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0);
'S O R m L A t v on bend D keep'.split(' ').forEach((n) => U[n] = g.getUniformLocation(p, n));
badge.prepend(cv); badge.classList.add('lens');
// without its drawing the card goes back to the plain glass of the page
cv.addEventListener('webglcontextlost', () => { fold.glass = null; badge.classList.remove('lens'); cv.remove(); });
// where a spring that starts at 0 and wants 1 is after s seconds: f how quick, z how damped (under 1 it swings past)
const spring = (s, f, z) => { if (s <= 0) return 0; const w = f * Math.sqrt(1 - z * z); return 1 - Math.exp(-z * f * s) * (Math.cos(w * s) + z * f / w * Math.sin(w * s)); };
let t0 = 0, seen = still, lx = -.5, ly = -.86, wx = lx, wy = ly;
// called by the folds after each of their own pictures, with their clock, so both show the same moment
fold.glass = (t, mx, my, v) => {
const cb = cv.getBoundingClientRect(), fb = fold.getBoundingClientRect(); if (cb.bottom < 0 || cb.top > innerHeight && !still) return;
const D = Math.min(devicePixelRatio || 1, touch ? 1.5 : 2, Math.max(1, Math.sqrt(1.6e6 / (cb.width * cb.height)))), w = Math.round(cb.width * D), h = Math.round(cb.height * D); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; g.viewport(0, 0, w, h); }
const s = still ? 9 : seen ? (performance.now() - t0) / 1000 : 0, k = (.955 + .045 * spring(s, 9, .75)) / 2, W = cb.width - 112, H = cb.height - 112;
lx += (wx - lx) * .07; ly += (wy - ly) * .07; const an = Math.atan2(ly, lx) + (1 - Math.min(1, s / 1.5)) ** 3 * 3.6;
g.uniform2f(U.S, cb.width, cb.height); g.uniform2f(U.O, cb.left - fb.left, cb.top - fb.top); g.uniform2f(U.R, fb.width, fb.height); g.uniform2f(U.m, mx, my); g.uniform2f(U.L, Math.cos(an), Math.sin(an));
g.uniform4f(U.A, cb.width / 2, cb.height / 2, W * k, H * k); g.uniform1f(U.t, t); g.uniform1f(U.v, v); g.uniform1f(U.on, still ? 1 : .3 + .7 * Math.min(1, s * 2.6)); g.uniform1f(U.bend, 120 * spring(s - .1, 6.5, .42)); g.uniform1f(U.D, D); g.uniform1f(U.keep, keep);
g.drawArrays(g.TRIANGLES, 0, 3); };
if (fold.at) fold.glass(...fold.at);
if (still) { badge.classList.add('there'); return; }
// it lies there unlit until most of it is in clear view, then it lights up: the reader is past the words above it by then
whenSeen(card, () => { seen = true; t0 = performance.now(); badge.classList.add('there'); }, .85);
// the light on the rim comes from where the pointer is, or on a touch screen from how far the card has come up the window
if (touch) addEventListener('scroll', () => { const b = card.getBoundingClientRect(), a = -2.1 + 1.6 * ((b.top + b.height / 2) / innerHeight - .5); wx = Math.cos(a); wy = Math.sin(a); }, { passive: true });
else addEventListener('pointermove', (e) => { const b = card.getBoundingClientRect(), x = e.clientX - b.left - b.width / 2, y = e.clientY - b.top - b.height / 2, l = Math.hypot(x, y) || 1; wx = x / l; wy = y / l; }, { passive: true });
});""".replace("FRAG_HERE", FRAG) + "\n</script>"
