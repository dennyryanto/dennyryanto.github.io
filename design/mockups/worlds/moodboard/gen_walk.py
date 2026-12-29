#!/usr/bin/env python3
"""Writes the board beside the project page: what changed when it went from a gallery to a walkthrough, and the references for it.
   usage: gen_walk.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
REFS = json.load(open(os.path.join(L.HERE, "walk_refs.json")))
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
CARD = "box-sizing: border-box; padding: 32px 34px 36px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 32px"
CHANGES = [("The room once, at the top", "The rendered room fills the top of the page from edge to edge, as on the landing. It is not used again inside the page."),
           ("A list of parts stays in view", "A glass pill at the foot of the window names the parts of the project and marks the one you are in."),
           ("Facts and reason first", "The facts sit on glass on the first picture. Each part then opens with its name and why it exists."),
           ("Screenshots as they are", "Inside the page each screen is shown flat and whole at the width of the page, with closer views under it, large enough to read."),
           ("One picture from edge to edge", "The fire alarm takes the whole width of the window, as it takes the whole wall. Its three later moments follow in a row."),
           ("Round glass", "The bar, the buttons and the list of parts are pills. Cards and pictures have large round corners. The square corners are gone.")]
PARTS = ["The room from edge to edge, with the headline and the facts on glass", "One paragraph", "One part for each screen: reason, screenshot, closer views",
         "The rules behind every screen", "Sources and what is not tested", "Next project"]


def board():
    def by(r): return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    refs = "\n".join(f'''<div>
<img src="{r['blob']}" alt="{e(r['title'])}, by {e(r['by'])}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 20px">
<p style="margin: 16px 0 0; font-size: 24px; line-height: 1.4">{e(r['take'])}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>''' for r in REFS.values())
    changes = "\n".join(f'''<div style="{CARD}">
<h3 style="{H3}">{e(t)}</h3>
<p style="{P}; font-size: 24px; color: #D8D0C4">{e(b)}</p>
</div>''' for t, b in CHANGES)
    parts = "\n".join(f'<li style="padding: 14px 26px; font-size: 24px; line-height: 1.3; border: 1px solid rgba(255, 255, 255, 0.16); border-radius: 999px; background: rgba(255, 255, 255, 0.045)">{e(x)}</li>' for x in PARTS)
    return f'''<div style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">A project page that walks you through</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">The first project page read like a gallery: a room for every screen. Now the room appears once, at the top, as on a shop's product page. Below it the screenshots themselves explain the project, part by part. The glass is round.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">What changed on the page</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{changes}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">The order of a project page</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The same order would hold for every project. A shipped product would add its results after the facts.</p>
<ol style="margin: 36px 0 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 14px">
{parts}
</ol>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The catalogue is searched by its text only, so a page that nobody described in words can be missed. Video references are shown as one frame.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


STYLE = "<style>\nbody{margin:0}\na{color:#EDBA85}a:hover{color:#FFD9AE}\n</style>"

if __name__ == "__main__":
    key = "Walk.dc.html"; b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(key, 3200)}})
    open(os.path.join(L.HERE, "project", key), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>A project page that walks you through</title>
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
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
''')
    if len(sys.argv) > 1 and sys.argv[1] == "plain":
        open(os.path.join(L.HERE, "_plain", "Walk.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>A project page that walks you through</title>\n{L.LINKTAG}\n{STYLE}\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
    print(key, L.SIZES.get(key, 3200))
