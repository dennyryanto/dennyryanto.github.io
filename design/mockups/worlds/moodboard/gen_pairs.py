#!/usr/bin/env python3
"""Writes the board of typeface pairings: six pairs of a heading face and a text face, each set on the same pieces of the real
   landing (the bar, the door, the paragraph, one band, three rows and the foot), at three quarters of their size.
   The pieces come from gen_landing.py; only the faces, weights and sizes change, through variables on each sample.
   usage: gen_pairs.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
KEY, TITLE = "Pairs.dc.html", "Typeface pairings"
FONTS = ("family=Hanken+Grotesk:wght@300..700&amp;family=Unbounded:wght@200..900&amp;family=Plus+Jakarta+Sans:wght@200..800"
         "&amp;family=Mona+Sans:wdth,wght@75..125,200..900&amp;family=Funnel+Display:wght@300..800&amp;family=Funnel+Sans:wght@300..800"
         "&amp;family=Geist:wght@100..900&amp;family=Archivo:wdth,wght@62..125,100..900")
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 10px; font-size: 26px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
PICK = ('<span style="display: inline-block; margin-left: 16px; padding: 3px 12px 4px; border-radius: 8px; background: #F1E9DD; color: #141312; '
        'font: 600 20px \'Hanken Grotesk\', sans-serif; letter-spacing: 0; vertical-align: middle">{}</span>')

# key; heading face (family, width, weights for headline, project name, wordmark); text face (family, width);
# sizes at 1440: headline, its spacing, project name, row name, foot; then the words
PAIRS = [
 dict(k="a", name="A. Unbounded with Hanken Grotesk", tag="On the pages now",
      head=("'Unbounded'", "100%", 300, 400, 500), text=("'Hanken Grotesk'", "100%"), h1=59, ls="-0.02em", h2=28, row=24, foot=48,
      what="A wide, soft heading face with round corners, and a plain grotesque for reading.",
      good="The headline is unlike most portfolios, and the text face stays out of its way. Both hold up small.",
      bad="The two faces share little, so the page reads as a display face laid over a neutral one. Unbounded is wide: a headline longer than five words runs to three lines."),
 dict(k="b", name="B. Unbounded with Plus Jakarta Sans", tag="",
      head=("'Unbounded'", "100%", 300, 400, 500), text=("'Plus Jakarta Sans'", "100%"), h1=59, ls="-0.02em", h2=28, row=24, foot=48,
      what="The same heading face, with a rounder and more open text face.",
      good="The round letters of the text pick up the curves of Unbounded, so the pair feels like one hand. It reads a little larger at the same size.",
      bad="It is friendlier, which suits a consumer product more than a gallery. Lines of text run wider, so the small grey lines take more room on a phone."),
 dict(k="c", name="C. Mona Sans, wide and regular", tag="My pick",
      head=("'Mona Sans'", "125%", 400, 500, 600), text=("'Mona Sans'", "100%"), h1=62, ls="-0.025em", h2=30, row=25, foot=50,
      what="One family in two widths: the wide cut for headings and names, the regular cut for everything else.",
      good="Wide like the heading face on the live site today, but lighter and cleaner, so it reads as new without the soft corners. Headings and text plainly belong together, and the numbers are clear.",
      bad="Less of a signature than Unbounded. Someone who liked the soft, rounded headline will miss it."),
 dict(k="d", name="D. Funnel Display with Funnel Sans", tag="",
      head=("'Funnel Display'", "100%", 400, 500, 600), text=("'Funnel Sans'", "100%"), h1=70, ls="-0.03em", h2=32, row=26, foot=56,
      what="A pair drawn together. The heading face is of normal width, with small cuts where the strokes join.",
      good="Not wide, so a headline can be longer and set larger. The detail in the letters gives it character at big sizes and disappears in text.",
      bad="The least futuristic of the six. The cuts are small, so in a project name it reads as an ordinary grotesque. Its ampersand is unusual, and the paragraph has P&L in it."),
 dict(k="e", name="E. Geist, one family", tag="",
      head=("'Geist'", "100%", 400, 500, 600), text=("'Geist'", "100%"), h1=74, ls="-0.045em", h2=32, row=26, foot=58,
      what="One technical face for everything, with tight spacing in the headline. Size and weight do the work.",
      good="The quietest: the wall and the screens are all you notice. It is the face many software products use now, so the site reads as a product.",
      bad="It is the face many software products use now, so the site also reads like many others. Nothing in the type would be remembered."),
 dict(k="f", name="F. Archivo, wide and heavy", tag="On the live site",
      head=("'Archivo'", "125%", 800, 800, 800), text=("'Switzer'", "100%"), h1=56, ls="-0.02em", h2=27, row=23, foot=46, lh="1.04",
      what="The pair the live site uses today, set in the room: Archivo wide and heavy for headings, Switzer for the text.",
      good="The loudest. A visitor who knows the current site would recognise it, and it holds its own against a full picture.",
      bad="Heavy type on a dark wall competes with the door and the screens, which is what the last rounds moved away from."),
]


def swap(s):     # the faces of the landing pieces become variables that each sample sets
    s = s.replace("font-family: 'Unbounded', sans-serif; font-weight: 300; font-weight: 400", "font-family: var(--fh); font-stretch: var(--sh); font-weight: var(--wl)")
    s = s.replace("font-family: 'Unbounded', sans-serif; font-weight: 300; font-weight: 500", "font-family: var(--fh); font-stretch: var(--sh); font-weight: var(--wn)")
    s = s.replace("font-family: 'Unbounded', sans-serif; font-weight: 300", "font-family: var(--fh); font-stretch: var(--sh); font-weight: var(--wh)")
    assert "Unbounded" not in s and "Hanken" not in s
    return s.replace('class="pic arrive band-wide"', 'class="pic band-wide"')     # a still board: the picture has arrived


def pieces():     # the same pieces for every pair, as the landing draws them
    PAD = "box-sizing: border-box; padding-left: 96px; padding-right: 96px"
    komunal = next(r for r in L.ROOMS if r[0] == "Komunal")
    rest = "\n".join(f'''<div class="rest-row" style="position: relative; display: flex; align-items: baseline; gap: 6px 32px; padding: 22px 44px 22px 0; border-top: 1px solid {L.RULE}">
<span class="row-name" style="flex: 1 1 260px; {L.H["row"]}">{n}</span>
<span style="flex: 2 1 320px; font-size: 20px; line-height: 1.4">{e(what)}</span>
<span style="flex: 1 1 240px; font-size: 18px; line-height: 1.4; color: {L.MUTED}">{e(who)}</span>
{L.icon("go")}
</div>''' for n, what, who in L.REST[:3])
    return swap(f'''{L.bar()}
{L.hero()}
<div style="{PAD}; padding-top: 80px; padding-bottom: 80px">
<p style="margin: 0; max-width: 1040px; font-weight: 300; font-size: 42px; line-height: 1.25; letter-spacing: -0.01em">Across fintech, enterprise and consumer platforms I have turned design strategy into P&amp;L results and rebuilt how teams design, plan and ship: lower cost to serve, higher conversion, and platforms used by tens of millions.</p>
</div>
<div class="cascade">
{L.band(0, 1, *komunal)}
</div>
<div style="{PAD}; padding-top: 72px">
<h2 class="rows-h" style="margin: 0 0 28px; {L.H["h2"]}">More rooms</h2>
{rest}
</div>
<div style="{PAD}; padding-top: 88px; padding-bottom: 72px; display: flex; align-items: flex-end; justify-content: space-between; gap: 32px">
<p class="foot-big" style="margin: 0; max-width: 860px; {L.H["big"]}">Product and AI design consultant, Jakarta.</p>
<div class="g-night">{L.word("Get in touch", "#contact")}</div>
</div>''')


PIECES = pieces()


def pair(p):
    fh, sh, wh, wl, wn = p["head"]; ft, st = p["text"]
    v = f"--fh: {fh}, sans-serif; --sh: {sh}; --wh: {wh}; --wl: {wl}; --wn: {wn}; --ft: {ft}, sans-serif; --st: {st}"
    tag = PICK.format(p["tag"]) if p["tag"] else ""
    one = fh == ft
    faces = (f'<span style="font-family: {fh}, sans-serif; font-stretch: {sh}; font-weight: {wh}; font-size: 40px; letter-spacing: {p["ls"]}">Aa Gg Rr 43% to 55%</span>'
             f'<span style="font-family: {ft}, sans-serif; font-stretch: {st}; font-size: 26px; color: #D8D0C4">Aa Gg Rr 0123456789, for reading</span>')
    return f'''<div>
<h3 style="margin: 0 0 18px; {L.HEAD}; font-size: 32px; line-height: 1.2; letter-spacing: -0.015em; white-space: nowrap">{p["name"]}{tag}</h3>
<div style="display: flex; align-items: baseline; justify-content: space-between; gap: 32px; margin: 0 0 22px; white-space: nowrap; overflow: hidden">{faces}</div>
<div style="border-radius: {L.R["l"]}; overflow: clip; border: 1px solid rgba(255, 255, 255, 0.1)">
<div class="pair pr-{p["k"]}" style="width: 1440px; zoom: 0.75; {v}; background: {L.PAGE}; color: {L.INK}; font-family: var(--ft); font-stretch: var(--st); container-type: inline-size; --H: 640px; --P: 900px">
{PIECES}
</div>
</div>
<p style="{P}; margin-top: 26px">{e(p["what"])}</p>
<h4 style="{H3}; margin-top: 22px">Where it is strong</h4>
<p style="{P}; font-size: 24px; color: #D8D0C4">{e(p["good"])}</p>
<h4 style="{H3}; margin-top: 18px">Where it is weak</h4>
<p style="{P}; font-size: 24px; color: #D8D0C4">{e(p["bad"])}</p>
</div>'''


def board():
    return f'''<div class="mock" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">Typeface pairings</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Six pairs of a heading face and a text face. Each is set on the same pieces of the landing: the bar, the door, the paragraph, one project, three rows and the foot.</p>
<p style="{P}; max-width: 1560px; margin-top: 20px; color: {L.MUTED}">The pieces are the real ones at three quarters of their size. Only the faces, their weights and the heading sizes change, because a wide face must be set smaller than a narrow one to fill the same line. All nine faces are free to use on the site.</p>
<div style="display: grid; grid-template-columns: repeat(2, 1080px); justify-content: space-between; gap: 104px 48px; margin-top: 88px">
{chr(10).join(pair(p) for p in PAIRS)}
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">What to look at</h2>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px; margin-top: 28px">
<div><h3 style="{H3}">The headline against the door</h3><p style="{P}; font-size: 24px; color: #D8D0C4">The door is the one large picture. A heavy or very wide headline fights it; a light one lets the light do the work.</p></div>
<div><h3 style="{H3}">Names beside sentences</h3><p style="{P}; font-size: 24px; color: #D8D0C4">On a project and in the rows, a name in the heading face stands right beside a sentence in the text face. This is where a pair either agrees or does not.</p></div>
<div><h3 style="{H3}">Numbers</h3><p style="{P}; font-size: 24px; color: #D8D0C4">The site is full of them: 43% to 55%, 70M+, 2021 to 2023. Look at the percent sign, the plus and the figures in each text face.</p></div>
</div>
</div>
</div>'''


def scoped():
    out = [".pair .bar-at{position:relative !important}",
           ".pair .cascade{margin-top:0}.pair .band{position:relative !important;top:auto !important;margin:0 !important}",
           ".pair .wb,.pair .rb::after,.pair .bar-links a{font-family:var(--ft);font-stretch:var(--st)}",
           ".pair h1,.pair .band h2,.pair .row-name,.pair .foot-big,.pair .rows-h,.pair .bar-name{font-stretch:var(--sh)}"]
    for p in PAIRS:
        k = f".pr-{p['k']}"; lh = p.get("lh", "1.08")
        out.append(f"{k} .door h1{{font-size:{p['h1']}px !important;letter-spacing:{p['ls']} !important;line-height:{lh} !important}}"
                   f"{k} .band h2{{font-size:{p['h2']}px !important}}{k} .row-name{{font-size:{p['row']}px !important}}"
                   f"{k} .foot-big{{font-size:{p['foot']}px !important;letter-spacing:{p['ls']} !important}}"
                   f"{k} .rows-h{{font-size:{round(p['foot'] * .7)}px !important}}")
    return "\n".join(out)


SWITZER = "/_blob/6138ec1d5d5ed8a37d1c8fcaacbdc1c1"     # the variable file of the live site (assets/fonts), added to the canvas
FACE = f"@font-face{{font-family:'Switzer';font-style:normal;font-weight:100 900;font-display:swap;src:url({SWITZER}) format('woff2')}}"
STYLE = L.STYLE.replace("</style>", FACE + "\n" + scoped() + "\n</style>")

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
{LINKTAG}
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
        open(os.path.join(L.HERE, "_plain", "Pairs.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{LINKTAG}\n{STYLE.replace('url(/_blob/', 'url(blob/')}\n</head>\n<body>\n{plain}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
