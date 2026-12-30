#!/usr/bin/env python3
"""Writes the options board: a room for each project (draft scenes) and three landings that do not show every work at once.
   usage: gen_options.py [plain]   (plain also writes _plain/Options.html to look at locally)"""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
PICS = json.load(open(os.path.join(HERE, "option_pics.json")))     # scene name -> /_blob/<id>
REFS = json.load(open(os.path.join(HERE, "option_refs.json")))     # key -> blob, title, by, url, take
e = html.escape
FONTS = "family=Anybody:wdth,wght@50..150,100..900&amp;family=Hanken+Grotesk:wght@300..700&amp;family=Instrument+Serif"
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
SANS = "font-family: 'Hanken Grotesk', sans-serif"
WIDE = "font-family: 'Anybody', sans-serif; font-stretch: 135%"
SERIF = "font-family: 'Instrument Serif', serif; font-weight: 400"
BG, INK, MUTED, RULE = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927"
H2 = f"margin: 0 0 12px; font-size: 60px; line-height: 1.05; {WIDE}; font-weight: 500"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {INK}"
NIGHT = ("background: rgba(16, 15, 14, 0.5); -webkit-backdrop-filter: blur(22px) saturate(1.3); backdrop-filter: blur(22px) saturate(1.3); "
         "border: 1px solid rgba(255, 255, 255, 0.16); box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.22), 0 24px 60px rgba(0, 0, 0, 0.4); border-radius: 4px; color: #F4EEE4")
ROOMS = [("linkaja", "LinkAja home", "On a ledge", "Seen from the right and a little from below. By day."),
         ("komunal", "Komunal deposits", "In a corner", "Seen from the left and a little from above. By day."),
         ("kitchen", "Kitchen screen", "In a niche with its own light", "Seen almost square on. At night."),
         ("crew", "Crew wall", "On the floor of a long wall", "Seen low, along the wall. At night.")]
NAV = "".join(f'<span style="padding: 0 14px">{x}</span>' for x in ("Work", "Lab", "About", "Contact"))
HEAD = "Design leadership, measured in outcomes."


def nav(style):
    return f'''<div style="position: absolute; left: 22px; right: 22px; top: 22px; height: 48px; padding: 0 8px 0 20px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 500; {style}">
<span style="font-weight: 600">Denny Ryanto</span><span>{NAV}</span>
</div>'''


def frame(inner, bg="#1A1918"):
    return f'<div style="position: relative; width: 1320px; height: 825px; overflow: hidden; background: {bg}; {SANS}">\n{inner}\n</div>'


def pic(name, pos="50% 100%"):
    return f'<img src="{PICS[name]}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {pos}; display: block">'


def option_a():
    return frame(f'''{pic("door")}
{nav(NIGHT)}
<p style="position: absolute; left: 96px; top: 104px; margin: 0; width: 640px; {SERIF}; font-size: 80px; line-height: 0.98; letter-spacing: -0.01em; color: #F4EEE4">Design leadership, measured in outcomes.</p>
<div style="position: absolute; left: 96px; bottom: 72px; width: 470px; padding: 20px 22px; box-sizing: border-box; {NIGHT}">
<p style="margin: 0; font-size: 17px; line-height: 1.45">I lead product design and the transformations that make it stick, across fintech, enterprise and consumer platforms.</p>
<p style="margin: 16px 0 0; display: inline-block; padding: 12px 20px; background: #F1E9DD; color: #141312; border-radius: 4px; font-size: 16px; font-weight: 600">Walk in</p>
</div>''')


def option_b():
    rows = "".join(f'''<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 11px 0; border-top: 1px solid rgba(255, 255, 255, 0.16); font-size: 17px; {'font-weight: 600' if on else 'color: #CFC7BB'}"><span>{n}</span><span style="font-size: 14px">{m}</span></div>'''
                   for n, m, on in (("LinkAja home", "2021 to 2023", False), ("Komunal deposits", "2024 to 2025", False), ("Kitchen screen", "Lab", False), ("Crew wall", "Now showing", True)))
    return frame(f'''{pic("crew")}
{nav(NIGHT)}
<div style="position: absolute; left: 22px; bottom: 22px; width: 380px; padding: 24px 24px 12px; box-sizing: border-box; {NIGHT}">
<p style="margin: 0 0 18px; font-weight: 300; font-size: 34px; line-height: 1.08; letter-spacing: -0.015em">Design leadership, measured in outcomes.</p>
{rows}
</div>
<div style="position: absolute; right: 22px; bottom: 22px; padding: 12px 16px; {NIGHT}; font-size: 15px"><span style="font-weight: 600">Crew wall</span><span style="color: #CFC7BB">, space station concept</span></div>''')


def option_c():
    wall, ink = "#B4B0A8", "#141312"
    return frame(f'''<div style="position: absolute; left: 22px; right: 22px; top: 22px; height: 48px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 500; color: {ink}; border-bottom: 1px solid rgba(20, 19, 18, 0.25)">
<span style="font-weight: 600">Denny Ryanto</span><span>{NAV}</span>
</div>
<p style="position: absolute; left: 22px; top: 150px; margin: 0; width: 800px; {SERIF}; font-size: 150px; line-height: 0.9; letter-spacing: -0.02em; color: {ink}">Design leadership, measured in outcomes.</p>
<div style="position: absolute; right: 96px; top: 250px; width: 300px">
<img src="{PICS["komunal"]}" alt="" style="width: 300px; height: 375px; object-fit: cover; object-position: 58% 50%; display: block; box-shadow: 0 30px 50px rgba(0, 0, 0, 0.22)">
<p style="margin: 14px 0 0; font-size: 15px; line-height: 1.35; color: {ink}"><span style="font-weight: 600">Komunal deposits</span><br>Completion from about 43% to about 55%, 2024 to 2025</p>
</div>
<p style="position: absolute; left: 22px; bottom: 30px; margin: 0; width: 420px; font-size: 17px; line-height: 1.45; color: {ink}">I lead product design and the transformations that make it stick, across fintech, enterprise and consumer platforms.</p>''', wall)


OPTIONS = [("A", "The doorway", option_a,
            "Nothing is on show yet. The wall carries the headline and a doorway of light says there is more behind it. The projects follow below, one room to a screen.",
            "The calmest first screen, and the one that reads most like a gallery. The headline has the whole wall.",
            "No work is visible until you scroll. A visitor who leaves after three seconds has seen a room and a sentence."),
           ("B", "One room at a time", option_b,
            "One work fills the frame, in its own room. A glass index names the others. Choosing one changes the room behind the glass with the fluted sweep.",
            "Work is on screen from the first second, and the landing is already the gallery walk.",
            "The headline is smaller, and the first work shown has to stand for all of them."),
           ("C", "Wall text", option_c,
            "The page itself is the wall. The headline is set very large, as wall text, and one small picture hangs beside it with a label. The picture can change on each visit.",
            "The strongest type, the fastest page, and the easiest on phones.",
            "The least glass, and the renders are small on the landing. They only become large on each project's page.")]


def board():
    rooms = "\n".join(f'''<div>
<img src="{PICS[k]}" alt="{e(n)}: {e(place.lower())}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<h3 style="{H3}; margin-top: 20px">{n}</h3>
<p style="{P}; font-size: 24px">{place}.</p>
<p style="{P}; font-size: 24px; color: {MUTED}">{cam}</p>
</div>''' for k, n, place, cam in ROOMS)
    opts = "\n".join(f'''<div style="display: flex; gap: 56px; align-items: flex-start; margin-top: 56px">
{fn()}
<div style="flex: 1; min-width: 0">
<h3 style="margin: 0 0 20px; font-size: 44px; line-height: 1.1; {WIDE}; font-weight: 500">{letter}. {name}</h3>
<p style="{P}">{e(what)}</p>
<h3 style="{H3}; margin-top: 32px">Where it is strong</h3>
<p style="{P}; font-size: 24px">{e(good)}</p>
<h3 style="{H3}; margin-top: 24px">Where it is weak</h3>
<p style="{P}; font-size: 24px">{e(bad)}</p>
</div>
</div>''' for letter, name, fn, what, good, bad in OPTIONS)

    def by(r):
        return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    refs = "\n".join(f'''<div>
<img src="{r['blob']}" alt="{e(r['title'])}, by {e(r['by'])}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 3px">
<p style="margin: 14px 0 0; font-size: 24px; line-height: 1.4">{e(r['take'])}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {MUTED}">{by(r)}</p>
</div>''' for r in REFS.values())
    return f'''<div style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {BG}; color: {INK}; {SANS}">
<h1 style="margin: 0; font-size: 150px; line-height: 0.98; letter-spacing: -0.01em; {WIDE}; font-weight: 500">A room for each project</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Every project gets its own place in the same cast concrete and its own camera. The landing page no longer lines the works up. These are options to choose from, and the pictures are quick drafts.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">Four rooms, as a first test</h2>
<p style="{P}; max-width: 1560px; color: {MUTED}">Same wall, same floor, same panel of glass. The place, the camera and the light change. Light screens are shown by day and dark screens at night.</p>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 56px 48px; margin-top: 36px">
{rooms}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {RULE}">
<h2 style="{H2}">Three landings that do not show everything at once</h2>
<p style="{P}; max-width: 1560px; color: {MUTED}">Each frame is a still of the first screen at desktop size. The headline is set in the same face in all three, so only the layout differs.</p>
{opts}
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {MUTED}">The catalogue is searched by its text only, so a landing that nobody described in words can be missed. Video references are shown as one frame.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


STYLE = "<style>\nbody{margin:0}\na{color:#EDBA85}a:hover{color:#FFD9AE}\n</style>"
b = board()
SIZES = json.load(open(os.path.join(HERE, "sizes.json")))
props = json.dumps({"$preview": {"width": 2400, "height": SIZES.get("Options.dc.html", 6000)}})
open(os.path.join(HERE, "project", "Options.dc.html"), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>A room for each project</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{LINKTAG}
{STYLE}
</helmet>
{b}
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
''')
if len(sys.argv) > 1 and sys.argv[1] == "plain":
    open(os.path.join(HERE, "_plain", "Options.html"), "w").write(
        f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>A room for each project</title>\n{LINKTAG}\n{STYLE}\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
print("Options.dc.html", SIZES.get("Options.dc.html", 6000))
