"""Draws the site icon: the D mark with the cut inside (the owner's, from Dash), black and cream, and the other way round when the browser is dark.
Writes site/img/icon.svg (browser tabs), icon-48.png (browsers and search engines that want a PNG) and icon-180.png (phone home screens, square: the phone rounds it).

    python3 tools/favicon.py"""
import json, pathlib, subprocess
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

NEXT = pathlib.Path(__file__).resolve().parent.parent
OUT = NEXT / "site" / "img"
INK, CREAM = "#0E0E0D", "#F1EADF"
WIDTH = 25.5      # of the mark, in a 32 square
CUT = "M754.923,278.993c0,0 -461.898,163.525 -547.357,377.393c-85.459,213.869 0,-267.562 0,-267.562l547.357,-109.832Z"
BODY = "M571.499,0c269.13,0 380.642,45.295 461.06,126.18c61.117,61.473 94.356,150.985 94.356,251.282c0,100.297 -33.239,189.809 -94.356,251.282c-80.417,80.885 -191.929,126.18 -461.06,126.18l-571.499,0l0,-754.923l571.499,0Zm-0.607,169.584l-357.544,0l0,415.755l357.544,0c172.349,0 243.002,-24.902 287.962,-70.375c29.974,-30.315 49.242,-72.54 49.242,-137.502c0,-64.962 -20.339,-108.27 -49.242,-137.502c-44.961,-45.473 -115.613,-70.375 -287.962,-70.375Z"

box = BoundsPen(None); parse_path(BODY, box); x0, y0, x1, y1 = box.bounds
k = WIDTH / (x1 - x0)
pen = SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
for part in (CUT, BODY): parse_path(part, TransformPen(pen, (k, 0, 0, k, 16 - k * (x0 + x1) / 2, 16 - k * (y0 + y1) / 2)))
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
