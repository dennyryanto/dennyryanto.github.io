#!/usr/bin/env python3
"""Writes the board for the second look at motion and type: four ways for a whole picture to arrive, and four futuristic faces.
   The four arrivals play on a loop here, because a board does not scroll; on the pages the chosen one follows the scroll.
   usage: gen_iter.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
REFS = json.load(open(os.path.join(L.HERE, "iter_refs.json")))
FONTS = ("family=Hanken+Grotesk:wght@300..700&amp;family=Unbounded:wght@200..900&amp;family=Michroma&amp;family=Jura:wght@300..700"
         "&amp;family=Anybody:wdth,wght@50..150,100..900")
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
H2 = f"margin: 0 0 12px; {L.HEAD}; font-size: 46px; line-height: 1.1; letter-spacing: -0.02em"
H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {L.INK}"
NIGHT = ("background: rgba(16, 15, 14, 0.5); -webkit-backdrop-filter: blur(22px) saturate(1.3); backdrop-filter: blur(22px) saturate(1.3); "
         "border: 1px solid rgba(255, 255, 255, 0.16); box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.22), 0 24px 60px rgba(0, 0, 0, 0.4); border-radius: 4px; color: #F4EEE4")
FLUTE = ("flex: 1 1 0; -webkit-backdrop-filter: blur(9px) brightness(1.04); backdrop-filter: blur(9px) brightness(1.04); "
         "background: linear-gradient(90deg, rgba(255, 255, 255, 0.16), rgba(255, 255, 255, 0.02) 55%, rgba(0, 0, 0, 0.16))")
# class, name, picture, what happens, strong, weak
MOVES = [("m-clear", "A. The glass clears", "linkaja", "The whole picture starts soft and a little dim, as if behind frosted glass, and comes into focus as the room arrives.",
          "Calm, and it keeps the glass idea without putting anything in front of the work. It is on the two pages now.",
          "A visitor who stops halfway sees a soft picture until they scroll a little more."),
         ("m-flute", "B. Fluted glass, then clear", "kitchen", "The whole picture is seen through a sheet of fluted glass, and the sheet fades away.",
          "The closest to the curtain you saw, but over the whole picture and with no moving strip.",
          "The busiest of the four, and the heaviest for a phone to draw."),
         ("m-door", "C. The doorway opens", "komunal", "The picture starts as a tall slot, the shape of the doorway on the landing, and opens to the full width.",
          "It repeats the doorway, so every room is entered the same way the site is.",
          "No glass in it at all, and the dark sides are empty while it opens."),
         ("m-light", "D. The lights come up", "crew", "The room starts almost dark and the light rises.",
          "The simplest, and right for the night rooms.",
          "Weak on the day rooms, where there is no lamp to turn on.")]
# key, family css, name, headline size, name size, what, strong, weak
FACES = [("unbounded", "font-family: 'Unbounded', sans-serif; font-weight: 300; letter-spacing: -0.02em", "A. Unbounded", 56, 16,
          "Wide and soft, with round corners. It is on the two pages now.",
          "Reads as new without looking like a game. Nine weights, clear numbers, and it holds up small.",
          "Wide, so headlines must stay short or run to three lines."),
         ("michroma", "font-family: 'Michroma', sans-serif; font-weight: 400; letter-spacing: -0.02em", "B. Michroma", 48, 15,
          "Wide and squared, the family the space station screens belong to.",
          "The page and the screens would speak with one voice.",
          "One weight only, and its percent sign is drawn oddly, which matters for a page with numbers."),
         ("jura", "font-family: 'Jura', sans-serif; font-weight: 400; letter-spacing: -0.01em", "C. Jura", 70, 20,
          "Thin and technical, like lettering on an instrument.",
          "The quietest. The wall and the work stay in front.",
          "Light on a dark picture, so it needs size to be read. It can look faint on a phone in daylight."),
         ("anybody", "font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 300; letter-spacing: -0.01em", "D. Anybody, expanded", 58, 17,
          "Wide, with flat-sided letters and an unusual r.",
          "The most character of the four.",
          "The unusual letters draw the eye to the type and away from the work.")]
NAV = "".join(f'<span style="padding: 0 14px">{x}</span>' for x in ("Work", "Lab", "About", "Contact"))


def move(cls, name, pic, what, good, bad):
    flutes = ('<div class="sheet" aria-hidden="true" style="position: absolute; inset: 0; display: flex">' + "".join(f'<div style="{FLUTE}"></div>' for _ in range(26)) + "</div>") if cls == "m-flute" else ""
    return f'''<div>
<div class="{cls}" style="position: relative; aspect-ratio: 16 / 10; overflow: hidden; background: #060606">
<img class="shot" src="{L.PICS[pic]}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block">
{flutes}
</div>
<h3 style="margin: 24px 0 10px; {L.HEAD}; font-size: 34px; line-height: 1.15; letter-spacing: -0.015em">{name}</h3>
<p style="{P}; font-size: 24px">{e(what)}</p>
<p style="{P}; font-size: 24px; margin-top: 12px"><span style="font-weight: 600">Strong:</span> {e(good)}</p>
<p style="{P}; font-size: 24px; margin-top: 6px; color: {L.MUTED}"><span style="font-weight: 600">Weak:</span> {e(bad)}</p>
</div>'''


def face(key, css, name, size, small, what, good, bad):
    return f'''<div style="display: flex; gap: 56px; align-items: flex-start; margin-top: 56px">
<div style="position: relative; flex: none; width: 1320px; height: 825px; overflow: hidden; background: #1A1918; {L.SANS}">
<img src="{L.PICS["door"]}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 100%; display: block">
<div style="position: absolute; left: 22px; right: 22px; top: 22px; height: 48px; padding: 0 8px 0 20px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; font-size: 16px; font-weight: 500; {NIGHT}">
<span style="{css}; font-size: {small}px; {"font-weight: 500" if key in ("unbounded", "anybody") else "font-weight: 600" if key == "jura" else ""}">Denny Ryanto</span><span>{NAV}</span>
</div>
<p style="position: absolute; left: 96px; top: 300px; margin: 0; width: 760px; {css}; font-size: {size}px; line-height: 1.08; color: #F4EEE4">Design leadership, measured in outcomes.</p>
<div style="position: absolute; left: 96px; bottom: 60px; width: 430px; padding: 20px 22px; box-sizing: border-box; {NIGHT}">
<p style="margin: 0; font-size: 17px; line-height: 1.45">I lead product design and the transformations that make it stick.</p>
<p style="margin: 16px 0 0; display: inline-block; padding: 12px 20px; background: #F1E9DD; color: #141312; border-radius: 4px; font-size: 16px; font-weight: 600">Walk in</p>
</div>
<div style="position: absolute; right: 22px; bottom: 22px; width: 330px; padding: 18px 20px; box-sizing: border-box; {NIGHT}">
<p style="margin: 0; {css}; font-size: {round(size * .5)}px; line-height: 1.12">Komunal</p>
<p style="margin: 8px 0 0; {css}; font-size: {round(size * .34)}px; line-height: 1.3">43% to 55%, 2024 to 2025</p>
</div>
</div>
<div style="flex: 1; min-width: 0">
<h3 style="margin: 0 0 20px; {css}; font-size: {round(size * .8)}px; line-height: 1.1">{name}</h3>
<p style="{P}">{e(what)}</p>
<h3 style="{H3}; margin-top: 32px">Where it is strong</h3>
<p style="{P}; font-size: 24px">{e(good)}</p>
<h3 style="{H3}; margin-top: 24px">Where it is weak</h3>
<p style="{P}; font-size: 24px">{e(bad)}</p>
</div>
</div>'''


def board():
    def by(r): return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])
    refs = "\n".join(f'''<div>
<img src="{r['blob']}" alt="{e(r['title'])}, by {e(r['by'])}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 3px">
<p style="margin: 14px 0 0; font-size: 24px; line-height: 1.4">{e(r['take'])}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">{by(r)}</p>
</div>''' for r in REFS.values())
    return f'''<div style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">Motion and type, second look</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">The moving strip of fluted glass is gone. A room now arrives as a whole picture. The serif is gone too, and four futuristic faces are set on the same first screen to choose from.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">Four ways for a whole picture to arrive</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">On this board each one plays on a loop. On the pages the chosen one follows the scroll, and it does nothing when reduced motion is set.</p>
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 64px 48px; margin-top: 36px">
{chr(10).join(move(*m) for m in MOVES)}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="{H2}">Four futuristic faces</h2>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">Each is used for the headline, the name in the bar and the name on a label. Running text stays in Hanken Grotesk in all four.</p>
{chr(10).join(face(*f) for f in FACES)}
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h3 style="{H3}">References from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {L.MUTED}">The catalogue is searched by its text only, and it does not name typefaces, so the type references were chosen by eye from the pictures. Video references are shown as one frame.</p>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px">
{refs}
</div>
</div>
</div>'''


STYLE = """<style>
body{margin:0}
a{color:#EDBA85}a:hover{color:#FFD9AE}
@media (prefers-reduced-motion: no-preference){
.m-clear .shot{animation:m-clear 6s ease-in-out infinite}
.m-flute .sheet{animation:m-flute 6s ease-in-out infinite}
.m-door .shot{animation:m-door 6s cubic-bezier(.6,0,.2,1) infinite}
.m-light .shot{animation:m-light 6s ease-in-out infinite}
}
@media (prefers-reduced-motion: reduce){.m-flute .sheet{display:none !important}}
@keyframes m-clear{0%,12%{filter:blur(30px) brightness(.62) saturate(.8);transform:scale(1.09)}55%,100%{filter:blur(0) brightness(1) saturate(1);transform:scale(1)}}
@keyframes m-flute{0%,12%{opacity:1}55%,100%{opacity:0}}
@keyframes m-door{0%,12%{clip-path:inset(0 41% 0 41%)}55%,100%{clip-path:inset(0 0 0 0)}}
@keyframes m-light{0%,12%{filter:brightness(.1) saturate(.5)}55%,100%{filter:brightness(1) saturate(1)}}
</style>"""

if __name__ == "__main__":
    key = "Iteration.dc.html"; b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(key, 7600)}})
    open(os.path.join(L.HERE, "project", key), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Motion and type, second look</title>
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
        open(os.path.join(L.HERE, "_plain", "Iteration.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Motion and type, second look</title>\n{LINKTAG}\n{STYLE}\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
    print(key, L.SIZES.get(key, 7600))
