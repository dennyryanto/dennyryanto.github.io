"""Draws artboards of an unzipped .sketch file as SVG: shapes, text, pictures, masks. Open the file with load(folder), then board(page, artboard).
Gotham is drawn in Montserrat, Gotham Condensed in Barlow Semi Condensed and SF in Inter Tight, the nearest open faces."""
import json,glob,re,base64,sys,html,collections
P={}; ROOT=['']
def load(folder):
    ROOT[0]=str(folder)+'/'
    for f in glob.glob(ROOT[0]+'pages/*.json'):
        p=json.load(open(f)); P[p['name']]=p
SEEN=collections.Counter(); uid=[0]
def nid(): uid[0]+=1; return f'i{uid[0]}'
def col(c,o=1): return f'rgb({c["red"]*255:.0f},{c["green"]*255:.0f},{c["blue"]*255:.0f})',c['alpha']*o
def pt(s): return [float(x) for x in re.findall(r'-?[\d.]+(?:e-?\d+)?',s)]
def path(l):
    k=l['_class']; w,h=l['frame']['width'],l['frame']['height']; pts=l.get('points') or []
    if not pts:
        return f'M0 0H{w}V{h}H0Z'
    X=[]
    for q in pts:
        a,b,c=pt(q['point']),pt(q['curveFrom']),pt(q['curveTo'])
        X.append(dict(p=(a[0]*w,a[1]*h),f=(b[0]*w,b[1]*h),t=(c[0]*w,c[1]*h),hf=q.get('hasCurveFrom'),ht=q.get('hasCurveTo'),r=q.get('cornerRadius',0) or 0))
    closed=l.get('isClosed',l.get('path',{}).get('isClosed',True)); n=len(X)
    if k=='rectangle' and not any(q['r'] for q in X) and l.get('fixedRadius'):
        for q in X:q['r']=l['fixedRadius']
    d='';segs=[]
    def corner(i):
        q=X[i]; a=X[i-1]['p']; b=X[(i+1)%n]['p']; p=q['p']
        import math
        la=math.dist(a,p) or 1; lb=math.dist(b,p) or 1; r=min(q['r'],la/2,lb/2)
        return ((p[0]+(a[0]-p[0])*r/la,p[1]+(a[1]-p[1])*r/la),(p[0]+(b[0]-p[0])*r/lb,p[1]+(b[1]-p[1])*r/lb))
    for i,q in enumerate(X):
        rnd=q['r']>0 and not q['hf'] and not q['ht'] and (closed or 0<i<n-1)
        s,e_=(corner(i) if rnd else (q['p'],q['p']))
        if i==0: d+=f'M{s[0]:.3f} {s[1]:.3f}'
        else:
            pr=X[i-1]
            d+=(f'C{pr["f"][0]:.3f} {pr["f"][1]:.3f} {q["t"][0]:.3f} {q["t"][1]:.3f} {s[0]:.3f} {s[1]:.3f}' if pr['hf'] or q['ht'] else f'L{s[0]:.3f} {s[1]:.3f}')
        if rnd: d+=f'A{abs(q["r"]) if 0 else min(q["r"],w/2,h/2):.3f} {min(q["r"],w/2,h/2):.3f} 0 0 1 {e_[0]:.3f} {e_[1]:.3f}'
    if closed:
        pr,q=X[-1],X[0]
        if pr['hf'] or q['ht']: d+=f'C{pr["f"][0]:.3f} {pr["f"][1]:.3f} {q["t"][0]:.3f} {q["t"][1]:.3f} {q["p"][0]:.3f} {q["p"][1]:.3f}'
        d+='Z'
    return d
def tf(l):
    f=l['frame']; t=f'translate({f["x"]:.3f} {f["y"]:.3f})'; w,h=f['width'],f['height']
    if l.get('rotation'): t+=f' rotate({-l["rotation"]:.3f} {w/2} {h/2})'
    if l.get('isFlippedHorizontal'): t+=f' translate({w} 0) scale(-1 1)'
    if l.get('isFlippedVertical'): t+=f' translate(0 {h}) scale(1 -1)'
    return t
def paint(l,d,rule='evenodd'):
    st=l.get('style') or {}; o='';sh=[s for s in st.get('shadows',[]) if s['isEnabled']]
    flt=''
    if sh:
        s=sh[0];i=nid();c,a=col(s['color']); o+=f'<filter id="{i}" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="{s["offsetX"]}" dy="{s["offsetY"]}" stdDeviation="{s["blurRadius"]/2}" flood-color="{c}" flood-opacity="{a}"/></filter>'; flt=f' filter="url(#{i})"'
    for f in st.get('fills',[]):
        if not f['isEnabled']: continue
        if f['fillType']==0: c,a=col(f['color']); o+=f'<path d="{d}" fill="{c}" fill-opacity="{a:.3f}" fill-rule="{rule}"{flt}/>'; flt=''
        elif f['fillType']==1:
            g=f['gradient'];i=nid();a,b=pt(g['from']),pt(g['to']); o+=f'<linearGradient id="{i}" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}">'+''.join(f'<stop offset="{s["position"]}" stop-color="{col(s["color"])[0]}" stop-opacity="{s["color"]["alpha"]}"/>' for s in g['stops'])+f'</linearGradient><path d="{d}" fill="url(#{i})"/>'
        else:
            SEEN['imgfill']+=1
            im=f.get('image',{}).get('_ref')
            if im: i=nid(); w,h=l['frame']['width'],l['frame']['height']; o+=f'<clipPath id="{i}"><path d="{d}"/></clipPath><image clip-path="url(#{i})" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" href="{uri(im)}"/>'
    for b in st.get('borders',[]):
        if not b['isEnabled'] or b.get('fillType',0)!=0: continue
        c,a=col(b['color']); t=b['thickness']; dash=(st.get('borderOptions') or {}).get('dashPattern') or []
        dd=f' stroke-dasharray="{" ".join(map(str,dash))}"' if dash else ''
        if b['position']==0: o+=f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{t}"{dd}/>'
        else: i=nid(); o+=(f'<clipPath id="{i}"><path d="{d}"/></clipPath><path clip-path="url(#{i})" d="{d}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{2*t}"{dd}/>' if b['position']==1 else f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity="{a}" stroke-width="{t*2}"{dd}/>')
    return o
def uri(r):
    r=r if r.endswith('.png') else r+'.png'; return 'data:image/png;base64,'+base64.b64encode(open(ROOT[0]+r,'rb').read()).decode()
W={'thin':200,'light':300,'book':400,'regular':400,'roman':400,'medium':500,'semibold':600,'demi':600,'bold':700,'black':800,'ultra':900}
def text(l):
    s=l['attributedString']; st=s['string']; w,h=l['frame']['width'],l['frame']['height']; al='left'; spans='';lh=None
    big=max(a['attributes']['MSAttributedStringFontAttribute']['attributes']['size'] for a in s['attributes']); one='\n' not in st.strip() and h<big*2.3
    for a in s['attributes']:
        A=a['attributes']; F=A['MSAttributedStringFontAttribute']['attributes']; n=F['name']; SEEN['font '+n]+=1
        c=A.get('MSAttributedStringColorAttribute') or dict(red=0,green=0,blue=0,alpha=1); c,al_=col(c)
        ps=A.get('paragraphStyle') or {}; al={0:'left',1:'right',2:'center'}.get(ps.get('alignment',0),'left'); lh=ps.get('minimumLineHeight') or ps.get('maximumLineHeight') or lh
        wt=next((v for k,v in sorted(W.items(),key=lambda z:-len(z[0])) if k in n.lower()),400)
        t=st[a['location']:a['location']+a['length']]
        if A.get('MSAttributedStringTextTransformAttribute')==1: t=t.upper()
        if one: lh=h
        fam='Barlow Semi Condensed' if 'condensed' in n.lower() else ('Montserrat' if 'gotham' in n.lower() or 'montserrat' in n.lower() else 'Inter Tight')
        SZ=F['size']*(.955 if fam=='Montserrat' and 'gotham' in n.lower() else 1)
        spans+=f'<span style="font:{wt} {SZ:.2f}px/{(str(lh)+"px") if lh else "1.2"} {fam!r};color:{c};opacity:{al_:.2f};letter-spacing:{A.get("kerning",0) or 0}px">{html.escape(t)}</span>'
    return f'<foreignObject x="-40" width="{w+80}" height="{h+40}" style="overflow:visible"><div xmlns="http://www.w3.org/1999/xhtml" style="margin:0 40px;width:{w+(.5)}px;text-align:{al};white-space:{"pre" if one else "pre-wrap"};{"display:flex;justify-content:"+{"left":"flex-start","center":"center","right":"flex-end"}[al] if one else ""}">{spans if one else "<div>"+spans+"</div>"}</div></foreignObject>'
def draw(l):
    if not l.get('isVisible',True): return ''
    k=l['_class']; SEEN[k]+=1; op=((l.get('style') or {}).get('contextSettings') or {}).get('opacity',1); b=''
    if k in('group','artboard'): b=kids(l['layers'])
    elif k=='shapeGroup': b=paint(l,' '.join(sub(c) for c in l['layers']))
    elif k in('rectangle','oval','shapePath','triangle','polygon','star'): b=paint(l,path(l))
    elif k=='text': b=text(l)
    elif k=='bitmap': b=f'<image width="{l["frame"]["width"]}" height="{l["frame"]["height"]}" preserveAspectRatio="none" href="{uri(l["image"]["_ref"])}"/>'
    elif k=='symbolInstance': SEEN['SYMBOL '+l['name']]+=1
    return f'<g transform="{tf(l)}" opacity="{op}">{b}</g>'
def sub(c):
    d=path(c) if c['_class']!='shapeGroup' else ' '.join(sub(q) for q in c['layers']); x,y=c['frame']['x'],c['frame']['y']
    import math
    w,h=c['frame']['width'],c['frame']['height']; r=-math.radians(c.get('rotation',0)); sx=-1 if c.get('isFlippedHorizontal') else 1; sy=-1 if c.get('isFlippedVertical') else 1
    def m(px,py):
        px,py=(px-w/2)*sx,(py-h/2)*sy; return px*math.cos(r)-py*math.sin(r)+w/2+x,px*math.sin(r)+py*math.cos(r)+h/2+y
    out='';
    for cmd,args in re.findall(r'([MLCAHVZ])([^MLCAHVZ]*)',d):
        v=[float(z) for z in args.split()]
        if cmd in 'MLC': q=[m(v[i],v[i+1]) for i in range(0,len(v),2)]; out+=cmd+' '.join(f'{a:.3f} {b:.3f}' for a,b in q)
        elif cmd=='A': a,b=m(v[5],v[6]); fl=int(v[4])^(sx*sy<0); out+=f'A{v[0]} {v[1]} {math.degrees(r)} 0 {fl} {a:.3f} {b:.3f}'
        elif cmd=='H': a,b=m(v[0],0); out+=f'L{a} {b}'
        elif cmd=='V': a,b=m(w,v[0]); out+=f'L{a} {b}'; 
        else: out+='Z'
    if 'H0' in d: a,b=m(0,h); out=out[:-1]+f'L{a} {b}Z'
    return out
def kids(ls):
    o='';open_=0
    for l in ls:
        if l.get('shouldBreakMaskChain') and open_: o+='</g>'*open_; open_=0
        o+=draw(l)
        if l.get('hasClippingMask') and l.get('isVisible',True):
            i=nid(); f=l['frame']; d=(' '.join(sub(c) for c in l['layers']) if l['_class']=='shapeGroup' else path(l)) if l['_class']!='group' else f'M0 0H{f["width"]}V{f["height"]}H0Z'
            o+=f'<clipPath id="{i}"><path transform="{tf(l)}" d="{d}"/></clipPath><g clip-path="url(#{i})">'; open_+=1
    return o+'</g>'*open_
def board(page,name,nth=0):
    a=[l for l in P[page]['layers'] if l['name']==name][nth]; w,h=a['frame']['width'],a['frame']['height']
    bg=col(a['backgroundColor'])[0] if a.get('hasBackgroundColor') else '#fff'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;overflow:hidden;background:{bg}">{kids(a["layers"])}</svg>',w,h
