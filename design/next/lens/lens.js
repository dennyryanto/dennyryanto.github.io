// The mark on the current link of the bar: a lens of clear glass that flows from one link to the next.
// Two capsules on springs, a stiff one that leads and a soft one that trails, are joined into one drop.
// The page works without this file: a plain lens made of CSS does the same job, and this replaces how it looks.
import { WebGLRenderer, Scene, OrthographicCamera, Mesh, PlaneGeometry, ShaderMaterial, Vector2, NoBlending } from 'three';

const FRAG = `
precision highp float;
varying vec2 vUv;
uniform vec2 uRes, uA, uB;
uniform float uPad, uOn, uMove;
float pill(vec2 p, vec2 c, float hh){ vec2 q = abs(p - vec2(c.x, uRes.y * .5)) - vec2(max(c.y - hh, 0.), 0.); return length(max(q, 0.)) - hh; }
float smin(float a, float b, float k){ float h = clamp(.5 + .5 * (b - a) / k, 0., 1.); return mix(b, a, h) - k * h * (1. - h); }
float field(vec2 p){ float hh = uRes.y * .5 - uPad; return smin(pill(p, uA, hh), pill(p, uB, hh * .9), 10.); }
void main(){
  vec2 p = vec2(vUv.x, 1. - vUv.y) * uRes;
  float d = field(p), hh = uRes.y * .5 - uPad;
  vec2 n = normalize(vec2(field(p + vec2(1., 0.)) - field(p - vec2(1., 0.)), field(p + vec2(0., 1.)) - field(p - vec2(0., 1.))) + 1e-5);
  float inside = smoothstep(.8, -.8, d);
  vec2 light = normalize(vec2(-.5, -.86));
  float lit = max(dot(n, light), 0.), back = max(dot(n, -light), 0.);
  float edge = .22 + 1.05 * pow(lit, 1.4) + .5 * pow(back, 2.5);
  // the rim, split a little by colour as thick glass does, more while the drop is moving
  float s = .7 + 1.0 * uMove;
  vec3 rim = vec3(smoothstep(3.4, 0., abs(d + 1.7 - s)), smoothstep(3.4, 0., abs(d + 1.7)), smoothstep(3.4, 0., abs(d + 1.7 + s))) * edge;
  float y = clamp((p.y - uPad) / (2. * hh), 0., 1.);
  float body = mix(.24, .09, y) + .1 * smoothstep(.55, 0., -d / hh) * (1. - y);
  body += .16 * uMove * exp(-pow((p.x - uA.x) / max(uA.y, 1.) * 1.6, 2.));
  vec3 col = (vec3(body) + rim) * inside * uOn;
  gl_FragColor = vec4(col, max(col.r, max(col.g, col.b)));
}`;
const VERT = 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';

export function mount(nav) {
  const canvas = document.createElement('canvas'); canvas.className = 'bar-gl'; canvas.setAttribute('aria-hidden', 'true');
  let r;
  try { r = new WebGLRenderer({ canvas, alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: 'low-power' }); } catch (e) { throw e; }
  nav.prepend(canvas);
  const u = { uRes: { value: new Vector2(1, 1) }, uA: { value: new Vector2(0, 0) }, uB: { value: new Vector2(0, 0) }, uPad: { value: 4 }, uOn: { value: 0 }, uMove: { value: 0 } };
  const scene = new Scene(); scene.add(new Mesh(new PlaneGeometry(2, 2), new ShaderMaterial({ uniforms: u, vertexShader: VERT, fragmentShader: FRAG, blending: NoBlending, depthTest: false })));
  const cam = new OrthographicCamera(-1, 1, 1, -1, 0, 1);
  r.setClearColor(0x000000, 0);
  const A = { x: 0, w: 0, vx: 0, vw: 0, k: 300, c: 24 }, B = { x: 0, w: 0, vx: 0, vw: 0, k: 120, c: 17 };
  let tx = 0, tw = 0, on = 0, want = 0, raf = 0, last = 0, placed = false;
  const size = () => { const W = nav.scrollWidth, H = nav.clientHeight; r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); r.setSize(W, H); u.uRes.value.set(W, H); };
  const step = (o, dt) => { o.vx += ((tx - o.x) * o.k - o.vx * o.c) * dt; o.x += o.vx * dt; o.vw += ((tw - o.w) * o.k - o.vw * o.c) * dt; o.w += o.vw * dt; };
  const draw = () => { u.uA.value.set(A.x, Math.max(A.w, 0)); u.uB.value.set(B.x, Math.max(B.w, 0)); u.uOn.value = on; u.uMove.value = Math.min(1, Math.abs(A.x - B.x) / 60 + Math.abs(A.vx) / 900); r.render(scene, cam); };
  const tick = (t) => {
    raf = 0; let dt = Math.min(.032, (t - last) / 1000 || .016); last = t;
    for (let i = 0; i < 2; i++) { step(A, dt / 2); step(B, dt / 2); }
    on += (want - on) * Math.min(1, dt * 9);
    draw();
    const busy = Math.abs(tx - A.x) + Math.abs(tx - B.x) + Math.abs(tw - A.w) + Math.abs(tw - B.w) > .1 || Math.abs(A.vx) + Math.abs(B.vx) > 1 || Math.abs(want - on) > .004;
    if (busy) raf = requestAnimationFrame(tick); else { A.x = B.x = tx; A.w = B.w = tw; on = want; draw(); }
  };
  const go = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(tick); } };
  size(); draw();
  return {
    // x and w: the left edge and the width of the link, in the bar's own pixels; null: no link is current
    to(x, w, jump) {
      if (x == null) { want = 0; go(); return; }
      size(); tx = x + w / 2; tw = w / 2; want = 1;
      if (jump || !placed) { A.x = B.x = tx; A.w = B.w = tw; A.vx = B.vx = A.vw = B.vw = 0; placed = true; }
      go();
    },
  };
}
