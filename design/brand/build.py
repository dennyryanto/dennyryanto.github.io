"""Writes the DR mark as files for posts, decks and documents, alone and with the name beside it, in cream and in black, on a clear ground.
The shapes are the ones in ../next/tools/favicon.py and in the header of the site, and the name is set as in the header:
Mona Sans, wide, semibold, drawn as shapes so no font is needed.

    python3 build.py"""
import json, pathlib, subprocess
from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

HERE = pathlib.Path(__file__).resolve().parent
COLOURS = {"cream": "#F1EADF", "black": "#0E0E0D"}
D = "M0 6A2 2 0 0 1 2 4H4A12 12 0 0 1 4 28H2A2 2 0 0 1 0 26Z"
R = "M18 6A2 2 0 0 1 20 4H24.3A7.7 7.7 0 0 1 28 18.45L32 28H20A2 2 0 0 1 18 26Z"
SIZE, GAP = 16 / .75, 10 / .75     # the header's 16px name and 10px gap, on the mark's own 32 by 24 grid


def name():
    """The name as one path, its capitals centred on the mark; and where it ends."""
    f = TTFont(HERE.parent / "mockups/revamp-2/fonts/mona-sans.woff2")
    f = instancer.instantiateVariableFont(f, {a.axisTag: {"wght": 600, "wdth": 125}.get(a.axisTag, a.defaultValue) for a in f["fvar"].axes})
    import io, uharfbuzz as hb
    raw = io.BytesIO(); f.flavor = None; f.save(raw)
    font = hb.Font(hb.Face(raw.getvalue())); buf = hb.Buffer(); buf.add_str("Denny Ryanto"); buf.guess_segment_properties(); hb.shape(font, buf)
    glyphs, order, k = f.getGlyphSet(), f.getGlyphOrder(), SIZE / f["head"].unitsPerEm
    base = 16 + f["OS/2"].sCapHeight * k / 2
    pen, box, x = SVGPathPen(glyphs, lambda v: f"{v:.3f}".rstrip("0").rstrip(".")), BoundsPen(glyphs), 32 + GAP
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        for p in (pen, box):
            glyphs[order[info.codepoint]].draw(TransformPen(p, Transform(k, 0, 0, -k, x + pos.x_offset * k, base)))
        x += pos.x_advance * k
    return pen.getCommands(), box.bounds


path, (_, top, right, foot) = name()
low = max(foot, 28); high = 32 - low     # as much room above the mark as below it, so the picture centres by itself
jobs = []
for colour, fill in COLOURS.items():
    for kind, d, w, y, h, px in (("dr", D + R, 32, 4, 24, 2048), ("dr-name", D + R + path, right, high, low - high, 3200)):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y:g} {w:.2f} {h:.2f}" fill="{fill}"><title>Denny Ryanto</title><path d="{d}"/></svg>\n'
        (HERE / f"{kind}-{colour}.svg").write_text(svg)
        jobs.append([svg, px, round(px * h / w), str(HERE / f"{kind}-{colour}.png")])
subprocess.run(["node", "-e", """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [svg,w,h,path] of JSON.parse(process.argv[1])){const p=await b.newPage({viewport:{width:w,height:h}});
await p.setContent(`<style>*{margin:0}svg{display:block;width:${w}px;height:${h}px}</style>`+svg);await p.screenshot({path,omitBackground:true})}
await b.close()})()""", json.dumps(jobs)], check=True)
print("wrote", len(jobs), "marks, each as SVG and PNG")
