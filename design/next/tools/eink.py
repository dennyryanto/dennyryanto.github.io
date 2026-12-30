#!/usr/bin/env python3
"""The three e-ink screens of the lab, redrawn flat from the photographs so a render can stay sharp: the two faces of the Garmin daily brief
(800 by 480) and the shelf label of the shoe tracker (400 by 240). Drawn at the panels' own size and turned to one bit with Floyd-Steinberg
   dithering, as the real renderer does, so every grey is made of black dots.
   usage: eink.py FONTS      FONTS: a node_modules folder with @fontsource/rubik, @fontsource/inter-tight and @phosphor-icons/core
   writes ../mockups/worlds/screens/{brief-1,brief-2,shoe-label}.png with every dot four pixels wide.
Left out: the last run's heart rate, which the photograph cuts short. The time of the sync follows the time in the header."""
import pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image
NM = pathlib.Path(sys.argv[1]).resolve(); HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent.parent / "mockups/worlds/screens"
PH = NM / "@phosphor-icons/core/assets"
def ic(n, s=14, kind="fill"):
    t = (PH / kind / f"{n}{'' if kind == 'regular' else '-' + kind}.svg").read_text()
    return t.replace("<svg ", f'<svg class="i" style="width:{s}px;height:{s}px" ', 1)
LUNGS = '<svg class="i" style="width:15px;height:14px" viewBox="0 0 30 28" fill="currentColor"><path d="M13.500 1h3v9l4 3V8.500C20.500 6 22 5 23.500 5.800 27.500 8.500 29 16 29 23c0 3.500-2.500 4.500-5 3.500l-4.500-2c-1.500-.7-2-1.500-2-3v-6L15 13.800l-2.500 1.700v6c0 1.500-.5 2.300-2 3l-4.500 2C3.500 27.500 1 26.500 1 23 1 16 2.500 8.500 6.500 5.800 8 5 9.500 6 9.500 8.500V13l4-3Z"/></svg>'
face = lambda fam, f, w: f"@font-face{{font-family:{fam};font-weight:{w};src:url(file://{NM}/@fontsource/{f}/files/{f}-latin-{w}-normal.woff2)}}"
CSS = "".join(face("R", "rubik", w) for w in (400, 500, 600, 700)) + "".join(face("T", "inter-tight", w) for w in (400, 500, 600, 700, 800)) + """
*{box-sizing:border-box;margin:0;padding:0}body{background:#fff}.f{position:relative;width:800px;height:480px;background:#fff;color:#000;font:400 12px/16px R;overflow:hidden}
.i{flex:none;fill:currentColor}b,strong{font-weight:600}.c{font-weight:500;font-size:11px;line-height:14px;letter-spacing:.07em;text-transform:uppercase;display:flex;align-items:center;gap:6px}
header{display:grid;grid-template-columns:138px 226px 156px 1fr;height:88px;background:#000;color:#fff;padding:13px 16px 0}
header>div{display:flex;gap:12px;align-items:center;height:62px}header>div+div{border-left:2px solid #fff;padding-left:18px}header>div:last-child{border:0;padding:0;justify-content:flex-end;text-align:right}
header big{display:block;font-size:22px;line-height:27px;font-weight:600}.bx{display:inline-flex;align-items:center;gap:6px;border:2px solid currentColor;padding:1px 7px;font-weight:600;font-size:11px;line-height:15px;letter-spacing:.07em}.bx.k{background:#000;color:#fff;border-color:#000}
.v{display:grid;grid-template-columns:repeat(4,1fr);height:148px;border-bottom:2px solid #000}.v>div{padding:12px 14px 0 16px}.v>div+div{border-left:2px solid #000}
.n{font-size:46px;line-height:50px;font-weight:700;margin-top:5px;letter-spacing:-.01em}.n small{font-size:12px;font-weight:400;margin-left:6px;vertical-align:14px;letter-spacing:0}.br{height:9px;border:2px solid #000;margin:5px 0 9px;background:linear-gradient(#000,#000) 0 0/var(--p) 100% no-repeat #C4C4C4}.v p:last-child{margin-top:5px}
.m{display:grid;grid-template-columns:1.17fr 1fr;height:186px;border-bottom:2px solid #000}.m>div{position:relative;padding:13px 16px}.m>div+div{border-left:2px solid #000}
.m h2{display:flex;align-items:center;gap:9px;font-size:22px;line-height:28px;font-weight:600;margin:4px 0 8px}.lo{position:absolute;left:16px;bottom:11px}.lo p{display:flex;gap:7px;align-items:center;line-height:19px}
.r{display:grid;grid-template-columns:104px 1fr auto;align-items:center;height:28px}.r b{font-size:15px}.r small{font-size:12px;font-weight:400;margin-left:6px}
footer{background:#E4E4E4;display:flex;height:58px;align-items:center;padding:0 16px;gap:16px}footer>div{display:flex;gap:9px;align-items:center;height:36px;line-height:15px}footer>div+div:not(.bx){border-left:2px solid #000;padding-left:16px}footer b{font-size:14px;line-height:17px}footer .bx{background:#fff;margin-left:auto;height:28px;padding:0 11px}
.g{display:grid;grid-template-columns:200px 1fr 212px;height:334px;border-bottom:2px solid #000}.g>div{padding:12px 14px}.g>div+div{border-left:2px solid #000}.g h2{font-size:21px;line-height:27px;font-weight:600;margin-top:2px}
.w{position:absolute;left:14px;top:176px;width:172px;height:238px;display:grid;grid-template-columns:repeat(4,1fr);gap:8px;align-items:end;text-align:center}.w i{display:block;border-radius:6px;background:#000;margin:5px 0 4px}.w u{display:inline-block;text-decoration:none;font-weight:600;font-size:13px;writing-mode:vertical-rl;rotate:180deg}
.w .d{background:#8C8C8C;border:2px solid #000}
.k7{display:grid;grid-template-columns:repeat(7,1fr);gap:7px 0;justify-items:center;margin-top:8px}.k7 span{display:grid;place-items:center;width:39px;height:39px;border-radius:50%}.k7 .h{height:16px;font-weight:500;font-size:11px;letter-spacing:.05em}.k7 .o{border:2px solid #000;background:#DDD}.k7 .t{border:3px solid #000;font-weight:600}.k7 .x{background:#000;color:#fff;display:flex;justify-content:center;align-items:center;gap:1px}
.g .sd{padding:0}.sd>div{height:111px;padding:11px 14px 0}.sd>div+div{border-top:2px solid #000}.sd .c span{margin-left:auto;font-weight:400;letter-spacing:0;text-transform:none;font-size:12px}.q{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;align-items:end;height:29px;margin-top:2px}.q i{background:#000;border-radius:3px}
footer p,.k7 .o{text-shadow:1px 0 #fff,-1px 0 #fff,0 1px #fff,0 -1px #fff,1px 1px #fff,-1px -1px #fff,1px -1px #fff,-1px 1px #fff,2px 0 #fff,-2px 0 #fff,0 2px #fff,0 -2px #fff}footer>div:not(.bx)>.i{background:#fff;border-radius:4px;outline:2px solid #fff}
.l{position:relative;width:400px;height:240px;background:#fff;color:#000;font:400 15px/19px T;padding:15px 20px}.l h1{font:700 27px/31px T;letter-spacing:-.015em}.l .c{font:600 13px/17px T;letter-spacing:.045em}.l hr{border:0;border-top:2px solid #000;margin:9px 0}
.l .a{display:grid;grid-template-columns:136px 1fr}.l .k{font:800 60px/56px T;letter-spacing:-.03em}.l .z{background:#C8C8C8;position:relative;height:25px;border:2px solid #000;margin:8px 0 7px}.l .z i{position:absolute;left:0;top:0;bottom:0;width:43%;background:#000}.l .e{display:flex;justify-content:space-between;align-items:center}
"""
def head(day, date, w, deg, wind, aq): return f'''<header><div><p><span class="c">{day}</span><big>{date}</big>PRODUCTIVE PHASE</p></div><div>{ic("cloud", 34)}<p><span class="c">{w}</span><big>{deg}</big>{wind}</p></div>
<div>{ic("wind", 30, "bold")}<p><span class="c">Air quality</span><big>{aq}</big><span class="bx">MODERATE</span></p></div><div><p><span class="c" style="justify-content:flex-end">Race predictions</span><big><small style="font-size:12px;font-weight:500;vertical-align:5px;margin-right:7px">FM</small>4:15:45</big>HM 1:53:21 · 10K 48:55 · 5K 23:20</p></div></header>'''
def foot(steps, at): return f'''<footer><div>{ic("person-simple-run", 22)}<p><span class="c">7-day run</span><b>6.1 km</b></p></div><div>{ic("barbell", 22)}<p><span class="c">Strength</span><b>3x</b> this week</p></div><div>{ic("chart-line", 20, "bold")}<p><span class="c">Load</span><b>467</b> Optimal</p></div><div>{ic("footprints", 22)}<p><span class="c">Steps</span><b>{steps}</b> / 7k</p></div><div class="bx">{ic("bell", 14)}SYNCED {at}</div></footer>'''
vit = lambda i, n, v, p, ii, s, x="": f'<div><p class="c">{i}{n}</p><p class="n">{v}</p><p class="br" style="--p:{p}%"></p><p class="c">{ii}{s}</p>{x}</div>'
F1 = f'''<div class="f" id="brief-1">{head("Thursday · 16:00", "21 MAY", "Mostly clear · WQ", "33°C", "Wind 19 km/h", 57)}
<div class="v">{vit(ic("lightning"), "Training readiness", "61", 61, ic("seal-check"), "Moderate to train", "<p>Fully recovered · 05:28</p>")}{vit(ic("battery-high", 16), "Body battery", "61", 61, ic("seal-check"), "Good")}{vit(LUNGS, "VO2 max", "50<small>mL</small>", 78, ic("medal"), "Excellent")}{vit(ic("fire"), "Endurance score", "5846", 100, ic("trend-up", 14, "bold"), "Stable")}</div>
<div class="m"><div><p class="c">{ic("calendar-check")}Today's suggestion</p><h2>{ic("person-simple-run", 24)}Easy Run</h2><p>50 min · Zone 2, Aerobic Base</p><p style="margin-top:9px"><span class="bx">{ic("tag", 12)}~ BASE</span></p>
<div class="lo"><p>{ic("clock-counter-clockwise", 14, "bold")}Treadmill Running · 8.6 km · 51:02</p><p>{ic("medal")}10K PR · 48:33 · 14 February 2026</p></div></div>
<div><p class="c" style="margin-bottom:6px">{ic("heartbeat", 15)}Recovery</p>''' + "".join(f'<div class="r"><span class="c">{ic(i, 14, k)}{n}</span><span><b>{v}</b>{s}</span>{b}</div>' for i, k, n, v, s, b in (
    ("moon", "fill", "Sleep", "7h 17m", "<small>90/100</small>", '<span class="bx k">GOOD</span>'), ("pulse", "bold", "HRV", "80 ms", "", '<span class="bx k">BALANCED</span>'), ("heart", "fill", "RHR", "38 bpm", "", ""),
    ("wind", "bold", "Resp", "12.0 brpm", "", ""), ("chart-line", "bold", "Factor", "Stress", "", '<span class="bx">MODERATE</span>'))) + f'</div></div>{foot("11,619", "16:00")}</div>'
D = {3: "s", 4: "r", 5: "rs", 7: "rs", 8: "s", 9: "r", 11: "s", 13: "r", 16: "s", 18: "rs", 20: "s", 21: "r"}
def cell(n):
    if n < 1: return f"<span>{30 + n}</span>"
    if n in D: return '<span class="x">' + "".join(ic({"r": "person-simple-run", "s": "barbell"}[q], 15 if len(D[n]) > 1 else 19) for q in D[n]) + "</span>"
    return f'<span class="{"t" if n == 22 else "o" if n > 22 else ""}">{n}</span>'
F2 = f'''<div class="f" id="brief-2">{head("Friday · 08:09", "22 MAY", "Overcast · WQ", "31°C", "UV 0 · Wind 3 km/h", 51)}
<div class="g"><div><p class="c">{ic("person-simple-run", 15)}Weekly km</p><h2>14.7 km</h2><p>this week · avg 13.3/wk</p><div class="w">''' + "".join(f'<div><u>{v}</u><i class="{c}" style="height:{v * 7.4:.0f}px"></i>{n}</div>' for n, v, c in (("W-3", 8.6, ""), ("W-2", 23.4, ""), ("W-1", 7.7, ""), ("<b>W-0</b>", 14.7, "d"))) + f'''</div></div>
<div><p class="c">{ic("calendar-check")}Activity, May 2026</p><div class="k7">{"".join(f'<span class="h">{x}</span>' for x in "MON TUE WED THU FRI SAT SUN".split())}{"".join(cell(n) for n in range(-3, 32))}</div></div>
<div class="sd"><div><p class="c">{ic("moon")}Sleep needed<span>tonight</span></p><h2>8h 30m</h2><p><b>+40m more than usual</b><br>sleep debt · rest more tonight</p></div>
<div><p class="c">{ic("moon")}Sleep score<span>avg 86</span></p><h2>90 <small style="font-size:12px;font-weight:400">last night</small></h2><p class="q">{"".join(f'<i style="height:{h}px"></i>' for h in (24, 23, 28, 25, 20, 26, 3))}</p></div>
<div><p class="c">{ic("fire")}Endurance</p><h2>5846 <small style="font-size:12px;font-weight:400">+0</small></h2><p class="q">{"".join(f'<i style="height:{h}px"></i>' for h in (3, 3, 28, 24, 22, 27, 3))}</p></div></div></div>{foot("12,807", "08:09")}</div>'''
LB = '''<div class="l" id="shoe-label"><p class="c">NIKE</p><h1>Alphafly Next% 2</h1><p>Volt / Black / University Gold</p><hr><div class="a"><div><p class="k">342</p><p class="c">KM TOTAL</p></div><div><p class="c" style="margin-top:2px">SHOE LIFE · 800 KM CAP</p><p class="z"><i></i></p><p><b style="font-weight:700">43%</b> · 457 km left</p></div></div><hr><div class="e"><span class="c">LAST RUN</span><b style="font:700 17px/20px T">APR 16, 2026</b></div></div>'''
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "e.html"; f.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{F1}{F2}{LB}")
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:800,height:1300},deviceScaleFactor:1});await p.goto('file://%s');await p.evaluate(()=>document.fonts.ready);"
          "for(const n of ['brief-1','brief-2','shoe-label'])await p.locator('#'+n).screenshot({path:'%s/'+n+'.png'});await b.close()})()") % (f, OUT)
    subprocess.run(["node", "-e", js], check=True)

def one_bit(p):
    """black or white, with the rest pushed on to the dots that follow; type is first pulled apart so its edges stay clean"""
    a = np.asarray(Image.open(p).convert("L")).astype(float); flat = np.isin(a, (0, 140, 196, 200, 221, 228, 255)); a = np.where(flat, a, np.clip((a - 150) * 6 + 150, 0, 255)); h, w = a.shape; a = np.pad(a, 1)
    for y in range(1, h + 1):
        for x in range(1, w + 1):
            o = a[y, x]; n = 255.0 if o > 127 else 0.0; a[y, x] = n; d = o - n
            if d: a[y, x + 1] += d * 7 / 16; a[y + 1, x - 1] += d * 3 / 16; a[y + 1, x] += d * 5 / 16; a[y + 1, x + 1] += d / 16
    Image.fromarray(a[1:-1, 1:-1].astype("uint8")).resize((w * 4, h * 4), Image.NEAREST).convert("1").save(p, optimize=True)
for n in ("brief-1", "brief-2", "shoe-label"): one_bit(OUT / f"{n}.png")
