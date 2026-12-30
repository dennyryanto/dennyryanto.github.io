"""Cleans the folding phone's screens before they are used: the finished boards carry slivers of a device frame and a camera in their
corners, and nothing of a real device's artwork goes on this site.   python3 next/tools/acme.py <acme-deposito folder>"""
import os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(sys.argv[1], "design", "duo-carousel", "screens")
OUT = os.path.join(HERE, "..", "shots", "acme"); WORLD = os.path.join(HERE, "..", "..", "mockups", "worlds", "screens")
# name: width in points, width of the picture here, corner radii in points (top left, top right, bottom right, bottom left), camera (points from the left and top)
JOBS = {"outer-list": (466, 1000, (8, 86, 86, 8), (418.5, 47.5)), "tent": (678, 1456, (8, 8, 86, 86), (630.5, 418.5)),
        "split": (951, 1902, (72,) * 4, None), "book": (951, 1902, (72,) * 4, None), "portrait": (669, 1339, (72,) * 4, None), "laptop": (669, 1339, (72,) * 4, None)}
for name, (pts, width, rad, cam) in JOBS.items():
    im = Image.open(os.path.join(SRC, name + ".webp")).convert("RGB"); W, H = im.size; k = W / pts; q = 2
    m = Image.new("L", (W * q, H * q), 255); d = ImageDraw.Draw(m)
    for (cx, cy, sx, sy), r in zip(((0, 0, 1, 1), (W, 0, -1, 1), (W, H, -1, -1), (0, H, 1, -1)), rad):
        r = r * k * q; x, y = cx * q, cy * q; X, Y = x + sx * r, y + sy * r
        d.rectangle([min(x, X), min(y, Y), max(x, X), max(y, Y)], fill=0); d.pieslice([X - r, Y - r, X + r, Y + r], 0, 360, fill=255)
    im = Image.composite(im, Image.new("RGB", (W, H), (6, 6, 6)), m.resize((W, H), Image.LANCZOS))
    if cam:
        dot = Image.new("L", (W * q, H * q), 0); x, y, r = cam[0] * k * q, cam[1] * k * q, 19.5 * k * q
        ImageDraw.Draw(dot).ellipse([x - r, y - r, x + r, y + r], fill=255); im.paste((0, 0, 0), (0, 0), dot.resize((W, H), Image.LANCZOS))
    if name == "book": im.resize((2140, round(2140 * H / W)), Image.LANCZOS).save(os.path.join(WORLD, "acme-book.png"))
    im = im.resize((width, round(width * H / W)), Image.LANCZOS); im.save(os.path.join(OUT, f"duo-{name}.webp"), quality=93, method=6); print(name, im.size)
