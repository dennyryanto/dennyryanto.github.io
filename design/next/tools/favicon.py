"""Draws the site icon: the D of the name in the wide cut of Mona Sans, black and cream, and the other way round when the browser is dark.
Writes site/img/icon.svg (browser tabs), icon-48.png (browsers and search engines that want a PNG) and icon-180.png (phone home screens, square: the phone rounds it).

    python3 tools/favicon.py"""
import json, pathlib, subprocess
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

NEXT = pathlib.Path(__file__).resolve().parent.parent
OUT = NEXT / "site" / "img"
INK, CREAM = "#0E0E0D", "#F1EADF"
WIDTH = 21      # of the letter, in a 32 square

font = instancer.instantiateVariableFont(TTFont(NEXT.parent / "mockups/revamp-2/fonts/mona-sans.woff2"), {"wght": 800, "wdth": 125})
glyph = font.getGlyphSet()[font.getBestCmap()[ord("D")]]
box = BoundsPen(None); glyph.draw(box); x0, y0, x1, y1 = box.bounds
k = WIDTH / (x1 - x0)
pen = SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
glyph.draw(TransformPen(pen, (k, 0, 0, -k, 16 - k * (x0 + x1) / 2, 16 + k * (y0 + y1) / 2)))
D = pen.getCommands()


def svg(r, dark=True):
    flip = f"@media (prefers-color-scheme:dark){{.b{{fill:{CREAM}}}.d{{fill:{INK}}}}}" if dark else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><style>.b{{fill:{INK}}}.d{{fill:{CREAM}}}{flip}</style>'
            f'<rect class="b" width="32" height="32" rx="{r}"/><path class="d" d="{D}"/></svg>')


(OUT / "icon.svg").write_text(svg(7) + "\n")
jobs = [[size, svg(r, dark=False), str(OUT / f"icon-{size}.png")] for size, r in ((48, 7), (180, 0))]
subprocess.run(["node", "-e", """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,svg,path] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:n,height:n}});
await p.setContent(`<style>*{margin:0}svg{display:block;width:${n}px}</style>`+svg);await p.screenshot({path,omitBackground:true})}
await b.close()})()""", json.dumps(jobs)], check=True)
print("wrote icon.svg, icon-48.png, icon-180.png")
