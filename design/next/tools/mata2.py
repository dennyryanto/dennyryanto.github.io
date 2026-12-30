"""MATA2, the cinema app, redrawn for the About page as three phones that read in order: the film (scrolled a little, so its details show), its showtimes, the paid ticket. The day and its showings are the
countdown circle at the start of a reel, read as a clock from noon to midnight: one ring per cinema, one arc per showing, as long as the film.
It replaces a soft 924 pixel picture of eight screens. Kept from those screens: the dark ground and the sand colour, the votes
(97), Anggrek XXI and its hearts, seats E17 and E18, the sums of the ticket. The film, its synopsis and its cast are made up and its poster is painted by poster.py,
because the old picture showed real film posters and faces.

    python3 tools/mata2.py FONT_DIR      # the "files" folder of @fontsource/montserrat; writes shots/mata2.jpg, then: python3 pics.py
    A second word, strip, draws the calendar that was not chosen (days on a strip of film) into shots/mata2-strip.jpg"""
import base64, math, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(pathlib.Path(sys.argv[1]) / f'montserrat-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800))
SAND = "#D9B07C"
ic = lambda d, w=22, f="none": f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="{f}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
BACK, SHARE = ic('<path d="M15 5l-7 7 7 7"/>'), ic('<circle cx="6" cy="12" r="2.500"/><circle cx="17" cy="6" r="2.500"/><circle cx="17" cy="18" r="2.500"/><path d="M8.300 10.800l6.400-3.500M8.300 13.200l6.400 3.500"/>')
UP = '<path d="M7 11v9H4v-9zM7 11l4-7c1.500 0 2.500 1 2.500 2.500V10H19a1.800 1.800 0 0 1 1.800 2.200l-1.500 6.300A2 2 0 0 1 17.300 20H7"/>'
HEART = '<path d="M12 20S4 15 4 9.500A4.200 4.200 0 0 1 12 7.500 4.200 4.200 0 0 1 20 9.500C20 15 12 20 12 20z"/>'
bar = lambda t: f'<div class="sb"><span>{t}</span><svg viewBox="0 0 44 14" fill="#fff"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="5" width="3" height="8" rx="1"/><rect x="10" y="2" width="3" height="11" rx="1"/><rect x="21" y="2.5" width="19" height="10" rx="3" fill="none" stroke="#fff" stroke-width="1.3"/><rect x="23" y="4.5" width="15" height="6" rx="1.5"/><rect x="41.5" y="5.5" width="1.8" height="4" rx=".9"/></svg></div>'
PO = f"data:image/jpeg;base64,{b64(HERE / 'shots/night-train.jpg')}"
POSTER = f'<img class="po" src="data:image/jpeg;base64,{b64(HERE / "shots/night-train.jpg")}">'      # painted by tools/poster.py
frame = lambda d, n, x, c="": f'<i class="{c}" style="--x:{x}%"><small>{d}</small>{n}</i>'          # a day is a frame of the film; the frames pan over the painted poster
strip = '<div class="fs">' + frame("Thu", 13, 0, "old") + frame("Fri", 14, 22, "old") + frame("Today", 15, 58, "on") + frame("Sun", 16, 78) + frame("Mon", 17, 100) + "</div>"
at = lambda t: (int(t[:2]) + int(t[3:]) / 60 - 12.6) * 25.9          # the evening on 280 pixels: 12:36 to 23:25
RUN, NOW = 112 / 60 * 25.9, "19:21"
hall = lambda name, fav, times, sel=None: f'<section><h3>{name}<em class="{"on" if fav else ""}">{ic(HEART, 20, "currentColor" if fav else "none")}</em></h3><p>{"".join(f"""<u class="{"on" if t == sel else "old" if t < NOW else ""}" style="left:{at(t):.1f}px;width:{RUN:.1f}px">{t}</u>""" for t in times)}</p></section>'
STRIP = f'''{strip}
<div class="tl"><div class="ru">{"".join(f"<span style='left:{at(f"{h}:00"):.0f}px'>{h}</span>" for h in (13, 15, 17, 21, 23))}</div><i class="nw" style="left:{at(NOW):.0f}px"><b>Now</b></i>{hall("Anggrek XXI", 1, ["13:00", "15:30", "18:15", "21:05"], "21:05")}{hall("Plaza Indonesia XXI", 0, ["12:45", "15:15", "18:15", "21:05"])}{hall("Senayan City XXI", 0, ["13:30", "16:00", "18:30", "21:15"])}</div>
<p class="pk"><b>21:05</b>Ends at 22:57</p>'''


# option B, the leader: the countdown circle at the start of a reel, read as a clock face from noon to midnight. One ring per cinema, one arc per showing
def pol(r, t, c=150):
    """the point at radius r and hour t; noon is up"""
    a = math.radians((t - 12) * 30 - 90); return f"{c + r * math.cos(a):.2f} {c + r * math.sin(a):.2f}"


hr = lambda t: int(t[:2]) + int(t[3:]) / 60
HALLS = [("Anggrek XXI", 1, ["13:00", "15:30", "18:15", "21:05"]), ("Plaza Indonesia XXI", 0, ["12:45", "15:15", "18:15", "21:05"]), ("Senayan City XXI", 0, ["13:30", "16:00", "18:30", "21:15"])]


def leader():
    o = f'<path d="M150 150L{pol(134, 12)}A134 134 0 1 1 {pol(134, hr(NOW))}Z" fill="#fff" opacity=".07"/>'
    o += "".join(f'<path d="M{pol(136 if h % 3 else 133, h)}L{pol(140, h)}" stroke="#8d8a87" stroke-width="1.500"/>' for h in range(12, 24))
    for n, (name, _, times) in enumerate(HALLS):
        r = 120 - 25 * n; o += f'<circle cx="150" cy="150" r="{r}" fill="none" stroke="#29292D" stroke-width="22"/>'
        for m, t in enumerate(times):
            h, on, old = hr(t), (n, m) == (0, 3), t < NOW; e = h + 112 / 60; pad = 11 / r * 180 / math.pi / 30; low = 90 < (h + .93 - 12) * 30 < 270
            o += f'<path d="M{pol(r, h + pad)}A{r} {r} 0 0 1 {pol(r, e - pad)}" fill="none" stroke="{SAND if on else "#3A3A3F" if old else "#F1EADF"}" stroke-width="22" stroke-linecap="round"/>'
            if h < hr(NOW) < e: continue          # already running: the hand goes through it, no label under the hand
            q = r + (4.6 if low else -4.6)
            o += f'<path id="t{n}{m}" fill="none" d="' + (f'M{pol(q, e)}A{q} {q} 0 0 0 {pol(q, h)}' if low else f'M{pol(q, h)}A{q} {q} 0 0 1 {pol(q, e)}') + f'"/><text fill="{"#8f8c88" if old else "#1B1510"}"><textPath href="#t{n}{m}" startOffset="50%">{t}</textPath></text>'
    o += f'<path d="M{pol(58, hr(NOW))}L{pol(137, hr(NOW))}" stroke="#fff" stroke-width="2.500" stroke-linecap="round"/>'
    o += '<g fill="#9A9793" style="font-size:12px;font-weight:600"><text x="161" y="7">12</text><text x="300" y="143">15</text><text x="161" y="302">18</text><text x="0" y="143">21</text></g>'
    return f"""<svg class="ld" viewBox="0 0 300 300" width="300" height="300"><g stroke="#3B3B40" stroke-width="1.500"><path d="M-20 150H320M150 -8V318"/></g>{o}<circle cx="150" cy="150" r="55" fill="#F4EFE8"/><circle cx="150" cy="150" r="50" fill="none" stroke="#1B1510" stroke-width="1.500" opacity=".25"/><text class="bg" x="150" y="170">15</text><text class="td" x="150" y="128">Today</text></svg>"""


ring = lambda n: '<svg viewBox="0 0 26 26" width="26" height="26" fill="none" stroke-width="2.600">' + "".join(f'<circle cx="13" cy="13" r="{r}" stroke="{"#F1EADF" if k == n else "#4a4a4f"}"/>' for k, r in enumerate((11.5, 7.5, 3.5))) + "</svg>"
LEADER = f"""<style>.ld{{position:absolute;left:10px;top:104px;overflow:visible;text-anchor:middle;font-size:12.500px;font-weight:700}}.bg{{font-size:52px;font-weight:800;letter-spacing:-.03em;fill:#17130F}}.td{{font-size:13px;font-weight:600;fill:#5d554b}}
.dn{{position:absolute;top:112px;text-align:center;font-size:21px;line-height:24px;font-weight:700;color:#BDBAB6}}.dn small{{display:block;font-size:12.500px;line-height:16px;font-weight:600;color:#8d8a87}}
.cn{{position:absolute;left:20px;right:20px;top:421px}}.cn p{{display:flex;align-items:center;gap:11px;height:50px;font-size:15px;font-weight:600;border-top:1px solid #2C2C30}}.cn p:first-child{{border:0}}.cn svg{{flex:none}}.cn b{{margin-left:auto;font-size:15px;font-weight:700;color:#F1EADF}}.cn p.on b{{padding:0 11px;border-radius:15px;line-height:30px;background:{SAND};color:#1B1510}}
</style><p class="dn" style="left:22px"><small>Fri</small>14</p><p class="dn" style="right:22px"><small>Sun</small>16</p>{leader()}
<div class="cn">{"".join(f'<p class="{"on" if n == 0 else ""}">{ring(n)}{name}<b>{t[3] + " to 22:57" if n == 0 else t[3]}</b></p>' for n, (name, _, t) in enumerate(HALLS))}</div>"""
OPTION = sys.argv[2] if len(sys.argv) > 2 else "leader"; SCHEDULE = LEADER if OPTION == "leader" else STRIP
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#fff;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.p{{position:absolute;top:66px;width:342px;height:708px;border-radius:54px;background:#0b0b0c;padding:11px;box-shadow:0 40px 60px -14px rgba(0,0,0,.52),0 8px 20px rgba(0,0,0,.2),inset 0 0 0 2px #57575b}}.p1{{left:173px}}.p2{{left:579px}}.p3{{left:985px}}
.s{{position:relative;height:100%;border-radius:43px;overflow:hidden;background:#131315}}.sb{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;padding:15px 26px 0;font-size:15px;font-weight:700}}.sb svg{{width:48px}}
.nv{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;height:44px;margin-top:10px;padding:0 20px;font-size:18px;font-weight:700}}.nv svg{{flex:none}}.hm{{position:absolute;left:50%;bottom:9px;width:112px;height:4px;margin-left:-56px;border-radius:2px;background:#fff}}
.po{{position:absolute;left:0;top:-146px;width:100%;height:480px;object-fit:cover;object-position:50% 100%}}.s1::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,22,.62) 0,rgba(10,14,22,.3) 14%,rgba(19,19,21,0) 26%,rgba(19,19,21,.12) 37%,rgba(19,19,21,.9) 45%,#131315 48.4%)}}
.in{{position:absolute;z-index:2;left:20px;right:20px;top:290px}}h1{{font-size:36px;line-height:42px;font-weight:800;letter-spacing:-.02em}}
.me{{display:flex;align-items:center;gap:7px;margin-top:10px;white-space:nowrap}}.me b{{display:flex;align-items:center;gap:6px;height:30px;padding:0 10px;border-radius:9px;background:#2B2B2F;font-size:13.5px;font-weight:600;color:#E6E3DF}}.me b.v{{color:{SAND}}}
.sy{{margin-top:15px;font-size:14.5px;line-height:21px;font-weight:500;color:#C9C5C0}}h4{{margin-top:17px;font-size:17px;line-height:22px;font-weight:700}}.ca{{display:flex;gap:14px;margin-top:11px}}.ca i{{width:62px;font-style:normal;text-align:center;font-size:13px;line-height:18px;font-weight:500;color:#C9C5C0}}.ca i::before{{content:attr(data-i);display:grid;place-items:center;width:54px;height:54px;margin:0 auto 7px;border-radius:50%;background:linear-gradient(160deg,#4a4038,#2c2825);color:{SAND};font-size:17px;font-weight:700}}
.ft{{position:absolute;z-index:3;left:0;right:0;bottom:0;height:148px;padding:56px 20px 0;background:linear-gradient(180deg,rgba(19,19,21,0),#131315 42%)}}.th{{position:absolute;z-index:3;right:4px;top:150px;width:3px;height:210px;border-radius:2px;background:rgba(255,255,255,.42)}}
.bt{{height:58px;border-radius:29px;background:{SAND};color:#1B1510;display:grid;place-items:center;font-size:18px;font-weight:700}}
.fs{{position:absolute;left:50%;top:112px;width:492px;height:126px;margin-left:-246px;display:flex;align-items:center;justify-content:center;gap:6px;background:#000;border-block:1px solid #2C2C30}}.fs::before,.fs::after{{content:"";position:absolute;left:0;right:0;height:7px;background:repeating-linear-gradient(90deg,#0000 0 5px,#3A3A3F 5px 14px,#0000 14px 19px)}}.fs::before{{top:6px}}.fs::after{{bottom:6px}}
.fs i{{position:relative;flex:none;width:80px;height:86px;border-radius:5px;overflow:hidden;font-style:normal;font-size:25px;line-height:28px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:9px;text-shadow:0 1px 6px rgba(0,0,0,.7)}}.fs i::before{{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(180deg,rgba(8,8,12,.05) 20%,rgba(8,8,12,.72)),url({PO}) var(--x) 62%/auto 178%;filter:saturate(.35) brightness(.62)}}.fs{{isolation:isolate}}.fs i{{z-index:0}}
.fs small{{font-size:12.5px;line-height:16px;font-weight:600;color:#D8D5D0}}.fs i.on{{width:104px;height:126px;border-radius:9px;font-size:36px;line-height:38px;padding-bottom:12px;box-shadow:0 0 0 3px {SAND},0 0 34px rgba(217,176,124,.4);z-index:2}}.fs i.on::before{{filter:none}}.fs i.on small{{font-size:13.5px;color:#fff}}.fs i.old{{color:#8f8c88}}.fs i.old::before{{filter:saturate(0) brightness(.36)}}.fs i.old small{{color:#8f8c88}}
.tl{{position:absolute;left:20px;right:20px;top:258px;height:287px}}.ru{{position:relative;height:18px;font-size:12px;line-height:14px;font-weight:600;color:#9A9793}}.ru span{{position:absolute;transform:translateX(-50%)}}.ru::after{{content:"";position:absolute;left:10.400px;right:0;top:19px;height:6px;background:repeating-linear-gradient(90deg,#4a4a4f 0 1px,#0000 1px 12.95px)}}
.nw{{position:absolute;top:0;bottom:12px;width:2px;margin-left:-1px;background:#F6F2EC}}.nw b{{font-style:normal;position:absolute;left:50%;top:-5px;transform:translateX(-50%);padding:0 8px;border-radius:10px;background:#F6F2EC;color:#17130F;font-size:12px;line-height:20px;font-weight:700}}
section{{padding-top:16px}}h3{{display:flex;justify-content:space-between;align-items:center;font-size:16px;line-height:22px;font-weight:700}}h3 em{{color:#8d8a87;height:20px}}h3 em.on{{color:{SAND}}}
section p{{position:relative;height:42px;margin-top:8px;border-radius:12px;background:#1D1D20}}u{{position:absolute;top:0;height:42px;border-radius:10px;background:#3A3A40;display:grid;place-items:center;text-decoration:none;font-size:13.5px;font-weight:700;color:#F1EEEA}}u.old{{background:#28282C;color:#77746F}}u.on{{background:{SAND};color:#1B1510;box-shadow:0 0 0 3px #131315,0 0 0 5px {SAND}}}
.pk{{position:absolute;left:20px;right:20px;bottom:106px;display:flex;justify-content:space-between;align-items:baseline;font-size:14px;line-height:20px;font-weight:500;color:#BDBAB6}}.pk b{{font-size:17px;font-weight:700;color:#fff}}
.ok{{position:relative;z-index:2;text-align:center;padding-top:20px;font-size:25px;line-height:32px;font-weight:700}}.ok span{{display:grid;place-items:center;width:78px;height:78px;margin:0 auto 14px;border-radius:50%;background:{SAND};color:#1B1510}}.ok svg{{stroke-width:2.6}}
.tk{{position:absolute;left:20px;right:20px;top:202px;height:368px;border-radius:20px;background:#F6F2EC;color:#1B1712;padding:20px 20px 0;-webkit-mask:radial-gradient(circle 11px at 0 206px,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 206px,#0000 98%,#000) right/51% 100% no-repeat}}
.tk h2{{font-size:22px;line-height:28px;font-weight:800;letter-spacing:-.01em}}.tk .at{{font-size:15px;line-height:20px;font-weight:500;color:#6A6259}}.tk dl{{display:grid;grid-template-columns:1.25fr 1fr;gap:14px 12px;margin-top:16px}}dt{{font-size:13px;line-height:18px;font-weight:500;color:#6A6259}}dd{{font-size:18px;line-height:23px;font-weight:700}}
.tk hr{{position:absolute;left:18px;right:18px;top:205px;border:0;border-top:2px dashed #CFC6BA}}.su{{position:absolute;left:20px;right:20px;top:228px}}.su p{{display:flex;justify-content:space-between;font-size:15px;line-height:28px;font-weight:500;color:#6A6259}}.su p.t{{margin-top:10px;padding-top:12px;border-top:1px solid #E0D8CD;font-size:21px;line-height:30px;font-weight:800;color:#1B1712}}
.p2 .bt,.p3 .bt{{position:absolute;left:20px;right:20px;bottom:34px}}
</style><div class="ci"></div>
<div class="p p1"><div class="s s1">{POSTER}{bar("19:20")}<div class="nv">{BACK}{SHARE}</div><div class="in"><h1>Night Train</h1><div class="me"><b class="v">{ic(UP, 16)}97</b><b>Drama</b><b>1 h 52 min</b><b>13+</b></div><p class="sy">A night guard finds a sleeping child on the last train over the mountains, four stops from dawn.</p><h4>Cast</h4><div class="ca"><i data-i="N">Nadia P.</i><i data-i="B">Bram S.</i><i data-i="T">Tio L.</i><i data-i="A">Ayu K.</i></div></div><i class="th"></i><div class="ft"><div class="bt">Buy ticket</div></div><i class="hm" style="z-index:4"></i></div></div>
<div class="p p2"><div class="s">{bar("19:21")}<div class="nv">{BACK}Schedule{SHARE}</div>{SCHEDULE}<div class="bt">Choose seats</div><i class="hm"></i></div></div>
<div class="p p3"><div class="s">{bar("19:23")}<div class="ok"><span>{ic('<path d="M5 12.500l4.800 4.800L19.500 7.500"/>', 44)}</span>Ticket paid</div>
<div class="tk"><h2>Night Train</h2><p class="at">Anggrek XXI</p><dl><div><dt>Date</dt><dd>Sat 15 Oct</dd></div><div><dt>Time</dt><dd>21:05</dd></div><div><dt>Seats</dt><dd>E17, E18</dd></div><div><dt>Tickets</dt><dd>2</dd></div></dl><hr><div class="su"><p><span>2 × 75.000</span><span>150.000</span></p><p><span>Fees</span><span>4.000</span></p><p class="t"><span>Paid</span><span>154.000</span></p></div></div>
<div class="bt">My tickets</div><i class="hm"></i></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / (f"shots/mata2-{OPTION}.jpg" if OPTION != "leader" else "shots/mata2.jpg")) + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
