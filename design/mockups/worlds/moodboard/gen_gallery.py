#!/usr/bin/env python3
"""Writes the Gallery room board: the concrete room with the glass taken out of the picture, at night and by day.
   usage: gen_gallery.py [plain]   (plain also writes _plain/Gallery.html to measure the height locally)"""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
REN = json.load(open(os.path.join(HERE, "renders.json")))
SIZES = json.load(open(os.path.join(HERE, "sizes.json"))) if os.path.exists(os.path.join(HERE, "sizes.json")) else {}
e = html.escape
W, FILE = 2400, "Gallery.dc.html"
BG, INK, MUTED, RULE, LINK, LINKH = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927", "#EDBA85", "#FFD9AE"
DISP = "font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 500"
FONTS = "family=Anybody:wdth,wght@50..150,100..900&amp;family=Hanken+Grotesk:wght@300..700"

SIDES = [
 dict(key="gallery", name="Night", lead="One warm light from the left. The rest of the wall stays in shade.",
      strong="With the glass gone, the screen and the light are the only two things to look at. It reads as a gallery wall after hours.",
      weak="Part of the wall is in deep shade. A light screen such as LinkAja still stands out more than a dark one."),
 dict(key="galleryday", name="Day", lead="The same wall by day, with sun from the left.",
      strong="Light and dark screens both hold. It is the calmer of the two and sits easily next to long text.",
      weak="It is very plain. The joints and the tie holes carry most of the character."),
]
REFS = [  # blob, what it gives, creator, link, title
 ("de1f3a02c54dc15c33b3f4d6148c5a8e", "A dark frosted menu over a picture.", "Ali Grids", "https://x.com/AliGrids/status/2008114213399777440", "Frosted Glass Dark Mode Navigation Menu"),
 ("fd6c867a381024a0112085f4471951d5", "A frosted panel floating over pictures.", "Gabriel", "https://x.com/gabriell_lab/status/2055319425578918101", "Agentic AI Reasoning Modal and Canvas"),
 ("58f12529b6a46c340fa41a4ad3a81924", "A floating frosted bar on a quiet page.", "Dhimas Putra", "https://x.com/halodhimas/status/2053056962922004644", "Agency Website Navigation and Drawer Menu Animation"),
 ("582a6d4d246600a0fffe3be257309262", "Raw concrete as the ground for small objects.", "Opal Electronics", "https://op.al/", "Opal Electronics"),
]
SW = REN["gallery_swatches"]


def body():
    H2 = f"margin: 0; font-size: 60px; line-height: 1.05; {DISP}"
    H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
    P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {INK}"
    cols = []
    for s in SIDES:
        r = REN[s["key"]]
        cols.append(f'''<div style="display: flex; flex-direction: column; gap: 16px">
<img src="{r['wide']}" alt="The crew wall screen leaning on a bare concrete wall, {s['name'].lower()} version" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<img src="{r['phone']}" alt="The LinkAja home screen leaning on a bare concrete wall, {s['name'].lower()} version" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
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
<h1 style="margin: 0; font-size: 176px; line-height: 0.98; letter-spacing: -0.01em; {DISP}">Gallery room</h1>
<p style="margin: 40px 0 0; max-width: 1500px; font-size: 40px; line-height: 1.35">The concrete room with the glass taken out of the picture. Only the wall, the floor, one light and the screen are rendered. The glass moves to the page, where it is live.</p>
<div style="margin-top: 88px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 48px">
{chr(10).join(cols)}
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {RULE}; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div>
<h3 style="{H3}">What left the picture</h3>
<p style="{P}">The slot of glass rods, the light line behind them and the leaning sheet of smoked glass. The screen now leans on the wall itself.</p>
<h3 style="{H3}; margin-top: 32px">What stays</h3>
<p style="{P}">Cast concrete with its joints and tie holes, a honed floor that holds a soft mirror of the screen, and the same camera and 16:10 frame.</p>
</div>
<div>
<h3 style="{H3}">The glass, live on the page</h3>
<p style="{P}">A glass bar for navigation, a glass plate for the title and the facts, and a fluted strip at the edge that shows the next scene through it. They are page elements, so they blur whatever scene sits behind them, and they move only when you act. The next artboard, Live glass, is a working example.</p>
</div>
<div>
<h3 style="{H3}">Colour, taken from the renders</h3>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; margin-top: 20px">
{sw}
</div>
</div>
</div>
<div style="margin-top: 96px; padding-top: 48px; border-top: 1px solid {RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one gives</h3>
<p style="{P}; max-width: 1500px; color: {MUTED}">Three are for the live glass and one is for the room. The catalogue has little on gallery rooms, because its search reads only titles and descriptions.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 48px 32px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


def page(h, plain=False):
    link = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
    style = f"<style>\nbody{{margin:0}}\na{{color:{LINK}}}a:hover{{color:{LINKH}}}\n</style>"
    if plain:
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Gallery room</title>\n{link}\n{style}\n</head>\n<body>\n{body()}\n</body>\n</html>\n'.replace('src="/_blob/', 'src="blob/')
    props = json.dumps({"$preview": {"width": W, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Gallery room, night and day</title>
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
    open(os.path.join(HERE, "_plain", "Gallery.html"), "w").write(page(h, True))
print(FILE, W, h)
