#!/usr/bin/env python3
"""Writes landing A, the doorway: an empty wall with the headline and a doorway of light, then one room to a screen.
   usage: gen_landing.py [plain]   (plain also writes _plain/Landing.html, with the handler hole removed, to look at locally)"""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
PICS = json.load(open(os.path.join(HERE, "landing_pics.json")))     # door, linkaja, komunal, kitchen, crew -> /_blob/<id>
SIZES = json.load(open(os.path.join(HERE, "sizes.json")))
e = html.escape
LINKTAG = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300..700'
           '&amp;family=Unbounded:wght@200..900&amp;display=swap">')
SANS = "font-family: 'Hanken Grotesk', sans-serif"
HEAD = "font-family: 'Unbounded', sans-serif; font-weight: 300"     # headings, names and the wordmark; wide, so sizes are smaller than a serif's
H = {  # the sizes the heading face is used at
 "hero": f"{HEAD}; font-size: clamp(30px, 4.1cqw, 62px); line-height: 1.08; letter-spacing: -0.02em",
 "big": f"{HEAD}; font-size: clamp(26px, 3.3cqw, 50px); line-height: 1.12; letter-spacing: -0.02em",
 "h2": f"{HEAD}; font-size: clamp(24px, 2.4cqw, 34px); line-height: 1.18; letter-spacing: -0.015em",
 "label": f"{HEAD}; font-weight: 400; font-size: 28px; line-height: 1.12; letter-spacing: -0.015em",
 "row": f"{HEAD}; font-size: 24px; line-height: 1.2; letter-spacing: -0.01em",
 "name": f"{HEAD}; font-weight: 500; font-size: 16px",
}
PAGE, INK, MUTED, RULE = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927"
G = {  # the two plates of glass: smoked for night rooms and the bar, milky for day rooms
 "night": dict(tint="rgba(16, 15, 14, 0.58)", edge="rgba(255, 255, 255, 0.16)", lip="rgba(255, 255, 255, 0.22)", shade="rgba(0, 0, 0, 0.4)",
               glow="rgba(255, 255, 255, 0.12)", on="#F4EEE4", soft="#CFC7BB", solid="#F1E9DD", solidInk="#141312"),
 "day": dict(tint="rgba(255, 255, 255, 0.62)", edge="rgba(255, 255, 255, 0.7)", lip="rgba(255, 255, 255, 0.9)", shade="rgba(40, 36, 30, 0.22)",
             glow="rgba(255, 255, 255, 0.5)", on="#141312", soft="#34312D", solid="#141312", solidInk="#F4EEE4"),
}
# name, picture, light, where the label sits, where the work is in the picture (for the crop on a phone), what, who and when, alt
ROOMS = [("LinkAja", "linkaja", "day", "left", "68%", "The home screen, redesigned and co-led: three balance cards and 53 icons for 70M+ users.",
          "Product Design Lead, 2021 to 2023", "The LinkAja home screen on a phone, leaning on a concrete wall above a ledge, in daylight"),
         ("Komunal", "komunal", "day", "left", "64%", "The deposit flow. Completion went from about 43% to about 55%.",
          "Senior Manager, Product Design, 2024 to 2025", "The Komunal deposit screen on a phone, standing in the corner of two concrete walls, in daylight"),
         ("Restaurant OS", "kitchen", "night", "left", "47%", "The kitchen screen of a restaurant system.",
          "Lab", "A kitchen order screen standing in a lit niche in a dark concrete wall"),
         ("Space station", "crew", "night", "right", "29%", "The crew wall: one screen for a crew of seven.",
          "Lab", "A crew status screen leaning on a long concrete wall at night, seen from low down, with one warm light across the wall")]
REST = [("Dash", "Table, captain and back office apps for 30+ chains.", "Founder and director, 2016 to 2024"),
        ("Lumio", "A signage CMS for 150+ locations.", "VP of Design"),
        ("Chrona", "An AI-first social-planning app.", "Independent consultant, 2025 to now"),
        ("Decision desk", "A data-to-decision workflow for the people running a business.", "Independent consultant, 2025 to now"),
        ("Lab hardware", "An e-ink panel, shoe labels and a Garmin cockpit concept.", "Personal work"),
        ("Appsindo", "Apps for retail, F&B and entertainment brands.", "Lead UI/UX, 2011 to 2016")]


def glass(t, blur=22, r="24px"):     # goes with class g-<t>, which sets the colours; r is the corner, 999px for a pill
    return ("background: radial-gradient(260px circle at var(--lx, 24%) var(--ly, 0%), var(--glow), rgba(255, 255, 255, 0) 70%), var(--tint); "
            f"-webkit-backdrop-filter: blur({blur}px) saturate(1.3); backdrop-filter: blur({blur}px) saturate(1.3); "
            f"border: 1px solid var(--edge); box-shadow: inset 0 1px 0 var(--lip), 0 24px 60px var(--shade); border-radius: {r}; color: var(--on)")


def gvars(t):
    return "; ".join(f"--{k}: {v}" for k, v in G[t].items())


def at(f):     # a spot on the picture, f being the fraction from its top; holds when the window cuts the picture's top
    return f"calc(var(--H) - {1 - f:.3f} * var(--P))"


WIDEWORK = {"kitchen", "crew", "medic", "suit"}     # landscape screens: on a phone their picture is kept low and wide, so the screen is not cut


def stage(name, alt, px="50%", arrive=False):     # arrive: the whole picture comes into focus as the room scrolls in, like frosted glass clearing
    return f'''<div class="stage{" wide" if name in WIDEWORK else ""}" style="position: relative; width: 100%; height: var(--H); overflow: clip; background: #1A1918">
<img class="pic{" arrive" if arrive else ""}" src="{PICS[name]}" alt="{e(alt)}" style="--px: {px}; position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block">
</div>'''


def button(t, label, href, solid=True):
    B = "display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; font: 600 17px 'Hanken Grotesk', sans-serif; text-decoration: none; border-radius: 999px"
    if solid: return f'<a href="{href}" style="{B}; background: var(--solid); color: var(--solidInk); border: 1px solid var(--solid)">{label}</a>'
    return f'<a data-glass class="g-{t}" href="{href}" style="{B}; {glass(t, 22, "999px")}">{label}</a>'


def bar():
    L = "display: flex; align-items: center; min-height: 44px; padding: 0 14px; font-size: 17px; font-weight: 500; color: inherit; text-decoration: none"
    links = "\n".join(f'<a href="#{x.lower()}" style="{L}">{x}</a>' for x in ("Work", "Lab", "About", "Contact"))
    return f'''<div style="position: sticky; top: 0; z-index: 5; height: 0">
<nav data-glass class="g-night" aria-label="Main" style="position: absolute; left: 24px; right: 24px; top: 20px; padding: 6px 12px 6px 26px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 16px; {glass("night", 22, "32px")}">
<a href="#top" style="{L}; padding: 0; {H["name"]}">Denny Ryanto</a>
<div style="display: flex; flex-wrap: wrap">
{links}
</div>
</nav>
</div>'''


def hero():
    return f'''<header style="position: relative">
{stage("door", "An empty cast concrete wall at night. Warm light falls through a tall doorway on the right and across the floor", "80%")}
<h1 class="on-wall" style="--top: {at(.47)}; margin: 0; {H["hero"]}; color: #F4EEE4">Design leadership, measured in outcomes.</h1>
<div class="hero-plate">
<div data-glass class="g-night" style="box-sizing: border-box; padding: 24px 26px 26px; display: flex; flex-direction: column; gap: 18px; {glass("night")}">
<p style="margin: 0; font-size: 19px; line-height: 1.45">I lead product design and the transformations that make it stick.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px">
{button("night", "Walk in", "#work")}
{button("night", "Get in touch", "#contact", False)}
</div>
</div>
</div>
</header>'''


def room(name, pic, t, side, px, what, who, alt):
    return f'''<section id="{name.lower().replace(" ", "-")}" style="position: relative; margin-top: clamp(48px, 8cqw, 120px)">
{stage(pic, alt, px, True)}
<div class="label label-{side}">
<div data-glass class="g-{t}" style="box-sizing: border-box; padding: 24px 26px 26px; {glass(t)}">
<h2 style="margin: 0; {H["label"]}">{name}</h2>
<p style="margin: 12px 0 0; font-size: 19px; line-height: 1.45">{e(what)}</p>
<p style="margin: 8px 0 18px; font-size: 16px; line-height: 1.4; color: var(--soft)">{e(who)}</p>
{button(t, "Enter this room", "#" + pic)}
</div>
</div>
</section>'''


def page():
    rooms = "\n".join(room(*r) for r in ROOMS)
    rest = "\n".join(f'''<a href="#{n.lower().replace(" ", "-")}" style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: 22px 0; border-top: 1px solid {RULE}; color: inherit; text-decoration: none">
<span style="flex: 1 1 260px; {H["row"]}">{n}</span>
<span style="flex: 2 1 320px; font-size: 20px; line-height: 1.4">{e(what)}</span>
<span style="flex: 1 1 240px; font-size: 18px; line-height: 1.4; color: {MUTED}">{e(who)}</span>
</a>''' for n, what, who in REST)
    PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {PAGE}; color: {INK}; {SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw)">
{bar()}
{hero()}
<div id="about" style="{PAD}; padding-top: clamp(64px, 9cqw, 136px); padding-bottom: clamp(16px, 3cqw, 40px)">
<p style="margin: 0; max-width: 1040px; font-weight: 300; font-size: clamp(26px, 2.9cqw, 42px); line-height: 1.25; letter-spacing: -0.01em">Across fintech, enterprise and consumer platforms I have turned design strategy into P&amp;L results and rebuilt how teams design, plan and ship: lower cost to serve, higher conversion, and platforms used by tens of millions.</p>
</div>
<div id="work">
{rooms}
</div>
<div id="lab" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: 40px">
<h2 style="margin: 0 0 28px; {H["h2"]}">More rooms</h2>
{rest}
</div>
<footer id="contact" style="{PAD}; padding-top: clamp(64px, 8cqw, 120px); padding-bottom: clamp(64px, 8cqw, 120px); display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 32px">
<p style="margin: 0; max-width: 860px; {H["big"]}">Product and AI design consultant, Jakarta.</p>
<div class="g-night">{button("night", "Get in touch", "#contact")}</div>
</footer>
</div>'''


LOGIC = r'''class Component extends DCLogic {
renderVals() {
if (!this.h) {
this.h = { move: (e) => {
if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
const root = e.currentTarget, x = e.clientX, y = e.clientY;
if (this.raf) return;
this.raf = requestAnimationFrame(() => {
this.raf = 0;
root.querySelectorAll('[data-glass]').forEach((el) => {
const r = el.getBoundingClientRect();
if (r.bottom < -200 || r.top > window.innerHeight + 200) return;
const k = r.width ? el.offsetWidth / r.width : 1;
el.style.setProperty('--lx', Math.round((x - r.left) * k) + 'px');
el.style.setProperty('--ly', Math.round((y - r.top) * k) + 'px');
});
});
} };
}
return { move: this.h.move };
}
}'''
STYLE = f"""<style>
body{{margin:0}}
.g-night{{{gvars("night")}}}
.g-day{{{gvars("day")}}}
a{{color:inherit}}a:hover{{color:inherit;text-decoration:underline}}
a:focus-visible{{outline:2px solid currentColor;outline-offset:3px}}
.pic{{object-position:50% 100%}}
.on-wall{{position:absolute;left:clamp(24px,6.7%,96px);top:var(--top);width:58%}}
.hero-plate{{position:absolute;left:clamp(24px,6.7%,96px);bottom:clamp(20px,2.6cqw,40px);width:clamp(320px,36%,500px)}}
.label{{position:absolute;bottom:clamp(20px,2.6cqw,40px);width:clamp(300px,30%,420px)}}
.label-left{{left:clamp(24px,6.7%,96px)}}.label-right{{right:clamp(24px,6.7%,96px)}}
@container (max-width: 820px){{
.pic{{object-position:var(--px) 100%}}
.on-wall{{position:static;width:auto;padding:28px 24px 0}}
.hero-plate,.label{{position:static;width:auto;padding:20px 24px 0}}
.label .g-day{{{gvars("night")}}}
}}
@container (max-width: 600px){{
.stage.wide{{height:80cqw !important}}
}}
@supports (animation-timeline: view()){{
@media (prefers-reduced-motion: no-preference){{
.pic.arrive{{animation:arrive linear both;animation-timeline:view();animation-range:entry 0% entry 78%;will-change:filter,transform}}
}}
}}
@keyframes arrive{{from{{filter:blur(30px) brightness(.62) saturate(.8);transform:scale(1.09)}}60%{{filter:blur(7px) brightness(.9) saturate(.95);transform:scale(1.03)}}to{{filter:blur(0) brightness(1) saturate(1);transform:scale(1)}}}}
@media (prefers-reduced-motion: reduce){{*{{transition:none !important}}}}
</style>"""


def doc(plain=False, b=None, title="The doorway", key="Landing.dc.html"):
    b = b or page()
    if plain:
        b = b.replace(' onPointerMove="{{ move }}"', "").replace('src="/_blob/', 'src="blob/')
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title}</title>\n{LINKTAG}\n{STYLE}\n</head>\n<body>\n{b}\n</body>\n</html>\n'
    props = json.dumps({"$preview": {"width": 1440, "height": SIZES.get(key, 6400)}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{LINKTAG}
{STYLE}
</helmet>
{b}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{LOGIC}
</script>
</body>
</html>
'''


if __name__ == "__main__":
    open(os.path.join(HERE, "project", "Landing.dc.html"), "w").write(doc())
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(HERE, "_plain", "Landing.html"), "w").write(doc(True))
    print("Landing.dc.html", SIZES.get("Landing.dc.html", 6400))
