#!/usr/bin/env python3
"""Build round two of the revamp into one page: python3 design/mockups/revamp-2/build.py <outdir>"""
import base64,json,os,sys,shutil
H=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1]
rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read(); b64=lambda f:base64.b64encode(open(os.path.join(H,f),'rb').read()).decode()
css=''.join("@font-face{font-family:'%s';font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(n,w,b64('fonts/'+f)) for n,f,w in (('Onest','onest.woff2','100 900'),('Host Grotesk','host-grotesk.woff2','300 800'),('Unbounded','unbounded.woff2','200 900'),('Mona Sans','mona-sans.woff2','200 900;font-stretch:75% 125%'),('Red Hat Display','red-hat-display.woff2','300 900'),('Geologica','geologica.woff2','100 900')))
img={k:'data:image/webp;base64,'+b64('screens/%s.webp'%k) for k in ('fire','suit','medic','live')}
h=rd('base.html')
for k,v in (('/*FONTS*/',css),('/*CSS*/',rd('style.css')),('/*CORE*/',rd('core.js').replace('/*SCREENS*/{}',json.dumps(img))),('/*PAUSE*/',rd('pause.js')),('/*HUNDRED*/',rd('hundred.js')),('/*DISC*/',rd('disc.js')),('/*ASK*/',rd('ask.js')),('/*DAY*/',rd('day.js')),('/*STILL*/',rd('still.js')),('/*BOOT*/',rd('boot.js').replace('/*REFS*/{}',rd('refs.json')))):
    assert h.count(k)==1,k; h=h.replace(k,v)
os.makedirs(os.path.join(out,'r2'),exist_ok=True); open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(h); shutil.copy(os.path.join(H,'lib.js'),os.path.join(out,'r2','lib.js')); print(len(h.encode())//1024,'KB')
