#!/usr/bin/env python3
"""Writes the board of places: where each remaining project will stand. The places are empty; the work comes later.
   usage: gen_places.py [plain]"""
import os, sys, json, html
import gen_landing as L

e = html.escape
WIDE = "font-family: 'Anybody', sans-serif; font-stretch: 135%"
PLACES = [("bench", "Dash", "A long bench cast out of the floor", "Table app, captain app and back office"),
          ("pier", "Lumio", "A pier standing free of the wall", "Signage CMS"),
          ("steps", "Chrona", "A flight of steps along the wall", "One scene"),
          ("table", "Decision desk", "A concrete table", "One scene"),
          ("recesses", "Lab hardware", "A row of small recesses", "E-ink panel and shoe label, Garmin concept"),
          ("doorstep", "Appsindo", "The threshold of the doorway", "One scene")]
HAVE = [("linkaja", "LinkAja", "The ledge"), ("komunal", "Komunal", "The corner"), ("kitchen", "Restaurant OS", "The niche"), ("crew", "Space station", "The long wall")]


def board():
    cells = "\n".join(f'''<div>
<img src="{L.PICS[k]}" alt="{e(place)}, empty" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<h3 style="margin: 20px 0 6px; {L.HEAD}; font-size: 34px; line-height: 1.1; letter-spacing: -0.015em">{n}</h3>
<p style="margin: 0; font-size: 24px; line-height: 1.4">{e(place)}.</p>
<p style="margin: 2px 0 0; font-size: 22px; line-height: 1.4; color: {L.MUTED}">{e(scenes)}</p>
</div>''' for k, n, place, scenes in PLACES)
    have = "\n".join(f'''<div>
<img src="{L.PICS[k]}" alt="{e(n)}: {e(place.lower())}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block">
<p style="margin: 14px 0 0; font-size: 24px; line-height: 1.4"><span style="font-weight: 600">{n}</span>. {e(place)}.</p>
</div>''' for k, n, place in HAVE)
    return f'''<div style="width: 2400px; box-sizing: border-box; padding: 112px 96px 120px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0; {L.HEAD}; font-size: 116px; line-height: 1.02; letter-spacing: -0.025em">Ten places in one building</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">Each project has one place, and its screens stay there while the camera moves. Four places have work in them. Six are empty and wait for their screens.</p>
<div style="margin-top: 96px">
<h2 style="margin: 0 0 28px; font-size: 27px; line-height: 1.3; font-weight: 600">With work in them</h2>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 28px">
{have}
</div>
</div>
<div style="margin-top: 104px; padding-top: 48px; border-top: 1px solid {L.RULE}">
<h2 style="margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600">Empty, as quick drafts</h2>
<p style="margin: 0 0 36px; max-width: 1560px; font-size: 26px; line-height: 1.5; color: {L.MUTED}">Shown by day so the shape reads. Each will take the light that suits its screens.</p>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 64px 40px">
{cells}
</div>
</div>
</div>'''


if __name__ == "__main__":
    key = "Places.dc.html"; b = board()
    props = json.dumps({"$preview": {"width": 2400, "height": L.SIZES.get(key, 3600)}})
    open(os.path.join(L.HERE, "project", key), "w").write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Ten places in one building</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{L.LINKTAG}
<style>
body{{margin:0}}
</style>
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
        open(os.path.join(L.HERE, "_plain", "Places.html"), "w").write(f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Ten places in one building</title>\n{L.LINKTAG}\n<style>body{{margin:0}}</style>\n</head>\n<body>\n{b.replace(chr(34) + "/_blob/", chr(34) + "blob/")}\n</body>\n</html>\n')
    print(key, L.SIZES.get(key, 3600))
