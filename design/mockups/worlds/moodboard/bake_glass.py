#!/usr/bin/env python3
"""Makes the picture that the glass headline of the landing shows inside its letters: the door picture as smoked glass sees it.
   Blurred, then turned the other way round (pale where the wall is dark, dark where the doorway is light), with the same
   numbers the CSS filter of the glass board used: blur(14px at 1440 wide) invert(.84) hue-rotate(180deg) saturate(1.2) contrast(1.05).
   It is baked into a file so the letters can be real text (background-clip: text), which a live filter cannot be cut to.
   usage: bake_glass.py door.png door-glass.jpg"""
import sys, math
import numpy as np
from PIL import Image, ImageFilter

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
im = im.filter(ImageFilter.GaussianBlur(14 * im.width / 1440))
a = np.asarray(im).astype(np.float64) / 255
a = a * (1 - .84) + (1 - a) * .84                                     # invert(.84)
c, s = math.cos(math.pi), math.sin(math.pi)                           # hue-rotate(180deg), the matrix of the Filter Effects spec
M = (np.array([[.213, .715, .072]] * 3) + c * np.array([[.787, -.715, -.072], [-.213, .285, -.072], [-.213, -.715, .928]])
     + s * np.array([[-.213, -.715, .928], [.143, .140, -.283], [-.787, .715, .072]]))
a = a @ M.T
k = 1.2                                                               # saturate(1.2)
S = np.array([[.213 + .787 * k, .715 - .715 * k, .072 - .072 * k], [.213 - .213 * k, .715 + .285 * k, .072 - .072 * k], [.213 - .213 * k, .715 - .715 * k, .072 + .928 * k]])
a = a @ S.T
a = (a - .5) * 1.05 + .5                                              # contrast(1.05)
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
im = im.resize((960, round(960 * im.height / im.width)), Image.LANCZOS)     # it is a blur: half the size loses nothing
im.save(out, quality=82, optimize=True)
print(out, im.size)
