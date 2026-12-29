#!/usr/bin/env python3
"""Writes the board beside the project page: three bars to choose from, the new corners, what changed inside a project page,
   and the references for all of it.
   usage: gen_walk.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
REFS = json.load(open(os.path.join(L.HERE, "nav_refs.json")))
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
CARD = f"box-sizing: border-box; padding: 30px 32px 34px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: {L.R['l']}"
PARTS = ["Crew wall", "Medic", "Fire alarm", "Spacewalk", "Badge"]
MAIN = ["Work", "Lab", "About", "Contact"]
BARS = [("a", "A. Plain, then glass", "At the top of a page the name and the links are plain words on a hairline, so the picture stays clean. After the first screen they gather into one small glass bar.", "6XE023 01TB40", False),
        ("b", "B. Three pieces", "The name, the links and one action, each on its own glass, with the current link filled. On a project page the links are the parts of the project, so one bar does both jobs. On a phone the links drop to the foot of the window.", "45PFJ3 WQ2GZ4 CBEXH2", True),
        ("c", "C. A dock at the foot", "Only the name stays at the top. The links sit in one dock at the foot of the window, on every size of screen.", "XK04XK 8M5Q0S", False)]
CHANGES = [("One screen to a row", "Each screenshot has a row of its own, at a size you can read. The grids of small pictures are gone."),
           ("A drawn shell on a drawn wall", "A screen sits in a thin frame or a tablet, on a concrete wall with its seams and one warm light. All of it is drawn by the page. Nothing below the first picture is a 3D render."),
           ("Parallax", "The wall, the shell and the sentence move at different speeds as you scroll, and the first picture falls back behind its headline. It is off for people who ask for less motion."),
           ("The fire alarm on one line", "Its four moments stand side by side. The page holds still and the line moves sideways while you scroll, so the alarm reads from start to all clear."),
           ("Things cut out of the screens", "A badge is taken from the lab's own page with nothing behind it and laid at an angle. The round after this one made it a single badge with a working light, shown on the board beside this one."),
           ("The parts live in the bar", "The list of parts moved from the foot of the window into the bar, and still marks the part you are in.")]


def credit(keys):
    return ", ".join(f'<a href="{e(REFS[k]["url"])}">{e(REFS[k]["by"])}</a>' for k in keys.split())


def links(items, on=0, cls="bar-links", extra=""):
    a = "\n".join(f'<a class="{"on" if i == on else ""}">{x}</a>' for i, x in enumerate(items))
    return f'<div class="g-night {cls}" style="{L.glass("night", 22, L.R["m"])}">{a}{extra}</div>'


def window(v, kind):     # one window, 1440 by 900, shown at half size
    home = kind == "home"
    pic = L.PICS["door" if home else "crew"]
    items = MAIN if home else PARTS
    head = ('<h1 style="position: absolute; left: 96px; top: 424px; margin: 0; width: 835px; ' + L.H["hero"].replace("clamp(30px, 4.1cqw, 62px)", "59px") + '; color: #F4EEE4">Design leadership, measured in outcomes.</h1>'
            if home else '<h1 style="position: absolute; left: 96px; top: 124px; margin: 0; width: 1100px; ' + L.H["hero"].replace("clamp(30px, 4.1cqw, 62px)", "47px") + '; color: #F4EEE4">A space station where the crew chooses what the wall shows.</h1>')
    low = 104 if v == "c" else 28
    under = (f'<div class="g-night" style="position: absolute; left: 96px; bottom: {low + 10}px; width: 500px; height: 174px; box-sizing: border-box; padding: 24px 26px; font-size: 19px; line-height: 1.45; {L.glass("night")}">I lead product design and the transformations that make it stick.</div>'
             if home else f'<div class="g-night" style="position: absolute; left: 96px; right: 96px; bottom: {low}px; height: 84px; box-sizing: border-box; padding: 18px 26px; font-size: 15px; color: #CFC7BB; {L.glass("night")}">Kind, for whom, screens, design system and data</div>')
    name = f'<span style="{L.H["name"]}">Denny Ryanto</span>'
    if v == "a":
        right = "".join(f'<span style="{"border-bottom: 2px solid #F4EEE4; padding-bottom: 4px" if (i == 0 and not home) else ""}">{x}</span>' for i, x in enumerate(items))
        nav = f'''<div style="position: absolute; left: 32px; right: 32px; top: 0; height: 76px; display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid rgba(255, 255, 255, 0.3); color: #F4EEE4">
<span>{name}{"" if home else '<span style="margin-left: 14px; font-size: 16px; color: #CFC7BB">Space station</span>'}</span>
<span style="display: flex; gap: 34px; font-size: 16px; font-weight: 500">{right}</span>
</div>'''
    elif v == "b":
        do = ('<span class="bar-do">Get in touch</span>' if home else
              f'<span class="bar-do bar-quiet" style="{L.glass("night", 22, L.R["m"])}">All work</span><span class="bar-do">Next project</span>')
        nav = f'''<div class="bar" style="pointer-events: none">
<span class="g-night bar-name" style="{L.glass("night", 22, L.R["m"])}; {L.H["name"]}">Denny Ryanto</span>
{links(items, -1 if home else 0)}
<div class="bar-right g-night">{do}</div>
</div>'''
    else:
        extra = "" if home else '<i style="width: 1px; margin: 6px 6px; background: rgba(255, 255, 255, 0.2)"></i><a>All work</a>'
        nav = f'''<div style="position: absolute; left: 32px; right: 32px; top: 0; height: 76px; display: flex; align-items: center; justify-content: space-between; color: #F4EEE4">
{name}<span style="font-size: 16px; font-weight: 500">{"Get in touch" if home else "Next project"}</span>
</div>
<div style="position: absolute; left: 0; right: 0; bottom: 24px; display: flex; justify-content: center">{links(items, -1 if home else 0, "bar-links", extra)}</div>'''
    shade = "" if home else '<div style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10, 10, 11, 0.62), rgba(10, 10, 11, 0.28) 26%, rgba(10, 10, 11, 0) 46%)"></div>'
    return f'''<div style="width: 720px; height: 450px; overflow: hidden; border-radius: {L.R["m"]}; border: 1px solid rgba(255, 255, 255, 0.14)">
<div style="position: relative; width: 1440px; height: 900px; transform: scale(0.5); transform-origin: 0 0; background: #1A1918; {L.SANS}; color: {L.INK}">
<img src="{pic}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 100%">
{shade}
{head}
{under}
{nav}
</div>
</div>'''


def board():
    def by(r): return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    refs = "\n".join(f'''<div>
<img src="{r['blob']}" alt="{e(r['title'])}, by {e(r['by'])}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: {L.R["m"]}">
<p style="margin: 16px 0 0; font-size: 24px; line-height: 1.4">{e(r['take'])}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>''' for r in REFS.values())
    bars = "\n".join(f'''<div style="display: flex; flex-direction: column; gap: 16px">
{window(v, "home")}
{window(v, "project")}
<div style="padding: 12px 4px 0">
<h3 style="{H3}">{e(t)}{'<span style="margin-left: 14px; padding: 4px 12px; font-size: 20px; font-weight: 600; border-radius: ' + L.R["s"] + '; background: #F1E9DD; color: #141312; vertical-align: 3px">Built into both pages</span>' if built else ""}</h3>
<p style="{P}; font-size: 24px; color: #D8D0C4">{e(b)}</p>
<p style="margin: 10px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">After {credit(keys)}</p>
</div>
</div>''' for v, t, b, keys, built in BARS)
    changes = "\n".join(f'''<div style="{CARD}">
<h3 style="{H3}">{e(t)}</h3>
<p style="{P}; font-size: 24px; color: #D8D0C4">{e(b)}</p>
</div>''' for t, b in CHANGES)
    S = "display: inline-flex; align-items: center; justify-content: center; box-sizing: border-box; font-size: 22px; font-weight: 600"
    def samples(btn, chip, card, cap):
        return f'''<div style="{CARD}; display: flex; flex-direction: column; gap: 22px">
<div style="display: flex; align-items: center; gap: 16px">
<span style="{S}; height: 60px; padding: 0 30px; border-radius: {btn}; background: #F1E9DD; color: #141312">Open Restaurant OS</span>
<span style="{S}; height: 60px; padding: 6px; gap: 2px; border-radius: {btn}; border: 1px solid rgba(255, 255, 255, 0.2); background: rgba(16, 15, 14, 0.6)"><span style="{S}; height: 100%; padding: 0 20px; border-radius: {chip}; background: #F1E9DD; color: #141312">Medic</span><span style="{S}; height: 100%; padding: 0 20px">Fire alarm</span></span>
</div>
<div style="height: 150px; border-radius: {card}; border: 1px solid rgba(255, 255, 255, 0.2); background: rgba(255, 255, 255, 0.06)"></div>
<p style="{P}; font-size: 24px; color: #D8D0C4">{cap}</p>
</div>'''
    return f'''<div class="mock g-night" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">The bar, the corners and one screen to a row</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Three things changed in this round. The bar has three versions to choose from. The corners are tighter. Inside a project page each screenshot now has a row of its own and moves with the scroll, and nothing there is a 3D render.</p>
<p style="margin: 20px 0 0; max-width: 1560px; font-size: 28px; line-height: 1.4; color: {L.MUTED}">On this canvas a page stands still. Open the first board of the project page and scroll it to see the movement.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">Three bars</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">Each one is shown on the landing and on a project page, at half size.</p>
<div style="display: grid; grid-template-columns: repeat(3, 720px); justify-content: space-between; margin-top: 36px">
{bars}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Corners</h2>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{samples("999px", "999px", "32px", "Before: buttons and bars were pills, and cards had corners of 24 to 32 px.")}
{samples(L.R["m"], L.R["s"], L.R["l"], "Now: 8 px for small parts, 12 px for buttons and bars, 16 px for cards and frames.")}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Inside a project page</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{changes}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The catalogue is searched by its text only, so a page that nobody described in words can be missed. Video references are shown as one frame.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


STYLE = L.STYLE.replace("</style>", "\n.mock a{color:#EDBA85}.mock a:hover{color:#FFD9AE}\n.mock .bar-links a{color:inherit}.mock .bar-links a.on{background:var(--solid);color:var(--solidInk)}\n</style>")

if __name__ == "__main__":
    key = "Walk.dc.html"; b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(key, 3200)}})
    open(os.path.join(L.HERE, "project", key), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>The bar, the corners and one screen to a row</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{L.LINKTAG}
{STYLE}
</helmet>
{b}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
    if len(sys.argv) > 1 and sys.argv[1] == "plain":
        open(os.path.join(L.HERE, "_plain", "Walk.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>The bar, the corners and one screen to a row</title>\n{L.LINKTAG}\n{STYLE}\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
    print(key, L.SIZES.get(key))
