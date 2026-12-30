#!/usr/bin/env python3
"""Build round three into <outdir>: python3 design/mockups/revamp-3/build.py <outdir> [route ...]   (no routes = all that exist)"""
import base64,glob,json,os,sys,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); out=sys.argv[1]; want=sys.argv[2:] or ['sentence','size','dial']
rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read(); b64=lambda f:base64.b64encode(open(os.path.join(H,f),'rb').read()).decode()
routes=[r for r in ('sentence','size','dial') if r in want and os.path.exists(os.path.join(H,r+'.js'))]
fonts=(('Familjen Grotesk','familjen','400 700'),('Hanken Grotesk','hanken','100 900'),('Anybody','anybody','100 900;font-stretch:50% 150%'))
css=''.join("@font-face{font-family:'%s';font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(n,w,b64('fonts/%s.woff2'%f)) for n,f,w in fonts)
h=rd('base.html')
for k,v in (('/*FONTS*/',css),('/*CSS*/','\n'.join(rd(r+'.css') for r in routes)),('/*CORE*/',rd('core.js')),('/*CASES*/',rd('cases.js')),('/*ROUTES*/','\n'.join('{\n'+rd(r+'.js')+'\n}' for r in routes)),('/*BOOT*/',rd('boot.js'))):
    assert h.count(k)==1,k; h=h.replace(k,v)
os.makedirs(os.path.join(out,'r3'),exist_ok=True); open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(h); shutil.copy(os.path.join(H,'lib.js'),os.path.join(out,'r3','lib.js'))
im={}
for p in sorted(glob.glob(os.path.join(H,'img','*.webp'))):
    w,g=Image.open(p).size; im[os.path.basename(p)[:-5]]={'src':'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode(),'w':w,'h':g}
open(os.path.join(out,'r3','img.js'),'w').write('window.IMG='+json.dumps(im)+';'); print(routes,len(h)//1024,'KB +',os.path.getsize(os.path.join(out,'r3','img.js'))//1024,'KB pictures')
