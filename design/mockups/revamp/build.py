#!/usr/bin/env python3
"""Build the six revamp options into one page: python3 design/mockups/revamp/build.py <outdir>  (npm fonts dir in FONTPK)"""
import base64,json,os,sys,io,re,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(H,'..','..'); out=sys.argv[1]
rd=lambda f:open(os.path.join(H,f),encoding='utf-8').read(); b64=lambda b:base64.b64encode(b).decode()
F=[('Archivo','../../fonts/archivo-var.woff2','100 900','62% 125%'),('Archivo Exp','../../fonts/archivo-var.woff2','100 900','62% 125%'),('Switzer','../../fonts/switzer-var.woff2','100 900',None),('Anton','fonts/anton.woff2','400',None),('Geist','fonts/geist.woff2','100 900',None),('Instrument Sans','fonts/instrument-sans.woff2','400 700','75% 100%'),('Inter Tight','fonts/inter-tight.woff2','100 900',None)]
seen={};css=''
for n,f,w,s in F:
    css+="@font-face{font-family:'%s';font-weight:%s;%sfont-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(n,w,'font-stretch:%s;'%s if s else '',b64(open(os.path.join(H,f),'rb').read()))
img={}
for k,f in (('pass','os-pass'),('wall','st-wall')):
    im=Image.open(os.path.join(D,'images','lab',f+'.webp')).convert('RGB'); im=im.resize((1400,round(im.height*1400/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'WEBP',quality=76,method=6); img[k]='data:image/webp;base64,'+b64(b.getvalue())
h=rd('base.html')
for k,v in (('/*FONTS*/',css),('/*CSS*/',rd('options.css')),('/*STACK*/',open(os.path.join(D,'generative','stack.js'),encoding='utf-8').read()),('/*DATA*/',rd('data.js').replace('/*IMG*/{}',json.dumps(img))),('/*FX*/',rd('fx.js')),('/*OPTIONS*/',rd('options.js').replace('/*REFS*/{}',rd('refs.json'))),('/*BOOT*/',rd('boot.js'))):
    assert h.count(k)==1,k; h=h.replace(k,v)
os.makedirs(os.path.join(out,'revamp'),exist_ok=True); open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(h); shutil.copy(os.path.join(H,'lib.js'),os.path.join(out,'revamp','lib.js')); print(len(h.encode())//1024,'KB')
