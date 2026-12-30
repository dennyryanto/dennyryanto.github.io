"""MATA2, the cinema app, redrawn for the About page as three phones that read in order: the film (scrolled a little, so its details show), its showtimes, the paid ticket. The day and its showings are the
countdown circle at the start of a reel, read as a clock from noon to midnight: one ring per cinema, one arc per showing, as long as the film.
The buttons are those of the real app (owner): a slim sand pill with a small bold label in capitals, and small square time chips in sand and grey. The sky runs round the dial with the hours, the moon of the poster is the middle, and the night train on its track is the time now.
It replaces a soft 924 pixel picture of eight screens. Kept from those screens: the dark ground and the sand colour, the votes
(97), Anggrek XXI and its hearts, seats E17 and E18, the sums of the ticket. The film, its synopsis and its cast are made up and its poster is painted by poster.py,
because the old picture showed real film posters and faces.

    python3 tools/mata2.py FONT_DIR      # the "files" folder of @fontsource/montserrat; writes shots/mata2.jpg, then: python3 pics.py
    A second word, strip, draws the calendar that was not chosen (days on a strip of film) into shots/mata2-strip.jpg"""
import base64, io, math, pathlib, random, subprocess, sys, tempfile
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;size-adjust:87%;font-weight:{w};src:url(data:font/woff2;base64,{b64(pathlib.Path(sys.argv[1]) / f'montserrat-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800))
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
button = lambda label: f'<div class="bt">{label}</div>'


STRIP = f'''{strip}
<div class="tl"><div class="ru">{"".join(f"<span style='left:{at(f"{h}:00"):.0f}px'>{h}</span>" for h in (13, 15, 17, 21, 23))}</div><i class="nw" style="left:{at(NOW):.0f}px"><b>Now</b></i>{hall("Anggrek XXI", 1, ["13:00", "15:30", "18:15", "21:05"], "21:05")}{hall("Plaza Indonesia XXI", 0, ["12:45", "15:15", "18:15", "21:05"])}{hall("Senayan City XXI", 0, ["13:30", "16:00", "18:30", "21:15"])}</div>
<p class="pk"><b>21:05</b>Ends at 22:57</p>'''


# option B, the leader: the countdown circle at the start of a reel, read as a clock face from noon to midnight. One ring per cinema, one arc per showing
def pol(r, t, c=150):
    """the point at radius r and hour t; noon is up"""
    a = math.radians((t - 12) * 30 - 90); return f"{c + r * math.cos(a):.2f} {c + r * math.sin(a):.2f}"


hr = lambda t: int(t[:2]) + int(t[3:]) / 60
HALLS = [("Anggrek XXI", 1, ["13:00", "15:30", "18:15", "21:05"]), ("Plaza Indonesia XXI", 0, ["12:45", "15:15", "18:15", "21:05"]), ("Senayan City XXI", 0, ["13:30", "16:00", "18:30", "21:15"])]


TRACK, SKY, MOON = 142, 131, 54
random.seed(15)


def moon():      # the moon of the poster, cut out
    im = Image.open(HERE / "shots/night-train.jpg").convert("RGB").crop((598, 406, 1068, 876)); b = io.BytesIO(); im.save(b, "JPEG", quality=92); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


on_track = lambda h, body, r=TRACK, k=1: f"<g transform='translate({pol(r, h)}) rotate({(h - 12) * 30:.2f}) scale({k} {-k})'>{body}</g>"      # rides on the rim, roof to the middle of the dial, so it is upright at the foot of the dial
WHEEL = lambda x, r=2.3: f"<circle cx='{x}' cy='-{r + .6}' r='{r}' fill='#2a1216' stroke='#E3B469' stroke-width='.8'/><circle cx='{x}' cy='-{r + .6}' r='.6' fill='#E3B469'/>"
CAR = "<rect x='-12.500' y='-14' width='25' height='10' rx='1.500' fill='#6E2433'/><path d='M-13-14.500c0-2 1.500-3 3.500-3h19c2 0 3.500 1 3.500 3z' fill='#33343F'/><path d='M-12.500-6.500h25' stroke='#E3B469' stroke-width='.7'/>" + "".join(f"<rect x='{-10.8 + n * 4.5:.1f}' y='-12.800' width='3.300' height='4.600' rx='.7' fill='#FFD27A'/>" for n in range(5)) + WHEEL(-8.5) + WHEEL(-3.8, 1.9) + WHEEL(3.8, 1.9) + WHEEL(8.5)
TENDER = "<path d='M-7-12h14v8H-7z' fill='#5B1D2A'/><path d='M-6-12c1-3 3-2 4-3 2-1 3 1 4 1 2 0 3 1 4 2z' fill='#17171C'/><path d='M-7-6.500H7' stroke='#E3B469' stroke-width='.7'/>" + WHEEL(-4) + WHEEL(4)
LOCO = "<path d='M16-9L52-20V6z' fill='url(#bm)'/><path d='M-14-17h9v13h-9z' fill='#6E2433'/><path d='M-15.500-18.500h12v2h-12z' fill='#33343F'/><rect x='-12' y='-14.500' width='5' height='5' rx='.6' fill='#FFD27A'/><rect x='-5' y='-14' width='18.500' height='8.500' rx='2.500' fill='#2B3240'/><rect x='-5' y='-13' width='18.500' height='2' fill='#5A667C'/><path d='M-1-14v8.500M4-14v8.500M9-14v8.500' stroke='#E3B469' stroke-width='.8'/><path d='M8-14l-.800-5h5.600l-.8 5z' fill='#1b2029'/><path d='M6.700-20h6.600v1.500H6.700z' fill='#E3B469'/><path d='M-1-14c0-3 4-3 4 0z' fill='#E3B469'/><circle cx='14' cy='-10' r='1.700' fill='#FFF3CF'/><path d='M13-5l5 4.500H9z' fill='#A93A2C'/><path d='M-5-5.500h18v2H-5z' fill='#17171C'/>" + WHEEL(-9.5, 2) + WHEEL(-2.5, 3) + WHEEL(4, 3) + WHEEL(10, 2) + "<path d='M-2.500-3.600H4' stroke='#E9E4DA' stroke-width='1'/>"
cloud = lambda h, r, k, o: f"<g transform='translate({pol(r, h)}) scale({k})' fill='#fff' opacity='{o}'><ellipse rx='15' ry='3.600'/><ellipse cx='-4' cy='-3' rx='6.500' ry='4.500'/><ellipse cx='4' cy='-4' rx='7' ry='5.500'/></g>"


def leader():
    now, gap = hr(NOW), 27.5 / TRACK * 180 / math.pi / 30
    stars = "".join(f"<circle cx='{a.split()[0]}' cy='{a.split()[1]}' r='{random.choice((.5, .6, .8, 1.2))}' opacity='{random.uniform(.5, 1):.2f}'/>" for a in (pol(math.sqrt(random.uniform(58 ** 2, 129 ** 2)), 24 - 4.4 * random.random() ** 1.25) for _ in range(120)))
    o = f"<g fill='#fff'>{stars}</g>{cloud(15.12, 119, .72, .8)}"
    # the railway: ballast, sleepers, two rails
    o = f"<circle cx='150' cy='150' r='{TRACK}' fill='none' stroke='#2A2326' stroke-width='11'/><circle cx='150' cy='150' r='{TRACK}' fill='none' stroke='#7A5A41' stroke-width='8' stroke-dasharray='2 3.948'/><g fill='none' stroke='#D8CFC4' stroke-width='1.100'><circle cx='150' cy='150' r='{TRACK - 2.4}'/><circle cx='150' cy='150' r='{TRACK + 2.4}'/></g>" + o
    for n, (name, _, times) in enumerate(HALLS):
        r = 117 - 24 * n; o += f'<circle cx="150" cy="150" r="{r}" fill="none" stroke="#0B0D18" stroke-opacity=".34" stroke-width="21"/>'
        for m, t in enumerate(times):
            h, on, old = hr(t), (n, m) == (0, 3), t < NOW; e = h + 112 / 60; pad = 10.5 / r * 180 / math.pi / 30; low = 90 < (h + .93 - 12) * 30 < 270
            o += f'<path d="M{pol(r, h + pad)}A{r} {r} 0 0 1 {pol(r, e - pad)}" fill="none" stroke="{SAND if on else "#fff" if old else "#F6F0E6"}" {"stroke-opacity='.24'" if old else ""} stroke-width="21" stroke-linecap="round" {"filter='url(#gw)'" if on else ""}/>'
            if h < now < e: continue          # already running: the hand goes through it, no label under the hand
            q = r + (4.6 if low else -4.6)
            o += f'<path id="t{n}{m}" fill="none" d="' + (f'M{pol(q, e)}A{q} {q} 0 0 0 {pol(q, h)}' if low else f'M{pol(q, h)}A{q} {q} 0 0 1 {pol(q, e)}') + f'"/><text fill="{"#fff" if old else "#1B1510"}"><textPath href="#t{n}{m}" startOffset="50%">{t}</textPath></text>'
    o += f"<circle cx='{pol(116, 12.5).split()[0]}' cy='{pol(116, 12.5).split()[1]}' r='20' fill='url(#sn)'/><circle cx='{pol(116, 12.5).split()[0]}' cy='{pol(116, 12.5).split()[1]}' r='7' fill='#FFF6D2'/>"
    k = 1.12; step = lambda px: px * k / TRACK * 180 / math.pi / 30; front = now - step(15); rim = TRACK + 6.5
    smoke = "".join(on_track(front + step(8 - n * 8), f"<circle cy='{-23 - n * 1.1:.1f}' r='{2.6 + n * .6:.1f}' fill='#F3E6DC' opacity='{.6 - n * .085:.2f}'/>", rim, k) for n in range(7))
    o += smoke + on_track(front - step(53), CAR, rim, k) + on_track(front - step(25.5), TENDER, rim, k) + on_track(front, LOCO, rim, k)
    o += f'<path d="M{pol(56, now)}L{pol(TRACK - 5, now)}" stroke="#fff" stroke-width="2.500" stroke-linecap="round"/><circle cx="{pol(TRACK - 6, now).split()[0]}" cy="{pol(TRACK - 6, now).split()[1]}" r="3.500" fill="#fff"/>'
    for h in (12, 15, 18, 21):
        x, y = pol(TRACK, h).split(); o += f'<g transform="translate({x} {y})"><rect x="-13" y="-10" width="26" height="20" rx="2" fill="#F6F0E6" stroke="#131315" stroke-width="3"/><text y="4.800" fill="#1B1510" style="font-size:14px">{h}</text></g>'
    return f"""<div class="sk"></div><svg class="ld" viewBox="0 0 300 300" width="300" height="300"><defs><radialGradient id="sn"><stop offset=".2" stop-color="#FFF1BD"/><stop offset="1" stop-color="#FFF1BD" stop-opacity="0"/></radialGradient><linearGradient id="bm" gradientUnits="userSpaceOnUse" x1="16" x2="50" y1="0" y2="0"><stop stop-color="#FFE9A8" stop-opacity=".75"/><stop offset="1" stop-color="#FFE9A8" stop-opacity="0"/></linearGradient><filter id="gw" x="-40%" y="-40%" width="180%" height="180%"><feDropShadow dx="0" dy="0" stdDeviation="5" flood-color="{SAND}" flood-opacity=".75"/></filter><clipPath id="mn"><circle cx="150" cy="150" r="{MOON}"/></clipPath></defs>{o}
<circle cx="150" cy="150" r="{MOON + 13}" fill="#FFE9B5" opacity=".13"/><g clip-path="url(#mn)"><image href="{moon()}" x="{150 - MOON - 1}" y="{150 - MOON - 1}" width="{MOON * 2 + 2}" height="{MOON * 2 + 2}"/><circle cx="150" cy="150" r="{MOON}" fill="#FFF3D2" opacity=".34"/></g><text class="bg" x="148" y="175">15</text><text class="td" x="150" y="127">Today</text></svg>"""


ring = lambda n: '<svg viewBox="0 0 26 26" width="15" height="15" fill="none" stroke-width="3.400">' + "".join(f'<circle cx="13" cy="13" r="{r}" stroke="{"#F1EADF" if k == n else "#5b5b61"}"/>' for k, r in enumerate((11, 6.5, 2))) + "</svg>"


def front(n):      # three small cinema fronts at night, made up
    wall, lite, sky = (("#8E2F3D", "#C65563", "#2A2348"), ("#2F5D7C", "#5E93B5", "#1D2A46"), ("#6A4A86", "#9C78BC", "#2B1F42"))[n]
    bulbs = "".join(f"<circle cx='{8.5 + k * 3.9:.1f}' cy='{y}' r='.9' fill='#FFE08A'/>" for y in (22.2, 29.8) for k in range(8))
    top = ("<path d='M10 21V12l12-6 12 6v9z' fill='{0}'/><path d='M22 6l12 6v9H22z' fill='#000' opacity='.18'/><rect x='19' y='9' width='6' height='12' rx='1' fill='#FFD27A'/>", "<path d='M9 21v-8a13 9 0 0 1 26 0v8z' fill='{0}'/><path d='M22 4a13 9 0 0 1 13 9v8H22z' fill='#000' opacity='.18'/><path d='M14 21v-6a8 6 0 0 1 16 0v6z' fill='#FFD27A'/><path d='M19 10v11M25 10v11' stroke='{0}' stroke-width='1.300'/>", "<path d='M8 21v-9h7V8h14v4h7v9z' fill='{0}'/><path d='M22 8h7v4h7v9H22z' fill='#000' opacity='.18'/><path d='M12 15h3v4h-3zM29 15h3v4h-3zM18 11h3v4h-3zM23 11h3v4h-3z' fill='#FFD27A'/>")[n].replace("{0}", wall)
    return f"<svg class='cf' viewBox='0 0 44 44' width='40' height='40'><rect width='44' height='44' fill='{sky}'/><g fill='#fff'><circle cx='6' cy='7' r='.7'/><circle cx='37' cy='5' r='.8'/><circle cx='40' cy='12' r='.6'/><circle cx='4' cy='15' r='.5'/></g>{top}<rect x='9' y='29' width='26' height='15' fill='{wall}'/><rect x='6' y='20.500' width='32' height='11' rx='1.500' fill='#1b1218'/><rect x='10' y='24' width='24' height='4' rx='.8' fill='#FFF6E3'/><path d='M12 26h9M23 26h8' stroke='{wall}' stroke-width='1.400'/>{bulbs}<rect x='11.500' y='33' width='5.500' height='8' rx='.6' fill='{lite}'/><rect x='27' y='33' width='5.500' height='8' rx='.6' fill='{lite}'/><path d='M18.500 33h7v11h-7z' fill='#FFD27A'/><path d='M22 33v11' stroke='#8a5a20' stroke-width='.8'/><path d='M0 42h44v2H0z' fill='#0f0c14'/><path d='M16 42h12l4 2H12z' fill='#C9432F'/></svg>"


LEADER = f"""<style>.sk{{position:absolute;left:{160 - SKY}px;top:{250 - SKY}px;width:{SKY * 2}px;height:{SKY * 2}px;border-radius:50%;background:radial-gradient(circle,rgba(10,10,24,.42) 40%,rgba(10,10,24,0) 78%),conic-gradient(#6FB4E8 0,#4D97D6 22%,#7FA6C4 33%,#F2B45E 43%,#E8743F 51%,#A8456A 57%,#4B3576 64%,#1F2658 73%,#101638 86%,#0A0E26)}}
.sy2{{position:absolute;inset:0 0 auto;height:440px;background:url({PO}) -165px 0/500px auto no-repeat;-webkit-mask:linear-gradient(rgba(0,0,0,.72) 0,rgba(0,0,0,.8) 60%,rgba(0,0,0,.9) 76%,#0000 98%)}}
.ld{{position:absolute;left:10px;top:100px;overflow:visible;text-anchor:middle;font-size:14px;font-weight:700}}.bg{{font-size:58px;font-weight:800;letter-spacing:-.03em;fill:#2A1C0C}}.td{{font-size:15.500px;font-weight:700;fill:#4A3518}}
.dn{{position:absolute;top:104px;text-align:center;font-size:24px;line-height:25px;font-weight:700;color:#E4E1DD}}.dn small{{display:block;font-size:14px;line-height:16px;font-weight:600;color:#B9B5B0}}
.cn{{position:absolute;left:20px;right:20px;top:418px}}.cn p{{display:flex;align-items:center;gap:11px;height:53px;font-size:17px;line-height:20px;font-weight:600;border-top:1px solid #2A2A2E}}.cn p:first-child{{border:0}}.cn svg{{flex:none}}.cf{{border-radius:3px}}.cn small{{display:flex;align-items:center;gap:6px;font-size:14px;line-height:17px;font-weight:500;color:#A5A19C}}.cn b{{margin-left:auto;font-size:17px;font-weight:700;color:#F1EADF}}.cn b{{padding:0 10px;border-radius:3px;line-height:28px;background:#3A3A3F}}.cn p.on b{{background:{SAND};color:#1B1510}}
</style><div class="sy2"></div><p class="dn" style="left:19px"><small>Fri</small>14</p><p class="dn" style="right:19px"><small>Sun</small>16</p>{leader()}
<div class="cn">{"".join(f'<p class="{"on" if n == 0 else ""}">{front(n)}<span>{name}<small>{ring(n)}4 shows today</small></span><b>{t[3]}</b></p>' for n, (name, _, t) in enumerate(HALLS))}</div>"""
OPTION = sys.argv[2] if len(sys.argv) > 2 else "leader"; SCHEDULE = LEADER if OPTION == "leader" else STRIP
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#fff;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.p{{position:absolute;top:66px;width:342px;height:708px;border-radius:54px;background:#0b0b0c;padding:11px;box-shadow:0 40px 60px -14px rgba(0,0,0,.52),0 8px 20px rgba(0,0,0,.2),inset 0 0 0 2px #57575b}}.p1{{left:173px}}.p2{{left:579px}}.p3{{left:985px}}
.s{{position:relative;height:100%;border-radius:43px;overflow:hidden;background:#131315}}.sb{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;padding:15px 26px 0;font-size:17px;font-weight:700}}.sb svg{{width:48px}}
.nv{{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;height:44px;margin-top:10px;padding:0 20px;font-size:21px;font-weight:700}}.nv svg{{flex:none}}.hm{{position:absolute;left:50%;bottom:9px;width:112px;height:4px;margin-left:-56px;border-radius:2px;background:#fff}}
.po{{position:absolute;left:0;top:-166px;width:100%;height:480px;object-fit:cover;object-position:50% 100%}}.s1::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,14,22,.62) 0,rgba(10,14,22,.3) 14%,rgba(19,19,21,0) 26%,rgba(19,19,21,.12) 34%,rgba(19,19,21,.9) 42%,#131315 45.6%)}}
.in{{position:absolute;z-index:2;left:20px;right:20px;top:262px}}h1{{font-size:46px;line-height:48px;font-weight:800;letter-spacing:-.01em}}
.me{{display:flex;align-items:center;margin-top:8px;white-space:nowrap;font-size:16px;line-height:22px;color:#E6E3DF}}.me b{{font-weight:600;padding:0 11px;border-left:1px solid #55524f}}.me b.v{{display:flex;align-items:center;gap:6px;padding:0 12px 0 0;border:0;color:{SAND};font-size:18px;font-weight:700}}.me b.r{{border:1.500px solid #8d8a87;border-radius:3px;padding:0 6px;line-height:20px;font-size:14px}}.me b:nth-last-child(2){{padding-right:11px}}
.sy{{margin-top:12px;font-size:16.500px;line-height:22px;font-weight:500;color:#C9C5C0}}h4{{margin-top:13px;font-size:19px;line-height:24px;font-weight:700}}.ca{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:9px}}.ca i{{font-style:normal;font-size:14.500px;line-height:18px;font-weight:600;color:#DAD6D1}}.ca i{{text-align:center}}.ca b{{display:grid;place-items:center;width:64px;height:64px;margin:0 auto 7px;border-radius:50%;font-size:22px;font-weight:600;letter-spacing:.02em;color:#F0D9B8;background:linear-gradient(160deg,#4A4038,#26231F);box-shadow:inset 0 0 0 1px rgba(240,217,184,.22)}}
.ft{{position:absolute;z-index:3;left:0;right:0;bottom:0;height:108px;padding:22px 20px 0;background:linear-gradient(180deg,rgba(19,19,21,0),#131315 14%)}}.th{{position:absolute;z-index:3;right:4px;top:150px;width:3px;height:210px;border-radius:2px;background:rgba(255,255,255,.42)}}
.bt{{height:48px;border-radius:24px;background:linear-gradient(180deg,#E2BC8A,#CFA36C);box-shadow:inset 0 1px 0 rgba(255,240,215,.55),0 8px 18px rgba(0,0,0,.35);color:#1B1510;display:grid;place-items:center;font-size:16.500px;font-weight:700;letter-spacing:.035em;text-transform:uppercase}}
.fs{{position:absolute;left:50%;top:112px;width:492px;height:126px;margin-left:-246px;display:flex;align-items:center;justify-content:center;gap:6px;background:#000;border-block:1px solid #2C2C30}}.fs::before,.fs::after{{content:"";position:absolute;left:0;right:0;height:7px;background:repeating-linear-gradient(90deg,#0000 0 5px,#3A3A3F 5px 14px,#0000 14px 19px)}}.fs::before{{top:6px}}.fs::after{{bottom:6px}}
.fs i{{position:relative;flex:none;width:80px;height:86px;border-radius:5px;overflow:hidden;font-style:normal;font-size:25px;line-height:28px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding-bottom:9px;text-shadow:0 1px 6px rgba(0,0,0,.7)}}.fs i::before{{content:"";position:absolute;z-index:-1;inset:0;background:linear-gradient(180deg,rgba(8,8,12,.05) 20%,rgba(8,8,12,.72)),url({PO}) var(--x) 62%/auto 178%;filter:saturate(.35) brightness(.62)}}.fs{{isolation:isolate}}.fs i{{z-index:0}}
.fs small{{font-size:12.5px;line-height:16px;font-weight:600;color:#D8D5D0}}.fs i.on{{width:104px;height:126px;border-radius:9px;font-size:36px;line-height:38px;padding-bottom:12px;box-shadow:0 0 0 3px {SAND},0 0 34px rgba(217,176,124,.4);z-index:2}}.fs i.on::before{{filter:none}}.fs i.on small{{font-size:13.5px;color:#fff}}.fs i.old{{color:#8f8c88}}.fs i.old::before{{filter:saturate(0) brightness(.36)}}.fs i.old small{{color:#8f8c88}}
.tl{{position:absolute;left:20px;right:20px;top:258px;height:287px}}.ru{{position:relative;height:18px;font-size:12px;line-height:14px;font-weight:600;color:#9A9793}}.ru span{{position:absolute;transform:translateX(-50%)}}.ru::after{{content:"";position:absolute;left:10.400px;right:0;top:19px;height:6px;background:repeating-linear-gradient(90deg,#4a4a4f 0 1px,#0000 1px 12.95px)}}
.nw{{position:absolute;top:0;bottom:12px;width:2px;margin-left:-1px;background:#F6F2EC}}.nw b{{font-style:normal;position:absolute;left:50%;top:-5px;transform:translateX(-50%);padding:0 8px;border-radius:10px;background:#F6F2EC;color:#17130F;font-size:12px;line-height:20px;font-weight:700}}
section{{padding-top:16px}}h3{{display:flex;justify-content:space-between;align-items:center;font-size:16px;line-height:22px;font-weight:700}}h3 em{{color:#8d8a87;height:20px}}h3 em.on{{color:{SAND}}}
section p{{position:relative;height:42px;margin-top:8px;border-radius:12px;background:#1D1D20}}u{{position:absolute;top:0;height:42px;border-radius:10px;background:#3A3A40;display:grid;place-items:center;text-decoration:none;font-size:13.5px;font-weight:700;color:#F1EEEA}}u.old{{background:#28282C;color:#77746F}}u.on{{background:{SAND};color:#1B1510;box-shadow:0 0 0 3px #131315,0 0 0 5px {SAND}}}
.pk{{position:absolute;left:20px;right:20px;bottom:106px;display:flex;justify-content:space-between;align-items:baseline;font-size:14px;line-height:20px;font-weight:500;color:#BDBAB6}}.pk b{{font-size:17px;font-weight:700;color:#fff}}
.ok{{position:relative;z-index:2;display:flex;align-items:center;justify-content:center;gap:12px;padding-top:22px;font-size:28px;line-height:40px;font-weight:700}}.ok span{{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:{SAND};color:#1B1510}}.ok svg{{stroke-width:3}}
.tk{{position:absolute;left:20px;right:20px;top:118px;height:452px;border-radius:6px;overflow:hidden;background:#F6F2EC;color:#1B1712;-webkit-mask:radial-gradient(circle 11px at 0 292px,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 11px at 100% 292px,#0000 98%,#000) right/51% 100% no-repeat}}
.pp{{position:relative;height:162px;padding:94px 18px 0;color:#fff;background:linear-gradient(180deg,rgba(10,12,22,0) 54%,rgba(14,12,18,.9) 78%),url({PO}) 0 -240px/280px auto no-repeat}}.tk h2{{font-size:32px;line-height:34px;font-weight:800;letter-spacing:-.005em}}.tk .at{{font-size:16.500px;line-height:21px;font-weight:600;color:#E9DCC8}}.tk dl{{display:grid;grid-template-columns:1.25fr 1fr;gap:12px;margin:15px 18px 0}}dt{{font-size:15px;line-height:18px;font-weight:500;color:#6A6259}}dd{{font-size:21px;line-height:25px;font-weight:700}}
.tk hr{{position:absolute;left:18px;right:18px;top:291px;border:0;border-top:2px dashed #CFC6BA}}.su{{position:absolute;left:18px;right:18px;top:309px}}.su p{{display:flex;justify-content:space-between;font-size:17px;line-height:27px;font-weight:500;color:#6A6259}}.su p.t{{margin-top:9px;padding-top:11px;border-top:1px solid #E0D8CD;font-size:26px;line-height:34px;font-weight:800;color:#1B1712}}
.p2 .bt,.p3 .bt{{position:absolute;left:20px;right:20px;bottom:38px}}
</style><div class="ci"></div>
<div class="p p1"><div class="s s1">{POSTER}{bar("19:20")}<div class="nv">{BACK}{SHARE}</div><div class="in"><h1>Night Train</h1><div class="me"><b class="v">{ic(UP, 16)}97</b><b>Drama</b><b>1 h 52 min</b><b class="r">13+</b></div><p class="sy">A night guard finds a sleeping child on the last train over the mountains, four stops from dawn.</p><h4>Cast</h4><div class="ca">{"".join(f"<i><b>{ini}</b>{name}</i>" for ini, name in (("NP", "Nadia P."), ("BS", "Bram S."), ("TL", "Tio L."), ("AK", "Ayu K.")))}</div></div><i class="th"></i><div class="ft">{button("Buy ticket")}</div><i class="hm" style="z-index:4"></i></div></div>
<div class="p p2"><div class="s">{bar("19:21")}<div class="nv">{BACK}Schedule{SHARE}</div>{SCHEDULE}{button("Choose seats")}<i class="hm"></i></div></div>
<div class="p p3"><div class="s">{bar("19:23")}<div class="ok"><span>{ic('<path d="M5 12.500l4.800 4.800L19.500 7.500"/>', 26)}</span>Ticket paid</div>
<div class="tk"><div class="pp"><h2>Night Train</h2><p class="at">Anggrek XXI</p></div><dl><div><dt>Date</dt><dd>Sat 15 Oct</dd></div><div><dt>Time</dt><dd>21:05</dd></div><div><dt>Seats</dt><dd>E17, E18</dd></div><div><dt>Tickets</dt><dd>2</dd></div></dl><hr><div class="su"><p><span>2 × 75.000</span><span>150.000</span></p><p><span>Fees</span><span>4.000</span></p><p class="t"><span>Paid</span><span>154.000</span></p></div></div>
{button("My tickets")}<i class="hm"></i></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / (f"shots/mata2-{OPTION}.jpg" if OPTION != "leader" else "shots/mata2.jpg")) + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
