#!/usr/bin/env python3
"""Writes the board for the line of role and years on a band of the landing: ten designs from ui-catalogue that set a name,
   a sentence and a small fact, and five ways to set ours, drawn on the LinkAja band at its real sizes (a 1440 window and a phone).
   The stills are other people's work and live only on the canvas; sub_refs.json holds the credits.
   usage: gen_sub.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
KEY, TITLE = "Sub.dc.html", "The role line: references and five ways"
REFS = json.load(open(os.path.join(L.HERE, "sub_refs.json")))
SOFT = "#D8D0C4"
H2 = f"margin: 0 0 14px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 8px; font-size: 28px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
IMG = f"display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; border-radius: {L.R['m']}; background: #1A1918; border: 1px solid rgba(255, 255, 255, 0.08)"
PICK = ('<span style="display: inline-block; margin-left: 16px; padding: 3px 12px 4px; border-radius: 8px; background: #F1E9DD; color: #141312; '
        'font-size: 20px; font-weight: 600; vertical-align: 3px">{}</span>')

GROUPS = [
 ("name", "The fact sits with the name",
  "Three designs put the small fact on the name's line or straight under it, before any sentence. The face stays the same. It is smaller and grey."),
 ("table", "The facts get a table of their own",
  "Four designs take the facts out of the text and into rows or columns, each with a label."),
 ("voice", "The fact gets a look of its own",
  "Three designs give the fact a box, a mono face or a column, so it reads as a different kind of thing."),
]
SAY = [
 ("Place does most of the work",
  "None of the ten sets the fact as a plain line under a sentence, which is where ours sits. They put it on the name's line, straight under the name, or in a column or table of its own."),
 ("In one face, it is smaller and grey",
  "Minsang Choi, Refraction and Georgi keep the fact in the face of the text. It is clearly smaller or greyer than what it sits next to, and it never follows a sentence."),
 ("A second look is a mono or a box",
  "Where the fact changes face, it turns mono. You ruled mono labels out, so I drew none. The narrow cut of Mona Sans is the nearest thing our family has, and a box is the other way."),
]

# ---- the five ways, on the band -------------------------------------------------------------------------------------
DAY = L.gvars("day")
NAME = L.H["label"]
ROOMS = {r[1]: r for r in L.ROOMS}
SMALL = "font-size: {}px; line-height: 1.4; color: var(--soft)"
CHIP = ("display: inline-flex; align-items: center; height: 26px; padding: 0 11px; border-radius: 13px; font-size: 13px; font-weight: 500; "
        "color: var(--on); background: var(--tint); border: 1px solid var(--edge); box-shadow: inset 0 1px 0 var(--lip), 0 1px 3px var(--shade); "
        "-webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px)")
ROWS = "display: grid; grid-template-columns: 64px 1fr; padding: 7px 0; border-top: 1px solid rgba(20, 19, 18, 0.22); font-size: 14px; line-height: 1.4"


def parts(who):
    role, _, years = who.rpartition(", ")
    return role, years


def words(way, room, phone):
    """The words of one band in one way. The name's line is S high, as on the page, so the next band covers what is under it."""
    _, pic, _, _, _, what, who, _ = ROOMS[room]
    name = ROOMS[room][0]
    S = 60 if phone else 72
    fs = 16 if phone else 19.4
    role, years = parts(who)
    h2 = f'<h2 style="{NAME}; margin: 0; white-space: nowrap">{name}</h2>'
    line = lambda inner, extra="": f'<div style="height: {S}px; display: flex; align-items: center; white-space: nowrap; {extra}">{inner}</div>'
    whatp = lambda mt: f'<p style="margin: {mt}px 0 0; font-size: {fs}px; line-height: 1.45">{e(what)}</p>'
    if way == "A":
        return line(h2) + whatp(2) + f'<p style="margin: {8 if phone else 10}px 0 0; {SMALL.format(13 if phone else 14)}; {L.FACT}">{e(who)}</p>'
    if way == "B":
        if phone:
            return line(h2) + f'<p style="margin: 0; {SMALL.format(14)}">{e(who)}</p>' + whatp(10)
        return line(h2 + f'<span style="margin-left: 22px; padding-top: 7px; {SMALL.format(15)}">{e(who)}</span>') + whatp(2)
    if way == "C":
        return line(h2) + f'<p style="margin: 0; {SMALL.format(14 if phone else 15)}; {L.FACT}">{e(who)}</p>' + whatp(10 if phone else 12)
    if way == "D":
        chips = f'<span style="{CHIP}">{e(role)}</span><span style="margin-left: 10px; {SMALL.format(14)}">{e(years)}</span>'
        if phone:
            return line(h2) + f'<div style="display: flex; align-items: center; margin-top: 2px">{chips}</div>' + whatp(12)
        return line(h2 + f'<span style="display: inline-flex; align-items: center; margin-left: 20px; padding-top: 4px">{chips}</span>') + whatp(2)
    if way == "E":
        rows = "".join(f'<div style="{ROWS}"><span style="color: var(--soft)">{k}</span><span style="font-weight: 500">{e(v)}</span></div>' for k, v in (("Role", role), ("Years", years)))
        return line(h2) + whatp(2) + f'<div style="margin-top: 16px; width: {300 if phone else 340}px; border-bottom: 1px solid rgba(20, 19, 18, 0.22)">{rows}</div>'


def veil(room, phone):
    v = L.VEIL.get(room, 0)
    if phone:
        return "linear-gradient(180deg, rgba(238,234,228,.62) 0, rgba(238,234,228,.5) 28%, rgba(238,234,228,0) 46%)"
    tw = L.BAND[room].replace("cqw", "")
    return f"linear-gradient(90deg, rgba(238,234,228,{v}) 0, rgba(238,234,228,{v}) {float(tw) + 6}%, rgba(238,234,228,0) {float(tw) + 26}%)"


def one(way, room, phone, top):
    W, B = (390, 499) if phone else (1440, 480)
    S = 60 if phone else 72
    pic = L.PICS[room] if phone else L.PICS["band-" + room]
    pos = f"{ROOMS[room][4]} 100%" if phone else "50% 50%"
    text = f"left: 24px; right: 64px" if phone else f"left: 96px; width: {float(L.BAND[room][:-3]) * 14.4:.0f}px"
    rb = f'<span class="rb" style="position: absolute; right: {12 if phone else 24}px; top: {(S - 44) // 2}px">{L.icon("go")}</span>'
    return f'''<div style="position: absolute; left: 0; top: {top}px; width: {W}px; height: {B}px; overflow: clip; background: #1A1918; color: var(--on); box-shadow: 0 -1px 0 rgba(255,255,255,.14), 0 -14px 36px rgba(0,0,0,.3)">
<img src="{pic}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {pos}; display: block">
<span style="position: absolute; inset: 0; background: {veil(room, phone)}"></span>
<div style="position: absolute; top: 0; {text}">{words(way, room, phone)}</div>
{rb}
</div>'''


def frame(way, phone):
    """The LinkAja band with the top line of the Komunal band over its foot, as in the cascade."""
    W, show = (390, 400) if phone else (1180, 400)
    S = 60 if phone else 72
    return (f'<div class="g-day" style="{DAY}; position: relative; flex: none; width: {W}px; height: {show + S}px; overflow: clip; border-radius: {L.R["m"]}; '
            f'border: 1px solid rgba(255, 255, 255, 0.1); {L.SANS}">{one(way, "linkaja", phone, 0)}{one(way, "komunal", phone, show)}</div>')


WAYS = [
 ("A", "Under the sentence, in the narrow cut", "",
  "What is on the landing now. The cut is new but the place is not: the line still follows the sentence, so it still reads as its last words.",
  "From the references: nothing. None of the ten puts the fact here."),
 ("B", "On the name's line", "My pick",
  "The role and years sit beside the name, small and grey, in the face of the text. The sentence stands alone under them. When the next band slides over, the line that stays in view says whose room it is and what I was there. On a phone there is no room beside the name, so the line goes straight under it.",
  "From the references: Minsang Choi, and Refraction on a phone."),
 ("C", "Under the name, in the narrow cut", "",
  "The role is the name's second line, and the sentence follows after a gap. It reads in the same order on both sizes. The next band covers it, so the stacked bands show the name alone.",
  "From the references: Refraction."),
 ("D", "The role in a chip of glass", "",
  "The role sits in a small plate of the same glass as the buttons, with the years beside it. It cannot be read as text. It can be read as a button, and it adds a third thing of glass to a band that has one.",
  "From the references: Nick Stepuk and Widya Bayu W."),
 ("E", "Two rows with labels", "",
  "Role and years become rows with a label each. It is the clearest and the heaviest, and it puts a table on a picture. On a phone the rows run into the screen in the picture. It suits the top of a project page, where the facts already are a list.",
  "From the references: Georgi, Widya Bayu W and Tony."),
]


def way(k, title, tag, body, src):
    return f'''<div style="margin-top: 56px">
<div style="display: flex; gap: 32px; align-items: flex-start">
{frame(k, False)}
{frame(k, True)}
<div style="min-width: 0; padding-left: 16px">
<h3 style="{H3}; font-size: 32px">{k}. {title}{PICK.format(tag) if tag else ""}</h3>
<p style="margin: 0; font-size: 24px; line-height: 1.45; color: {SOFT}">{e(body)}</p>
<p style="margin: 14px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">{e(src)}</p>
</div>
</div>
</div>'''


# ---- the references -------------------------------------------------------------------------------------------------
def by(r):
    who = f'<a href="{e(r["url"])}" style="color: inherit">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    return who + (", part of one frame of a video" if r.get("still") else ", part of a still")


def card(r):
    return f'''<div>
<img src="{r["blob"]}" alt="{e(r["title"])}" style="{IMG}">
<h3 style="{H3}; margin-top: 20px">{e(r["short"])}</h3>
<p style="margin: 0; font-size: 24px; line-height: 1.45; color: {SOFT}">{e(r["take"])}</p>
<p style="margin: 10px 0 0; font-size: 20px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>'''


def group(g, title, intro):
    rs = [r for r in REFS.values() if r["group"] == g]
    cards = "\n".join(card(r) for r in rs)
    return f'''<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">{title}</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">{e(intro)}</p>
<div style="display: grid; grid-template-columns: repeat({len(rs)}, minmax(0, 1fr)); gap: 64px 40px; margin-top: 44px">
{cards}
</div>
</div>'''


def board():
    say = "\n".join(f'<div><h3 style="{H3}">{t}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>' for t, b in SAY)
    return f'''<div class="mock" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">The role line</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Five ways to set the role and years on a band, each drawn on the LinkAja band at its real size. Under them, the ten designs from the catalogue they come from.</p>
<p style="{P}; max-width: 1560px; margin-top: 20px; color: {L.MUTED}">Each way shows a 1440 window cut at its right side, and a phone. The strip at the foot is the next band, Komunal, sliding over.</p>

<div style="margin-top: 72px; padding-top: 8px; border-top: 1px solid {L.RULE}">
{chr(10).join(way(*w) for w in WAYS)}
</div>

<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">What the references say</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin-top: 32px">
{say}
</div>
</div>
{chr(10).join(group(*g) for g in GROUPS)}

<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">What I could not find</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">A name, a sentence and a role set on a photograph. The ten are lists, cards and headers on plain grounds, so none shows how small grey text holds on a wall. The catalogue is searched by its words, and few entries describe their small text. I looked at 24 designs and kept these ten. Seven are part of one frame of a video. The work belongs to the people credited.</p>
</div>
</div>'''


STYLE = ("<style>\n.mock a{text-decoration:underline;text-decoration-color:rgba(255,255,255,.3);text-underline-offset:4px}\n"
         f".mock .rb{{box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%;color:var(--on);"
         f"background:{L.SHEEN},var(--tint);-webkit-backdrop-filter:blur(22px) saturate(1.3);backdrop-filter:blur(22px) saturate(1.3);border:1px solid var(--edge);"
         "box-shadow:inset 0 1px 0 var(--lip),0 2px 8px var(--shade)}\n.mock .rb .ic-go{margin-left:1px}\n</style>")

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
        open(os.path.join(L.HERE, "_plain", "Sub.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{L.LINKTAG}\n{STYLE}\n<style>body{{margin:0}}</style>\n</head>\n<body>\n{plain}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
