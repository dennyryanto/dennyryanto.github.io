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


R = {"s": "8px", "m": "12px", "l": "16px"}     # corners: small parts and pictures, controls and bars, cards and frames


def glass(t, blur=22, r=R["l"]):     # goes with class g-<t>, which sets the colours; r is the corner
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


# an arrow says where a press leads: go, further into the site; back, to where you came from; down, further down this page; out, away from the site
IC = {"go": "M7.5 4.5 13 10l-5.5 5.5", "back": "M12.5 4.5 7 10l5.5 5.5", "down": "M10 4v12M5 11l5 5 5-5", "out": "M6 14 14 6M7.5 6H14v6.5"}


def icon(k):
    return f'<svg class="ic ic-{k}" viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IC[k]}"/></svg>'


def button(t, label, href, solid=True, ic="go"):
    """Two of the three kinds of button. solid: the one main action of a screen, filled, with its arrow after the label.
       Otherwise an inline action: the words and an arrow, with no box. A back arrow goes before the words."""
    inner = f"{icon(ic)}<span>{label}</span>" if ic == "back" else f"<span>{label}</span>{icon(ic)}"
    return f'<a class="{"btn" if solid else "lnk"}{" lead" if ic == "back" else ""}" href="{href}">{inner}</a>'


def cell(label, href, ic="go", note=""):     # the third kind: a row with its arrow at the far end, alone or in a list
    n = f'<span class="cell-note">{note}</span>' if note else ""
    return f'<a class="cell" href="{href}"><span>{label}</span>{n}{icon(ic)}</a>'


def bar(kind="home", links=None, right=None):
    """Three pieces on one line: the name, the links with the current one marked, and one or two actions. kind is home or project;
       when the window is too narrow for all three, the links drop to the foot of the window as a dock.
       links: (label, href) in order, link i is marked while the section with class c<i> is in the middle of the window."""
    links = links or [("Work", "#work"), ("Lab", "#lab"), ("About", "#about"), ("Contact", "#contact")]
    right = right or [("Get in touch", "#contact", True)]
    a = "\n".join(f'<a class="s{i}" href="{h}">{x}</a>' for i, (x, h) in enumerate(links))
    r = "\n".join(f'<a class="bar-do{"" if solid else " bar-quiet g-night"}"{"" if solid else " data-glass"} href="{h}" style="{"" if solid else glass("night", 22, R["m"])}">{"" if solid else icon("back")}<span>{x}</span>{icon("go") if solid else ""}</a>' for x, h, solid in right)
    return f'''<div class="bar-at" style="position: sticky; top: 0; z-index: 5; height: 0">
<div class="bar bar-{kind}">
<a data-glass class="g-night bar-name" href="#top" style="{glass("night", 22, R["m"])}; {H["name"]}">Denny Ryanto</a>
<nav data-glass class="g-night bar-links" aria-label="{"Main" if kind == "home" else "Parts of this project"}" style="{glass("night", 22, R["m"])}">
{a}
</nav>
<div class="bar-right g-night">
{r}
</div>
</div>
</div>'''


def hero():
    return f'''<header style="position: relative">
{stage("door", "An empty cast concrete wall at night. Warm light falls through a tall doorway on the right and across the floor", "80%")}
<h1 class="on-wall" style="--top: {at(.47)}; margin: 0; {H["hero"]}; color: #F4EEE4">Design leadership, measured in outcomes.</h1>
<div class="hero-plate">
<div data-glass class="g-night" style="box-sizing: border-box; padding: 24px 26px 26px; display: flex; flex-direction: column; gap: 18px; {glass("night")}">
<p style="margin: 0; font-size: 19px; line-height: 1.45">I lead product design and the transformations that make it stick.</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 4px 28px">
{button("night", "Walk in", "#work", True, "down")}
{button("night", "Get in touch", "#contact", False)}
</div>
</div>
</div>
</header>'''


def room(name, pic, t, side, px, what, who, alt):
    return f'''<section id="{name.lower().replace(" ", "-")}" style="position: relative; margin-top: clamp(48px, 8cqw, 120px)">
{stage(pic, alt, px, True)}
<div class="label label-{side}">
<div data-glass class="g-{t} card-foot" style="box-sizing: border-box; padding: 24px 26px 0; {glass(t)}">
<h2 style="margin: 0; {H["label"]}">{name}</h2>
<p style="margin: 12px 0 0; font-size: 19px; line-height: 1.45">{e(what)}</p>
<p style="margin: 8px 0 20px; font-size: 16px; line-height: 1.4; color: var(--soft)">{e(who)}</p>
{cell("Enter this room", "#" + pic)}
</div>
</div>
</section>'''


def page():
    rooms = "\n".join(room(*r) for r in ROOMS)
    rest = "\n".join(f'''<a class="rest-row" href="#{n.lower().replace(" ", "-")}" style="position: relative; display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: 22px 44px 22px 0; border-top: 1px solid {RULE}; color: inherit; text-decoration: none">
<span style="flex: 1 1 260px; {H["row"]}">{n}</span>
<span style="flex: 2 1 320px; font-size: 20px; line-height: 1.4">{e(what)}</span>
<span style="flex: 1 1 240px; font-size: 18px; line-height: 1.4; color: {MUTED}">{e(who)}</span>
{icon("go")}
</a>''' for n, what, who in REST)
    PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {PAGE}; color: {INK}; {SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw); timeline-scope: --c0, --c1, --c2, --c3">
{bar()}
{hero()}
<div id="about" class="c2" style="{PAD}; padding-top: clamp(64px, 9cqw, 136px); padding-bottom: clamp(16px, 3cqw, 40px)">
<p style="margin: 0; max-width: 1040px; font-weight: 300; font-size: clamp(26px, 2.9cqw, 42px); line-height: 1.25; letter-spacing: -0.01em">Across fintech, enterprise and consumer platforms I have turned design strategy into P&amp;L results and rebuilt how teams design, plan and ship: lower cost to serve, higher conversion, and platforms used by tens of millions.</p>
</div>
<div id="work" class="c0">
{rooms}
</div>
<div id="lab" class="c1" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: 40px">
<h2 style="margin: 0 0 28px; {H["h2"]}">More rooms</h2>
{rest}
</div>
<footer id="contact" class="c3" style="{PAD}; min-height: min(60vh, 640px); padding-top: clamp(64px, 8cqw, 120px); padding-bottom: clamp(64px, 8cqw, 120px); display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 32px">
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
.bar{{position:absolute;left:24px;right:24px;top:20px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:12px;pointer-events:none}}
.bar > *{{pointer-events:auto}}
.bar a{{text-decoration:none}}.bar a:hover{{text-decoration:none}}
.bar-name{{justify-self:start;box-sizing:border-box;display:flex;align-items:center;height:48px;padding:0 18px;white-space:nowrap}}
.bar-links{{box-sizing:border-box;display:flex;gap:2px;padding:4px;max-width:100%;overflow-x:auto;scrollbar-width:none}}
.bar-links::-webkit-scrollbar{{display:none}}
.bar-links a{{flex:none;display:flex;align-items:center;height:38px;padding:0 14px;border-radius:{R["s"]};font-size:16px;font-weight:500;white-space:nowrap}}
.bar-links a:hover{{background:rgba(255,255,255,.1)}}
.bar-right{{justify-self:end;display:flex;gap:8px}}
.bar-do{{box-sizing:border-box;display:flex;align-items:center;gap:6px;height:48px;padding:0 12px 0 18px;border-radius:{R["m"]};font-size:16px;font-weight:600;white-space:nowrap;background:var(--solid);color:var(--solidInk);border:1px solid var(--solid)}}
.bar-do.bar-quiet{{padding:0 18px 0 10px}}
.bar-do .ic{{width:18px;height:18px}}
.ic{{flex:none;transition:transform .18s ease-out}}
a:hover > .ic-go{{transform:translateX(3px)}}a:hover > .ic-back{{transform:translateX(-3px)}}a:hover > .ic-down{{transform:translateY(3px)}}a:hover > .ic-out{{transform:translate(2px,-2px)}}
.btn,.lnk,.cell{{box-sizing:border-box;align-items:center;font:600 17px 'Hanken Grotesk',sans-serif;text-decoration:none}}
.btn:hover,.lnk:hover,.cell:hover,.rest-row:hover{{text-decoration:none}}
.btn{{display:inline-flex;gap:10px;min-height:48px;padding:0 14px 0 20px;border-radius:{R["m"]};background:var(--solid);color:var(--solidInk)}}
.btn:hover{{color:var(--solidInk)}}
.lnk{{display:inline-flex;gap:6px;min-height:44px;padding:0 8px 0 12px;margin:0 -8px 0 -12px;border-radius:{R["s"]}}}
.lnk.lead{{padding:0 12px 0 6px;margin:0 -12px 0 -6px}}
.lnk:hover,.cell:hover{{background:rgba(128,128,128,.16)}}
.cell{{display:flex;gap:12px;min-height:56px;border-top:1px solid var(--edge, rgba(255,255,255,.14))}}
.cell .ic{{margin-left:auto}}
.cell-note{{margin-left:auto;font-weight:400;color:var(--soft)}}.cell-note + .ic{{margin-left:0}}
.card-foot > .cell{{margin:0 -26px;padding:0 20px 0 26px;border-radius:0 0 15px 15px}}
.rest-row > .ic{{position:absolute;right:4px;top:26px;color:{MUTED}}}
.rest-row:hover{{background:rgba(255,255,255,.04)}}
.bar-do:hover{{color:var(--solidInk)}}.bar-quiet:hover{{color:var(--on)}}
.c0{{view-timeline-name:--c0}}.c1{{view-timeline-name:--c1}}.c2{{view-timeline-name:--c2}}.c3{{view-timeline-name:--c3}}.c4{{view-timeline-name:--c4}}
.c0,.c1,.c2,.c3,.c4{{view-timeline-axis:block;view-timeline-inset:46% 46%}}
@supports (animation-timeline: view()){{
@media (max-height: 2400px){{
.bar-links .s0{{animation:spy linear;animation-timeline:--c0}}.bar-links .s1{{animation:spy linear;animation-timeline:--c1}}.bar-links .s2{{animation:spy linear;animation-timeline:--c2}}.bar-links .s3{{animation:spy linear;animation-timeline:--c3}}.bar-links .s4{{animation:spy linear;animation-timeline:--c4}}
}}
}}
@keyframes spy{{from,to{{background:var(--solid);color:var(--solidInk)}}}}
@container (max-width: 720px){{
.bar-home{{left:12px;right:12px;top:12px;grid-template-columns:1fr auto}}
.bar-home .bar-links{{position:absolute;left:50%;transform:translateX(-50%);top:calc(min(100vh, 215cqw) - 84px);max-width:calc(100cqw - 24px)}}
.bar-home .bar-links a{{height:44px}}
}}
@container (max-width: 1120px){{
.bar-project{{left:12px;right:12px;top:12px;grid-template-columns:1fr auto}}
.bar-project .bar-links{{position:absolute;left:50%;transform:translateX(-50%);top:calc(min(100vh, 215cqw) - 84px);max-width:calc(100cqw - 24px)}}
.bar-project .bar-links a{{height:44px}}
}}
@container (max-width: 520px){{
.bar-project .bar-quiet{{display:none}}
.bar-project .bar-links a{{padding:0 8px;font-size:14px}}
}}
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
        b = b.replace(' onPointerMove="{{ move }}"', "").replace('src="/_blob/', 'src="blob/').replace('url(/_blob/', 'url(blob/')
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
