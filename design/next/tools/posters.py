"""The demos' posters, with the dark panel behind a phone taken out, so a poster stands on the wall as its live demo does.
Run once after the posters are copied into site/stageshow/posters; running it again changes nothing."""
import os
from PIL import Image, ImageDraw

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "stageshow", "posters")
BARE = ["linkaja-routing-wide", "linkaja-routing-compact", "komunal-shipped-flow-wide", "komunal-shipped-flow-compact", "ai-decision-desk-compact",
        "ai-chrona-compact", "linkaja-home-compact", "linkaja-home-before-compact"]
PANEL, KEY = (25, 27, 31), (255, 0, 255)

for name in BARE:
    path = os.path.join(HERE, name + ".webp")
    im = Image.open(path).convert("RGBA"); w, h = im.size
    rgb = im.convert("RGB"); px = rgb.load(); al = im.getchannel("A").load()
    seeds = [(x, y) for x in range(0, w, 4) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 4) for x in (0, w - 1)]
    for s in seeds:     # from the edges inward, only through the panel's own colour
        if al[s] and sum(abs(a - b) for a, b in zip(px[s], PANEL)) <= 8: ImageDraw.floodfill(rgb, s, KEY, thresh=9)
    out = im.copy(); o = out.load(); px = rgb.load(); n = 0
    for y in range(h):
        for x in range(w):
            if px[x, y] == KEY: o[x, y] = (0, 0, 0, 0); n += 1
    if n: out.save(path, "WEBP", quality=90, method=6)
    print(f"{name:34} {n * 100 // (w * h)}% cleared")
