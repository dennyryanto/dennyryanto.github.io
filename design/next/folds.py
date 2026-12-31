"""The moving background behind the summary and the profile card on the landing, at the top of the About page and at the foot of every page: a sheet of dark metal that folds slowly, with light along its
   creases (option B of the board in mockups/worlds/moodboard/gen_shade.py, chosen by the owner). It fades to the page above and below and stays
   dim under the words, runs only while it can be seen, and is one still picture for people who turn motion off or have no WebGL (then: none)."""

FRAG = """precision highp float;uniform vec2 r,m;uniform float t,v,f;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return s;}
float H(vec2 P){float T=t*.05;return sin(P.x*5.2+fb(P*1.15+vec2(T,-T*.6))*6.4+T*2.)*.5+fb(P*2.1-T)*.35;}
void main(){vec2 u=gl_FragCoord.xy/r,p=(gl_FragCoord.xy-.5*r)/r.y;p+=(m-.5)*.12;
vec2 q=mat2(.83,-.56,.56,.83)*p*vec2(1.5,.62);float d=.006,a=H(q),dx=(H(q+vec2(d,0))-a)/d,dy=(H(q+vec2(0,d))-a)/d;vec3 n=normalize(vec3(-dx*.34,-dy*.34,1.));
vec3 l=normalize(vec3(.55,.5,.62)),h=normalize(l+vec3(0,0,1));
vec3 c=vec3(.055,.053,.05)*(.4+max(dot(n,l),0.));
c+=vec3(pow(max(dot(n,h),0.),34.),pow(max(dot(n,normalize(h+vec3(.03,0,0))),0.),38.),pow(max(dot(n,normalize(h+vec3(.065,0,0))),0.),44.))*vec3(.78,.66,.55);
c+=pow(1.-n.z,2.2)*vec3(.20,.16,.12);
float wide=step(1.2,r.x/r.y),e=mix(smoothstep(0.,.24,u.y)*smoothstep(1.,.8,u.y),mix(.14*smoothstep(0.,.1,u.y),1.,smoothstep(.22,.46,u.y)),f);
float w=mix(mix(.30,.6,smoothstep(.62,.46,u.y)),mix(.30,1.,smoothstep(.40,.72,u.x)),wide);
c=vec3(.051,.051,.051)+max(c-.03,0.)*e*w*v;gl_FragColor=vec4(c+(h1(gl_FragCoord.xy+fract(t))-.5)/170.,1.);}"""

CANVAS = '<canvas class="folds" aria-hidden="true"></canvas>'
HEAD = '<canvas class="folds folds-head" aria-hidden="true"></canvas>'      # at the top of a page: it runs up under the bar and goes dim over the row of facts
CSS = ("#about{isolation:isolate}.home-top{position:relative}"
       ".folds{position:absolute;z-index:-1;left:50%;width:100cqw;margin-left:-50cqw;top:calc(0px - clamp(64px,9cqw,136px));height:calc(100% + clamp(64px,9cqw,136px) + clamp(40px,5cqw,72px));display:block;pointer-events:none}"
       ".hero-plain{position:relative;isolation:isolate}.folds-head{top:0;height:100%}"
       ".closing{isolation:isolate}.folds-foot{top:0;height:100%}.closing:has(canvas.folds)::before{display:none}")
JS = "<script>\ndocument.querySelectorAll('canvas.folds').forEach((c) => { const g = c.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'low-power' }); if (!g) { c.remove(); return; }\n" \
     "const F = `" + FRAG + "`;\n" + """const still = matchMedia('(prefers-reduced-motion: reduce)').matches, box = c.parentElement, p = g.createProgram();
[[g.VERTEX_SHADER, 'attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}'], [g.FRAGMENT_SHADER, F]].forEach(([y, x]) => { const o = g.createShader(y); g.shaderSource(o, x); g.compileShader(o); g.attachShader(p, o); });
g.linkProgram(p); if (!g.getProgramParameter(p, g.LINK_STATUS)) { console.error('folds', g.getProgramInfoLog(p)); c.remove(); return; }
g.useProgram(p); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
const at = g.getAttribLocation(p, 'a'), U = {}; g.enableVertexAttribArray(at); g.vertexAttribPointer(at, 2, g.FLOAT, false, 0, 0); 'rmtvf'.split('').forEach((n) => U[n] = g.getUniformLocation(p, n));
let on = false, raf = 0, t = 20, last = 0, v = still ? 1 : 0, mx = .72, my = .5, tx = .72, ty = .5;
const draw = () => { g.viewport(0, 0, c.width, c.height); g.uniform2f(U.r, c.width, c.height); g.uniform2f(U.m, mx, my); g.uniform1f(U.t, t); g.uniform1f(U.v, v); g.uniform1f(U.f, c.classList.contains('folds-head') ? 1 : 0); g.drawArrays(g.TRIANGLES, 0, 3); c.at = [t, mx, my, v]; if (c.glass) c.glass(...c.at); };
const size = () => { const k = Math.min(devicePixelRatio || 1, 1.5) * .7, w = Math.round(c.clientWidth * k), h = Math.round(c.clientHeight * k); if (c.width !== w || c.height !== h) { c.width = w; c.height = h; draw(); } };
const step = (n) => { const d = Math.min(50, n - (last || n)) / 1000; last = n; t += d; v += (1 - v) * (1 - Math.exp(-d * 1.6)); mx += (tx - mx) * (1 - Math.exp(-d * 3)); my += (ty - my) * (1 - Math.exp(-d * 3)); draw(); raf = on ? requestAnimationFrame(step) : 0; };
new ResizeObserver(size).observe(c); size(); if (still) return;
box.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return; const b = c.getBoundingClientRect(); tx = (e.clientX - b.left) / b.width; ty = 1 - (e.clientY - b.top) / b.height; });
box.addEventListener('pointerleave', () => { tx = .72; ty = .5; });
new IntersectionObserver((x) => { on = x[x.length - 1].isIntersecting; if (on && !raf) { last = 0; raf = requestAnimationFrame(step); } }).observe(c); });
</script>"""
