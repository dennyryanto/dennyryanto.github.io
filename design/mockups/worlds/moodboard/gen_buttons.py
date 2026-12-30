#!/usr/bin/env python3
"""Writes the board for the seventh review: the three kinds of button, what each arrow says, where the buttons changed on the two
   pages, what changed in the Badge part of the project page, and the references for the buttons.
   usage: gen_buttons.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
KEY, TITLE = "Buttons.dc.html", "Buttons with arrows, and one badge"
REFS = json.load(open(os.path.join(L.HERE, "btn_refs.json")))
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
SOFT = "#D8D0C4"
CARD = f"box-sizing: border-box; padding: 30px 32px 34px; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: {L.R['l']}"
BIG = "zoom: 1.6"     # the samples are the pages' own buttons, shown larger
KINDS = [("Main action", "Filled, with its arrow after the words. One to a screen, for the step the page most wants.",
          "Walk in, Open Restaurant OS, Next project in the bar",
          f'<div style="display: flex; flex-wrap: wrap; gap: 14px">{L.button("night", "Walk in", "#", True, "down")}{L.button("night", "Open Restaurant OS", "#")}</div>'),
         ("Inline action", "The words and an arrow, with no box. It sits in a line of text or beside the main action. A back arrow goes before the words.",
          "Get in touch beside Walk in, All work in the next project card",
          f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 6px 40px; padding: 0 12px">{L.button("night", "Get in touch", "#", False)}{L.button("night", "All work", "#", False, "back")}</div>'),
         ("Row", "The whole line is the button and the arrow sits at its far end, as in a list on a phone. It closes a card or makes a list.",
          "Enter this room under each room label, every line of More rooms",
          f'<div style="border: 1px solid rgba(255, 255, 255, 0.14); border-radius: 12px; overflow: clip">{L.cell("Enter this room", "#").replace("class=\"cell\"", "class=\"cell\" style=\"border-top: 0; padding: 0 14px 0 18px\"")}{L.cell("Restaurant OS", "#", "go", "Next project").replace("class=\"cell\"", "class=\"cell\" style=\"padding: 0 14px 0 18px\"")}</div>')]
ARROWS = [("go", "Further in", "A room, a project or the next page."),
          ("back", "Back", "To where you came from. This one goes before the words."),
          ("down", "Down", "Further down the page you are on."),
          ("out", "Out", "Away from this site, to LinkedIn or to an email. Drawn, and not used on the two pages yet.")]
BADGE = [("One badge", "The four badges on a table are gone. There is one, the captain's, lying flat on its cord and seen from straight above. The edge of the screen cuts one corner. It is not a render: the page draws its bevelled edge, the glass over its face with a soft glare, its shadows and the glow of its light."),
         ("The light works", "The light along the top edge is drawn by the page over the picture. Choose one of its six states beside the badge and the light changes: white, blue and moving, the middle part alone, red and flashing, amber."),
         ("The finger reader", "The reader in the key turns green while you talk, because that is when it reads your finger. A new row below shows what the badge allows when the finger is yours, not read, or someone else's."),
         ("Sharper pictures", "The four fire alarm screens and the three badge drawings are taken again from the lab's own pages at twice the size, so they hold up at the full width of the window.")]
OLD = "display: inline-flex; align-items: center; min-height: 48px; padding: 0 22px; font: 600 17px 'Hanken Grotesk', sans-serif; border-radius: 12px"


def plate(new):     # the glass plate of the first screen, with its two buttons
    row = (f'<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 4px 28px">{L.button("night", "Walk in", "#", True, "down")}{L.button("night", "Get in touch", "#", False)}</div>' if new else
           f'<div style="display: flex; gap: 12px"><span style="{OLD}; background: var(--solid); color: var(--solidInk)">Walk in</span><span style="{OLD}; {L.glass("night", 22, L.R["m"])}">Get in touch</span></div>')
    return f'''<div class="g-night" style="box-sizing: border-box; padding: 24px 26px 26px; display: flex; flex-direction: column; gap: 18px; {L.glass("night")}">
<p style="margin: 0; font-size: 19px; line-height: 1.45">I lead product design and the transformations that make it stick.</p>
{row}
</div>'''


def label(new):     # a room's label
    foot = L.cell("Enter this room", "#") if new else f'<span style="{OLD}; background: var(--solid); color: var(--solidInk); margin-bottom: 26px">Enter this room</span>'
    return f'''<div class="g-night card-foot" style="box-sizing: border-box; padding: 24px 26px 0; {L.glass("night")}">
<h2 style="margin: 0; {L.H["label"]}">LinkAja</h2>
<p style="margin: 12px 0 0; font-size: 19px; line-height: 1.45">The home screen, redesigned and co-led: three balance cards and 53 icons for 70M+ users.</p>
<p style="margin: 8px 0 20px; font-size: 16px; line-height: 1.4; color: var(--soft)">Product Design Lead, 2021 to 2023</p>
{foot}
</div>'''


def board():
    def by(r): return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    refs = "\n".join(f'''<div>
<img src="{r["blob"]}" alt="{e(r["title"])}" style="display: block; width: 100%; aspect-ratio: 8 / 5; object-fit: cover; border-radius: {L.R["s"]}; background: #1A1918">
<p style="margin: 16px 0 6px; font-size: 22px; line-height: 1.4">{e(r["take"])}</p>
<p style="margin: 0; font-size: 20px; line-height: 1.4; color: {L.MUTED}">{by(r)}{", an app screen" if r["kind"] == "app screen" else ""}</p>
</div>''' for r in REFS.values())
    kinds = "\n".join(f'''<div style="{CARD}; display: flex; flex-direction: column; gap: 20px">
<div class="g-night" style="display: flex; align-items: center; min-height: 230px"><div style="{BIG}; width: 100%">{demo}</div></div>
<h3 style="{H3}; margin: 0">{t}</h3>
<p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p>
<p style="{P}; font-size: 22px; color: {L.MUTED}">Used for: {e(u)}.</p>
</div>''' for t, b, u, demo in KINDS)
    arrows = "\n".join(f'''<div style="{CARD}; display: flex; gap: 24px; align-items: flex-start">
<span style="flex: none; display: flex; align-items: center; justify-content: center; width: 72px; height: 72px; border-radius: {L.R["m"]}; background: #F1E9DD; color: #141312"><span style="zoom: 2; display: flex">{L.icon(k)}</span></span>
<div><h3 style="{H3}; margin: 0 0 6px">{t}</h3><p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p></div>
</div>''' for k, t, b in ARROWS)
    def pair(f, cap0, cap1):
        return f'''<div style="{CARD}; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 32px; align-items: start; background: linear-gradient(180deg, #2A2825, #1B1A18)">
<div><div style="zoom: 1.25">{f(False)}</div><p style="{P}; font-size: 24px; color: {SOFT}; margin-top: 24px">{cap0}</p></div>
<div><div style="zoom: 1.25">{f(True)}</div><p style="{P}; font-size: 24px; color: {SOFT}; margin-top: 24px">{cap1}</p></div>
</div>'''
    badge = "\n".join(f'''<div style="{CARD}">
<h3 style="{H3}">{t}</h3>
<p style="{P}; font-size: 24px; color: {SOFT}">{e(b)}</p>
</div>''' for t, b in BADGE)
    return f'''<div class="mock g-night" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">{TITLE}</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Two things changed in this round. Buttons now carry an arrow that says where they lead, in the way lists and links do on a phone. The Badge part of the project page shows one badge, with its light and its finger reader at work.</p>
<p style="margin: 20px 0 0; max-width: 1560px; font-size: 28px; line-height: 1.4; color: {L.MUTED}">Both are built into the landing and the project page on this canvas. To try the light, open the last board of the project page and choose a state.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">Three kinds of button</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">These are the pages' own buttons, shown larger.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{kinds}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">What the arrow says</h2>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{arrows}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">Before and now</h2>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{pair(plate, "Before: two boxes of the same weight.", "Now: one filled action that points down the page, and an inline action beside it.")}
{pair(label, "Before: a filled box inside the label.", "Now: the label ends in a row, and the whole row opens the room.")}
</div>
</div>
<div style="margin-top: 96px">
<h2 style="{H2}">The badge</h2>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px; margin-top: 36px">
{badge}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The catalogue is searched by its text only, so a button that nobody described in words can be missed. Video references are shown as one frame. An app screen belongs to the company that makes the app.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


STYLE = L.STYLE.replace("</style>", "\n.mock p a{color:#EDBA85}.mock p a:hover{color:#FFD9AE}\n</style>")

if __name__ == "__main__":
    b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(KEY, 3200)}})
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
        open(os.path.join(L.HERE, "_plain", "Buttons.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{L.LINKTAG}\n{STYLE}\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
