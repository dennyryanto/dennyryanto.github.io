#!/usr/bin/env python3
"""Makes the picture that the headline of the door shows inside its letters: the door picture as clear glass shows it. Seams, holes
   and grain stay readable, the dark wall is a little lighter and the lit doorway a little deeper, so the letters part from both.
   The page lays it slightly out of line with the wall (gen_landing.py), which is what makes it look bent by glass.
   usage: bake_clear.py door.jpg door-clear.jpg"""
import sys
import numpy as np
from PIL import Image, ImageFilter

im = Image.open(sys.argv[1]).convert("RGB"); im = im.resize((1920, round(1920 * im.height / im.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6))
a = np.asarray(im).astype(float) / 255; l = a @ np.array([.213, .715, .072])
to = np.interp(l, [0, .12, .24, .32, .5, .84, 1], [.09, .25, .40, .47, .50, .49, .60])
sat = np.interp(l, [.3, .8], [1, 1.35])[..., None]
b = to[..., None] * (1 + (a / np.maximum(l, .02)[..., None] - 1) * sat)
Image.fromarray((np.clip(b, 0, 1) * 255 + .5).astype("uint8")).save(sys.argv[2], quality=84, optimize=True)
