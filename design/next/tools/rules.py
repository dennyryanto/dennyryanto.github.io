"""The four pictures beside the space station's rules, cut from the finished screens.   python3 next/tools/rules.py
Writes next/shots/rules/rule-1..4.png, which pics.py takes in. Every picture is 1240 by 744, cut with no redrawing."""
import os
from PIL import Image
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); S = os.path.join(H, "..", "mockups", "worlds", "screens"); I = os.path.join(H, "site", "img")
W, T, G = 1240, 744, 10
o = lambda p: Image.open(p).convert("RGB")
crew, kitchen, suit = (o(os.path.join(S, n + ".png")) for n in ("crew-wall", "kitchen-pass", "station-suit"))
fire1, fire2, clear, badge = (o(os.path.join(I, n + ".webp")) for n in ("d-fire1", "d-fire2", "d-fire4", "b-s4"))


def put(parts, name):
    """parts: (picture, left, top, width of the cut, box on the canvas); the cut's height follows the box"""
    c = Image.new("RGB", (W, T), (44, 43, 42))
    for im, x, y, w, (a, b, cw, ch) in parts:
        h = round(w * ch / cw); assert x + w <= im.width and y + h <= im.height, (name, x + w, y + h, im.size)
        c.paste(im.crop((x, y, x + w, y + h)).resize((cw, ch), Image.LANCZOS), (a, b))
    os.makedirs(os.path.join(H, "shots", "rules"), exist_ok=True); c.save(os.path.join(H, "shots", "rules", name + ".png"))


half, low = (W - G) // 2, (T - G) // 2
cells = [(0, 0, half, low), (half + G, 0, half, low), (0, low + G, half, low), (half + G, low + G, half, low)]
put([(crew, 612, 822, 1150, (0, 0, W, T))], "rule-1")
put([(crew, 1815, 112, 580, (0, 0, half, T)), (fire1, 0, 112, 2420, cells[1]), (clear, 0, 0, 1230, cells[3])], "rule-2")
put([(fire2, 0, 0, 2420, (0, 0, W, T))], "rule-3")
put([(kitchen, 24, 200, 722, cells[0]), (crew, 1210, 432, 605, cells[1]), (suit, 1172, 90, 648, cells[2]), (badge, 0, 0, 2682, cells[3])], "rule-4")
