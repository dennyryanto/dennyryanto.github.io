"""The Genki Sushi queue system, redrawn for the About page as three pictures of one evening at Lippo Mall Puri:
  shots/genki.jpg        the kiosk on a tablet and its ticket coming out of a thermal printer
  shots/genki-guest.jpg  three phones: book a table, wait in the queue, the table is ready
  shots/genki-staff.jpg  the queue display on a wall screen and the queue manager on a tablet
The screens are a new reading of the four original modules, not a copy of them: what each one does is kept (party size, queue number, waiting parties sorted by table
size, a reservation called like a walk-in, five minutes to come to the table), with the yellow, the site's copy of the logo and the QR code of the old ticket.
Numbers agree across the screens: The month in the booking screen is a sushi belt: a plate is a day with tables left, a gap is a full day. A27 takes a ticket at 19:24 and is called to table 12 at 19:38. Names are samples.

    python3 tools/genki.py NODE_MODULES      # needs @fontsource/montserrat and @phosphor-icons/core; then: python3 pics.py"""
import base64, io, pathlib, subprocess, sys, tempfile
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent.parent; NM = pathlib.Path(sys.argv[1])
QR = """#######...#.#.#######
#.....#.#.#.#.#.....#
#.###.#.#.##..#.###.#
#.###.#.....#.#.###.#
#.###.#.#####.#.###.#
#.....#.###...#.....#
#######.#.#.#.#######
........#............
##.#..##..###.###.##.
##..##.##.##.####..##
......#.####..#..##.#
###....#.#..######.##
#.#...#.#..#..#......
........###..##...#..
#######.#.###.#.####.
#.....#..##...##...#.
#.###.#.....###....#.
#.###.#.#.#..########
#.###.#..#.#.##.#.#.#
#.....#.#.###........
#######.#.#..#.#.#.#.""".split("\n")
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(NM / f'@fontsource/montserrat/files/montserrat-latin-{w}-normal.woff2')})}}" for w in (500, 600, 700, 800))
mark = Image.open(HERE / "site/img/lg-genki.webp").convert("RGBA")          # lines only: the half-clear fill of the face goes
mark.putalpha(mark.getchannel("A").point(lambda a: max(0, min(255, (a - 120) * 255 // 110)))); buf = io.BytesIO(); mark.save(buf, "PNG")
logo = lambda w: f'<img class="lg" style="width:{w}px" src="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}">'
qr = '<svg class="qr" viewBox="0 0 21 21" shape-rendering="crispEdges">' + "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(QR) for x, c in enumerate(r) if c == "#") + "</svg>"


def ic(name, size=20, kind="bold"):
    f = NM / f"@phosphor-icons/core/assets/{kind}/{name}{'' if kind == 'regular' else '-' + kind}.svg"
    return f.read_text().replace("<svg ", f'<svg class="ic" width="{size}" height="{size}" ', 1)


TEAR = ",".join(f"{x * 100 / 50:.1f}% {0 if x % 2 else 3}px" for x in range(51)) + ",100% 100%,0 100%"      # the torn edge of the paper
BASE = fonts + """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}body{overflow:hidden;position:relative;width:1500px;font-family:M;font-weight:600;color:#1B1917;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}
.ci{position:absolute;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}
.lg{display:block}.ic{display:block;fill:currentColor;flex:none}i,em,u{font-style:normal;text-decoration:none}b{font-weight:700}
.pad{position:absolute;border-radius:44px;background:#0d0e0e;box-shadow:inset 0 0 0 3px #b9bcbd,inset 0 0 0 4.5px #55595a,0 40px 60px -16px rgba(0,0,0,.46),0 8px 20px rgba(0,0,0,.14)}
.pad::before{content:"";position:absolute;left:50%;top:10px;width:7px;height:7px;margin-left:-3px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#41526b,#12161c 60%);box-shadow:0 0 0 2px #1b1d1e}
.sc{position:absolute;inset:26px;border-radius:20px;overflow:hidden}
.bt{display:flex;align-items:center;justify-content:center;gap:10px;font-weight:700;white-space:nowrap}
"""
# ---- 1. the kiosk and the ticket
tile = lambda n: f'<i class="{"on" if n == 4 else ""}">{n}{"<small>or more</small>" if n == 8 else ""}</i>'
KIOSK = f"""<style>{BASE}body{{height:840px}}.ci{{left:-157px;top:167px}}
.pad{{left:534px;top:88px;width:856px;height:656px}}.k{{background:#FFBE12;padding:30px 40px}}
.hd{{display:flex;align-items:center;justify-content:space-between;font-size:16px}}.hd p{{display:flex;padding:4px;border-radius:19px;background:rgba(27,25,23,.1)}}.hd u{{padding:0 14px;border-radius:15px;font-size:14px;line-height:30px;font-weight:700}}.hd u.on{{background:#1B1917;color:#fff}}
h1{{margin-top:22px;font-size:42px;line-height:48px;font-weight:800;letter-spacing:-.025em}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:26px}}.g i{{position:relative;height:128px;border-radius:22px;background:rgba(255,255,255,.42);display:grid;place-items:center;font-size:46px;font-weight:700;letter-spacing:-.02em}}.g i.on{{background:#fff;box-shadow:0 0 0 4px #1B1917}}.g small{{position:absolute;bottom:13px;font-size:12px;letter-spacing:0;font-weight:600}}.g i:has(small){{padding-bottom:14px}}
.f{{position:absolute;left:40px;right:40px;bottom:32px;display:flex;align-items:center;justify-content:space-between}}.f div{{font-size:15px;line-height:22px}}.f div b{{display:block;font-size:22px;line-height:28px;letter-spacing:-.01em}}.f .bt{{height:68px;padding:0 34px;border-radius:34px;background:#1B1917;color:#fff;font-size:20px}}
.t{{position:absolute;left:165px;top:64px;width:250px;height:500px;background:linear-gradient(#fff 0,#fff 90%,#dcdcdc 97%,#b5b5b5);text-align:center;clip-path:polygon({TEAR});padding:28px 22px 0}}.t .lg{{margin:0 auto;filter:grayscale(1) brightness(0)}}
.t h2{{margin-top:22px;font-size:76px;line-height:72px;font-weight:800;letter-spacing:-.025em}}.t>p{{margin-top:8px;font-size:15px;font-weight:700}}.t hr{{margin:20px 0 14px;border:0;border-top:2px dashed #1B1917}}
.t dl{{display:grid;grid-template-columns:auto auto;row-gap:5px;font-size:12.5px;line-height:17px;text-align:left}}.t dd{{text-align:right;font-weight:700}}.qr{{display:block;width:96px;height:96px;margin:20px auto 0}}.t em{{display:block;margin-top:10px;font-size:11.5px;line-height:16px}}
.pr{{position:absolute;left:110px;top:540px;width:360px;height:204px;border-radius:26px 26px 20px 20px;background:linear-gradient(180deg,#3b3e40 0,#2b2d2f 12%,#232527 70%,#1a1c1d);box-shadow:0 36px 50px -14px rgba(0,0,0,.5),0 8px 18px rgba(0,0,0,.18),inset 0 1.5px 0 rgba(255,255,255,.22)}}
.lip{{position:absolute;left:34px;right:34px;top:14px;height:20px;border-radius:10px;background:#0b0c0c;box-shadow:inset 0 3px 6px #000,0 1px 0 rgba(255,255,255,.16)}}.pr.front{{clip-path:inset(24px 0 0 0);box-shadow:none}}
.lid{{position:absolute;left:0;right:0;top:56px;height:1.5px;background:#0c0d0d;box-shadow:0 1px 0 rgba(255,255,255,.1)}}
.fd{{position:absolute;right:34px;top:110px;width:66px;height:38px;border-radius:19px;background:linear-gradient(#45494b,#33363a);box-shadow:0 2px 4px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.18)}}.fd::after{{content:"";position:absolute;left:50%;top:50%;width:11px;height:11px;margin:-7px 0 0 -6px;border:solid #d6d9da;border-width:2.500px 0 0 2.500px;transform:translateY(3px) rotate(45deg)}}
.led{{position:absolute;left:38px;top:125px;width:9px;height:9px;border-radius:50%;background:#62e58a;box-shadow:0 0 10px 2px rgba(98,229,138,.6)}}.led.b{{left:60px;background:#565a5c;box-shadow:none}}
</style><div class="ci"></div><div class="pad"><div class="sc k"><div class="hd">{logo(76)}<p><u class="on">English</u><u>Indonesia</u></p></div>
<h1>How many people?</h1><div class="g">{"".join(tile(n) for n in range(1, 9))}</div>
<div class="f"><div>3 groups ahead of you<b>About 15 minutes</b></div><span class="bt">Get my number{ic("arrow-right", 22)}</span></div></div></div>
<div class="pr"><div class="lip"></div></div>
<div style="filter:drop-shadow(0 8px 14px rgba(0,0,0,.26))"><div class="t">{logo(58)}<h2>A27</h2><p>4 people</p><hr><dl><dt>Taken at</dt><dd>19:24</dd><dt>Groups ahead</dt><dd>3</dd><dt>Wait</dt><dd>About 15 min</dd></dl>{qr}<em>Scan to follow the queue<br>on your phone</em></div></div>
<div class="pr front"><div class="lid"></div><i class="led"></i><i class="led b"></i><div class="fd"></div></div>"""

# ---- 2. the guest's phone
bar = lambda t: f'<div class="sb"><span>{t}</span><svg viewBox="0 0 44 14"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="5" width="3" height="8" rx="1"/><rect x="10" y="2" width="3" height="11" rx="1"/><rect x="21" y="2.5" width="19" height="10" rx="3" fill="none" stroke="#1B1917" stroke-width="1.3"/><rect x="23" y="4.5" width="15" height="6" rx="1.5"/><rect x="41.5" y="5.5" width="1.8" height="4" rx=".9"/></svg></div>'
phone = lambda n, cls, t, body: f'<div class="p p{n}"><div class="s {cls}">{bar(t)}{body}<div class="hm"></div></div></div>'
def belt():
    """February 2016 on a sushi belt: every week is a lane, the lanes are one track, a plate is a day with tables left and a gap is a full (or past) day"""
    X, Y = (lambda c: 32 + 36 * c), (lambda r: 22 + 46 * r); FULL = {1, 2, 3, 4, 6, 13, 14, 20, 27}; o = ""
    track = f"M-30 {Y(0)}H{X(6)}a23 23 0 0 1 0 46H{X(0)}a23 23 0 0 0 0 46H{X(6)}a23 23 0 0 1 0 46H{X(0)}a23 23 0 0 0 0 46H{X(0) + 8}"
    for n in range(1, 30):
        x, y = X((n - 1) % 7), Y((n - 1) // 7)
        if n == 5: o += f'<circle cx="{x}" cy="{y + 3}" r="22.500" opacity=".2"/><circle cx="{x}" cy="{y}" r="22.500" fill="#fff"/><circle cx="{x}" cy="{y}" r="18.500"/><text x="{x}" y="{y + 6.5}" fill="#FFBE12" style="font-size:18px;font-weight:800">{n}</text>'
        elif n in FULL: o += f'<text x="{x}" y="{y + 5}" opacity=".42" style="font-weight:600">{n}</text>'
        else: o += f'<circle cx="{x}" cy="{y + 1.5}" r="15.500" opacity=".16"/><circle cx="{x}" cy="{y}" r="15.500" fill="#fff"/><circle cx="{x}" cy="{y}" r="12" fill="none" stroke="#EFE6D3" stroke-width="1.500"/><text x="{x}" y="{y + 5}">{n}</text>'
    y = Y(4); o += f'<g style="font-size:13px;font-weight:600;text-anchor:start"><circle cx="112" cy="{y}" r="8" fill="#fff" stroke="#DCD2BD" stroke-width="1.500"/><text x="126" y="{y + 4.5}">Tables left</text><circle cx="219" cy="{y}" r="8" fill="#FFBE12"/><text x="233" y="{y + 4.5}">Full</text></g>'
    return f'<svg class="bl" viewBox="0 0 280 230" width="280" height="230"><path d="{track}" fill="none" stroke="#FFBE12" stroke-width="38" stroke-linecap="round"/>{o}</svg>'


BUSY = [30, 38, 52, 74, 96, 100, 90, 62, 48, 34, 24]          # half hours from 17:00: how full the restaurant is
hours = lambda: '<div class="hr">' + "".join(f'<i class="{"on" if n == 6 else ""}" style="height:{h * .62:.0f}px"></i>' for n, h in enumerate(BUSY)) + '</div><p class="hl">' + "".join(f"<span>{h}</span>" for h in (17, 18, 19, 20, 21, 22)) + "</p>"
GUEST = f"""<style>{BASE}body{{height:840px}}.ci{{left:900px;top:-250px}}
.p{{position:absolute;top:66px;width:342px;height:708px;border-radius:54px;background:#0b0b0c;padding:11px;box-shadow:0 40px 60px -14px rgba(0,0,0,.52),0 8px 20px rgba(0,0,0,.2),inset 0 0 0 2px #57575b}}.p1{{left:173px}}.p2{{left:579px}}.p3{{left:985px}}
.s{{position:relative;height:100%;border-radius:43px;overflow:hidden;background:#FFFCF5;padding:0 20px}}.s.y{{background:#FFBE12}}.sb{{display:flex;justify-content:space-between;align-items:center;margin:0 -20px;padding:15px 26px 0;font-size:15px;font-weight:700}}.sb svg{{width:48px;fill:#1B1917}}
.hm{{position:absolute;left:50%;bottom:9px;width:112px;height:4px;margin-left:-56px;border-radius:2px;background:#1B1917}}.s>.bt{{position:absolute;left:20px;right:20px;bottom:34px;height:58px;border-radius:29px;background:#1B1917;color:#fff;font-size:17px}}.s>.bt.b{{background:#FFBE12;color:#1B1917}}.s>.bt.o{{background:none;box-shadow:inset 0 0 0 2px #E4DDCF;color:#1B1917}}
.pl{{display:flex;align-items:center;gap:6px;margin-top:24px;font-size:14px;color:#6B655B}}.y .pl{{color:#1B1917}}
h1{{margin-top:6px;font-size:33px;line-height:38px;font-weight:800;letter-spacing:-.025em}}h3{{margin-top:23px;font-size:15px;line-height:20px;font-weight:700}}
.mo{{display:flex;align-items:center;justify-content:space-between;margin-top:15px;font-size:18px;line-height:36px;font-weight:700}}.mo span{{display:flex;align-items:center;gap:9px;height:36px;padding:0 12px;border-radius:18px;background:#F3EDDF;font-size:14.5px}}
.wd{{display:grid;grid-template-columns:repeat(7,36px);margin:11px 0 0 14px;text-align:center;font-size:12.5px;line-height:16px;color:#6B655B}}.bl{{display:block;margin-top:8px;overflow:visible;font-size:14.5px;font-weight:700;text-anchor:middle;fill:#1B1917}}
.wh{{display:flex;align-items:baseline;justify-content:space-between;margin-top:17px;font-size:13.5px;line-height:20px;color:#6B655B}}.wh b{{font-size:17px;color:#1B1917}}
.hr{{display:grid;grid-template-columns:repeat(11,1fr);gap:4px;align-items:end;height:66px;margin-top:9px}}.hr i{{border-radius:7px;background:#EDE5D3}}.hr i.on{{background:#FFBE12;box-shadow:0 0 0 2.500px #1B1917}}.hl{{display:grid;grid-template-columns:repeat(11,1fr);gap:4px;margin-top:7px;font-size:12px;line-height:15px;text-align:center;color:#6B655B}}.hl span{{grid-column:span 2}}.hl span:last-child{{grid-column:span 1}}.hl span:not(:last-child){{padding-right:50%}}
.rg{{position:relative;width:236px;height:236px;margin:26px auto 0}}.rg svg.r{{position:absolute;inset:0;width:100%;height:100%;transform:rotate(-90deg)}}.rg div{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:14px;color:#6B655B}}.rg b{{font-size:68px;line-height:70px;font-weight:800;letter-spacing:-.025em;color:#1B1917}}
.q{{display:flex;justify-content:center;align-items:center;gap:7px;margin-top:22px}}.q i{{display:grid;place-items:center;height:36px;padding:0 12px;border-radius:18px;background:#F3EDDF;font-size:14.5px;font-weight:700}}.q i.me{{background:#FFBE12}}
.nt{{display:flex;align-items:center;gap:12px;margin-top:24px;padding:14px 15px;border-radius:19px;background:#F3EDDF;font-size:14px;line-height:19px}}
.big{{margin-top:22px;padding:22px 22px 20px;border-radius:28px;background:#fff}}.big small{{display:block;font-size:14px;line-height:18px;color:#6B655B;font-weight:600}}.big b{{display:block;font-size:112px;line-height:104px;font-weight:800;letter-spacing:-.025em;margin-left:-5px}}.big hr{{margin:18px 0 15px;border:0;border-top:2px dashed #E4DDCF}}.big p{{display:grid;grid-template-columns:1fr 1fr;font-size:19px;line-height:25px;font-weight:700}}
.tm{{display:flex;align-items:baseline;justify-content:space-between;margin-top:26px;font-size:15px}}.tm b{{font-size:30px;line-height:32px;font-weight:800;letter-spacing:-.02em;font-variant-numeric:tabular-nums}}.pg{{height:9px;margin-top:11px;border-radius:5px;background:rgba(27,25,23,.16)}}.pg::after{{content:"";display:block;width:87%;height:100%;border-radius:5px;background:#1B1917}}
</style><div class="ci"></div>
{phone(1, "", "18:05", f'''<p class="pl">{ic("map-pin", 16)}Lippo Mall Puri</p><h1>Book a table</h1><p class="mo">February<span>{ic("minus", 14)}4 people{ic("plus", 14)}</span></p><p class="wd">{"".join(f"<span>{d}</span>" for d in "MTWTFSS")}</p>{belt()}
<p class="wh"><b>Fri 5, 20:00</b>Busy, a few tables left</p>{hours()}<span class="bt b">Book for 20:00</span>''')}
{phone(2, "", "19:30", f'''<p class="pl">{ic("map-pin", 16)}Lippo Mall Puri</p><h1>You are in line</h1><div class="rg"><svg class="r" viewBox="0 0 236 236" fill="none" stroke-width="14" stroke-linecap="round"><circle cx="118" cy="118" r="109" stroke="#F3EDDF"/><circle cx="118" cy="118" r="109" stroke="#FFBE12" stroke-dasharray="411 700"/></svg><div>Your number<b>A27</b>About 8 min</div></div>
<div class="q"><i>A24</i>{ic("caret-right", 14)}<i>A26</i>{ic("caret-right", 14)}<i class="me">A27, you</i></div><p class="nt">{ic("bell-ringing", 24)}We tell you when your table is ready. You can walk around.</p><span class="bt o">Leave the line</span>''')}
{phone(3, "y", "19:38", f'''<p class="pl">{ic("map-pin", 16)}Lippo Mall Puri</p><h1>Your table<br>is ready</h1><div class="big"><small>Table</small><b>12</b><hr><p><small>Number</small><small>People</small>A27<span>4</span></p></div><div class="tm"><span>Please come within</span><b>4:20</b></div><div class="pg"></div><span class="bt">{ic("check", 20)}We are coming</span>''')}"""

# ---- 3. the wall screen and the manager
now = lambda n, t: f'<div><b>{n}</b><span>{ic("arrow-right", 30)}Table {t}</span></div>'


def card(n, people, wait, name="", book="", call=None):
    who = f'<p>{ic("users", 17)}{people}{f"<span>{name}</span>" if name else ""}</p>'
    if call:
        return f'<li class="on"><header><b>{n}</b><em>{call[1]}</em></header>{who}<footer><span class="bt k">{ic("check", 17)}Seated, table {call[0]}</span><span class="bt x">{ic("x", 17)}</span></footer></li>'
    return f'<li><header><b>{n}</b><em>{ic("calendar-blank", 16) + book if book else f"{wait} min"}</em></header>{who}</li>'


col = lambda size, n, cards: f'<section><h2>{size} people<em>{n} waiting</em></h2><ul>{"".join(cards)}</ul></section>'
STAFF = f"""<style>{BASE}body{{height:720px}}.ci{{left:-260px;top:-330px}}
.tv{{position:absolute;left:54px;top:174px;width:604px;height:346px;padding:8px 8px 12px;border-radius:9px;background:#101112;box-shadow:inset 0 0 0 1.5px #3c3f41,0 34px 48px -14px rgba(0,0,0,.44),0 6px 16px rgba(0,0,0,.16)}}
.w{{zoom:.459375;width:1280px;height:710px;background:#FFBE12;display:grid;grid-template-columns:1fr 372px;overflow:hidden}}.w>main{{padding:38px 44px 44px;display:flex;flex-direction:column}}.w h3{{display:flex;align-items:center;justify-content:space-between;font-size:30px;font-weight:700}}
.one{{flex:1;margin-top:30px;padding:0 44px;border-radius:36px;background:#fff;display:flex;align-items:center;justify-content:space-between}}.one b{{font-size:196px;line-height:200px;font-weight:800;letter-spacing:-.025em;margin-left:-8px}}.one span{{text-align:right;font-size:30px;line-height:38px}}.one span b{{display:block;font-size:116px;line-height:112px;margin:0}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:20px}}.two div{{height:128px;padding:0 30px;border-radius:30px;background:rgba(255,255,255,.46);display:flex;align-items:center;justify-content:space-between}}.two b{{font-size:66px;font-weight:800;letter-spacing:-.025em}}.two span{{display:flex;align-items:center;gap:12px;font-size:28px;font-weight:700}}
.w>aside{{background:#1B1917;color:#fff;padding:44px 44px 0}}.w>aside h3{{justify-content:flex-start;height:46px}}.w>aside b{{display:block;height:133px;line-height:133px;font-size:76px;font-weight:700;letter-spacing:-.025em;border-top:2px solid #3B3733}}.w>aside h3+b{{margin-top:28px;color:#FFBE12;border:0}}
.pad{{left:706px;top:68px;width:740px;height:568px}}.m{{inset:24px;zoom:1;background:#F7F2E7}}.m>div{{zoom:.67578;width:1024px;height:770px;position:relative;padding:26px 28px}}
.nav{{display:flex;align-items:center;gap:26px}}.nav p{{display:flex;padding:5px;border-radius:26px;background:#EAE2D1}}.nav u{{height:42px;padding:0 20px;border-radius:21px;display:grid;place-items:center;font-size:17px;font-weight:700;color:#5F594F}}.nav u.on{{background:#fff}}.nav u.on.on{{background:#1B1917;color:#fff}}.nav .bt{{margin-left:auto;height:52px;padding:0 24px 0 20px;border-radius:26px;background:#FFBE12;font-size:17px}}
.sm{{display:flex;align-items:flex-end;margin:26px 0 22px;gap:44px}}.sm h1{{flex:1;font-size:36px;line-height:42px;font-weight:800;letter-spacing:-.025em}}.sm h1 small{{display:block;font-size:16px;line-height:22px;font-weight:600;letter-spacing:0;color:#5F594F}}.sm div{{font-size:15px;line-height:20px;color:#5F594F}}.sm div b{{display:block;font-size:27px;line-height:32px;font-weight:800;letter-spacing:-.02em;color:#1B1917}}
.bd{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}h2{{display:flex;align-items:baseline;justify-content:space-between;font-size:20px;line-height:26px;font-weight:800;letter-spacing:-.01em}}h2 em{{font-size:15px;font-weight:600;letter-spacing:0;color:#5F594F}}.bd ul{{list-style:none;display:grid;gap:12px;margin-top:14px}}
.bd li{{padding:16px 18px;border-radius:20px;background:#fff}}.bd li.on{{background:#FFBE12;padding-bottom:14px}}.bd header{{display:flex;align-items:center;justify-content:space-between}}.bd header b{{font-size:31px;line-height:34px;font-weight:800;letter-spacing:-.02em}}.bd header em{{display:flex;align-items:center;gap:6px;font-size:17px;font-weight:700}}.bd li.on header em{{font-size:22px;font-weight:800;font-variant-numeric:tabular-nums}}
.bd li p{{display:flex;align-items:center;gap:7px;margin-top:7px;font-size:16px;line-height:20px;color:#5F594F}}.bd li p span{{margin-left:9px}}.bd li.on p{{color:#1B1917}}.bd footer{{display:flex;gap:8px;margin-top:14px}}.bd footer .bt{{height:44px;border-radius:22px;font-size:15.5px;gap:7px}}.bd .k{{flex:1;background:#1B1917;color:#fff}}.bd .x{{width:44px;background:rgba(255,255,255,.55)}}
</style><div class="ci"></div><div class="tv"><div class="w"><main><h3>{logo(92)}<span>19:38</span></h3><div class="one"><b>A27</b><span>Please go to table<b>12</b></span></div><div class="two">{now("A25", 4)}{now("R10", 8)}</div></main><aside><h3>Next</h3><b>A28</b><b>R14</b><b>A29</b><b>A30</b></aside></div></div>
<div class="pad"><div class="sc m"><div><div class="nav">{logo(70)}<p><u class="on">Queue</u><u>Reservations</u><u>History</u></p><span class="bt">{ic("plus", 18)}Add a group</span></div>
<div class="sm"><h1><small>Lippo Mall Puri</small>Tonight&rsquo;s queue</h1><div><b>7</b>groups waiting</div><div><b>3</b>called</div><div><b>13 min</b>longest wait</div></div>
<div class="bd">{col("1 to 2", 3, [card("A25", 2, 0, call=(4, "2:10")), card("A28", 2, 13), card("A30", 1, 9), card("A31", 2, 6)])}{col("3 to 4", 3, [card("A27", 4, 0, call=(12, "4:20")), card("R14", 4, 0, "Sari W.", "20:00"), card("A29", 3, 11), card("A32", 4, 4)])}{col("5 or more", 1, [card("R10", 6, 0, "Andi P.", call=(8, "3:05")), card("A33", 5, 3)])}</div></div></div></div>"""

with tempfile.TemporaryDirectory() as d:
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all(%s.map(async([n,h])=>{const p=await b.newPage({viewport:{width:1500,height:h},deviceScaleFactor:2});await p.goto('file://%s/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'%s/'+n+'.jpg',quality:88,type:'jpeg'})}));await b.close()})()"
    for n, page in (("genki", KIOSK), ("genki-guest", GUEST), ("genki-staff", STAFF)): (pathlib.Path(d) / f"{n}.html").write_text(f'<!doctype html><meta charset="utf-8">{page}')
    subprocess.run(["node", "-e", js % ('[["genki",840],["genki-guest",840],["genki-staff",720]]', d, HERE / "shots")], check=True)
