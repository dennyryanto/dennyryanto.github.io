#!/usr/bin/env python3
"""Writes the board of live shaders for the part of the landing with the summary and the profile card. Each one runs behind the real words and
   the real card, taken from the built page. The owner asked for options, so none of this is in the site yet. References from the
   ui-catalogue: shade_refs.json (names and links only).
   usage: gen_shade.py OUT.html [THUMBS]     THUMBS: a folder with <id>.jpg stills for the private board, other people's work, never in this repo."""
import base64, html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, "../../../next/site")
page = open(os.path.join(SITE, "index.html")).read(); e = html.escape
b64 = lambda p, m: f"data:{m};base64," + base64.b64encode(open(p, "rb").read()).decode()
TOP = page[page.index('<div class="home-top">'):page.index('<div class="see home-years">')]
TOP = TOP.replace("img/me.webp", b64(os.path.join(SITE, "img/me.webp"), "image/webp")).replace("me-badge see", "me-badge see in")
STYLE = "".join(re.findall(r"<style>.*?</style>", page, re.S))

BASE = """precision highp float;uniform vec2 r,m;uniform float t,v,k;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n2(p);p=mat2(1.6,1.2,-1.2,1.6)*p+3.1;a*=.5;}return s;}
"""
# every shader ends in out_(colour): it fades to the page at the top and foot, dims under the words, and dithers so a dark gradient has no steps
END = """void out_(vec3 c,vec2 u){float wide=step(1.2,r.x/r.y);float e=smoothstep(0.,.22,u.y)*smoothstep(1.,.8,u.y);
float w=mix(mix(.45,.75,u.y<.5?1.:0.),mix(.34,1.,smoothstep(.38,.72,u.x)),wide);c=vec3(.051,.051,.055)+max(c,0.)*e*w*v;gl_FragColor=vec4(c+(h1(gl_FragCoord.xy+fract(t))-.5)/170.,1.);}
"""
FOLDS = """void main(){vec2 u=gl_FragCoord.xy/r,p=(gl_FragCoord.xy-.5*r)/r.y;p+= (m-.5)*.12;float T=t*.05;
mat2 R=mat2(.83,-.56,.56,.83);vec2 q=R*p*vec2(1.5,.62);float d=1e-3;
#define H(P) (sin((P).x*5.2+fb((P)*1.15+vec2(T,-T*.6))*6.4+T*2.)*.5+fb((P)*2.1-T)*.35)
float a=H(q),dx=(H(q+vec2(d*6.,0))-a)/(d*6.),dy=(H(q+vec2(0,d*6.))-a)/(d*6.);vec3 n=normalize(vec3(-dx*.34,-dy*.34,1.));
vec3 l=normalize(vec3(.55,.5,.62));vec3 hv=normalize(l+vec3(0,0,1));float s=max(dot(n,hv),0.);
vec3 c=vec3(.055,.053,.05)*(.4+max(dot(n,l),0.));c+=vec3(pow(s,34.),pow(max(dot(n,normalize(hv+vec3(.03,0,0))),0.),38.),pow(max(dot(n,normalize(hv+vec3(.065,0,0))),0.),44.))*vec3(.78,.66,.55);
c+=pow(1.-n.z,2.2)*vec3(.20,.16,.12);out_(c,u);}"""
RIBBON = """void main(){vec2 u=gl_FragCoord.xy/r;vec2 p=(gl_FragCoord.xy-.5*r)/r.y;p.y+=(m.y-.5)*.10;float T=t*.16;vec3 c=vec3(0);
for(int i=0;i<3;i++){float f=float(i),o=f*.011;float x=p.x*1.05+o;float y=.17*sin(x*1.7+T)+.09*sin(x*3.1-T*1.3+1.4)+.05*(fb(vec2(x*1.4,T))-.5)+.02;
float th=.10+.09*sin(x*1.2-T*.7+.8);float d=p.y-y+o*.8;float core=exp(-d*d/(.0011+.0040*th));float up=exp(-max(d,0.)/(.12+th))*step(0.,d);float dn=exp(-max(-d,0.)/.035)*step(d,0.);
float b=core*.62+(up*.40+dn*.30)*(.75+.25*sin(d*62.+x*6.+T*2.));vec3 w=i==0?vec3(1.,.30,.10):i==1?vec3(.15,.80,.22):vec3(.05,.12,.86);c+=b*w*vec3(.80,.62,.46);}
c*=.78+.22*h1(floor(gl_FragCoord.xy/ k));out_(c,u);}"""
DOTS = """void main(){float S=9.*k;vec2 g=floor(gl_FragCoord.xy/S),f=fract(gl_FragCoord.xy/S)-.5,cc=(g+.5)*S;vec2 u=gl_FragCoord.xy/r,p=(cc-.5*r)/r.y;float T=t*.10;
float a=fb(p*1.7+vec2(T,-T*.5)),b=fb(p*2.6+a*2.2-vec2(T*.7,T));float hgt=smoothstep(.30,.78,b)*.9;
float s=smoothstep(.02,0.,abs(fract(b*7.)-.5)-.10);hgt=max(hgt*.55,s*.62*smoothstep(.3,.6,b));
float dm=length((cc/r-m)*vec2(r.x/r.y,1.));hgt+=.55*exp(-dm*dm/.018);float rad=.07+.36*clamp(hgt,0.,1.);
float d=smoothstep(rad+.09,rad-.05,length(f));vec3 c=d*mix(vec3(.16,.15,.14),vec3(.96,.89,.78),clamp(hgt*1.15,0.,1.))*(.35+hgt*.75);out_(c,u);}"""
SHAFT = """void main(){vec2 u=gl_FragCoord.xy/r,p=gl_FragCoord.xy/r.y;float A=r.x/r.y,T=t*.05;vec2 o=vec2(A*.86+(m.x-.5)*.10,1.22);vec2 d=p-o;float an=atan(d.x,-d.y);
float beam=0.;for(int i=0;i<4;i++){float f=float(i);float c=-.62+f*.27+.05*sin(T*3.+f*2.1);float w=.055+.03*sin(f*3.3+1.);beam+=smoothstep(w,w*.25,abs(an-c))*(.55+.45*fb(vec2(an*22.+f*9.,T*2.)));}
float L=length(d);float smoke=.35+1.1*fb(p*2.3+vec2(T*2.2,-T*1.2)+fb(p*1.3-T)*1.3);float fall=exp(-L*.62);
vec3 c=vec3(1.,.80,.56)*beam*smoke*fall*.80;c+=vec3(1.,.76,.5)*exp(-L*L*1.3)*.34;
vec2 q=p*44.+vec2(T*8.,-T*14.);vec2 id=floor(q);float s=h1(id);vec2 fp=fract(q)-.5-(vec2(h1(id+3.),h1(id+7.))-.5)*.7;
c+=step(.955,s)*smoothstep(.07,.0,length(fp))*(beam*1.3+.05)*vec3(1.,.9,.74)*(.5+.5*sin(t*.9+s*90.));out_(c,u);}"""
HEAT = """void main(){vec2 u=gl_FragCoord.xy/r,p=(gl_FragCoord.xy-.5*r)/r.y;float A=r.x/r.y,T=t*.07;vec2 c0=vec2((m.x-.5)*A,m.y-.5);
vec2 w=p+.28*vec2(fb(p*1.5+T)-.5,fb(p*1.5+7.-T)-.5);vec2 b1=vec2(.36*A+.10*sin(T*2.),.05+.16*cos(T*1.6)),b2=mix(vec2(.10*A,-.16),c0,.75);
float a=exp(-pow(length((w-b1)*vec2(.62,1.15)),2.)*7.)+.85*exp(-pow(length(w-b2),2.)*13.);a*=.72+.56*fb(w*3.2-vec2(T*2.,0));a=clamp(a,0.,1.15);
vec3 c=vec3(0);c=mix(c,vec3(.20,.085,.035),smoothstep(.05,.36,a));c=mix(c,vec3(.66,.30,.10),smoothstep(.30,.62,a));c=mix(c,vec3(.98,.74,.44),smoothstep(.56,.86,a));c=mix(c,vec3(1.,.95,.86),smoothstep(.84,1.1,a));
float fl=fract(gl_FragCoord.x/(26.*k));c*=.80+.30*smoothstep(0.,.9,fl)-.16*smoothstep(.92,1.,fl);out_(c*.86,u);}"""
OPTS = [("Light through dust", "The warm light of the doorway above carries on down the page, as slow beams with dust in them. It continues the picture you scroll out of, so it feels like one place. The pointer turns the beams a little.", SHAFT, "My pick", [4, 5], 1),
        ("Dark folds", "A sheet of dark metal that moves very slowly, with light running along its creases. The richest surface of the five, and the glass card looks best over it.", FOLDS, "", [0], .7),
        ("Ribbon of light", "One band of warm light that bends behind the card, with a thin split of colour at its edge. The simplest shape and the strongest contrast.", RIBBON, "", [1], 1),
        ("Field of dots", "A grid of small dots that swell into slow contours. The pointer lights the dots near it. The most technical, and the closest to the lab work.", DOTS, "", [2, 3], 1),
        ("Heat behind ribbed glass", "A soft warm glow seen through ribbed glass. It follows your pointer slowly. The warmest one, and the most colour of the five.", HEAT, "", [6, 7], 1)]
CSS = """
body{margin:0;background:#0D0D0E}.brd{container-type:inline-size;color:#F1E9DD;font-family:'Mona Sans',sans-serif}
.bd{box-sizing:border-box;max-width:1440px;margin:0 auto;padding:0 clamp(24px,6.7%,96px)}.bh{padding-top:56px}
.bh h1,.op h2{margin:0;font-stretch:125%;font-weight:400;letter-spacing:-.01em;line-height:1.15;font-size:clamp(30px,4vw,52px)}.op h2{font-weight:500;font-size:clamp(24px,2.6vw,34px)}
.op h2 i{display:inline-block;margin-left:14px;padding:3px 12px 4px;border-radius:13px;background:#F1E9DD;color:#141312;font:600 16px/22px 'Mona Sans',sans-serif;letter-spacing:0;vertical-align:4px}
.bh p,.op .bd > p{margin:14px 0 0;max-width:44em;font-size:18px;line-height:1.5;color:#C9C1B5}.jp{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0}
.jp a{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:22px;border:1px solid rgba(255,255,255,.22);color:#F1E9DD;text-decoration:none;font-size:16px;font-weight:500}.jp a:hover{background:rgba(255,255,255,.1)}
.op{padding-top:88px}.stg{position:relative;margin-top:24px;overflow:clip}.stg canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.stg > div{position:relative;box-sizing:border-box;max-width:1440px;margin:0 auto;padding:clamp(72px,9cqw,136px) clamp(24px,6.7%,96px)}
.rf{display:flex;flex-wrap:wrap;gap:20px 24px;margin:20px 0 0;padding:0;list-style:none}.rf li{width:220px}.rf a{display:block;color:#F1E9DD;text-decoration:none;font-size:16px;line-height:22px}.rf a:hover span{text-decoration:underline}
.rf img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:12px;margin-bottom:10px}.rf small{font-size:15px;color:#A69E93}.op h3{margin:28px 0 0;font-size:18px;line-height:26px;font-weight:600}
"""
JS = """
document.documentElement.classList.add('js');const still=matchMedia('(prefers-reduced-motion: reduce)').matches,VS='attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}';
document.querySelectorAll('.stg').forEach((s)=>{const c=s.querySelector('canvas'),g=c.getContext('webgl',{alpha:false,antialias:false,powerPreference:'low-power'});if(!g)return;
const sh=(y,x)=>{const o=g.createShader(y);g.shaderSource(o,x);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(s.id,g.getShaderInfoLog(o));return o;};
const p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,VS));g.attachShader(p,sh(g.FRAGMENT_SHADER,s.querySelector('script').textContent));g.linkProgram(p);g.useProgram(p);
g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');g.vertexAttribPointer(g.getAttribLocation(p,'a'),2,g.FLOAT,false,0,0);
const U={};'rmtvk'.split('').forEach((n)=>U[n]=g.getUniformLocation(p,n));const q=+c.dataset.q;let k=1,on=false,raf=0,t=20,last=0,v=still?1:0,mx=.72,my=.5,tx=.72,ty=.5;
const size=()=>{k=Math.min(devicePixelRatio||1,1.5)*q;const w=Math.round(s.clientWidth*k),h=Math.round(s.clientHeight*k);if(c.width!==w||c.height!==h){c.width=w;c.height=h;}};
const draw=()=>{g.viewport(0,0,c.width,c.height);g.uniform2f(U.r,c.width,c.height);g.uniform2f(U.m,mx,my);g.uniform1f(U.t,t);g.uniform1f(U.v,v);g.uniform1f(U.k,k);g.drawArrays(g.TRIANGLES,0,3);};
const step=(n)=>{const d=Math.min(50,n-(last||n))/1000;last=n;t+=d;v+=(1-v)*(1-Math.exp(-d*1.6));mx+=(tx-mx)*(1-Math.exp(-d*3));my+=(ty-my)*(1-Math.exp(-d*3));draw();raf=on?requestAnimationFrame(step):0;};
new ResizeObserver(()=>{size();draw();}).observe(s);size();draw();if(still)return;
s.addEventListener('pointermove',(e)=>{const b=s.getBoundingClientRect();tx=(e.clientX-b.left)/b.width;ty=1-(e.clientY-b.top)/b.height;});s.addEventListener('pointerleave',()=>{tx=.72;ty=.5;});
new IntersectionObserver((x)=>{on=x[x.length-1].isIntersecting;if(on&&!raf){last=0;raf=requestAnimationFrame(step);}},{threshold:.05}).observe(s);});
document.querySelectorAll('.stg a').forEach((a)=>a.addEventListener('click',(ev)=>ev.preventDefault()));
"""
def board(th):
    refs = json.load(open(os.path.join(HERE, "shade_refs.json"))); out = []
    for i, (n, why, fs, tag, rs, q) in enumerate(OPTS):
        L = "ABCDE"[i]
        r = "".join(f'<li><a href="{e(refs[j]["source"])}">' + (f'<img src="{b64(os.path.join(th, refs[j]["id"] + ".jpg"), "image/jpeg")}" alt="">' if th else "") + f'<span>{e(refs[j]["title"])}<br><small>{e(refs[j]["creator"])}</small></span></a></li>' for j in rs)
        out.append(f'<section class="op" id="{L.lower()}"><div class="bd"><h2>{L}. {n}{f"<i>{tag}</i>" if tag else ""}</h2><p>{why}</p></div>\n<div class="stg" id="s-{L.lower()}"><canvas data-q="{q}" aria-hidden="true"></canvas><script type="x-shader">{BASE}{END}{fs}</script><div>{TOP}</div></div>\n<div class="bd"><h3>What it takes from the ui-catalogue</h3><ul class="rf">{r}</ul></div></section>')
    return "\n".join(out)
if __name__ == "__main__":
    font = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&display=swap">'
    jump = "".join(f'<a href="#{"abcde"[i]}">{"ABCDE"[i]}. {o[0]}</a>' for i, o in enumerate(OPTS))
    open(sys.argv[1], "w").write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Shader options</title>
<meta name="claude:search" content="A design board with five live shader backgrounds for the summary and profile card of a dark portfolio site: light through dust, dark metal folds, a ribbon of light, a field of dots and heat behind ribbed glass. Credits the references each one draws on. Used to compare and choose one.">
{font}{STYLE}<style>{CSS}</style></head><body><div class="brd g-night"><header class="bd bh"><h1>Five live backgrounds for the summary</h1><p>Each one runs behind your real words and card. Move the pointer over them. They only run while you can see them, and stand still for people who turn motion off.</p><nav class="jp" aria-label="Options">{jump}</nav></header>
{board(sys.argv[2] if len(sys.argv) > 2 else "")}<div style="height:96px"></div></div><script>{JS}</script></body></html>''')
