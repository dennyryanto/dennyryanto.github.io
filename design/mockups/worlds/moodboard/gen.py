#!/usr/bin/env python3
"""Writes the moodboard artboards. usage: gen.py [plain]
   plain = also write project/_plain/*.html without the x-dc wrapper, to measure heights locally."""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "project")
CRED = json.load(open(os.path.join(HERE, "credits.json")))
REN = json.load(open(os.path.join(HERE, "renders.json")))
SIZES = json.load(open(os.path.join(HERE, "sizes.json"))) if os.path.exists(os.path.join(HERE, "sizes.json")) else {}

BLOB = dict(x.split() for x in """
2Z89ZP 687244f6ed53d103a65e5c01eee085fa
JE4GNA f1536320112b11b8d709fd6e3ef45e75
3PYWG2 59dbdede1a28fe432f64136873e1d14c
19E27V e41eb6ee53e3a5c15f0e2f5268612286
ZCRR6K fc202e889a33f98721c8429bb73dfbf8
4B1C4M 68de18715b5d77016c626ce74f044ee5
MK096J 60d3ad0ea13295d0ede2ef58bfb55609
H4E0K1 4d99c1bf9aa351027f80008b58a115eb
EN6E5E 6895b2dc5920ae8a5bd0013b2c9f8c33
F0YFQF a9268f6530d7778e1fcf640ff299cdb5
R5G965 d1fa143d981d829a2e5d4d9dcd2e79d5
E996GQ fdb763d5b44b7abe11eed5c59d53d128
D24HR6 e8d2e22ec1d92cd4d5f3ed3e0c0ff5eb
TB8ZA5 f282d61225e9a4a16863da0d9e9294d0
VE3KNY b9cb4093d74a2edc51dfe9b177900df9
W694CF 1524f0f3549f4503d7a6f2df9072a550
PP0D7P f158d0ebbede0724ad3ea216f1f2fc8d
PPKE8F 73a4c68b116a8833a3cab2e595d55230
H3EJMM 4caa61f04d13a6474faeac31534c355a
T33JF9 a997255464d61488508d6c70a13dc530
KZGV2A b1e3ffe4bd0f08da3e8e2ee5b8cdaebd
5F4FNS 1959f3b2c9b7bf977dd279026db763e2
75HER8 3d8de5f67d744a6cd298a95db5962361
J7ZJH5 3e418f78c1db29a5712b4a37b0efe070
""".strip().splitlines())

e = html.escape

WORLDS = [
 dict(key="day", file="Daylight.dc.html", name="Daylight",
  lead="A pale studio with one low sun. The screen is the darkest thing in the room.",
  bg="#F3F1ED", ink="#15171B", muted="#565A62", rule="#D6D2CA", link="#1B46C2", linkh="#0F2F8C",
  fonts="family=Mona+Sans:wdth,wght@75..125,200..900",
  disp="font-family: 'Mona Sans', sans-serif; font-stretch: 125%; font-weight: 300",
  body="font-family: 'Mona Sans', sans-serif",
  face="Mona Sans, light and wide for titles, regular for text.",
  place="A plaster wall and a frosted glass shelf. One low sun comes in from the left through a window we never see. The sky fills in the rest, so the shadows stay soft and a little cool.",
  mat="Limewashed plaster. Frosted glass, one pane leaning on the wall. Brushed aluminium on the edge of the panel. Nothing shines except the screen.",
  strong="Light screens sit here without effort, and the picture stays calm next to long text. It is the easiest world to keep consistent across eighteen scenes.",
  weak="It is the closest to an ordinary product shot. The sun edge and the glass have to do the work of making it a place. A dark screen reads as a black window.",
  sw=[("Paper", "#F3F1ED"), ("Plaster", "#C6C0B8"), ("Glass", "#B3B6AA"), ("Shade", "#868788"), ("Cobalt", "#1B46C2")],
  swnote="Plaster, glass and shade are taken from the render. The page is near white. Cobalt is the one accent and it stays on the page, in links and marks. It never enters the scene.",
  refs=[("2Z89ZP", "Soft grey daylight on machined metal."), ("JE4GNA", "Screens standing as objects on a pale ground."),
        ("3PYWG2", "Warm plaster tones and translucent sheet."), ("19E27V", "One blue accent on near white."),
        ("ZCRR6K", "Brushed aluminium and a hard sun edge."), ("4B1C4M", "One dark shape in an empty pale room."),
        ("MK096J", "Low sun raking across a pale surface."), ("H4E0K1", "Glass that bends what sits behind it.")]),
 dict(key="dark", file="DarkGlass.dc.html", name="Dark glass",
  lead="A dark room where the light comes from behind smoked glass. Warm light, and no neon.",
  bg="#0B0B0C", ink="#F1E9DD", muted="#A69E93", rule="#2B2927", link="#EDBA85", linkh="#FFD9AE",
  fonts="family=Anybody:wdth,wght@50..150,100..900&amp;family=Hanken+Grotesk:wght@300..700",
  disp="font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 500",
  body="font-family: 'Hanken Grotesk', sans-serif",
  face="Anybody, wide, for titles. Hanken Grotesk for text.",
  place="A polished black bench in front of a wall of smoked glass sheets. Warm light sits in the seams between the sheets and washes the wall behind them. The bench mirrors the screen.",
  mat="Smoked glass. Polished black stone. Graphite posts and rails. Steel pipe, seen only through the glass.",
  strong="Dark screens glow here. The kitchen screen and the crew wall belong in this room, and it carries the futuristic part of the brief best.",
  weak="A light screen such as LinkAja becomes the brightest thing in the picture. It is also the closest to the gunmetal renders you already have, so it is the smallest change. The test render came out more bronze than black. That can be pulled back if you prefer black.",
  sw=[("Black", "#0B0B0C"), ("Smoke", "#2A2015"), ("Bench", "#95836C"), ("Warm white", "#F1E9DD"), ("Ember", "#EDBA85")],
  swnote="Smoke and bench are taken from the render. The page is black with warm white text. The only colour is the warm light in the seams.",
  refs=[("EN6E5E", "Light living inside clear material on black."), ("F0YFQF", "Smoke and glow held behind glass."),
        ("R5G965", "Graphite metal on a reflective black floor."), ("E996GQ", "White type on black with a glass edge."),
        ("D24HR6", "Warm colour glowing through translucent layers."), ("TB8ZA5", "One warm light source in a black frame."),
        ("VE3KNY", "A row of glass sheets lit from behind."), ("W694CF", "A glass form catching warm light on black.")]),
 dict(key="green", file="Greenhouse.dc.html", name="Greenhouse",
  lead="Frosted panes with a garden out of focus behind them. The colour comes from what is growing.",
  bg="#E8E5DB", ink="#1A211C", muted="#515C4C", rule="#CBC7B8", link="#2C5637", linkh="#173A22",
  fonts="family=Commissioner:FLAR,VOLM,wght@0..100,0..100,100..900",
  disp="font-family: 'Commissioner', sans-serif; font-weight: 300; font-variation-settings: 'FLAR' 100, 'VOLM' 0",
  body="font-family: 'Commissioner', sans-serif",
  face="Commissioner with flared strokes for titles, plain for text.",
  place="A limestone ledge over still water, in front of frosted panes held by thin bronze bars. The sun comes through leaves and dapples the stone. Fern shadows touch the back of the glass.",
  mat="Frosted glass. Pale limestone. Dark bronze. Still water. A few river stones.",
  strong="It answers the organic and glass parts of the brief most directly. Light and dark screens both hold, and no other portfolio will look like it.",
  weak="It has the busiest backdrop of the three, so the screen has to fight a little harder. The water mirrors the screen, which is a second thing to look at.",
  sw=[("Page", "#E8E5DB"), ("Stone", "#D6D1C4"), ("Sage", "#809C6F"), ("Leaf", "#425948"), ("Ink", "#1A211C")],
  swnote="Stone, sage and leaf are taken from the render. The page stays pale. All the colour is in the garden behind the glass, so it changes with the picture and never with the layout.",
  refs=[("PP0D7P", "Foliage blurred to colour behind white marks."), ("PPKE8F", "Frosted glass glowing green from behind."),
        ("H3EJMM", "A frosted panel over living flowers."), ("T33JF9", "Wet glass and saturated plant colour."),
        ("KZGV2A", "Garden colour inside a clean card."), ("5F4FNS", "Warm sun through frosted layers."),
        ("75HER8", "Open sky as the backdrop."), ("J7ZJH5", "A phone screen with a landscape behind glass.")]),
]

SCENES = ["LinkAja", "Komunal", "Dash table app", "Dash captain app", "Dash back office", "Lumio, the CMS and one sign",
          "Chrona", "Decision desk", "Restaurant dashboard", "Guest menu", "Kitchen screen", "Crew wall",
          "Medic", "Suit and wrist", "Badge", "E-ink panel and shoe label", "Garmin concept", "Appsindo"]

FIXED = [("One frame", "Every scene is 16:10. It is composed so a 4:5 crop still holds the whole screen on a phone."),
         ("Just the scene", "The screen is a plain thin panel. There is no designed housing. The work goes into the place and the light."),
         ("Shipped screens are exact", "LinkAja and Komunal keep real phone proportions and the screens as they shipped."),
         ("Nothing borrowed", "No people or hands. No logos except the ones on the screens."),
         ("Stills first", "Motion comes later, once the world is chosen.")]


def page(title, w, h, fonts, linkcol, linkhov, body, plain=False):
    link = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&amp;display=swap">'
    style = f"<style>\nbody{{margin:0}}\na{{color:{linkcol}}}a:hover{{color:{linkhov}}}\n</style>"
    if plain:
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{e(title)}</title>\n{link}\n{style}\n</head>\n<body>\n{body}\n</body>\n</html>\n'
    props = json.dumps({"$preview": {"width": w, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{link}
{style}
</helmet>
{body}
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


def world(W):
    r = REN[W["key"]]
    k = W
    H2 = f"margin: 0 0 14px; font-size: 25px; line-height: 1.25; font-weight: 600; color: {k['ink']}"
    P = f"margin: 0; font-size: 24px; line-height: 1.5; color: {k['ink']}"
    CAP = f"margin: 12px 0 0; font-size: 19px; line-height: 1.4; color: {k['muted']}"
    pos = r.get("pos", {})
    refs = []
    for key, take in k["refs"]:
        c = CRED[key]
        by = e(c["by"])
        who = f'<a href="{e(c["url"])}">{by}</a>' if c["url"].startswith("http") else by
        refs.append(f'''<div style="display: flex; flex-direction: column">
<img src="/_blob/{BLOB[key]}" alt="{e(c['title'])}, by {by}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 3px">
<p style="margin: 12px 0 0; font-size: 21px; line-height: 1.4; color: {k['ink']}">{e(take)}</p>
<p style="margin: 4px 0 0; font-size: 19px; line-height: 1.4; color: {k['muted']}">{who}</p>
</div>''')
    sw = []
    for name, hx in k["sw"]:
        sw.append(f'''<div style="display: flex; flex-direction: column; gap: 8px">
<div style="height: 96px; background: {hx}; border: 1px solid {k['rule']}; border-radius: 3px"></div>
<p style="margin: 0; font-size: 19px; line-height: 1.3; color: {k['ink']}">{e(name)}</p>
<p style="margin: 0; font-size: 18px; line-height: 1.3; color: {k['muted']}; font-variant-numeric: tabular-nums">{hx}</p>
</div>''')
    body = f'''<div style="width: 1600px; box-sizing: border-box; background: {k['bg']}; color: {k['ink']}; {k['body']}; display: flex; flex-direction: column">
<img src="{r['wide']}" alt="The crew wall screen as a thin panel in the {e(k['name'])} world" style="width: 1600px; height: 1000px; object-fit: cover; display: block">
<div style="padding: 72px 80px 0; display: flex; flex-direction: column; gap: 20px">
<h1 style="margin: 0; font-size: 128px; line-height: 1; letter-spacing: -0.02em; {k['disp']}">{e(k['name'])}</h1>
<p style="margin: 0; max-width: 980px; font-size: 32px; line-height: 1.35; color: {k['ink']}">{e(k['lead'])}</p>
</div>
<div style="padding: 64px 80px 0; display: grid; grid-template-columns: 704px 352px 352px; gap: 16px">
<div>
<img src="{r['phone']}" alt="The LinkAja home screen as a thin panel in the {e(k['name'])} world" style="width: 704px; height: 440px; object-fit: cover; display: block">
<p style="{CAP}">The LinkAja home screen in the same room, 16:10.</p>
</div>
<div>
<img src="{r['phone']}" alt="The same picture cropped to 4:5" style="width: 352px; height: 440px; object-fit: cover; object-position: {pos.get('phone', '50% 50%')}; display: block">
<p style="{CAP}">The same picture cropped 4:5.</p>
</div>
<div>
<img src="{r['wide']}" alt="The crew wall picture cropped to 4:5" style="width: 352px; height: 440px; object-fit: cover; object-position: {pos.get('wide', '50% 50%')}; display: block">
<p style="{CAP}">The crew wall cropped 4:5.</p>
</div>
</div>
<div style="padding: 72px 80px 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div>
<h2 style="{H2}">Place and light</h2>
<p style="{P}">{e(k['place'])}</p>
</div>
<div>
<h2 style="{H2}">Materials</h2>
<p style="{P}">{e(k['mat'])}</p>
</div>
<div>
<h2 style="{H2}">Where it is strong</h2>
<p style="{P}">{e(k['strong'])}</p>
<h2 style="{H2}; margin-top: 28px">Where it is weak</h2>
<p style="{P}">{e(k['weak'])}</p>
</div>
</div>
<div style="margin: 72px 80px 0; padding-top: 40px; border-top: 1px solid {k['rule']}; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 64px">
<div>
<h2 style="{H2}">Colour</h2>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; margin-top: 20px">
{chr(10).join(sw)}
</div>
<p style="{P}; margin-top: 24px">{e(k['swnote'])}</p>
</div>
<div>
<h2 style="{H2}">Type</h2>
<p style="margin: 20px 0 0; font-size: 68px; line-height: 1.02; letter-spacing: -0.02em; color: {k['ink']}; {k['disp']}">LinkAja home</p>
<p style="margin: 20px 0 0; font-size: 27px; line-height: 1.45; color: {k['ink']}">Home redesign, co-led. Three balance cards and 53 icons for 70M+ users.</p>
<p style="{P}; margin-top: 24px; color: {k['muted']}">{e(k['face'])}</p>
</div>
</div>
<div style="margin: 72px 80px 0; padding: 40px 0 88px; border-top: 1px solid {k['rule']}">
<h2 style="{H2}">References from the ui-catalogue, and what each one gives this world</h2>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 24px; margin-top: 24px">
{chr(10).join(refs)}
</div>
</div>
</div>'''
    return body


def main_board():
    ink, muted, rule, bg = "#141414", "#55554F", "#D4D2CB", "#F1F0EC"
    HEAD = "font-family: 'Archivo', sans-serif; font-stretch: 125%; font-weight: 800"
    cols = []
    for W in WORLDS:
        r = REN[W["key"]]
        cols.append(f'''<div style="display: flex; flex-direction: column; gap: 16px">
<img src="{r['phone']}" alt="LinkAja home screen in the {e(W['name'])} world" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<img src="{r['wide']}" alt="Crew wall screen in the {e(W['name'])} world" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<h2 style="margin: 20px 0 0; font-size: 52px; line-height: 1.05; letter-spacing: -0.01em; {HEAD}">{e(W['name'])}</h2>
<p style="margin: 0; font-size: 27px; line-height: 1.45; color: {ink}">{e(W['lead'])}</p>
</div>''')
    fixed = "\n".join(f'''<div>
<h3 style="margin: 0 0 8px; font-size: 27px; line-height: 1.3; font-weight: 700">{e(a)}</h3>
<p style="margin: 0; font-size: 25px; line-height: 1.5; color: {ink}">{e(b)}</p>
</div>''' for a, b in FIXED)
    scenes = "\n".join(f'<li style="margin: 0; padding: 14px 0; border-top: 1px solid {rule}; font-size: 26px; line-height: 1.3">{e(s)}</li>' for s in SCENES)
    return f'''<div style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {bg}; color: {ink}; font-family: 'Archivo', sans-serif; display: flex; flex-direction: column">
<h1 style="margin: 0; font-size: 190px; line-height: 0.95; letter-spacing: -0.02em; {HEAD}">Three worlds</h1>
<p style="margin: 40px 0 0; max-width: 1500px; font-size: 40px; line-height: 1.35">Every app sits in one place, under one light. Each world below holds the same two screens from the same camera, so you compare the place and not the content.</p>
<div style="margin-top: 88px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
{chr(10).join(cols)}
</div>
<div style="margin-top: 120px; padding-top: 48px; border-top: 2px solid {ink}; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div style="display: flex; flex-direction: column; gap: 36px">
<h2 style="margin: 0; font-size: 52px; line-height: 1.05; {HEAD}">The same in every world</h2>
{fixed}
</div>
<div style="grid-column: span 2; display: flex; flex-direction: column; gap: 36px">
<h2 style="margin: 0; font-size: 52px; line-height: 1.05; {HEAD}">Eighteen scenes in the world you pick</h2>
<ul style="margin: 0; padding: 0; list-style: none; columns: 2; column-gap: 48px">
{scenes}
</ul>
<p style="margin: 0; font-size: 25px; line-height: 1.5; color: {muted}">The fire alarm is a state of the crew wall, not a scene. The e-ink faces, the shoe label and the Genki Sushi kiosk are redrawn from pictures. The other Appsindo apps are shown small at the quality they have.</p>
<div style="margin-top: 20px; padding-top: 40px; border-top: 1px solid {rule}">
<h2 style="margin: 0 0 20px; font-size: 52px; line-height: 1.05; {HEAD}">What happens next</h2>
<p style="margin: 0; max-width: 1200px; font-size: 27px; line-height: 1.5">Pick one world, or name the parts you want mixed. Then every screen is captured again at full sharpness and all eighteen scenes are rendered in that world. The gunmetal kitchen and crew wall renders stay as they are in the Lab posts.</p>
</div>
</div>
</div>
</div>'''


def main():
    plain = len(sys.argv) > 1 and sys.argv[1] == "plain"
    os.makedirs(OUT, exist_ok=True)
    boards = {}
    mh = SIZES.get("Main.dc.html", 2600)
    files = [("Main.dc.html", "Three worlds, side by side", 2400, mh, "family=Archivo:wdth,wght@62..125,100..900", "#1B46C2", "#0F2F8C", main_board())]
    for W in WORLDS:
        files.append((W["file"], W["name"] + " world", 1600, SIZES.get(W["file"], 3100), W["fonts"], W["link"], W["linkh"], world(W)))
    x = 0
    for f, title, w, h, fonts, lc, lh, body in files:
        open(os.path.join(OUT, f), "w").write(page(title, w, h, fonts, lc, lh, body))
        if plain:
            os.makedirs(os.path.join(HERE, "_plain"), exist_ok=True)
            open(os.path.join(HERE, "_plain", f.replace(".dc.html", ".html")), "w").write(page(title, w, h, fonts, lc, lh, body, plain=True).replace('src="/_blob/', 'src="blob/').replace('href="/_blob/', 'href="blob/'))
        boards[f] = {"x": x, "y": 0, "w": w, "h": h, "title": title}
        x += w + 80
    canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-29T02:06:00Z"}, "title": "Three worlds moodboard",
              "launch": {"view": "canvas"}, "pages": [], "boards": boards, "order": [f[0] for f in files],
              "notes": {}, "designSystems": []}
    json.dump(canvas, open(os.path.join(OUT, "canvas.json"), "w"), indent=1)
    print({f: (b["w"], b["h"]) for f, b in boards.items()})


main()
