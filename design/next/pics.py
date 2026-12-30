"""Puts pictures into site/img/ and lists them in pics.json (key -> file, width, height).

    python3 design/next/pics.py

ADD names the pictures the pages use beyond those taken over from the moodboard: captures of the live site's drawn screens
(shots/, made by a capture pass over index.html), files of the site before this one (shots/from-old-site/), renders from design/mockups/worlds/renders/ and
crops of the demos' posters. A flat screen is stored without loss when that stays small, a photograph or render as WebP at 88.
"""
import json, os, sys
from PIL import Image
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(HERE, "site", "img")


def screen_of(poster):
    """the screen inside the phone a demo's poster shows: the bright area inside the black bezel, cut square"""
    im = Image.open(poster).convert("RGB"); n = np.asarray(im).astype(int)
    black = (n.sum(2) < 40)
    ys, xs = np.where(black)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()     # the bezel's outer box
    row = black[(y0 + y1) // 2]; col = black[:, (x0 + x1) // 2]
    a = x0
    while row[a]: a += 1
    b = x1
    while row[b]: b -= 1
    c = y0
    while col[c]: c += 1
    d = y1
    while col[d]: d -= 1
    return im.crop((a, c, b + 1, d + 1))


S, W, A, P = "shots/", "../mockups/worlds/renders/", "shots/from-old-site/", "site/stageshow/posters/"
ADD = {
    "la-pay1": S + "linkaja-paylater-1-onboarding.png", "la-pay2": S + "linkaja-paylater-2-active-limit.png",
    "la-pay3": S + "linkaja-paylater-3-application-status.png", "la-pay4": S + "linkaja-paylater-4-faq.png",
    "la-icons": S + "linkaja-icon-set.png", "la-home": S + "linkaja-home-screen.png",
    "la-before": ("screen", P + "linkaja-home-before-compact.webp"),
    "dl-table": S + "dash-table-app.png", "dl-captain": S + "dash-captain.png", "dl-office": S + "dash-backoffice.png", "dl-cms": S + "lumio-cms.png",
    "dl-net1": S + "lumio-network-1-highways.png", "dl-net2": S + "lumio-network-2-city-streets.png",
    "dl-net3": S + "lumio-network-3-supermarkets.png", "dl-net4": S + "lumio-network-4-public-transport.png",
}
I = "../images/lab/"
ADD.update({
    # Acme Deposito: its phone screens, option rounds and folding phone screens, from its own repository, and its room
    "acme-hero": W + "room-acmeside.jpg", "band-acme-hero": W + "band-acme.jpg",
    **{f"ad-{k}": f"shots/acme/{k}.webp" for k in ("list january detail due bilyet paper dep0 dep1 dep2 dep3 mat1 mat2 mat3 tl1 tl2 tl3 lens1 lens2 lens3 lens4 "
                                                   "duo-outer-list duo-tent duo-split duo-book duo-portrait duo-laptop").split()},
    # Restaurant OS: the dashboard and the menu from design/images/lab, the kitchen screen flat from the lab's own page
    "ro-plan": I + "os-plan.webp", "ro-plan-m": I + "os-plan-m.webp", "ro-insight": I + "os-insight.webp", "ro-live": I + "os-live.webp",
    "ro-voice": I + "os-voice.webp", "ro-voice-back": I + "os-voice-back.webp",
    "ro-dish": ("cut", I + "os-dish.webp", (17, 17, 17, 0)), "ro-ask": ("cut", I + "os-ask.webp", (17, 17, 17, 0)), "ro-order": ("cut", I + "os-order.webp", (17, 17, 17, 0)),
    "ro-pass": S + "kitchen-pass.png", "ro-times": S + "kitchen-times.png", "ro-allergy": S + "kitchen-allergy.png", "ro-station": S + "kitchen-station.png",
    # Chrona: the store screens and single pieces of the interface, from its own repository, and its room
    **{f"ch-{k}": f"../mockups/worlds/screens/chrona-{f}.png" for k, f in dict(ask="ask", today="today", circle="circle", invites="invites", pulse="pulse", week="today-week", month="today-month", replies="replies", compose="compose").items()},
    **{f"ch-{k}": f"shots/chrona/el-{k}.png" for k in ("nlfield", "nudge", "overlap", "birthday", "circlerow", "planned")},
    "chrona-hero": W + "room-chronaside.jpg", "band-chrona-hero": W + "band-chrona.jpg",
    # the lab: the two e-ink builds, and the cockpit concept's screens
    "lab-brief": W + "room-brief.jpg", "lab-shoe": W + "room-shoe.jpg", "lab-face1": "../mockups/worlds/screens/brief-1.png", "lab-face2": "../mockups/worlds/screens/brief-2.png",     # screens by tools/eink.py
    # the phone screens carry a status bar and the design's tab bar: tools/cockpit_screens.js
    "ck-home": "shots/cockpit/ck-home.png", "ck-dense": "shots/cockpit/ck-dense.png", "ck-hard": "shots/cockpit/ck-hard.png", "ck-plan": "shots/cockpit/ck-plan.png",
    **{f"rule-{i}": f"shots/rules/rule-{i}.png" for i in (1, 2, 3, 4)},      # cut by tools/rules.py
    "ck-ready": "shots/cockpit/ck-ready.png", "ck-status": "shots/cockpit/ck-status.png", "ck-load": "shots/cockpit/ck-load.png",
    # about: the four Appsindo boards, the portrait and the client marks
    "ap-genki": "shots/genki.jpg", "ap-genki-guest": "shots/genki-guest.jpg", "ap-genki-staff": "shots/genki-staff.jpg", "ap-foodhall": "shots/foodhall.jpg", "ap-summarecon": "shots/summarecon.jpg", "ap-mata2": "shots/mata2.jpg",
    "me": A + "660d758f46bb1e92.webp",
    "lg-ismaya": A + "ac2ac290fea1c806.webp", "lg-sogo": A + "25879fcf2fd2097c.webp", "lg-map": A + "79fa8c4231d018b4.webp", "lg-philips": A + "90d223dadf0d14f9.webp",
    "lg-dana": A + "36a2550cb92e35db.webp", "lg-tokopedia": A + "6359421b4fb15eeb.webp", "lg-netflix": A + "83e6f557c41a3ea6.webp", "lg-jasamarga": A + "879f2fe89a77bae8.webp",
    "lg-summarecon": A + "004c1a2077547d57.webp", "lg-lafayette": A + "4329b92e43394303.webp", "lg-genki": A + "c60007fda0404d12.webp",
    # the rooms rendered for the pages made after the first four
    "door-clear": W + "door-clear.jpg",     # what the glass headline shows inside its letters (moodboard/bake_clear.py)
    "dash": W + "room-dash.jpg", "band-dash": W + "band-dash.jpg", "band-lab-brief": W + "band-brief.jpg", "band-lab-shoe": W + "band-shoe.jpg", "band-cockpit": W + "band-cockpit.jpg", "desk": W + "room-desk.jpg", "cockpit": W + "room-cockpit.jpg",
    # the same rooms with the view moved sideways, so the screen stands right of the middle and the headline has bare wall: the heroes
    "kitchen-hero": W + "room-kitchenside.jpg", "dash-hero": W + "room-dashside.jpg", "desk-hero": W + "room-deskside.jpg", "cockpit-hero": W + "room-cockpitside.jpg",
})
if os.path.exists(os.path.join(HERE, "pics_more.py")):
    from pics_more import MORE
    ADD.update(MORE)

if __name__ == "__main__":
    pics = json.load(open(os.path.join(HERE, "pics.json")))
    for key, src in ADD.items():
        if key in pics and len(sys.argv) < 2: continue
        path = os.path.join(HERE, src[1] if isinstance(src, tuple) else src)
        if not os.path.exists(path): print(f"{key:14} not there yet: {os.path.relpath(path, HERE)}"); continue
        if path.endswith(".jpg"):            # a photograph or a render goes in as it is
            import shutil
            shutil.copy(path, os.path.join(OUT, key + ".jpg")); im = Image.open(path)
            pics[key] = {"file": "img/" + key + ".jpg", "w": im.size[0], "h": im.size[1]}
            print(f"{key:14} {im.size[0]}x{im.size[1]}  {os.path.getsize(path) // 1024} KB"); continue
        im = Image.open(path)
        if isinstance(src, tuple) and src[0] == "screen": im = screen_of(path)
        if isinstance(src, tuple) and src[0] == "cut":     # left, top, right, bottom taken off: a bezel that the page draws itself
            l, t, r, b = src[2]; im = im.crop((l, t, im.size[0] - r, im.size[1] - b))
        im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") and "transparency" in im.info or im.mode == "RGBA" else "RGB")
        f = os.path.join(OUT, key + ".webp")
        im.save(f, "WEBP", lossless=True, method=6)
        if os.path.getsize(f) > 320_000: im.save(f, "WEBP", quality=88, method=6)
        pics[key] = {"file": "img/" + key + ".webp", "w": im.size[0], "h": im.size[1]}
        print(f"{key:14} {im.size[0]}x{im.size[1]}  {os.path.getsize(f) // 1024} KB")
    json.dump(pics, open(os.path.join(HERE, "pics.json"), "w"), indent=1)
