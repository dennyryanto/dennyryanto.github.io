"""Builds the new site (the concrete rooms direction) as plain pages into design/next/site/.

    python3 design/next/build.py            every page
    python3 design/next/build.py linkaja    only the pages named

The landing and the space station page come from the moodboard generators (design/mockups/worlds/moodboard/gen_landing.py and
gen_room.py), which also draw the canvas boards. Every other page is a module in pages/ that describes one project with the
parts in kit.py, and build.py lays it out with the same shell: bar, hero in its rendered room, outcomes, what I did, the
walkthrough, the next project and the closing. Pictures are files in site/img/, listed in pics.json (key -> file, width, height).
The live site at the repo root is not touched by this script: tools/golive.py copies site/ there.
"""
import importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "mockups", "worlds", "moodboard"))
sys.path.insert(0, HERE)
import gen_landing as L          # noqa: E402
import gen_room as R             # noqa: E402
import kit as K                  # noqa: E402

SITE = os.path.join(HERE, "site")
PICS = json.load(open(os.path.join(HERE, "pics.json")))
L.PICS = K.Pics({k: v["file"] for k, v in PICS.items()})     # the generators now find files, not canvas uploads
K.PICS, K.SIZES = L.PICS, {k: (v["w"], v["h"]) for k, v in PICS.items()}

# the order of the projects: each page ends with a door to the next one, and the last leads back to the first
ORDER = ["linkaja", "komunal", "dash-lumio", "ai", "chrona", "restaurant-os", "space-station", "acme-deposit", "lab"]
# what the landing and the generators' own links point at, as real pages
LINKS = {"#linkaja-case": "linkaja.html", "#komunal-case": "komunal.html", "#dash-and-lumio-case": "dash-lumio.html",
         "#restaurant-os-case": "restaurant-os.html", "#space-station-case": "space-station.html", "#chrona-case": "chrona.html",
         "#dash-and-lumio": "dash-lumio.html", "#chrona": "chrona.html", "#decision-desk": "ai.html#decision-desk",
         "#hardware-builds": "lab.html", "#lab-builds": "lab.html", "#appsindo": "about.html#earlier-work", "#about-page": "about.html"}
SITE_URL = "https://dennyryanto.github.io/"
FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&amp;display=swap">')


# moving between the site's pages: the browser cross-fades the two pages where it can (a view transition), the name and the
# buttons of the bar hold still through it, and the bar's own start-up is kept for a first load or a refresh. Every page then
# starts the same way: its picture comes into focus, its headline comes out of a blur, the rest follows
# the site before this one was a single page; links to its parts that are pages now go to those pages
OLD_LINKS = """
<script>{ const to = { "#ai": "ai.html", "#board": "dash-lumio.html", "#background": "about.html", "#lab-ui": "lab.html" }[location.hash]; if (to) location.replace(to); }</script>"""
ARRIVE = """<script>try { var n = performance.getEntriesByType('navigation')[0]; if (sessionStorage.getItem('in') && n && n.type !== 'reload') document.documentElement.classList.add('came'); sessionStorage.setItem('in', '1'); } catch (e) {}</script>
<style>
@view-transition{navigation:auto}
.bar-name{view-transition-name:bar-name}.bar-dr{view-transition-name:bar-mark}.bar-right{view-transition-name:bar-right}
::view-transition-old(root){animation:vt-out .28s ease both}::view-transition-new(root){animation:vt-in .5s ease .08s both}
::view-transition-group(bar-name),::view-transition-group(bar-mark),::view-transition-group(bar-right){animation-duration:.4s}
@keyframes vt-out{to{opacity:0}}@keyframes vt-in{from{opacity:0}}
html.came .bar > .bar-lead,html.came .bar > .bar-right{animation:none}
html.came .bar > .bar-links{animation-delay:.1s}html.came .bar-links a{animation-delay:calc(.25s + var(--k,0) * 50ms)}
@media (prefers-reduced-motion: no-preference){
.hero .stage .pic{animation:in-pic 1.5s cubic-bezier(.2,.7,.2,1) both}
.hero .hero-shade{animation:in-fade 1.2s ease both}
.hero .hero-kicker{animation:in-rise .8s cubic-bezier(.2,.7,.2,1) .2s both}
.hero h1{animation:in-focus 1.1s cubic-bezier(.2,.7,.2,1) .3s both}
.hero :is(.facts,.hp-facts){animation:in-rise .9s cubic-bezier(.2,.7,.2,1) .55s both}
.lead-in{animation:in-rise .9s cubic-bezier(.2,.7,.2,1) .7s both}
}
@media (prefers-reduced-motion: reduce){::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none !important}}
@keyframes in-pic{from{opacity:0;filter:blur(18px);scale:1.06}to{opacity:1;filter:blur(0);scale:1}}
@keyframes in-fade{from{opacity:0}}
@keyframes in-rise{from{opacity:0;translate:0 18px}to{opacity:1;translate:0 0}}
@keyframes in-focus{from{opacity:0;filter:blur(16px);translate:0 14px}to{opacity:1;filter:blur(0);translate:0 0}}
</style>"""


def script():
    """the pointer and scroll numbers the glass and the door read, and the two small behaviours of a project page: parts come
    into view once (for drawings that build), and a screen opens larger when it is tapped"""
    move = L.LOGIC[L.LOGIC.index("move: (e) => {") + len("move: (e) => {"):L.LOGIC.index("} };")].replace("this.raf", "S.raf")
    ss = sorted(os.listdir(os.path.join(SITE, "stageshow")))
    cfg = json.dumps({"js": "stageshow/" + next(f for f in ss if f.endswith(".js")), "css": "stageshow/" + next(f for f in ss if f.endswith(".css"))})
    return ("<script>\nwindow.SS = " + cfg + ";\n(() => { const S = { raf: 0 };\n" + L.SCROLL_JS
            + "\ndocument.getElementById('top').addEventListener('pointermove', (e) => {" + move + "});\n" + K.JS + "})();\n"
            + 'window.LENS = "./js/lens.js";\n' + L.NAV_JS + "\n</script>")


def head(title, desc, style, path, pic="img/share.jpg"):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{K.e(title)}</title>
<meta name="description" content="{K.e(desc)}">
<meta name="theme-color" content="#0E0E0D">
<link rel="canonical" href="{SITE_URL}{"" if path == "index.html" else path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{K.e(title)}">
<meta property="og:description" content="{K.e(desc)}">
<meta property="og:url" content="{SITE_URL}{"" if path == "index.html" else path}">
<meta property="og:site_name" content="Denny Ryanto">
<meta property="og:image" content="{SITE_URL}{pic}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/icon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="img/icon.svg" sizes="any" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/icon-180.png">
{FONT}
{style}
{ARRIVE}{OLD_LINKS if path == "index.html" else ""}
</head>
<body>
'''


def finish(html, path):
    html = html.replace(' onPointerMove="{{ move }}"', "")     # the canvas wires the pointer there; here script() does
    for a, b in LINKS.items():
        html = html.replace(f'href="{a}"', f'href="{b}"')
    if path != "index.html":     # on a project page the name leads home, and the round sign with the grid leads to the list of work
        html = html.replace('class="g-night bar-name" href="#top"', 'class="g-night bar-name" href="index.html"')
    missing = sorted(set(re.findall(r'(?:src|href)="(img/[^"]+)"', html)) - set(os.listdir(SITE) and ["img/" + f for f in os.listdir(os.path.join(SITE, "img"))]))
    if missing: print("  ! pictures not in site/img:", missing)
    return html


def write(path, title, desc, style, body, pic="img/share.jpg"):
    import folds, cardlens     # the moving light is at the foot of every page, and at the top of two
    style = style.replace("</style>", folds.CSS + "\n" + cardlens.CSS + "</style>")
    html = finish(head(title, desc, style, path, pic) + body + "\n" + K.SEEN + "\n" + folds.JS + "\n" + cardlens.JS + "\n" + script() + "\n</body>\n</html>\n", path)
    open(os.path.join(SITE, path), "w").write(html)
    print(f"{path:22} {len(html) // 1024} KB")


# how much of its band the picture takes on a phone, from the styles in pages/home.py: the others take all of it
TALL = {"garmin-daily-brief": .8, "shoe-tracker": .8, "dash-and-lumio": .76, "komunal": .89}


def soften(body):
    """The pictures of the bands, made light for a phone. The tall one is cut to the part a phone shows, so it takes a quarter of the memory:
    six whole ones on one screen are heavy.
    After them comes the soft copy of the wide one: small, blurred and a little darker, inside the page. A phone gets none, see gen_landing.py"""
    import base64, io
    from PIL import Image, ImageEnhance, ImageFilter

    def soft(im, w, sigma):
        im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(sigma)); f = io.BytesIO()
        ImageEnhance.Brightness(im).enhance(.82).save(f, "WEBP", quality=88, method=6)
        return f'\n<img class="pic band-wide band-soft" src="data:image/webp;base64,{base64.b64encode(f.getvalue()).decode()}" alt="">'

    def light(m):
        slug, wide, tall = m[2], m[4], m[6]
        src, px = re.search(r'src="([^"]+)"', tall)[1], float(re.search(r"--px: ([\d.]+)%", tall)[1]) / 100
        im = Image.open(os.path.join(SITE, src)).convert("RGB")
        w = min(im.width, round(im.height / (1.28 * TALL.get(slug, 1)))); x = round((im.width - w) * px)
        im = im.crop((x, 0, x + w, im.height)); h = min(im.height, 1440); im = im.resize((round(w * h / im.height), h), Image.LANCZOS)
        if slug not in TALL:     # the wall behind the name is soft in the picture itself, so the strip that is left when the band folds is calm
            ease = Image.new("L", (1, h)); ease.putdata([round(255 * min(1, max(0, (.22 - y / h) / .08))) for y in range(h)])
            im.paste(im.filter(ImageFilter.GaussianBlur(im.width / 26)), (0, 0), ease.resize(im.size))
        out = "img/tall-" + os.path.basename(src); im.save(os.path.join(SITE, out), quality=84, optimize=True, progressive=True)
        big = Image.open(os.path.join(SITE, re.search(r'src="([^"]+)"', wide)[1])).convert("RGB")
        return m[1] + m[3] + wide + m[5] + tall.replace(src, out) + soft(big, 240, 2.6)
    body, n = re.subn(r'(<a class="band [^>]*id="([^"]+)")([^>]*>\s*)(<img class="pic band-wide"[^>]*>)(\s*)(<img class="pic band-tall"[^>]*>)', light, body)
    assert n == body.count('<a class="band '), n
    return body


def landing():
    import pages.home as H
    H.apply(L)
    # About is the third link of the bar and another page, so the closing is the fourth part the bar follows
    body = H.lab(K, H.career(K, L.page(), L.glass("night"))).replace('class="c2 closing', 'class="c3 closing').replace("timeline-scope: --c0, --c1, --c2", "timeline-scope: --c0, --c1, --c2, --c3", 1)
    body = soften(body)
    write("index.html", "Denny Ryanto, product design leader in Jakarta", L.SAY, L.STYLE.replace("</style>", K.CSS + H.CSS + "</style>"), body)


def space_station():
    body = R.page()
    nxt = K.NEXT["space-station"]
    # the generator ends on the room it was drawn beside; here the page ends on the next project of the site's order
    a, z = body.index('<footer id="next"'), body.index("</footer>", body.index('<footer id="next"')) + len("</footer>")
    body = (body[:a] + K.door(nxt) + body[z:]).replace("Next: Restaurant OS", "Next: " + K.CARDS[nxt][0])
    body = body.replace('href="#top" aria-label="All work"', 'href="index.html#work" aria-label="All work"')
    # the name above the headline, as on the other pages
    import re
    m = re.search(r'<h1 class="hero-h" style="([^"]*)">(.*?)</h1>', body, re.S)
    body = body.replace(m.group(0), f'<div class="hero-h"><p class="hero-kicker">Space station</p><h1 style="{m.group(1)}">{m.group(2)}</h1></div>')
    # the same larger view of a screen as on the other pages
    zoom = f'<dialog class="zoom" aria-label="The screen at full size"><form method="dialog"><button class="rb" aria-label="Close">{K.icon("x")}</button></form><div class="zoom-pan"><img alt=""></div></dialog>'
    k = body.rindex("</div>")
    body = body[:k] + zoom + "\n" + body[k:]
    write("space-station.html", "Space station, screens for a crew of seven. Denny Ryanto",
          "Screens for a space station with a crew of seven: a wall in the galley, the medic's screen, a fire alarm, a display for spacewalks and a badge to talk with.",
          R.STYLE.replace("</style>", K.CSS + "</style>"), body, "img/crew.jpg")


def project(slug):
    P = importlib.import_module("pages." + slug.replace("-", "_"))
    body = K.page(P.SPEC)
    write(slug + ".html", P.SPEC["title"], P.SPEC["desc"], R.STYLE.replace("</style>", K.CSS + P.SPEC.get("css", "") + "</style>"), body,
          K.PICS.get((P.SPEC["hero"] or ("door",))[0], "img/door.jpg"))


if __name__ == "__main__":
    K.NEXT = {s: ORDER[(i + 1) % len(ORDER)] for i, s in enumerate(ORDER)}
    want = sys.argv[1:]
    pages = [("index", landing), ("space-station", space_station)] + [(f[:-3].replace("_", "-"), None) for f in sorted(os.listdir(os.path.join(HERE, "pages")))
                                                                      if f.endswith(".py") and f not in ("home.py", "__init__.py")]
    for name, fn in pages:
        if want and name not in want: continue
        fn() if fn else project(name)
