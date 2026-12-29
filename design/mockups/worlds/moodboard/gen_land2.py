#!/usr/bin/env python3
"""Writes the research board for the eighth review: the door as the one large picture with no plate under it, three ways to
   lay the projects under it as shorter pieces, and three sets of buttons that carry a sign in place of words.
   Nothing here is built into the landing yet; the board is for choosing.
   usage: gen_land2.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
KEY, TITLE = "Second.dc.html", "The landing, second look: research"
REFS = json.load(open(os.path.join(L.HERE, "land2_refs.json")))
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
SOFT = "#D8D0C4"
CARD = f"box-sizing: border-box; padding: 30px 32px 34px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: {L.R['l']}"
PICK = '<span style="display: inline-block; margin-left: 14px; padding: 3px 12px 4px; border-radius: 8px; background: #F1E9DD; color: #141312; font: 600 20px \'Hanken Grotesk\', sans-serif; letter-spacing: 0; vertical-align: middle">My pick</span>'
ROOMS = [(r[0], r[1], r[5], r[6]) for r in L.ROOMS]     # name, picture, what, who
CROP = {"linkaja": "50% 78%", "komunal": "50% 74%", "kitchen": "50% 62%", "crew": "50% 82%", "door": "50% 100%"}
HEARD = [("One large picture", "The door is the only picture that fills the window. The small plate in its left corner goes: the sentence stands on the wall under the headline, with one round button that leads down."),
         ("Shorter projects", "A project on the landing is no longer a second full window. It is a shorter piece, set in from the edges, and the projects follow one another closely, so the door stays the largest thing on the page."),
         ("Quieter buttons", "Today three boxes with words stand on the first screen, and Get in touch is there twice. Buttons that only move you get a sign and no words. One button keeps its words.")]


def pic(k, style):
    return f'<img src="{L.PICS[k]}" alt="" style="display: block; width: 100%; object-fit: cover; object-position: {CROP[k]}; {style}">'


def rb(ic, label, shape="50%", solid=False, word=""):     # a button with a sign and no words; word: the name it grows when pointed at
    w = f'<span style="padding: 0 4px 0 16px; font: 600 16px \'Hanken Grotesk\', sans-serif; white-space: nowrap">{word}</span>' if word else ""
    return (f'<span class="rb{" rb-solid" if solid else ""}" title="{label}" style="border-radius: {shape if not word or shape != "50%" else "22px"}; '
            f'{"width: auto; padding-right: 11px" if word else ""}">{w}{L.icon(ic)}</span>')


def words(label, shape="12px", arrow=False):     # the one button that keeps its words
    return (f'<span style="box-sizing: border-box; display: inline-flex; align-items: center; gap: 6px; height: 44px; padding: 0 {"12px" if arrow else "18px"} 0 18px; border-radius: {shape}; '
            f'background: var(--solid); color: var(--solidInk); font: 600 16px \'Hanken Grotesk\', sans-serif; white-space: nowrap">{label}{L.icon("go") if arrow else ""}</span>')


def minibar(right, plate="12px", inner="8px", h=44, links=("Work", "Lab", "About", "Contact")):     # the bar, standing still
    g = f'{L.glass("night", 22, plate)}; box-sizing: border-box; display: flex; align-items: center; height: {h}px'
    a = "".join(f'<span style="display: flex; align-items: center; height: {h - 10}px; padding: 0 14px; border-radius: {inner}; font-size: 16px; font-weight: 500; white-space: nowrap; '
                f'{"background: var(--solid); color: var(--solidInk)" if i == 0 and len(links) > 4 else ""}">{x}</span>' for i, x in enumerate(links))
    return f'''<div style="display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 12px">
<span style="{g}; justify-self: start; padding: 0 18px; {L.H["name"]}; white-space: nowrap">Denny Ryanto</span>
<span style="{g}; gap: 2px; padding: 0 4px">{a}</span>
<span style="justify-self: end; display: flex; align-items: center; gap: 8px">{right}</span>
</div>'''


def door():     # the first screen, with no plate
    return f'''<div class="g-night" style="position: relative; width: 1440px; height: 900px; overflow: clip; border-radius: {L.R["l"]}; background: #1A1918">
{pic("door", "position: absolute; inset: 0; height: 100%")}
<div style="position: absolute; left: 24px; right: 24px; top: 20px">{minibar(words("Get in touch"))}</div>
<div style="position: absolute; left: 96px; top: 388px">
<p style="margin: 0; {L.H["hero"]}; font-size: 62px; color: #F4EEE4; white-space: nowrap">Design leadership,<br>measured in outcomes.</p>
<p style="margin: 28px 0 0; max-width: 520px; font-size: 21px; line-height: 1.45; color: #E4DCD0">I lead product design and the transformations that make it stick.</p>
<div style="margin-top: 32px">{rb("down", "Walk in")}</div>
</div>
</div>'''


def strip(name, what, who, sign=True, top=True, open_=False):     # the line that names a project: what stays in view when the next one covers it
    return f'''<div style="display: flex; align-items: center; gap: 32px; min-height: 84px; padding: 0 20px 0 28px">
<span style="flex: 0 0 300px; {L.H["row"]}">{name}</span>
<span style="flex: 1 1 0; font-size: 19px; line-height: 1.35">{e(what)}</span>
<span style="flex: 0 0 300px; font-size: 16px; line-height: 1.35; color: {L.MUTED}">{e(who)}</span>
{rb("go", "Open " + name) if sign else L.icon("down" if not open_ else "go")}
</div>'''


SHEET = f"box-sizing: border-box; background: #1B1A18; border: 1px solid rgba(255, 255, 255, 0.12); border-radius: {L.R['l']}; overflow: clip; box-shadow: 0 -18px 40px rgba(0, 0, 0, 0.45)"


def opt_a():     # the cascade: caught half way down the page, two projects folded to their names, one open, one arriving
    (n0, _, w0, r0), (n1, _, w1, r1), (n2, p2, w2, r2), (n3, p3, w3, r3) = ROOMS
    return f'''<div class="g-night" style="padding: 96px 48px 0">
<div style="{SHEET}">{strip(n0, w0, r0)}</div>
<div style="{SHEET}; margin-top: -16px; position: relative">{strip(n1, w1, r1)}</div>
<div style="{SHEET}; margin-top: -16px; position: relative">{strip(n2, w2, r2)}{pic(p2, "aspect-ratio: 21 / 9")}</div>
<div style="{SHEET}; margin-top: -170px; position: relative">{strip(n3, w3, r3)}{pic(p3, "aspect-ratio: 21 / 9")}</div>
</div>'''


def opt_b():     # one list for every project; the line in the middle of the window is open
    rows = []
    for i, (n, p, w, r) in enumerate(ROOMS + [(x[0], None, x[1], x[2]) for x in L.REST[:4]]):
        rows.append(f'<div style="border-top: 1px solid {L.RULE}">{strip(n, w, r, False, open_=p is None)}'
                    + (f'<div style="padding: 0 0 28px">{pic(p, f"aspect-ratio: 21 / 9; border-radius: " + L.R["l"])}</div>' if i == 1 else "") + "</div>")
    return f'<div class="g-night" style="padding: 96px 48px 0">{"".join(rows)}</div>'


def opt_c():     # two columns, the right one starting lower, so the projects step down the page
    def tile(n, p, w, r):
        return f'''<div>{pic(p, "aspect-ratio: 5 / 4; border-radius: " + L.R["l"])}
<div style="display: flex; align-items: flex-start; gap: 20px; margin-top: 20px">
<div style="flex: 1"><p style="margin: 0; {L.H["row"]}">{n}</p><p style="margin: 8px 0 0; font-size: 19px; line-height: 1.35">{e(w)}</p><p style="margin: 6px 0 0; font-size: 16px; color: {L.MUTED}">{e(r)}</p></div>
{rb("go", "Open " + n)}
</div></div>'''
    t = [tile(*r) for r in ROOMS]
    return f'''<div class="g-night" style="padding: 96px 48px 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0 48px">
<div style="display: flex; flex-direction: column; gap: 72px">{t[0]}{t[2]}</div>
<div style="display: flex; flex-direction: column; gap: 72px; padding-top: 200px">{t[1]}{t[3]}</div>
</div>'''


OPTS = [("A. The cascade", True, opt_a, "Each project is a sheet with its name on the top line and a short, wide picture under it. As you scroll, the next sheet slides up over the picture of the one before and leaves its name showing, so the names pile up under the bar. Caught here half way down: two folded, one open, one arriving.",
         "The most movement for the least space, and it needs no script. On a short window the sheets stop sticking and simply follow one another."),
        ("B. One list", False, opt_b, "All ten projects are one list of lines. The line in the middle of the window opens and shows its picture; the others stay closed. More rooms is no longer a separate part.",
         "The calmest. One picture at a time, but the rendered rooms get the least room, and six lines have no picture to open."),
        ("C. Steps", False, opt_c, "Two columns, with the right one starting lower, so the four rooms step down the page. Each picture has its name and one line under it, and no plate.",
         "The simplest to build and nothing moves. The pictures are smaller, and the page is the longest of the three on a phone, where it becomes one column.")]
GROUND = f"background: #1A1918 url({L.PICS['door']}) 18% 34% / 260% auto"
NOWBAR = (f'<span style="box-sizing: border-box; display: flex; align-items: center; gap: 6px; height: 48px; padding: 0 18px 0 10px; font: 600 16px \'Hanken Grotesk\', sans-serif; {L.glass("night", 22, "12px")}">{L.icon("back")}All work</span>'
          f'<span style="box-sizing: border-box; display: flex; align-items: center; gap: 6px; height: 48px; padding: 0 12px 0 18px; border-radius: 12px; font: 600 16px \'Hanken Grotesk\', sans-serif; background: var(--solid); color: var(--solidInk)">Next project{L.icon("go")}</span>')
PARTS = ("Crew wall", "Medic", "Fire alarm", "Spacewalk", "Badge")


def sample(shape, plate="12px", inner="8px"):     # one set of buttons, on the bar of a project page and on the door
    grown = rb("go", "Next project", shape, word="Restaurant OS")
    return f'''<div class="g-night" style="{GROUND}; border-radius: {L.R["l"]}; padding: 28px 30px 34px; overflow: clip"><div style="zoom: 1.5">
{minibar(rb("back", "All work", shape) + rb("go", "Next project", shape) + words("Get in touch", plate), plate, inner, 44, PARTS)}
<div style="display: flex; align-items: center; gap: 14px; margin-top: 30px">
{rb("down", "Walk in", shape)}<span style="font-size: 15px; color: #CFC7BB; margin-right: 36px">on the door</span>
{grown}<span style="font-size: 15px; color: #CFC7BB">pointed at, the next project says its name</span>
</div>
</div></div>'''


def now():
    plate = f'''<div style="box-sizing: border-box; display: inline-flex; flex-direction: column; gap: 14px; padding: 18px 20px; {L.glass("night")}">
<div style="display: flex; align-items: center; gap: 4px 28px">{L.button("night", "Walk in", "#", True, "down")}{L.button("night", "Get in touch", "#", False)}</div></div>'''
    return f'''<div class="g-night" style="{GROUND}; border-radius: {L.R["l"]}; padding: 28px 30px 34px; overflow: clip"><div style="zoom: 1.5">
{minibar(NOWBAR, "12px", "8px", 48, PARTS)}
<div style="display: flex; align-items: center; gap: 24px; margin-top: 26px">{plate}{words("Get in touch", "12px", True)}<span style="font-size: 15px; color: #CFC7BB">the door has these three, and each room a line that says Enter this room</span></div>
</div></div>'''


SETS = [("Now", False, now, "Five boxes with words on two screens, and Get in touch stands twice on the door. The pieces of the bar are not one height."),
        ("1. Round signs beside rounded words", True, lambda: sample("50%"), "Yes, a round button can stand beside the rounded ones, on one condition: round has one job. Here it means a sign with no words, which moves you: down, back, next, open. The one button with words keeps the 12 px corner and asks for one thing. Everything is 44 px high. The round shape also repeats the round holes the wall already has."),
        ("2. One corner for everything", False, lambda: sample("12px"), "The same signs in squares with the 12 px corner. One family and nothing to explain, but the sign buttons read as more boxes in a row of boxes, which is close to the trouble we have now."),
        ("3. Everything round", False, lambda: sample("50%", "23px", "18px"), "Pills and circles throughout. It hangs together, but it takes back the tighter corners from the sixth review.")]
SWAPS = [("Walk in, on the door", "down", "A round arrow that points down. Its name stays for screen readers and shows when you point at it."),
         ("Get in touch, beside Walk in", None, "Gone. It is already in the bar."),
         ("Enter this room, on each room", "go", "The whole sheet opens the room, and a round arrow at the end of its name says so."),
         ("All work, in the bar of a project", "back", "A round arrow that points back."),
         ("Next project, in the bar of a project", "go", "A round arrow that points on. Pointed at, it says the name of the next project."),
         ("Open Restaurant OS, at the foot of a project", "go", "The whole card opens it, with a round arrow."),
         ("Get in touch, in the bar and the footer", "words", "Stays in words, filled, with no arrow. It is the one thing the site asks for.")]


def board():
    def by(r): return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    def refs(g):
        return "\n".join(f'''<div>
<img src="{r["blob"]}" alt="{e(r["title"])}" style="display: block; width: 100%; aspect-ratio: 8 / 5; object-fit: cover; border-radius: {L.R["s"]}; background: #1A1918">
<p style="margin: 16px 0 6px; font-size: 22px; line-height: 1.4">{e(r["take"])}</p>
<p style="margin: 0; font-size: 20px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>''' for r in REFS.values() if r["group"] == g)
    heard = "\n".join(f'<div style="{CARD}"><h3 style="{H3}">{t}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>' for t, b in HEARD)
    opts = "\n".join(f'''<div>
<div style="height: 760px; overflow: clip; border-radius: {L.R["l"]}; border: 1px solid rgba(255, 255, 255, 0.1); background: {L.PAGE}"><div style="width: 1440px; zoom: 0.5">{f()}</div></div>
<h3 style="{H3}; margin: 28px 0 10px">{t}{PICK if pick else ""}</h3>
<p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p>
<p style="{P}; font-size: 22px; color: {L.MUTED}; margin-top: 12px">{e(n)}</p>
</div>''' for t, pick, f, b, n in OPTS)
    sets = "\n".join(f'''<div style="display: grid; grid-template-columns: 560px minmax(0, 1fr); gap: 40px; align-items: center">
<div><h3 style="{H3}">{t}{PICK if pick else ""}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>
{f()}
</div>''' for t, pick, f, b in SETS)
    def then(k): return "" if k is None else (f'<span class="g-night" style="display: flex">{words("Get in touch")}</span>' if k == "words" else f'<span class="g-night" style="display: flex">{rb(k, "")}</span>')
    swaps = "\n".join(f'''<div style="display: grid; grid-template-columns: 620px 150px minmax(0, 1fr); gap: 32px; align-items: center; min-height: 76px; padding: 8px 0; border-top: 1px solid {L.RULE}">
<span style="font-size: 25px; font-weight: 600">{e(a)}</span>{then(k) or "<span></span>"}<span style="font-size: 24px; color: {SOFT}">{e(b)}</span>
</div>''' for a, k, b in SWAPS)
    return f'''<div class="mock g-night" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">The landing, second look</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Research and sketches for three notes: keep the door as the one large picture, make the projects under it shorter, and make the buttons quieter. The landing beside this board is now built from it, with three changes you asked for: the cascade runs the full width with its words on the picture, the buttons with words are as round as the sign buttons, and Get in touch carries a letter.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 72px">
{heard}
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">The door, without its plate</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The first screen at 1440 by 900, shown at three quarters of its size.</p>
<div style="display: grid; grid-template-columns: 1080px minmax(0, 1fr); gap: 56px; align-items: start; margin-top: 36px">
<div style="zoom: 0.75">{door()}</div>
<div style="display: flex; flex-direction: column; gap: 24px">
<div style="{CARD}"><h3 style="{H3}">Words on the wall</h3><p style="{P}; font-size: 24px; color: {SOFT}">The sentence that was on the plate stands under the headline, on the concrete, in the same column. The wall is dark and even there, so it reads without glass behind it.</p></div>
<div style="{CARD}"><h3 style="{H3}">One sign</h3><p style="{P}; font-size: 24px; color: {SOFT}">Walk in becomes a round arrow that points down. Get in touch is said once, in the bar.</p></div>
<div style="{CARD}"><h3 style="{H3}">One height in the bar</h3><p style="{P}; font-size: 24px; color: {SOFT}">The name, the links and the button are all 44 px high. Today they are 48, 46 and 48.</p></div>
</div>
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Three ways to lay the projects under it</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">Each is drawn at half size with the real pictures, from the first project down. In all three a picture is about a third as tall as the door, and set in from the edges, so it reads as a piece of the page and not as a second first screen.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{opts}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Buttons: a sign or words, not both</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">Each set is shown on the bar of a project page and on the door, at one and a half times its size, over the wall.</p>
<div style="display: flex; flex-direction: column; gap: 32px; margin-top: 36px">
{sets}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Words that become signs</h2>
<div style="margin-top: 28px; max-width: 2000px">
{swaps}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h3 style="{H3}">References from the ui-catalogue: the page</h3>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The catalogue is searched by its text only, so a page that nobody described in words can be missed. Video references are shown as one frame.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs("page")}
</div>
<h3 style="{H3}; margin-top: 72px">References from the ui-catalogue: the buttons</h3>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs("button")}
</div>
</div>
</div>'''


STYLE = L.STYLE.replace("</style>", """
.mock p a{color:#EDBA85}.mock p a:hover{color:#FFD9AE}
.rb{box-sizing:border-box;flex:none;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;color:var(--on);background:var(--tint);border:1px solid var(--edge);box-shadow:inset 0 1px 0 var(--lip);-webkit-backdrop-filter:blur(22px) saturate(1.3);backdrop-filter:blur(22px) saturate(1.3)}
.rb-solid{background:var(--solid);color:var(--solidInk);border-color:var(--solid)}
</style>""")

if __name__ == "__main__":
    b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(KEY, 6000)}})
    open(os.path.join(L.HERE, "project", KEY), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{TITLE}</title>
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
        plain = b.replace(chr(34) + "/_blob/", chr(34) + "blob/").replace("url(/_blob/", "url(blob/")
        open(os.path.join(L.HERE, "_plain", "Second.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{L.LINKTAG}\n{STYLE}\n</head>\n<body>\n{plain}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
