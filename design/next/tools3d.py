"""The tools on the About page: each logo is a solid piece of glass that floats, bobs and spins (asked for by the owner: "a 3D version", spinning "like my profile card gold
   coin", "like items in mario kart"; no tile behind it). All seven are the same glass; the newest (NEW) carry
   a small badge and hop once after each spin. Empty NEW when they are not new any more.
   A shader draws them: the outline of each logo becomes a distance field, the field is given depth, and light is followed into the glass and out again.
   The spin has the time of the gold seals: one turn, then a rest facing the reader. It runs only while it can be seen. With reduced motion it is one still picture, and
   without WebGL 2 or scripts the logos are plain SVG. Logos: Simple Icons (CC0; Adobe from version 11 or older), in one colour."""
from kit import e

P = {
    "adobe": "M13.966 22.624l-1.69-4.281H8.122l3.892-9.144 5.662 13.425zM8.884 1.376H0v21.248zm15.116 0h-8.884L24 22.624Z",
    "figma": "M15.852 8.981h-4.588V0h4.588c2.476 0 4.49 2.014 4.49 4.49s-2.014 4.491-4.49 4.491zM12.735 7.51h3.117c1.665 0 3.019-1.355 3.019-3.019s-1.355-3.019-3.019-3.019h-3.117V7.51zm0 1.471H8.148c-2.476 0-4.49-2.014-4.49-4.49S5.672 0 8.148 0h4.588v8.981zm-4.587-7.51c-1.665 0-3.019 1.355-3.019 3.019s1.354 3.02 3.019 3.02h3.117V1.471H8.148zm4.587 15.019H8.148c-2.476 0-4.49-2.014-4.49-4.49s2.014-4.49 4.49-4.49h4.588v8.98zM8.148 8.981c-1.665 0-3.019 1.355-3.019 3.019s1.355 3.019 3.019 3.019h3.117V8.981H8.148zM8.172 24c-2.489 0-4.515-2.014-4.515-4.49s2.014-4.49 4.49-4.49h4.588v4.441c0 2.503-2.047 4.539-4.563 4.539zm-.024-7.51a3.023 3.023 0 0 0-3.019 3.019c0 1.665 1.365 3.019 3.044 3.019 1.705 0 3.093-1.376 3.093-3.068v-2.97H8.148zm7.704 0h-.098c-2.476 0-4.49-2.014-4.49-4.49s2.014-4.49 4.49-4.49h.098c2.476 0 4.49 2.014 4.49 4.49s-2.014 4.49-4.49 4.49zm-.097-7.509c-1.665 0-3.019 1.355-3.019 3.019s1.355 3.019 3.019 3.019h.098c1.665 0 3.019-1.355 3.019-3.019s-1.355-3.019-3.019-3.019h-.098z",
    "sketch": "M12 1.25l6.75 6.637V2L12 1.25zm0 0l-6.05 7h12.1l-6.05-7zm0 0L5.25 2v5.887L12 1.25zM5.25 2L0 9l4.416-.68L5.25 2zM0 9l11.959 13.703.008-.014L4.443 9H0zm18.75-7l.834 6.32L24 9l-5.25-7zM24 9h-4.506l-7.523 13.69.029.06L24 9zM12 22.75l-.031-.057-.008.012.039.045zM5.436 9l6.533 13.686L18.564 9H5.436Z",
    "framer": "M4 0h16v8h-8zM4 8h8l8 8H4zM4 16h8v8z",
    "claudecode": "M21 10.5h3v3h-3v3h-1.5v3H18v-3h-1.5v3H15v-3H9v3H7.5v-3H6v3H4.5v-3H3v-3H0v-3h3v-6h18Zm-15 0h1.5v-3H6Zm10.5 0H18v-3h-1.5z",
    "git": "M13.09 23.549a1.54 1.54 0 0 1-2.18 0L.451 13.089a1.54 1.54 0 0 1 0-2.179l7.191-7.19 2.733 2.733a1.85 1.85 0 0 0 .964 2.326v6.66a1.849 1.849 0 1 0 1.54 0V8.957l2.508 2.508a1.85 1.85 0 1 0 1.09-1.09l-2.634-2.634a1.85 1.85 0 0 0-2.378-2.377L8.73 2.63 10.91.451a1.54 1.54 0 0 1 2.179 0l10.459 10.46a1.54 1.54 0 0 1 0 2.179z",
    "github": "M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12",
}
TOOLS = [("figma", "Figma", "Product design"), ("adobe", "Adobe suite", "Graphics and images"), ("sketch", "Sketch", "Interface design"), ("framer", "Framer", "Interactive prototypes"),
         ("claudecode", "Claude Code", "Building with AI"), ("git", "Git", "Version history"), ("github", "GitHub", "Reviews and releases")]

NEW = ("git", "github")


def html():
    li = "".join(f'<li><span class="t3d-m" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="{P[k]}"/></svg></span>{"<b>New</b>" if k in NEW else ""}<strong>{e(n)}</strong><em>{e(w)}</em></li>' for k, n, w in TOOLS)
    return f'<div class="t3d"><canvas aria-hidden="true"></canvas><ul aria-label="Tools">{li}</ul></div>'


CSS = """.t3d{--t:clamp(72px,7.6cqw,108px);position:relative;padding:36px 0 4px}.t3d canvas{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;opacity:0;transition:opacity .5s ease}
.t3d ul{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));row-gap:52px;margin:0;padding:0;list-style:none}
.t3d li{position:relative;display:grid;align-content:start;justify-items:center;text-align:center}
.t3d-m{display:block;width:var(--t);height:var(--t);color:#D9D2C7}.t3d-m svg{display:block;width:100%;height:100%}
.t3d b{position:absolute;left:calc(50% + var(--t) * .34);top:-12px;padding:4px 9px;border-radius:99px;background:#F1EADF;color:#171513;font-size:13px;font-weight:600;line-height:1.2;will-change:transform}
.t3d strong{margin-top:46px;font-size:18px;font-weight:600;line-height:1.25}.t3d em{font-style:normal;margin-top:4px;color:#B9B2A7;font-size:15px;line-height:1.35}
.t3d.gl canvas{opacity:1}.t3d.gl .t3d-m svg{visibility:hidden}
@container (max-width: 1000px){.t3d ul{grid-template-columns:repeat(4,minmax(0,1fr))}}
@container (max-width: 640px){.t3d{--t:clamp(40px,15cqw,68px);padding-top:20px}.t3d ul{row-gap:42px}.t3d strong{margin-top:28px;font-size:15px}.t3d em{display:none}.t3d b{left:calc(50% + var(--t) * .2);top:-13px;padding:3px 7px;font-size:11px}}"""

FRAG = """precision highp float;
uniform vec2 c;uniform float s,a,b,h,px,v;uniform sampler2D A;
const float H=.27,R=.125;
float d2(vec2 p){vec2 q=clamp(p,-1.24,1.24);return texture2D(A,q/2.5+.5).r+length(p-q);}
float sd(vec3 p){vec2 w=vec2(d2(p.xy)+R,abs(p.z)-H+R);return min(max(w.x,w.y),0.)+length(max(w,0.))-R;}
vec3 nor(vec3 p){vec2 e=vec2(.024,0);return normalize(vec3(sd(p+e.xyy)-sd(p-e.xyy),sd(p+e.yxy)-sd(p-e.yxy),sd(p+e.yyx)-sd(p-e.yyx))+1e-6);}
mat3 rot(float y,float x){float q=cos(y),w=sin(y),e=cos(x),r=sin(x);return mat3(q,0.,w,0.,1.,0.,-w,0.,q)*mat3(1.,0.,0.,0.,e,r,0.,-r,e);}
vec3 env(vec3 d){vec3 o=vec3(.030,.028,.026);
 o+=vec3(1.,.97,.92)*1.5*smoothstep(.50,.80,d.y)*smoothstep(1.,.2,abs(d.x));
 o+=vec3(1.,.98,.95)*1.7*smoothstep(.20,.06,abs(d.x+.70))*smoothstep(-.75,-.1,d.y);
 o+=vec3(.95,.72,.48)*.85*smoothstep(.26,.05,abs(d.x-.74))*smoothstep(-.8,0.,d.y);
 o+=vec3(.20,.165,.125)*smoothstep(.1,-1.,d.y);
 o+=vec3(.30,.285,.26)*smoothstep(.35,1.,d.z)*(.55+.9*d.y);o+=vec3(.34,.31,.27)*smoothstep(.3,1.,-d.z)*(.75+.8*d.y+.5*d.x);return o;}
void main(){vec2 q=(gl_FragCoord.xy-c)/s;vec4 o=vec4(0.);
 float sw=length((q-vec2(0.,-1.42))*vec2(1.,5.2)),wd=.45+.55*abs(cos(a));sw=length((q-vec2(0.,-1.42))*vec2(1./wd,5.2));
 float pool=pow(clamp(1.-sw,0.,1.),2.)*max(.07,.30-.5*b)*.7;o=vec4(vec3(1.,.90,.76)*pool,pool*.6);
 vec2 u=q-vec2(0.,b);u=vec2(u.x*sqrt(h),(u.y+1.)/h-1.);
 if(abs(u.x)<1.2&&abs(u.y)<1.2){mat3 M=rot(a,.13);vec3 ro=vec3(0.,0.,5.4)*1.,rd=normalize(vec3(u,0.)-ro);ro=ro*M;rd=rd*M;
  float t=4.2,best=1e3,bt=4.2;bool hit=false;
  for(int i=0;i<44;i++){float d=sd(ro+rd*t);if(d<best){best=d;bt=t;}if(d<.0022){hit=true;break;}t+=d*.92;if(t>6.7)break;}
  float al=hit?1.:clamp(1.-best/px,0.,1.);
  if(al>.004){vec3 p=ro+rd*bt,n=nor(p);float nv=clamp(-dot(n,rd),0.,1.),F=.05+.95*pow(1.-nv,4.);
   mat3 W=M;vec3 rf=W*reflect(rd,n);vec3 rl=env(rf);vec3 col;
   vec3 wn=W*n;
   {vec3 r1=refract(rd,n,1./1.46);float k=.03;for(int i=0;i<16;i++){float d=-sd(p-n*.012+r1*k);if(d<.002&&i>1)break;k+=max(d,.012);}
    vec3 p2=p+r1*k,n2=-nor(p2);vec3 th;
    vec3 a1=refract(r1,n2,1.445),a2=refract(r1,n2,1.46),a3=refract(r1,n2,1.475);vec3 fl=reflect(r1,n2);
    if(dot(a1,a1)<.1)a1=fl;if(dot(a2,a2)<.1)a2=fl;if(dot(a3,a3)<.1)a3=fl;
    th=vec3(env(W*a1).r,env(W*a2).g,env(W*a3).b);
    float df=.5+.5*dot(wn,normalize(vec3(-.35,.75,.6)));
    col=th*vec3(.86,.83,.78)*exp(-k*.55)*(1.-F)*.9+vec3(.30,.28,.25)*(.35+.75*df*df)+rl*(F*1.0+.16);col+=vec3(1.,.95,.87)*pow(1.-nv,3.)*.34;}
   col=col/(1.+max(col-.75,0.)*.7);o=mix(o,vec4(col,1.),al);}}
 gl_FragColor=clamp(o,0.,1.)*v;}"""

JS = ("""<script>
document.querySelectorAll('.t3d').forEach((box) => { const c = box.querySelector('canvas'), marks = [...box.querySelectorAll('.t3d-m')], N = marks.length, g = c.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false }); if (!g) return;
const p = g.createProgram(), F = `@@FRAG@@`;
[[g.VERTEX_SHADER, 'attribute vec2 z;void main(){gl_Position=vec4(z,0,1);}'], [g.FRAGMENT_SHADER, F]].forEach(([y, x]) => { const o = g.createShader(y); g.shaderSource(o, x); g.compileShader(o); if (!g.getShaderParameter(o, g.COMPILE_STATUS)) console.error('tools', g.getShaderInfoLog(o)); g.attachShader(p, o); });
g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) return;
g.useProgram(p); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
const at = g.getAttribLocation(p, 'z'), U = {}; g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0); ['c', 's', 'a', 'b', 'h', 'px', 'v'].forEach((n) => U[n] = g.getUniformLocation(p, n));
g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
const still = matchMedia('(prefers-reduced-motion: reduce)').matches, tex = [], news = marks.map((m) => m.parentElement.querySelector('b'));
// the hop of a new one, once a turn: it sinks, jumps, lands, and gives a small second hop. Returns its height and how far it is squashed or stretched
const hop = (t) => { const S = Math.sin, P = Math.PI, x = t - 3.05; if (x < 0 || x > 1.5) return [0, 1]; if (x < .2) return [0, 1 - .17 * S(x / .2 * P / 2)];
  if (x < .74) { const u = (x - .2) / .54; return [.50 * 4 * u * (1 - u), u < .12 ? .83 + .27 * u / .12 : 1 + .10 * Math.abs(1 - 2 * u)]; } if (x < .90) return [0, 1.10 - .26 * S((x - .74) / .16 * P / 2)];
  if (x < 1.2) { const u = (x - .9) / .3; return [.15 * 4 * u * (1 - u), .84 + .18 * Math.min(1, u * 3)]; } return [0, 1.02 - .06 * S(Math.min(1, (x - 1.2) / .3) * P) - .02 * (x - 1.2) / .3]; };
// the outline of a logo as distances: how far every point is from its edge, inside and out (Felzenszwalb and Huttenlocher)
const S = 384, Q = S / 2, far = 1e9, f = new Float64Array(S), d = new Float64Array(S), z = new Float64Array(S + 1), w = new Int32Array(S);
const line = (G, o, st) => { for (let i = 0; i < S; i++) f[i] = G[o + i * st]; let k = 0; w[0] = 0; z[0] = -far; z[1] = far;
  for (let i = 1; i < S; i++) { let q; do { const r = w[k]; q = (f[i] - f[r] + i * i - r * r) / (i - r) / 2; } while (q <= z[k] && --k > -1); k++; w[k] = i; z[k] = q; z[k + 1] = far; }
  for (let i = 0, j = 0; i < S; i++) { while (z[j + 1] < i) j++; const r = w[j]; G[o + i * st] = f[r] + (i - r) * (i - r); } };
const field = (D) => { const a = document.createElement('canvas'); a.width = a.height = S; const x = a.getContext('2d', { willReadFrequently: true }), m = S / 2.5 / 12; x.translate(S / 2, S / 2); x.scale(m, -m); x.translate(-12, -12); x.fill(new Path2D(D));
  const im = x.getImageData(0, 0, S, S).data, n = S * S, O = new Float64Array(n), I = new Float64Array(n); for (let i = 0; i < n; i++) { const v = im[i * 4 + 3] / 255; O[i] = v >= 1 ? 0 : v <= 0 ? far : Math.max(0, .5 - v) ** 2; I[i] = v <= 0 ? 0 : v >= 1 ? far : Math.max(0, v - .5) ** 2; }
  for (const G of [O, I]) { for (let i = 0; i < S; i++) line(G, i, S); for (let i = 0; i < S; i++) line(G, i * S, 1); }
  const E = new Float32Array(Q * Q), e = (i) => Math.sqrt(O[i]) - Math.sqrt(I[i]); for (let y = 0; y < Q; y++) for (let X = 0; X < Q; X++) { const i = y * 2 * S + X * 2; E[y * Q + X] = (e(i) + e(i + 1) + e(i + S) + e(i + S + 1)) / 4 * 2.5 / S; }
  for (let n = 0; n < 3; n++) for (const st of [1, Q]) { const C = E.slice(); for (let i = Q; i < Q * Q - Q; i++) E[i] = (C[i - st] + 2 * C[i] + C[i + st]) / 4; }      // smooths the pixel steps on slanted edges
  const t = g.createTexture(); g.bindTexture(g.TEXTURE_2D, t); g.texImage2D(g.TEXTURE_2D, 0, g.R16F, Q, Q, 0, g.RED, g.FLOAT, E);
  [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]].forEach(([k, v]) => g.texParameteri(g.TEXTURE_2D, k, v)); return t; };
let k = 1, P = [], raf = 0, last = 0, T = 0, seen = false, ready = false;
const size = () => { const b = c.getBoundingClientRect(); if (!b.width) return; k = Math.min(devicePixelRatio || 1, 2); const W = Math.round(b.width * k), H = Math.round(b.height * k); if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
  P = marks.map((m) => { const q = m.getBoundingClientRect(); return [(q.left - b.left + q.width / 2) * k, H - (q.top - b.top + q.height / 2) * k, q.width / 2 * k]; }); if (ready && !raf) draw(); };
const ease = (x) => { if (x >= 1) return 1; let u = x; for (let i = 0; i < 6; i++) { const m = 1 - u, X = 3 * m * m * u * .45 + 3 * m * u * u * .2 + u * u * u - x, dX = 3 * m * m * .45 + 6 * m * u * (.2 - .45) + 3 * u * u * .8; u = Math.min(1, Math.max(0, u - X / Math.max(dX, .05))); } return 3 * (1 - u) * u * u + u * u * u; };
const draw = () => { g.disable(g.SCISSOR_TEST); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.enable(g.SCISSOR_TEST); g.viewport(0, 0, c.width, c.height);
  P.forEach(([x, y, s], i) => { const t = T - i * .22, on = still ? 1 : Math.min(1, Math.max(0, t / .7)), rise = 1 - Math.pow(1 - on, 3); if (on <= 0) return;
    const turn = still ? 0 : ease(Math.min(1, (t % 5.6) / 1.904)) * Math.PI * 2, a = turn + (still ? -.42 : Math.sin(t * 1.12 - .9) * .40), [up, h] = still || !news[i] ? [0, 1] : hop(t % 5.6), b = still ? 0 : Math.sin(t * 2.1) * .055 - (1 - rise) * .5 + up;
    if (news[i] && !still) news[i].style.transform = `translateY(${(-(b + (h - 1) * 2) * s / k).toFixed(2)}px)`;
    g.bindTexture(g.TEXTURE_2D, tex[i]); g.scissor(Math.floor(x - s * 1.25), Math.floor(y - s * 1.8), Math.ceil(s * 2.5), Math.ceil(s * 3.7)); g.uniform2f(U.c, x, y); g.uniform1f(U.s, s); g.uniform1f(U.a, a); g.uniform1f(U.b, b); g.uniform1f(U.h, h); g.uniform1f(U.px, 1.3 / s); g.uniform1f(U.v, rise); g.drawArrays(g.TRIANGLES, 0, 3); }); };
const step = (n) => { T += Math.min(50, n - (last || n)) / 1000; last = n; draw(); raf = seen ? requestAnimationFrame(step) : 0; };
const go = () => { if (ready && seen && !still && !raf) { last = 0; raf = requestAnimationFrame(step); } };
c.addEventListener('webglcontextlost', () => { box.classList.remove('gl'); ready = seen = false; });
const make = (i) => { if (i < N) { tex[i] = field(marks[i].querySelector('path').getAttribute('d')); setTimeout(make, 0, i + 1); return; } ready = true; size(); box.classList.add('gl'); new ResizeObserver(size).observe(c); if (still) draw(); go(); };
const soon = new IntersectionObserver((x) => { if (x.some((e) => e.isIntersecting)) { soon.disconnect(); make(0); } }, { rootMargin: '900px' }); soon.observe(box);
new IntersectionObserver((x) => { seen = x[x.length - 1].isIntersecting; go(); }, { threshold: .15 }).observe(box); });
</script>""").replace("@@FRAG@@", FRAG)
