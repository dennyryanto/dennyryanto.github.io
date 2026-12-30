"""Takes finished 3200 by 2000 room renders into renders/ and site/img/.   python3 next/tools/hires.py <folder with room-*.png>"""
import glob, json, os, sys
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pics as P
R = os.path.join(P.ROOT, "design", "mockups", "worlds", "renders")
pj = os.path.join(P.HERE, "pics.json"); pics = json.load(open(pj))
# the heroes of the first pages came from the moodboard, so pics.py does not list them
SRC = {"door": "room-door", "linkaja": "room-linkaja", "komunal": "room-komunal", "kitchen": "room-kitchen", "crew": "room-crew", "dash": "room-dash", "desk": "room-desk",
       "cockpit": "room-cockpit", "kitchen-hero": "room-kitchenside", "dash-hero": "room-dashside", "desk-hero": "room-deskside", "cockpit-hero": "room-cockpitside"}
for key, name in SRC.items():
    src = os.path.join(sys.argv[1], name + ".png")
    if not os.path.exists(src): print(f"{key:13} not rendered yet"); continue
    im = Image.open(src).convert("RGB"); out = os.path.join(P.OUT, key + ".jpg")
    for f in (os.path.join(R, name + ".jpg"), out): im.save(f, "JPEG", quality=84, optimize=True, progressive=True)
    if key in pics: pics[key].update(w=im.size[0], h=im.size[1])
    print(f"{key:13} {im.size[0]}x{im.size[1]} {os.path.getsize(out) // 1024} KB")
json.dump(pics, open(pj, "w"), indent=1)
