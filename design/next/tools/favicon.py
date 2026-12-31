"""Draws the site icon: D and R as two solid boxes. There is no square behind them in a browser tab: the boxes are the letters.
Black, and cream when the browser is dark. The straight edges sit on even numbers of the 32 grid, so they stay sharp at 16px.
Writes site/img/icon.svg (browser tabs), icon-48.png (browsers and search engines that want a PNG) and icon-180.png (phone home screens).
The two PNGs cannot change colour, so they have the letters in cream on black. The phone rounds its own corners.

    python3 tools/favicon.py"""
import json, pathlib, subprocess

OUT = pathlib.Path(__file__).resolve().parent.parent / "site" / "img"
INK, CREAM = "#0E0E0D", "#F1EADF"
D = "M0 6A2 2 0 0 1 2 4H4A12 12 0 0 1 4 28H2A2 2 0 0 1 0 26Z"
R = "M18 6A2 2 0 0 1 20 4H24.3A7.7 7.7 0 0 1 28 18.45L32 28H20A2 2 0 0 1 18 26Z"
SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'


def tile(corner, scale):
    """The letters on a black square, for the PNGs."""
    at = 16 * (1 - scale)
    return f'{SVG}<rect width="32" height="32" rx="{corner}" fill="{INK}"/><path transform="translate({at:.2f} {at:.2f}) scale({scale})" fill="{CREAM}" d="{D}{R}"/></svg>'


(OUT / "icon.svg").write_text(f'{SVG}<style>path{{fill:{INK}}}@media (prefers-color-scheme:dark){{path{{fill:{CREAM}}}}}</style><path d="{D}{R}"/></svg>\n')
jobs = [[size, tile(corner, scale), str(OUT / f"icon-{size}.png")] for size, corner, scale in ((48, 7, .75), (180, 0, .64))]
subprocess.run(["node", "-e", """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [n,svg,path] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:n,height:n}});
await p.setContent(`<style>*{margin:0}svg{display:block;width:${n}px}</style>`+svg);await p.screenshot({path,omitBackground:true})}
await b.close()})()""", json.dumps(jobs)], check=True)
print("wrote icon.svg, icon-48.png, icon-180.png")
