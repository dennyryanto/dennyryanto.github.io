const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const GLSL = `precision highp float;uniform vec2 R,M;uniform float T,S,D;uniform sampler2D X;varying vec2 v0;vec4 o;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float gr(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fbm(vec2 p){float v=0.,a=.5;for(int k=0;k<4;k++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}
`;
const FRAG = {
 // ordered dither: ink rising through the red
 signal: `const mat4 B=mat4(0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.);
 void draw(){float px=5.*D;vec2 g=floor((v0*R)/px),u=(g+.5)*px/R,q=u*vec2(R.x/R.y,1.),m=M*vec2(R.x/R.y,1.);
 float v=((1.-u.y)*1.5-.62+(fbm(q*1.7+vec2(T*.07,-T*.05))-.5)*1.5)*smoothstep(.56,.36,u.y);v-=exp(-9.*dot(q-m,q-m))*.9;
 float t=(B[int(mod(g.x,4.))][int(mod(g.y,4.))]+.5)/16.;o=step(t,clamp(v,0.,1.))*vec4(.04,.04,.04,1.);}`,
 // reeded glass: each rib shows its own slice of the sun behind it
 flute: `void draw(){vec2 u=(v0*R)/R;float a=R.x/R.y,N=a>1.?30.:14.,x=u.x*N,f=fract(x)-.5;
 float l=sin(f*3.14159)*.5;vec2 q=vec2((u.x-l*(a>1.?.17:.2))*a,u.y);
 vec2 s=vec2(a*(a>1.?.74:.62)+sin(T*.13)*.06+(M.x-.5)*.08,(a>1.?.52:.41)+cos(T*.17)*.05+S*.22+(M.y-.5)*.06);float r=a>1.?.34:.2,d=length(q-s);
 vec3 blue=vec3(.05,.12,1.),c=mix(blue,vec3(.02,.05,.72),smoothstep(.2,1.3,length(q-s)));
 c=mix(c,mix(vec3(1.,.28,.05),vec3(1.,.55,.66),smoothstep(-r,r,q.y-s.y)),smoothstep(r+.012,r-.012,d));
 vec2 s2=s+vec2(-r*.25,-r*(a>1.?1.12:.9));c=mix(c,vec3(1.,.86,.05),smoothstep(r*.34+.01,r*.34-.01,length(q-s2)));
 c+=pow(abs(f)*2.,7.)*.12*(f>0.?1.:-1.2);c+=smoothstep(.1,.0,abs(f+.27))*.05;o=vec4(c,1.);}`,
 // poster gradient with heavy grain
 grain: `void draw(){vec2 u=(v0*R)/R,q=u*vec2(R.x/R.y,1.);vec2 w=vec2(fbm(q*1.5+T*.06),fbm(q*1.5+7.-T*.05));float v=fbm(q*1.5+w*2.4+(M-.5)*.5+3.);
 vec3 c=mix(vec3(.12,.23,1.),vec3(1.,.66,.84),smoothstep(.28,.46,v));c=mix(c,vec3(1.,.29,.07),smoothstep(.44,.6,v));c=mix(c,vec3(1.,.83,0.),smoothstep(.62,.78,v));
 c+=(gr(floor(v0*R)+floor(fract(T)*61.)*7.)-.5)*.2;o=vec4(c,1.);}`,
 // light pulled out from one point
 burst: `void draw(){vec2 u=(v0*R)/R,p=(u-vec2(.5+(M.x-.5)*.08,.5+(M.y-.5)*.08))*vec2(R.x/R.y,1.);float r=length(p)+.0001;vec2 d=p/r;if(R.x<R.y)r*=1.75;float z=log(r)*.55-T*.09;
 float a=fbm(d*3.1+vec2(z*.35,3.)),b=n(d*13.+vec2(z,1.))*.5+n(d*31.+z)*.3;float v=a*1.05+b*.42-.32;v*=smoothstep(.1,.95,r)*1.45;
 vec3 c=mix(vec3(.02),vec3(.02,.24,.12),smoothstep(.05,.3,v));c=mix(c,vec3(.78,.96,.2),smoothstep(.34,.62,v));c=mix(c,vec3(1.,.36,.08),smoothstep(.2,.55,a*r*1.5-.12)*smoothstep(.2,.6,v));c=mix(c,vec3(1.,.97,.9),smoothstep(.8,1.1,v));
 c+=(gr(floor(v0*R)+floor(fract(T)*61.)*7.)-.5)*.05;o=vec4(c,1.);}`,
 // slow drops of ink and red on pink
 drops: `void draw(){float a=R.x/R.y;vec2 q=(v0*R)/R*vec2(a,1.);float k=0.,j=0.;for(int i=0;i<7;i++){float f=float(i);
 vec2 c=vec2(a*(.5+.44*sin(T*.09*(1.+f*.13)+f*2.1)),.44+.36*cos(T*.11*(1.+f*.09)+f*1.7+S*2.));float r=.075+.05*fract(f*.618);float e=r*r/dot(q-c,q-c);if(i<4)k+=e;else j+=e;}
 vec2 m=M*vec2(a,1.);k+=.006/dot(q-m,q-m);vec3 c=vec3(1.,.62,.86);c=mix(c,vec3(1.,.18,.04),smoothstep(.98,1.02,j));c=mix(c,mix(vec3(.04),vec3(1.,.93,.98),smoothstep(.45,.9,S)),smoothstep(.98,1.02,k));
 float x=texture2D(X,vec2(v0.x,v0.y-S)).a*step(v0.y-S,1.)*step(0.,v0.y-S);c=mix(c,mix(vec3(.04),vec3(1.,.62,.86),smoothstep(.98,1.02,k)),x);o=vec4(c,1.);}`,
 // black type on white, for the glass to bend
 type: `void draw(){float x=texture2D(X,v0).a;o=vec4(vec3(1.-x*.96),1.);}`
};
const L = window.LIB, {gsap} = L;
if (REDUCE) gsap.from = gsap.fromTo = () => {}; // everything starts, and stays, in place
let live = [];
const VERT = 'varying vec2 v0;void main(){v0=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
// colours are written as sRGB in the shaders and handed to three.js as linear, so glass in front of them samples the right colour
const mat = (kind, tex) => new L.ShaderMaterial({uniforms: {R: {value: new L.Vector2()}, M: {value: new L.Vector2(.7, .5)}, T: {value: 6}, S: {value: 0}, D: {value: 1}, X: {value: tex || null}}, vertexShader: VERT,
 fragmentShader: GLSL + FRAG[kind] + '\nvoid main(){draw();gl_FragColor=vec4(pow(max(o.rgb,0.),vec3(2.2)),o.a);\n#include <colorspace_fragment>\n}', blending: L.NoBlending, depthWrite: true});
// one three.js stage on a canvas: size, pointer, clock, pause off screen, clean up
function stage(cv, {dpr = 1.25, x = .7, y = .5, setup}) {
 let gl; try { gl = new L.WebGLRenderer({canvas: cv, alpha: true, antialias: dpr > 1.3, powerPreference: 'high-performance'}); } catch (e) { cv.hidden = true; return; }
 gl.setPixelRatio(Math.min(devicePixelRatio || 1, dpr)); gl.setClearColor(0, 0);
 const m = {x, y, touched: false}, toX = gsap.quickTo(m, 'x', {duration: .9, ease: 'power3'}), toY = gsap.quickTo(m, 'y', {duration: .9, ease: 'power3'});
 const st = setup(gl, m); let seen = true;
 const size = () => { const r = cv.parentElement.getBoundingClientRect(); if (!r.width) return; gl.setSize(r.width, r.height, false); st.size(r.width, r.height, r); };
 const tick = t => { if (!seen || document.hidden) return; st.frame(REDUCE ? 6 : t + 6, m); };
 const move = e => { const r = cv.getBoundingClientRect(); if (e.clientY < r.top || e.clientY > r.bottom) return; m.touched = true; toX((e.clientX - r.left) / r.width); toY(1 - (e.clientY - r.top) / r.height); };
 const io = new IntersectionObserver(es => { seen = es[es.length - 1].isIntersecting; }); io.observe(cv);
 const ro = new ResizeObserver(() => { size(); if (REDUCE) st.frame(6, m); }); ro.observe(cv.parentElement);
 size(); if (REDUCE) { st.frame(6, m); addEventListener('scroll', once, {passive: true}); } else { gsap.ticker.add(tick); addEventListener('pointermove', move, {passive: true}); }
 function once() { st.frame(6, m); }
 live.push(() => { gsap.ticker.remove(tick); io.disconnect(); ro.disconnect(); removeEventListener('pointermove', move); removeEventListener('scroll', once); gl.dispose(); gl.forceContextLoss(); });
 return st;
}
const feed = (u, gl, w, h, t, m) => { const d = gl.getPixelRatio(); u.R.value.set(w * d, h * d); u.D.value = d; u.T.value = t; u.M.value.set(m.x, m.y); u.S.value = scrollY / innerHeight; };
// a full-bleed shader
const fx = (cv, kind, opt = {}) => stage(cv, {...opt, setup(gl) {
 const sc = new L.Scene(), cam = new L.OrthographicCamera(-.5, .5, .5, -.5, 0, 2), mt = mat(kind), me = new L.Mesh(new L.PlaneGeometry(1, 1), mt); cam.position.z = 1; sc.add(me); let W = 1, H = 1;
 return {mt, size(w, h) { W = w; H = h; }, frame(t, m) { feed(mt.uniforms, gl, W, H, t, m); gl.render(sc, cam); }};
}});
// soft boxes for the glass to reflect
function studio(gl, cols) {
 const s = new L.Scene(), room = new L.Mesh(new L.BoxGeometry(20, 20, 20), new L.MeshBasicMaterial({color: cols[0], side: L.BackSide})); s.add(room);
 [[cols[1], 9, 6, -5, 6, -6, 14], [cols[2], 3, 12, 9, 0, 0, 7], [cols[3], 3, 12, -9, -2, 1, 7], ['#ffffff', 12, 2, 0, 9, 3, 16], ['#ffffff', 5, 5, 3, 3, 9, 9]].forEach(([c, w, h, x, y, z, k]) => { const b = new L.Mesh(new L.BoxGeometry(w, h, .2), new L.MeshBasicMaterial({color: new L.Color(c).multiplyScalar(k)})); b.position.set(x, y, z); b.lookAt(0, 0, 0); s.add(b); });
 const p = new L.PMREMGenerator(gl), e = p.fromScene(s, .03).texture; p.dispose(); return e;
}
// the words of an element, painted where the page has set them
function paintWords(el, r, d) {
 const c = document.createElement('canvas'); c.width = r.width * d; c.height = r.height * d; const g = c.getContext('2d'), cs = getComputedStyle(el); g.scale(d, d); g.font = `${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; g.letterSpacing = cs.letterSpacing; g.textBaseline = 'alphabetic'; g.fillStyle = '#000';
 const w = document.createTreeWalker(el, 4), a = g.measureText('x'); let t;
 while (t = w.nextNode()) for (const q of t.data.matchAll(/\S+/g)) { const k = document.createRange(); k.setStart(t, q.index); k.setEnd(t, q.index + q[0].length); const b = k.getBoundingClientRect(); g.fillText(q[0], b.left - r.left, b.top - r.top + (b.height + a.fontBoundingBoxAscent - a.fontBoundingBoxDescent) / 2); }
 return c;
}
// set a line of type to the exact width of its box
const fitAll = root => root.querySelectorAll('[data-fit]').forEach(e => { e.style.fontSize = '100px'; const w = e.firstElementChild.getBoundingClientRect().width; e.style.fontSize = 100 * e.clientWidth / w * .996 + 'px'; });
