"""MATA2, the cinema app, redrawn for the About page as three phones that read in order: the film, its showtimes, the paid ticket.
It replaces a soft 924 pixel picture of eight screens. Kept from those screens: the dark ground and the sand colour, the votes
(97), Anggrek XXI and its hearts, seats E17 and E18, the sums of the ticket. The film and its poster are made up and drawn here,
because the old picture showed real film posters and faces.

    python3 tools/mata2.py FONT_DIR      # the "files" folder of @fontsource/montserrat; writes shots/mata2.jpg, then: python3 pics.py"""
import base64, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(pathlib.Path(sys.argv[1]) / f'montserrat-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800))
SAND = "#D9B07C"
ic = lambda d, w=22, f="none": f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="{f}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
BACK, SHARE = ic('<path d="M15 5l-7 7 7 7"/>'), ic('<circle cx="6" cy="12" r="2.500"/><circle cx="17" cy="6" r="2.500"/><circle cx="17" cy="18" r="2.500"/><path d="M8.300 10.800l6.400-3.500M8.300 13.200l6.400 3.500"/>')
UP = '<path d="M7 11v9H4v-9zM7 11l4-7c1.500 0 2.500 1 2.500 2.500V10H19a1.800 1.800 0 0 1 1.800 2.200l-1.500 6.300A2 2 0 0 1 17.300 20H7"/>'
HEART = '<path d="M12 20S4 15 4 9.500A4.200 4.200 0 0 1 12 7.500 4.200 4.200 0 0 1 20 9.500C20 15 12 20 12 20z"/>'
bar = lambda t: f'<div class="sb"><span>{t}</span><svg viewBox="0 0 44 14" fill="#fff"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="5" width="3" height="8" rx="1"/><rect x="10" y="2" width="3" height="11" rx="1"/><rect x="21" y="2.5" width="19" height="10" rx="3" fill="none" stroke="#fff" stroke-width="1.3"/><rect x="23" y="4.5" width="15" height="6" rx="1.5"/><rect x="41.5" y="5.5" width="1.8" height="4" rx=".9"/></svg></div>'
stars = "".join(f'<circle cx="{(i * 83 + 17) % 320}" cy="{(i * 47 + 9) % 210}" r="{.6 + i % 3 * .35}" opacity="{.35 + i % 4 * .15}"/>' for i in range(38))
win = "".join(f'<rect x="{x}" y="371" width="13" height="9" rx="1.5"/>' for x in range(6, 220, 19))
arch = "".join(f'<path d="M{x} 470v-46a19 19 0 0 1 38 0v46z"/>' for x in range(-14, 330, 50))
POSTER = f'''<svg class="po" viewBox="0 0 320 480" preserveAspectRatio="xMidYMin slice"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0B1524"/><stop offset=".45" stop-color="#24405A"/><stop offset=".72" stop-color="#B5694A"/><stop offset=".84" stop-color="#EBB072"/></linearGradient>
<radialGradient id="gl"><stop stop-color="#FFE9C4" stop-opacity=".55"/><stop offset="1" stop-color="#FFE9C4" stop-opacity="0"/></radialGradient><linearGradient id="bm" x1="0" x2="1"><stop stop-color="#FFE7B8" stop-opacity=".85"/><stop offset="1" stop-color="#FFE7B8" stop-opacity="0"/></linearGradient></defs>
<rect width="320" height="480" fill="url(#sky)"/><g fill="#fff">{stars}</g><circle cx="206" cy="196" r="150" fill="url(#gl)"/><circle cx="206" cy="196" r="66" fill="#FBE6C2"/><g fill="#E9CDA0" opacity=".6"><circle cx="186" cy="178" r="12"/><circle cx="226" cy="212" r="17"/><circle cx="214" cy="164" r="7"/></g>
<path d="M0 318l52-58 34 30 50-74 58 84 38-40 88 74v90H0z" fill="#4A4B5C"/><path d="M0 356l70-52 56 40 64-48 60 50 70-38v90H0z" fill="#2A2E3E"/>
<path d="M258 372L330 350v44l-72-10z" fill="url(#bm)"/><path d="M-10 362h226c26 0 42 10 46 28H-10z" fill="#0C0F17"/><g fill="#FFD48A">{win}</g><path d="M238 369c8 1 13 5 16 11h-16z" fill="#FFD48A"/>
<path d="M-10 390h340v90H-10z" fill="#141826"/><g fill="#23293B">{arch}</g></svg>'''
day = lambda d, n, on="": f'<i class="{on}"><small>{d}</small>{n}</i>'
hall = lambda name, fav, times, sel=None: f'<section><h3>{name}<em class="{"on" if fav else ""}">{ic(HEART, 22, "currentColor" if fav else "none")}</em></h3><p>{"".join(f"""<u class="{"on" if t == sel else ""}">{t}</u>""" for t in times)}</p></section>'
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#fff;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.p{{position:absolute;top:66px;width:342px;height:708px;border-radius:54px;background:#0b0b0c;padding:11px;box-shadow:0 40px 60px -14px rgba(0,0,0,.52),0 8px 20px rgba(0,0,0,.2),inset 0 0 0 2px #57575b}}.p1{{left:173px}}.p2{{left:579px}}.p3{{left:985px}}
.s{{position:relative;height:100%;border-radius:43px;overflow:hidden;background:#131315}}.sb{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;padding:15px 26px 0;font-size:15px;font-weight:700}}.sb svg{{width:48px}}
.nv{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;height:44px;margin-top:10px;padding:0 20px;font-size:18px;font-weight:700}}.nv svg{{flex:none}}.hm{{position:absolute;left:50%;bottom:9px;width:112px;height:4px;margin-left:-56px;border-radius:2px;background:#fff}}
.po{{position:absolute;left:0;top:0;width:100%;height:480px}}.s1::after{{content:"";position:absolute;left:0;right:0;top:0;bottom:0;background:linear-gradient(180deg,rgba(10,14,22,.45) 0,rgba(10,14,22,0) 16%,rgba(19,19,21,0) 44%,rgba(19,19,21,.94) 65%,#131315 70%)}}
.in{{position:absolute;z-index:2;left:20px;right:20px;bottom:34px;text-align:center}}h1{{font-size:38px;line-height:42px;font-weight:800;letter-spacing:-.02em}}.in p{{margin-top:8px;font-size:15px;font-weight:500;color:#BDBAB6}}
.vo{{display:flex;justify-content:center;align-items:center;gap:20px;margin:18px 0 20px;font-size:28px;font-weight:700}}.vo svg:last-child{{transform:rotate(180deg);color:#A9A6A2}}.vo svg:first-child{{color:{SAND}}}
.bt{{height:58px;border-radius:29px;background:{SAND};color:#1B1510;display:grid;place-items:center;font-size:18px;font-weight:700}}
.dy{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:16px 20px 0}}.dy i{{height:70px;border-radius:16px;background:#222225;font-style:normal;font-size:23px;line-height:26px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:center}}.dy small{{font-size:13px;line-height:18px;font-weight:500;color:#BDBAB6}}.dy .on{{background:#F4EFE8;color:#17130F}}.dy .on small{{color:#5d554b}}
section{{margin:0 20px;padding:19px 0 20px;border-bottom:1px solid #2C2C30}}section:last-of-type{{border:0}}h3{{display:flex;justify-content:space-between;align-items:center;font-size:18px;line-height:24px;font-weight:700}}h3 em{{color:#8d8a87;height:22px}}h3 em.on{{color:{SAND}}}
section p{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:13px}}u{{text-decoration:none;height:42px;border-radius:11px;background:#2B2B2F;display:grid;place-items:center;font-size:15.5px;font-weight:600;color:#E6E3DF}}u.on{{background:{SAND};color:#1B1510;font-weight:700}}
.ok{{position:relative;z-index:2;text-align:center;padding-top:20px;font-size:25px;line-height:32px;font-weight:700}}.ok span{{display:grid;place-items:center;width:78px;height:78px;margin:0 auto 14px;border-radius:50%;background:{SAND};color:#1B1510}}.ok svg{{stroke-width:2.6}}
.tk{{position:absolute;left:20px;right:20px;top:202px;height:368px;border-radius:20px;background:#F6F2EC;color:#1B1712;padding:20px 20px 0;-webkit-mask:radial-gradient(circle 11px at 0 206px,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 206px,#0000 98%,#000) right/51% 100% no-repeat}}
.tk h2{{font-size:22px;line-height:28px;font-weight:800;letter-spacing:-.01em}}.tk .at{{font-size:15px;line-height:20px;font-weight:500;color:#6A6259}}.tk dl{{display:grid;grid-template-columns:1.25fr 1fr;gap:14px 12px;margin-top:16px}}dt{{font-size:13px;line-height:18px;font-weight:500;color:#6A6259}}dd{{font-size:18px;line-height:23px;font-weight:700}}
.tk hr{{position:absolute;left:18px;right:18px;top:205px;border:0;border-top:2px dashed #CFC6BA}}.su{{position:absolute;left:20px;right:20px;top:228px}}.su p{{display:flex;justify-content:space-between;font-size:15px;line-height:28px;font-weight:500;color:#6A6259}}.su p.t{{margin-top:10px;padding-top:12px;border-top:1px solid #E0D8CD;font-size:21px;line-height:30px;font-weight:800;color:#1B1712}}
.p2 .bt,.p3 .bt{{position:absolute;left:20px;right:20px;bottom:34px}}
</style><div class="ci"></div>
<div class="p p1"><div class="s s1">{POSTER}{bar("19:20")}<div class="nv">{BACK}{SHARE}</div><div class="in"><h1>Night Train</h1><p>Drama</p><div class="vo">{ic(UP, 30)}97{ic(UP, 30)}</div><div class="bt">Buy ticket</div></div><i class="hm" style="z-index:3"></i></div></div>
<div class="p p2"><div class="s">{bar("19:21")}<div class="nv">{BACK}Schedule{SHARE}</div><div class="dy">{day("Fri", 14)}{day("Sat", 15, "on")}{day("Sun", 16)}{day("Mon", 17)}</div>
<div style="height:8px"></div>{hall("Anggrek XXI", 1, ["13:00", "15:30", "18:15", "21:05"], "21:05")}{hall("Plaza Indonesia XXI", 0, ["12:45", "15:15", "18:15", "21:05"])}{hall("Senayan City XXI", 0, ["13:30", "16:00", "18:30", "21:15"])}<div class="bt">Choose seats</div><i class="hm"></i></div></div>
<div class="p p3"><div class="s">{bar("19:23")}<div class="ok"><span>{ic('<path d="M5 12.500l4.800 4.800L19.500 7.500"/>', 44)}</span>Ticket paid</div>
<div class="tk"><h2>Night Train</h2><p class="at">Anggrek XXI</p><dl><div><dt>Date</dt><dd>Sat 15 Oct</dd></div><div><dt>Time</dt><dd>21:05</dd></div><div><dt>Seats</dt><dd>E17, E18</dd></div><div><dt>Tickets</dt><dd>2</dd></div></dl><hr><div class="su"><p><span>2 × 75.000</span><span>150.000</span></p><p><span>Fees</span><span>4.000</span></p><p class="t"><span>Paid</span><span>154.000</span></p></div></div>
<div class="bt">My tickets</div><i class="hm"></i></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/mata2.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
