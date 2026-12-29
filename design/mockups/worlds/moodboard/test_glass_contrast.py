#!/usr/bin/env python3
"""Reads the shots of test_glass_contrast.js. For every pixel well inside a letter it compares the letter with the picture at
   the same place without the headline (WCAG contrast). Prints, for the part on the wall and the part in the doorway, the
   median, the lowest twentieth, and the share of pixels at 3:1 or more (the level for large type)."""
import os, sys, glob
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
def lum(a):
    a = a[..., :3].astype(np.float64) / 255; a = np.where(a <= .03928, a / 12.92, ((a + .055) / 1.055) ** 2.4)
    return a @ np.array([.2126, .7152, .0722])
names = sys.argv[1:]
for i in range(len(glob.glob(os.path.join(HERE, "_plain", "glass-*-full.png")))):
    f = lambda k: Image.open(os.path.join(HERE, "_plain", f"glass-{i}-{k}.png")).convert("RGB")
    full = lum(np.asarray(f("full")))
    back = lum(np.asarray(f("back").filter(ImageFilter.BoxBlur(6))))          # the wall near a letter, not one speck
    inside = np.asarray(f("mask").convert("L").filter(ImageFilter.MinFilter(5))) > 250          # well inside the strokes
    c = (np.maximum(full, back) + .05) / (np.minimum(full, back) + .05)
    out = [names[i] if i < len(names) else str(i)]
    for zone, sel in (("wall", back < .25), ("doorway", back >= .25)):
        v = c[inside & sel]
        if v.size < 200: continue
        out.append(f"{zone}: median {np.median(v):.2f}, lowest 5% {np.percentile(v, 5):.2f}, at 3:1 or more {100 * (v >= 3).mean():.0f}% of {v.size} px")
    print(" | ".join(out))
