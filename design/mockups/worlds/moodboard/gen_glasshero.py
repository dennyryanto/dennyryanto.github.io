#!/usr/bin/env python3
"""Writes the board of the door hero with a wide, bold headline made of glass: the wall shows through the letters.
   The glass is live on the page, not in the render: a second copy of the picture lies exactly over the first, changed by
   a CSS filter and cut to the shape of the letters with an SVG clip path; an edge of light and a soft shadow are drawn
   from the same letters. (A backdrop-filter layer cut the same way lost its cut inside a rounded, scaled frame in Chromium:
   it filled the whole box of the text. The copy does not.)
   The bar comes from gen_landing.py through the face variables of gen_pairs.py.
   usage: gen_glasshero.py [plain]"""
import os, sys, json, html
import gen_landing as L
import gen_pairs as PR

e = html.escape
KEY, TITLE = "GlassHero.dc.html", "Hero: wide type in glass"
FONTS = ("family=Hanken+Grotesk:wght@300..700&amp;family=Unbounded:wght@200..900"
         "&amp;family=Mona+Sans:wdth,wght@75..125,200..900&amp;family=Archivo:wdth,wght@62..125,100..900")
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
SOFT = "#D8D0C4"
H2 = f"margin: 0 0 14px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 8px; font-size: 28px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
SAY = "I lead product design and the transformations that make it stick."
TWO = ["Design leadership,", "measured in outcomes."]
THREE = ["Design leadership,", "measured in", "outcomes."]
FOUR = ["Design", "leadership,", "measured in", "outcomes."]

# the glass: what the layer does to the picture behind the letters, its own tint, and how strong the edge of light is
GLASS = {
 "smoke": ("blur(14px) invert(.84) hue-rotate(180deg) saturate(1.2) contrast(1.05)", "rgba(244, 238, 228, .04)", .8),
 "clear": ("blur(16px) brightness(1.75) saturate(1.25)", "rgba(244, 238, 228, .14)", 1),
 "frost": ("blur(26px) brightness(1.3) saturate(1.1)", "rgba(244, 238, 228, .52)", .7),
}
# the face of the headline (family, width, weight, letter spacing) and the faces of the bar (as the pairs board sets them)
MONA = dict(fam="'Mona Sans'", st="125%", w=700, ls="-0.03em",
            bar="--fh: 'Mona Sans', sans-serif; --sh: 125%; --wh: 400; --wl: 500; --wn: 600; --ft: 'Mona Sans', sans-serif; --st: 100%")
ARCH = dict(fam="'Archivo'", st="125%", w=800, ls="-0.025em",
            bar="--fh: 'Archivo', sans-serif; --sh: 125%; --wh: 800; --wl: 800; --wn: 800; --ft: 'Switzer', sans-serif; --st: 100%")
UNB = dict(fam="'Unbounded'", st="100%", w=700, ls="-0.035em",
           bar="--fh: 'Unbounded', sans-serif; --sh: 100%; --wh: 300; --wl: 400; --wn: 500; --ft: 'Hanken Grotesk', sans-serif; --st: 100%")
BAR = PR.swap(L.bar())
N = [0]


def hero(face, glass, lines, fs, y0, W=1440, Hh=810, x=96, px="80%", say_w=None, bar=True):
    """One door with the headline in glass. fs: the size of the headline; y0: the baseline of its first line."""
    N[0] += 1; i = N[0]
    bf, tint, edge = GLASS[glass]
    lh = round(fs * 1.03, 1)
    st = f"font-family: {face['fam']}; font-stretch: {face['st']}; font-weight: {face['w']}; font-size: {fs}px; letter-spacing: {face['ls']}"
    tx = "".join(f'<text x="{x}" y="{y0 + k * lh:.1f}" style="{st}">{e(l)}</text>' for k, l in enumerate(lines))
    yb = y0 + (len(lines) - 1) * lh + (44 if W > 600 else 30)
    SVG = "position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none"
    return f'''<div class="gh" style="position: relative; width: {W}px; height: {Hh}px; overflow: clip; background: #1A1918; color: {L.INK}; container-type: inline-size; --H: {Hh}px; --P: {max(Hh, 900)}px; {face["bar"]}; font-family: var(--ft); font-stretch: var(--st)">
<img src="{L.PICS["door"]}" alt="An empty cast concrete wall at night. Warm light falls through a tall doorway on the right and across the floor" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {px} 50%; display: block">
<svg class="gh-under" aria-hidden="true" style="{SVG}"><defs>
<clipPath id="ghc{i}" clipPathUnits="userSpaceOnUse">{tx}</clipPath>
<linearGradient id="ghe{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{.95 * edge:.2f}"/><stop offset=".45" stop-color="#fff" stop-opacity="{.18 * edge:.2f}"/><stop offset="1" stop-color="#fff" stop-opacity="{.5 * edge:.2f}"/></linearGradient>
<linearGradient id="ghs{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".1"/></linearGradient>
<filter id="ghb{i}" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="{9 if W > 600 else 5}"/></filter></defs>
<g filter="url(#ghb{i})" opacity=".5" transform="translate(0,{9 if W > 600 else 5})" fill="#000">{tx}</g></svg>
<img class="gh-glass" src="{L.PICS["door"]}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {px} 50%; display: block; -webkit-filter: {bf}; filter: {bf}; -webkit-clip-path: url(#ghc{i}); clip-path: url(#ghc{i})">
<svg class="gh-over" aria-hidden="true" style="{SVG}"><g fill="{tint}">{tx}</g><g fill="url(#ghs{i})" stroke="url(#ghe{i})" stroke-width="1.2">{tx}</g></svg>
<h1 class="vh">Design leadership, measured in outcomes.</h1>
<div class="g-night" style="position: absolute; left: {x}px; top: {yb:.0f}px; width: {say_w or 620}px">
<p style="margin: 0 0 {26 if W > 600 else 20}px; font-size: {20 if W > 600 else 17}px; line-height: 1.45; color: #DDD5C9">{SAY}</p>
{L.sign("down", "Walk in", "#work", "tip-side")}
</div>
{BAR if bar else ""}
</div>'''


def fit(inner, W, Hh, s, r="l"):     # a hero at a part of its size
    return (f'<div style="width: {W * s:.0f}px; height: {Hh * s:.0f}px; overflow: clip; border-radius: {L.R[r]}; border: 1px solid rgba(255, 255, 255, 0.1)">'
            f'<div style="width: {W}px; height: {Hh}px; transform: scale({s}); transform-origin: 0 0">{inner}</div></div>')


def cell(title, tag, inner, body, s=.5):
    return f'''<div>
{fit(inner, 1440, 810, s, "m")}
<h3 style="{H3}; margin-top: 22px">{title}{PR.PICK.format(tag) if tag else ""}</h3>
<p style="margin: 0; font-size: 24px; line-height: 1.45; color: {SOFT}">{e(body)}</p>
</div>'''


def board():
    big = hero(MONA, "smoke", TWO, 96, 340)
    row = lambda cells: f'<div style="display: grid; grid-template-columns: repeat(3, 720px); justify-content: space-between; gap: 24px; margin-top: 40px">{chr(10).join(cells)}</div>'
    glass = row([
        cell("Smoked in the light", "My pick", hero(MONA, "smoke", TWO, 96, 340),
             "The glass turns what is behind it the other way round: pale letters on the dark wall, dark letters in the doorway. So the headline can cross the light and still be read."),
        cell("Clear", "", hero(MONA, "clear", THREE, 78, 300),
             "The glass only blurs and brightens the wall. The most like real glass, and the hardest to read. It has to stay on the wall, because in the doorway it disappears, so it is smaller and takes three lines."),
        cell("Frosted", "", hero(MONA, "frost", THREE, 78, 300),
             "Half glass, half paint. The easiest to read, and the least see-through: from a step back it is a pale headline with a soft edge."),
    ])
    faces = row([
        cell("Mona Sans, wide and bold", "My pick", hero(MONA, "smoke", TWO, 96, 340),
             "The bold weight of the family in pair C, so the headline, the names and the text can all come from one family. The closest of the three to the Jesko Jets headline."),
        cell("Archivo, wide and heavy", "", hero(ARCH, "smoke", TWO, 84, 336),
             "The heading face of the live site. Wider and heavier, so it is set smaller to fit the same two lines. The glass shows best here because the strokes are the thickest."),
        cell("Unbounded, bold", "", hero(UNB, "smoke", TWO, 84, 336),
             "The face on the pages now, in its bold weight. Round and soft. It keeps what you have, but bold Unbounded reads more playful than the light weight did."),
    ])
    phone = hero(MONA, "smoke", FOUR, 46, 250, W=390, Hh=720, x=24, px="63%", say_w=212, bar=False)
    return f'''<div class="mock" style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">Hero: wide type in glass</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">The door, with the headline set wide and bold and made of glass. The headline stays in one block. The wall shows through the letters, and where they cross the doorway they catch its light.</p>
<p style="{P}; max-width: 1560px; margin-top: 20px; color: {L.MUTED}">The glass is live on the page, not part of the picture. The first frame is my pick at full size. Under it are three kinds of glass, then three faces, then a phone.</p>

<div style="margin-top: 80px; display: flex; justify-content: center">
{fit(big, 1440, 810, 1.5)}
</div>

<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">Three kinds of glass</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">The same face in each. What changes is what the glass does to the picture behind the letters.</p>
{glass}
</div>

<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">Three wide, bold faces</h2>
<p style="{P}; max-width: 1560px; color: {SOFT}">The same glass in each. The bar above each headline is set in the faces that would go with it.</p>
{faces}
</div>

<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}; display: grid; grid-template-columns: 468px minmax(0, 1fr); gap: 96px; align-items: start">
{fit(phone, 390, 720, 1.2)}
<div>
<h2 style="{H2}">On a phone</h2>
<p style="{P}; color: {SOFT}; max-width: 1100px">The same picture cut tall, with the headline in four lines over the wall and the doorway. On the landing as it is now, a phone shows the words under the picture. Glass letters only work on the picture, so this changes that.</p>
<h2 style="{H2}; margin-top: 72px">How it is made</h2>
<p style="{P}; color: {SOFT}; max-width: 1100px">A second copy of the picture lies exactly over the first. It is blurred and changed, and cut to the shape of the letters, so the change shows only inside them. A thin edge of light and a soft shadow are drawn from the same letters. The headline is still real text for a screen reader and for search.</p>
<h2 style="{H2}; margin-top: 72px">Checked and not checked</h2>
<p id="checked" style="{P}; color: {SOFT}; max-width: 1100px">{CHECKED}</p>
</div>
</div>
</div>'''


CHECKED = "Not measured yet."
SCOPED = ("<style>\n.gh .wb,.gh .rb::after,.gh .bar-links a{font-family:var(--ft);font-stretch:var(--st)}\n.gh .bar-name{font-stretch:var(--sh)}\n"
          ".gh .bar-at{position:absolute !important;left:0;right:0;top:0}\n.gh text{font-kerning:normal}\n</style>")
STYLE = L.STYLE + "\n<style>\n" + PR.FACE + "\n</style>\n" + SCOPED

if __name__ == "__main__":
    f = os.path.join(L.HERE, "glass_checked.txt")
    if os.path.exists(f): CHECKED = open(f).read().strip()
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
        pl = lambda s: s.replace(chr(34) + "/_blob/", chr(34) + "blob/").replace("url(/_blob/", "url(blob/")
        open(os.path.join(L.HERE, "_plain", "GlassHero.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{TITLE}</title>\n{LINKTAG}\n{pl(STYLE)}\n<style>body{{margin:0}}</style>\n</head>\n<body>\n{pl(b)}\n</body>\n</html>\n')
    print(KEY, L.SIZES.get(KEY))
