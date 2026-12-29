#!/usr/bin/env python3
"""Writes the Concrete room board: the dark glass world in a cast concrete room, dark and by day.
   usage: gen_concrete.py [plain]   (plain also writes _plain/Concrete.html to measure the height locally)"""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
REN = json.load(open(os.path.join(HERE, "renders.json")))
SIZES = json.load(open(os.path.join(HERE, "sizes.json"))) if os.path.exists(os.path.join(HERE, "sizes.json")) else {}
e = html.escape
W, FILE = 2400, "Concrete.dc.html"
BG, INK, MUTED, RULE, LINK, LINKH = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927", "#EDBA85", "#FFD9AE"
DISP = "font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 500"
FONTS = "family=Anybody:wdth,wght@50..150,100..900&amp;family=Hanken+Grotesk:wght@300..700"

SIDES = [
 dict(key="raw", name="Dark", lead="Night. The light comes from the slot of glass rods and rakes along the wall.",
      strong="It keeps what you liked in Dark glass: a dark room lit from behind glass. The concrete gives the light something to land on, so the room has weight.",
      weak="Part of every picture is in deep shade. A light screen such as LinkAja is still the brightest thing in it."),
 dict(key="pale", name="Light", lead="The same room by day. Sun from the left, sky behind the rods.",
      strong="Light and dark screens both hold. It sits more easily next to long text.",
      weak="It loses the glow. The smoked glass reads as a grey sheet, and the room is plainer."),
]
REFS = [  # blob, what it gives, creator, link, title
 ("582a6d4d246600a0fffe3be257309262", "Raw concrete as the ground for small objects.", "Opal Electronics", "https://op.al/", "Opal Electronics"),
 ("f764087bb55b092691f8df0bf4f7d9b1", "Warm light behind dark fluted panels.", "Salman", "https://x.com/saluiux/status/2002712052608192600", "Savio AI Finance Hero Section"),
 ("37acbf5f21e9a5087d03937bf43e2971", "Translucent sheets layered over a dark ground.", "Serge", "https://x.com/tdeser/status/2069753855974248497", "Industrial Modernization"),
 ("b5a07952f984d89e8d1049f87c43abf0", "One dark cast object, heavy and plain.", "Monolith", "https://monolith.nyc/", "Monolith"),
 ("d1fa143d981d829a2e5d4d9dcd2e79d5", "Graphite metal on a reflective floor.", "Nothing", "https://x.com/nothing/status/2125590327189021093", "Nothing Ear Note AI Hardware Launch Film"),
 ("b9cb4093d74a2edc51dfe9b177900df9", "A row of glass lit from behind.", "MovinDesign", "https://x.com/movindesign_/status/2088596757181517905", "HE20 AI Studio Dark Futuristic Hero"),
 ("a9268f6530d7778e1fcf640ff299cdb5", "Glow held behind glass.", "Minsang Choi", "https://x.com/radiofun8/status/2068734787343528138", "Flames in Glass"),
 ("6895b2dc5920ae8a5bd0013b2c9f8c33", "Light living inside clear material.", "Sony", "https://www.instagram.com/p/DfDE629FEYe/", "PlayStation Prism Collection Launch Film"),
]
SW = REN.get("concrete_swatches", [["Shade", "#141312"], ["Concrete", "#5A554E"], ["Lit concrete", "#A89C8A"], ["Rod light", "#F3D9B0"], ["Day concrete", "#B9B4AA"]])


def body():
    H2 = f"margin: 0; font-size: 60px; line-height: 1.05; {DISP}"
    H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
    P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {INK}"
    cols = []
    for s in SIDES:
        r = REN[s["key"]]
        cols.append(f'''<div style="display: flex; flex-direction: column; gap: 16px">
<img src="{r['wide']}" alt="The crew wall screen in the concrete room, {s['name'].lower()} version" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<img src="{r['phone']}" alt="The LinkAja home screen in the concrete room, {s['name'].lower()} version" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<h2 style="{H2}; margin-top: 28px">{s['name']}</h2>
<p style="margin: 0; font-size: 32px; line-height: 1.35">{e(s['lead'])}</p>
<div style="margin-top: 20px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 40px">
<div>
<h3 style="{H3}">Where it is strong</h3>
<p style="{P}">{e(s['strong'])}</p>
</div>
<div>
<h3 style="{H3}">Where it is weak</h3>
<p style="{P}">{e(s['weak'])}</p>
</div>
</div>
</div>''')
    sw = "\n".join(f'''<div style="display: flex; flex-direction: column; gap: 8px">
<div style="height: 110px; background: {hx}; border: 1px solid {RULE}; border-radius: 3px"></div>
<p style="margin: 0; font-size: 21px; line-height: 1.3">{e(n)}</p>
<p style="margin: 0; font-size: 20px; line-height: 1.3; color: {MUTED}; font-variant-numeric: tabular-nums">{hx}</p>
</div>''' for n, hx in SW)
    refs = "\n".join(f'''<div style="display: flex; flex-direction: column">
<img src="/_blob/{b}" alt="{e(t)}, by {e(by)}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 3px">
<p style="margin: 14px 0 0; font-size: 24px; line-height: 1.4">{e(take)}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {MUTED}"><a href="{e(url)}">{e(by)}</a></p>
</div>''' for b, take, by, url, t in REFS)
    return f'''<div style="width: {W}px; box-sizing: border-box; padding: 112px 96px 120px; background: {BG}; color: {INK}; font-family: 'Hanken Grotesk', sans-serif; display: flex; flex-direction: column">
<h1 style="margin: 0; font-size: 176px; line-height: 0.98; letter-spacing: -0.01em; {DISP}">Concrete room</h1>
<p style="margin: 40px 0 0; max-width: 1500px; font-size: 40px; line-height: 1.35">The dark glass world, moved into a cast concrete room with glass in it. The same room is shown twice, at night and by day, with the same two screens from the same camera.</p>
<div style="margin-top: 88px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 48px">
{chr(10).join(cols)}
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {RULE}; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div>
<h3 style="{H3}">Place and light</h3>
<p style="{P}">A wall of cast concrete with its joints and tie holes showing, and a honed concrete floor. One slot runs from floor to ceiling and is closed with glass rods. A sheet of smoked glass leans on the wall, and the screen leans on the glass.</p>
</div>
<div>
<h3 style="{H3}">Materials</h3>
<p style="{P}">Cast concrete, raw on the wall and honed on the floor. Clear glass rods. Smoked glass with a polished edge. Graphite on the edge of the panel.</p>
<h3 style="{H3}; margin-top: 32px">One set, two lights</h3>
<p style="{P}">Because it is one room, the two can be mixed. Dark screens could sit in the night version and light screens in the day version, and the work would still share one place.</p>
</div>
<div>
<h3 style="{H3}">Colour, taken from the renders</h3>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; margin-top: 20px">
{sw}
</div>
</div>
</div>
<div style="margin-top: 96px; padding-top: 48px; border-top: 1px solid {RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one gives this room</h3>
<p style="{P}; max-width: 1500px; color: {MUTED}">The catalogue has little on concrete rooms, because its search reads only titles and descriptions. The first four are new. The other four carry over from Dark glass.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 48px 32px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


def page(h, plain=False):
    link = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
    style = f"<style>\nbody{{margin:0}}\na{{color:{LINK}}}a:hover{{color:{LINKH}}}\n</style>"
    if plain:
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Concrete room</title>\n{link}\n{style}\n</head>\n<body>\n{body()}\n</body>\n</html>\n'.replace('src="/_blob/', 'src="blob/')
    props = json.dumps({"$preview": {"width": W, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Concrete room, dark and light</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{link}
{style}
</helmet>
{body()}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''


h = SIZES.get(FILE, 4200)
os.makedirs(os.path.join(HERE, "project"), exist_ok=True)
open(os.path.join(HERE, "project", FILE), "w").write(page(h))
if len(sys.argv) > 1 and sys.argv[1] == "plain":
    os.makedirs(os.path.join(HERE, "_plain"), exist_ok=True)
    open(os.path.join(HERE, "_plain", "Concrete.html"), "w").write(page(h, True))
print(FILE, W, h)
