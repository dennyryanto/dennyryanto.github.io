#!/usr/bin/env python3
"""Writes the board of references for the typeface pairings: sixteen designs from ui-catalogue, grouped by what each says
   about pairing a heading face with a text face, with the pair it backs and a credit under each.
   The stills are other people's work and live only on the canvas; type_refs.json holds the credits.
   usage: gen_typerefs.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
KEY, TITLE = "TypeRefs.dc.html", "Typeface pairings: references"
REFS = json.load(open(os.path.join(L.HERE, "type_refs.json")))
SOFT = "#D8D0C4"
H2 = f"margin: 0 0 14px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 8px; font-size: 28px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
IMG = f"display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: cover; border-radius: {L.R['m']}; background: #1A1918; border: 1px solid rgba(255, 255, 255, 0.08)"

GROUPS = [
 ("one", "One family does both jobs",
  "Six designs that take headings and text from one family and rank them by weight and size. This is the idea behind pairs C and E."),
 ("wide", "A wide face for the name, a plain one for the rest",
  "Six designs with a wide face. In every one it sets a name or a headline and nothing else. What changes between them is the weight."),
 ("voice", "A second voice",
  "Three ways to add a second voice to a plain sans: a mono, a serif and handwriting. None of the six pairs does this."),
]
SAY = [
 ("One family is the common answer",
  "Four boards here name their faces. Three use one family, and one adds a mono."),
 ("Wide is for the name only",
  "In all six wide examples the wide face sets one name or one headline. The menu, the labels and the sentences are in a face of normal width."),
 ("Weight decides whether the type fights the picture",
  "Infinite Machine and Jesko Jets both put a wide headline on a full picture. The heavy one takes over the picture. The medium one leaves it alone, which is what the door needs."),
]
PAIRS = [
 ("A and B, Unbounded", "The structure is backed: a wide face for the name and a plain one for the rest. The face is not. Dive is the nearest and it is bolder. I found no design with a light, soft, wide face, so Unbounded stands on your taste, not on a reference."),
 ("C, Mona Sans in two widths", "Backed twice: one family for both jobs, and a wide headline that is not heavy over a full picture."),
 ("D, Funnel", "No reference. Nothing here pairs a display cut and a text cut of normal width."),
 ("E, Geist", "Backed by the first group. It is the safe answer, and the designer's own site shows how quiet it gets."),
 ("F, Archivo with Switzer", "Backed by Infinite Machine for the heading and by Optimal Intellect for the text face. The references also show its cost: heavy and wide takes over the picture."),
]


def by(r):
    who = f'<a href="{e(r["url"])}" style="color: inherit">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    return who + (", one frame of a video" if r.get("still") else "")


def card(r):
    backs = f'<p style="margin: 10px 0 0; font-size: 22px; line-height: 1.4; color: {SOFT}">Backs: {e(r["backs"])}.</p>' if r["backs"] else ""
    return f'''<div>
<img src="{r["blob"]}" alt="{e(r["title"])}" style="{IMG}">
<h3 style="{H3}; margin-top: 20px">{e(r["short"])}</h3>
<p style="margin: 0; font-size: 24px; line-height: 1.45; color: {SOFT}">{e(r["take"])}</p>
{backs}
<p style="margin: 10px 0 0; font-size: 20px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>'''


def group(g, title, intro):
    cards = "\n".join(card(r) for r in REFS.values() if r["group"] == g)
    return f'''<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">{title}</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">{e(intro)}</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 64px 40px; margin-top: 44px">
{cards}
</div>
</div>'''


def board():
    lead = next(r for r in REFS.values() if r["group"] == "lead")
    say = "\n".join(f'<div><h3 style="{H3}">{t}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>' for t, b in SAY)
    prs = "\n".join(f'<div style="display: grid; grid-template-columns: 520px minmax(0, 1fr); gap: 40px; padding: 22px 0; border-top: 1px solid {L.RULE}">'
                    f'<h3 style="{H3}; margin: 0">{t}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>' for t, b in PAIRS)
    return f'''<div class="mock" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">Typeface pairings: references</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Sixteen designs from the catalogue, sorted by what each one says about pairing a heading face with a text face.</p>
<p style="{P}; max-width: 1560px; margin-top: 20px; color: {L.MUTED}">Under each is the pair on the other board that it backs. The work belongs to the people credited. The catalogue is searched by its words, and few entries name their faces, so this is what the words could find.</p>

<div style="display: grid; grid-template-columns: 1180px minmax(0, 1fr); gap: 64px; align-items: center; margin-top: 88px">
<img src="{lead["blob"]}" alt="{e(lead["title"])}" style="{IMG}">
<div>
<h2 style="{H2}">The one reference about pairing itself</h2>
<h3 style="{H3}; margin-top: 26px">{e(lead["short"])}</h3>
<p style="{P}; color: {SOFT}">{e(lead["take"])}</p>
<p style="margin: 14px 0 0; font-size: 20px; line-height: 1.4; color: {L.MUTED}">{by(lead)}</p>
</div>
</div>
{chr(10).join(group(*g) for g in GROUPS)}

<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">What the references say</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 40px; margin-top: 32px">
{say}
</div>
</div>

<div style="margin-top: 104px">
<h2 style="{H2}">What this means for the six pairs</h2>
<div style="margin-top: 28px; border-bottom: 1px solid {L.RULE}">
{prs}
</div>
</div>

<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">What I could not find</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">A portfolio that pairs a wide heading face with a text face on dark pictures of rooms. The closest are a vehicle site and a jet site. The site references are one frame of a video each, so I saw each headline at one size and saw no long text. I looked at 37 designs and kept these sixteen.</p>
</div>
</div>'''


STYLE = "<style>\n.mock a{text-decoration:underline;text-decoration-color:rgba(255,255,255,.3);text-underline-offset:4px}\n</style>"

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
        open(os.path.join(L.HERE, "_plain", "TypeRefs.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{L.LINKTAG}\n{STYLE}\n<style>body{{margin:0}}</style>\n</head>\n<body>\n{plain}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
