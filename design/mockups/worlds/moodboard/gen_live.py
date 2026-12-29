#!/usr/bin/env python3
"""Writes LiveGlass.dc.html: a page mock where the room is a picture and the glass is live interface.
   usage: gen_live.py [plain]   (plain also writes _plain/Live-night.html and Live-day.html, with the holes filled in, to look at locally)"""
import json, sys, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REN = json.load(open(os.path.join(HERE, "renders.json")))
SIZES = json.load(open(os.path.join(HERE, "sizes.json"))) if os.path.exists(os.path.join(HERE, "sizes.json")) else {}
W, FILE = 1440, "LiveGlass.dc.html"
NIGHT = REN.get("gallery", {}).get("phone", "/_blob/night")
DAY = REN.get("galleryday", {}).get("phone", "/_blob/day")
FONTS = "family=Anybody:wdth,wght@50..150,100..900&amp;family=Hanken+Grotesk:wght@300..700"
EASE = "cubic-bezier(.7, 0, .2, 1)"
BAND = 6      # the fluted strip's width, in percent of the picture

# what changes between night and day; the logic class returns the same keys
STATE = {
 "night": dict(pageBg="#0D0D0E", pageInk="#F1E9DD", pageMuted="#A69E93", rule="#2B2927", ink="#F4EEE4", muted="#CFC7BB",
               tint="rgba(16, 15, 14, 0.46)", edge="rgba(255, 255, 255, 0.16)", lip="rgba(255, 255, 255, 0.22)", shade="rgba(0, 0, 0, 0.4)",
               glow="rgba(255, 255, 255, 0.12)", clip="3%", bandLeft="94%", label="See it by day", pressed="false"),
 "day": dict(pageBg="#E9E7E2", pageInk="#141312", pageMuted="#55514B", rule="#C9C5BD", ink="#141312", muted="#34312D",
             tint="rgba(255, 255, 255, 0.6)", edge="rgba(255, 255, 255, 0.7)", lip="rgba(255, 255, 255, 0.9)", shade="rgba(40, 36, 30, 0.22)",
             glow="rgba(255, 255, 255, 0.5)", clip="97%", bandLeft="0%", label="See it at night", pressed="true"),
}
DEFAULTS = dict(blur="22px", bandShow="flex")


def body():
    GLASS = ("background: radial-gradient(260px circle at var(--lx, 24%) var(--ly, 0%), {{glow}}, rgba(255, 255, 255, 0) 70%), {{tint}}; "
             "-webkit-backdrop-filter: blur({{blur}}) saturate(1.3); backdrop-filter: blur({{blur}}) saturate(1.3); "
             "border: 1px solid {{edge}}; box-shadow: inset 0 1px 0 {{lip}}, 0 24px 60px {{shade}}; border-radius: 4px; color: {{ink}}; "
             f"transition: background-color 0.9s {EASE}, color 0.9s {EASE}, border-color 0.9s {EASE}, box-shadow 0.9s {EASE}")
    LINK = "display: flex; align-items: center; min-height: 44px; padding: 0 14px; font-size: 17px; font-weight: 500; color: inherit; text-decoration: none"
    flute = ("flex: 1 1 0; -webkit-backdrop-filter: blur(9px) brightness(1.06); backdrop-filter: blur(9px) brightness(1.06); "
             "background: linear-gradient(90deg, rgba(255, 255, 255, 0.26) 0%, rgba(255, 255, 255, 0.05) 26%, rgba(0, 0, 0, 0.08) 68%, rgba(0, 0, 0, 0.26) 100%)")
    flutes = "\n".join(f'<div style="{flute}"></div>' for _ in range(7))
    return f'''<div style="width: 100%; background: {{{{pageBg}}}}; color: {{{{pageInk}}}}; font-family: 'Hanken Grotesk', sans-serif; transition: background-color 0.9s {EASE}, color 0.9s {EASE}">
<div onPointerMove="{{{{ light }}}}" style="display: grid; position: relative; overflow: hidden">
<div style="grid-area: 1 / 1; position: relative; width: 100%; aspect-ratio: 16 / 10; min-height: 520px; overflow: hidden; background: #1A1918">
<img src="{DAY}" alt="The LinkAja home screen on a phone, leaning on a cast concrete wall in daylight" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block">
<img src="{NIGHT}" alt="The same phone and wall at night, lit by one warm light from the left" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; clip-path: inset(0 {{{{clip}}}} 0 0); transition: clip-path 1.1s {EASE}">
<div aria-hidden="true" style="position: absolute; top: 0; bottom: 0; left: {{{{bandLeft}}}}; width: {BAND}%; display: {{{{bandShow}}}}; transition: left 1.1s {EASE}; box-shadow: 0 0 40px rgba(0, 0, 0, 0.25)">
{flutes}
</div>
</div>
<div style="grid-area: 2 / 1; padding-bottom: clamp(0px, calc((700px - 100%) * 999), 340px)"></div>
<nav data-glass aria-label="Main" style="grid-area: 1 / 1; align-self: start; position: relative; margin: 24px; padding: 4px 10px 4px 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 16px; {GLASS}">
<a href="#top" style="{LINK}; padding: 0; font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 600; font-size: 18px">Denny Ryanto</a>
<div style="display: flex; flex-wrap: wrap">
<a href="#work" style="{LINK}">Work</a>
<a href="#lab" style="{LINK}">Lab</a>
<a href="#about" style="{LINK}">About</a>
<a href="#contact" style="{LINK}">Contact</a>
</div>
</nav>
<div style="grid-area: 1 / 1 / 3 / 2; align-self: end; position: relative; display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px; padding: 0 calc({BAND}% + clamp(12px, 2.2%, 32px)) 40px">
<div data-glass style="box-sizing: border-box; width: clamp(260px, 30%, 420px); padding: 28px 30px 30px; {GLASS}">
<h1 style="margin: 0; font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 500; font-size: 34px; line-height: 1.08">LinkAja home</h1>
<p style="margin: 16px 0 0; font-size: 19px; line-height: 1.45">Home redesign, co-led. Three balance cards and 53 icons for 70M+ users.</p>
<p style="margin: 18px 0 0; font-size: 16px; line-height: 1.4; color: {{{{muted}}}}; transition: color 0.9s {EASE}">Product Design Lead, 2021 to 2023</p>
</div>
<button data-glass type="button" aria-pressed="{{{{pressed}}}}" onClick="{{{{ flip }}}}" style="min-height: 52px; padding: 0 24px; font: 600 17px 'Hanken Grotesk', sans-serif; cursor: pointer; {GLASS}">{{{{label}}}}</button>
</div>
</div>
<div id="work" style="box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding: 72px clamp(24px, 6%, 96px) 96px; display: flex; flex-wrap: wrap; gap: 32px 64px">
<h2 style="flex: 1 1 300px; margin: 0; font-family: 'Anybody', sans-serif; font-stretch: 135%; font-weight: 500; font-size: 44px; line-height: 1.08">Home, and help inside the app</h2>
<div style="flex: 2 1 420px; display: flex; flex-direction: column; gap: 18px; max-width: 760px">
<p style="margin: 0; font-size: 24px; line-height: 1.45">I led product design at LinkAja from 2021 to 2023. The home redesign was co-led, with three balance cards and 53 icons for 70M+ users.</p>
<p style="margin: 0; font-size: 24px; line-height: 1.45; color: {{{{pageMuted}}}}; transition: color 0.9s {EASE}">About 72 of 100 support cases were solved in the app, and customer service cost fell by up to 80%.</p>
</div>
</div>
</div>'''


LOGIC = r'''class Component extends DCLogic {
renderVals() {
const day = !!(this.state && this.state.day);
if (!this.h) {
this.h = {
flip: () => this.setState({ day: !(this.state && this.state.day) }),
light: (e) => {
if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
const root = e.currentTarget, x = e.clientX, y = e.clientY;
if (this.raf) return;
this.raf = requestAnimationFrame(() => {
this.raf = 0;
root.querySelectorAll('[data-glass]').forEach((el) => {
const r = el.getBoundingClientRect();
const k = r.width ? el.offsetWidth / r.width : 1;
el.style.setProperty('--lx', Math.round((x - r.left) * k) + 'px');
el.style.setProperty('--ly', Math.round((y - r.top) * k) + 'px');
});
});
}
};
}
const S = __STATE__;
const blur = Math.max(0, Math.min(48, Number(this.props.blur ?? 22)));
const flutes = this.props.flutes ?? true;
return Object.assign({}, day ? S.day : S.night, { blur: blur + 'px', bandShow: flutes ? 'flex' : 'none', flip: this.h.flip, light: this.h.light });
}
}'''

STYLE = ("<style>\nbody{margin:0}\na{color:inherit}a:hover{color:inherit;text-decoration:underline}\n"
         "button:focus-visible,a:focus-visible{outline:2px solid currentColor;outline-offset:3px}\n"
         "@media (prefers-reduced-motion: reduce){*{transition:none !important}}\n</style>")
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'


def page(h):
    props = json.dumps({"blur": {"editor": "range", "default": 22, "min": 0, "max": 48, "step": 1, "unit": "px", "section": "Glass"},
                        "flutes": {"editor": "boolean", "default": True, "section": "Glass"},
                        "$preview": {"width": W, "height": h}})
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Live glass over the concrete room</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{LINKTAG}
{STYLE}
</helmet>
{body()}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{LOGIC.replace("__STATE__", json.dumps(STATE))}
</script>
</body>
</html>
'''


def plain(which):
    vals = dict(STATE[which], **DEFAULTS)
    b = re.sub(r"\{\{\s*(\w+)\s*\}\}", lambda m: vals.get(m.group(1), ""), body())
    b = b.replace('src="/_blob/', 'src="blob/').replace(' onPointerMove=""', "").replace(' onClick=""', "")
    return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Live glass</title>\n{LINKTAG}\n{STYLE}\n</head>\n<body>\n{b}\n</body>\n</html>\n'


h = SIZES.get(FILE, 1300)
os.makedirs(os.path.join(HERE, "project"), exist_ok=True)
open(os.path.join(HERE, "project", FILE), "w").write(page(h))
if len(sys.argv) > 1 and sys.argv[1] == "plain":
    os.makedirs(os.path.join(HERE, "_plain"), exist_ok=True)
    for w in ("night", "day"):
        open(os.path.join(HERE, "_plain", f"Live-{w}.html"), "w").write(plain(w))
print(FILE, W, h)
