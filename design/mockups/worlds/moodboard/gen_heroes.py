#!/usr/bin/env python3
"""Writes the landing page studies for the gallery room with live glass: four hero pages and the board of references.
   usage: gen_heroes.py [plain]   (plain also writes _plain/<name>.html, with the handler holes removed, to look at locally)"""
import json, sys, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
REN = json.load(open(os.path.join(HERE, "renders.json")))
SIZES = json.load(open(os.path.join(HERE, "sizes.json"))) if os.path.exists(os.path.join(HERE, "sizes.json")) else {}
REFS = json.load(open(os.path.join(HERE, "hero_refs.json"))) if os.path.exists(os.path.join(HERE, "hero_refs.json")) else {}
e = html.escape
PIC = {k: REN.get(a, {}).get(b, f"/_blob/{a}-{b}") for k, (a, b) in dict(
    rowN=("hall", "row"), rowD=("hallday", "row"), emptyD=("hallday", "empty"), phoneN=("gallery", "phone")).items()}
FONTS = ("family=Anybody:wdth,wght@50..150,100..900&amp;family=Archivo:wdth,wght@62..125,100..900"
         "&amp;family=Hanken+Grotesk:wght@300..700&amp;family=Instrument+Serif")
LINKTAG = f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS}&amp;display=swap">'
SANS = "font-family: 'Hanken Grotesk', sans-serif"
WIDE = "font-family: 'Anybody', sans-serif; font-stretch: 135%"
HEAVY = "font-family: 'Archivo', sans-serif; font-stretch: 125%; font-weight: 800"
SERIF = "font-family: 'Instrument Serif', serif; font-weight: 400"
T = {  # one glass recipe for night, one for day
 "night": dict(page="#0D0D0E", ink="#F1E9DD", muted="#A69E93", rule="#2B2927", on="#F4EEE4", onMuted="#CFC7BB",
               tint="rgba(16, 15, 14, 0.46)", edge="rgba(255, 255, 255, 0.16)", lip="rgba(255, 255, 255, 0.22)", shade="rgba(0, 0, 0, 0.4)",
               glow="rgba(255, 255, 255, 0.12)", solid="#F1E9DD", solidInk="#141312"),
 "day": dict(page="#E9E7E2", ink="#141312", muted="#55514B", rule="#C9C5BD", on="#141312", onMuted="#34312D",
             tint="rgba(255, 255, 255, 0.6)", edge="rgba(255, 255, 255, 0.7)", lip="rgba(255, 255, 255, 0.9)", shade="rgba(40, 36, 30, 0.22)",
             glow="rgba(255, 255, 255, 0.5)", solid="#141312", solidInk="#F4EEE4"),
}
LEDE = "I lead product design and the transformations that make it stick, across fintech, enterprise and consumer platforms."
WORK = [("LinkAja", "Product Design Lead", "2021 to 2023", "Home redesign for 70M+ users, and help inside the app."),
        ("Komunal", "Senior Manager, Product Design", "2024 to 2025", "Deposit completion from about 43% to about 55%."),
        ("Dash", "Founder and director", "2016 to 2024", "Table, captain and back office apps for 30+ chains."),
        ("Lumio", "VP of Design", "", "A signage CMS for 150+ locations."),
        ("Lab", "Personal work", "", "Restaurant OS, a space station crew wall and an e-ink panel.")]


def glass(t, blur=22, tint=None, edge=None):
    c = T[t]
    return (f"background: radial-gradient(260px circle at var(--lx, 24%) var(--ly, 0%), {c['glow']}, rgba(255, 255, 255, 0) 70%), {tint or c['tint']}; "
            f"-webkit-backdrop-filter: blur({blur}px) saturate(1.3); backdrop-filter: blur({blur}px) saturate(1.3); "
            f"border: 1px solid {edge or c['edge']}; box-shadow: inset 0 1px 0 {c['lip']}, 0 24px 60px {c['shade']}; border-radius: 4px; color: {c['on']}")


def bar(t, name=WIDE + "; font-weight: 600; font-size: 18px"):
    L = "display: flex; align-items: center; min-height: 44px; padding: 0 14px; font-size: 17px; font-weight: 500; color: inherit; text-decoration: none"
    links = "\n".join(f'<a href="#{x.lower()}" style="{L}">{x}</a>' for x in ("Work", "Lab", "About", "Contact"))
    return f'''<nav data-glass aria-label="Main" style="grid-area: 1 / 1; align-self: start; position: relative; margin: 24px; padding: 4px 10px 4px 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 16px; {SANS}; {glass(t, 22, "rgba(16, 15, 14, 0.6)" if t == "night" else None)}">
<a href="#top" style="{L}; padding: 0; {name}">Denny Ryanto</a>
<div style="display: flex; flex-wrap: wrap">
{links}
</div>
</nav>'''


def buttons(t):
    c = T[t]; B = f"display: inline-flex; align-items: center; min-height: 52px; padding: 0 24px; font: 600 17px 'Hanken Grotesk', sans-serif; text-decoration: none; border-radius: 4px"
    return f'''<div style="display: flex; flex-wrap: wrap; gap: 12px">
<a href="#work" style="{B}; background: {c['solid']}; color: {c['solidInk']}; border: 1px solid {c['solid']}">See the work</a>
<a data-glass href="#contact" style="{B}; {glass(t)}">Get in touch</a>
</div>'''


def stage(src, alt):
    # --H is the height of the hero: 16:10, but never taller than the window, and never so short that more than an eighth of the
    # picture is lost. --P is the height the picture is drawn at. The picture is pinned to the floor, so anything placed with
    # at(f) stays at the same spot of the picture, f being the fraction from its top.
    return f'''<div style="grid-area: 1 / 1; position: relative; width: 100%; height: var(--H); overflow: hidden; background: #1A1918">
<img src="{src}" alt="{e(alt)}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 100%; display: block">
</div>'''


def at(f):
    return f"calc(var(--H) - {1 - f:.3f} * var(--P))"


def spacer(*steps):     # (page width, px): below that width the dock hangs this much further below the picture
    drop = " + ".join(f"clamp(0px, calc(({w}px - 100%) * 999), {px}px)" for w, px in steps)
    return f'<div style="grid-area: 2 / 1; padding-bottom: calc({drop})"></div>'


def hero(t, inner, least="55cqw"):     # least: how short the window may make the hero
    c = T[t]
    return f'''<div id="top" style="width: 100%; background: {c['page']}; color: {c['ink']}; {SANS}; container-type: inline-size">
<div onPointerMove="{{{{ move }}}}" style="display: grid; position: relative; overflow: hidden; --H: clamp(max(560px, {least}), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw)">
{inner}
</div>'''


def worklist(t, face=WIDE + "; font-weight: 500; font-size: 30px"):
    c = T[t]
    rows = "\n".join(f'''<a href="#{n.lower()}" style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: 22px 0; border-top: 1px solid {c['rule']}; color: inherit; text-decoration: none">
<span style="flex: 1 1 220px; {face}; line-height: 1.1">{n}</span>
<span style="flex: 2 1 320px; font-size: 20px; line-height: 1.4">{e(what)}</span>
<span style="flex: 1 1 240px; font-size: 18px; line-height: 1.4; color: {c['muted']}">{e(role)}{", " + yrs if yrs else ""}</span>
</a>''' for n, role, yrs, what in WORK)
    return f'''<div id="work" style="box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding: 72px clamp(24px, 6%, 96px) 96px">
<h2 style="margin: 0 0 28px; font-size: 20px; font-weight: 600; line-height: 1.3">Selected work</h2>
{rows}
</div>'''


def intro(t, head, face):
    c = T[t]
    return f'''<div id="about" style="box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding: 80px clamp(24px, 6%, 96px) 104px; display: flex; flex-wrap: wrap; gap: 32px 64px">
<h2 style="flex: 1 1 300px; margin: 0; {face}; font-size: 44px; line-height: 1.05">{head}</h2>
<div style="flex: 2 1 420px; max-width: 760px; display: flex; flex-direction: column; gap: 28px">
<p style="margin: 0; font-size: 24px; line-height: 1.45">I lead product design and the transformations that make it stick. Across fintech, enterprise and consumer platforms I have turned design strategy into P&amp;L results and rebuilt how teams design, plan and ship.</p>
{buttons(t)}
</div>
</div>'''


# ---------------------------------------------------------------- A: the title wall
def hero_a():
    t = "night"
    inner = f'''{stage(PIC["rowN"], "Four works lean in a row on a cast concrete wall at night: the Komunal and LinkAja apps on phones, a kitchen screen and a crew wall screen")}
{spacer((1000, 110), (700, 190))}
<h1 style="grid-area: 1 / 1; align-self: start; position: relative; margin: {at(.278)} 6% 0 clamp(24px, 16.6%, 240px); {WIDE}; font-weight: 500; font-size: clamp(30px, 4.3cqw, 64px); line-height: 1.04; color: #F4EEE4">Design leadership, measured in outcomes.</h1>
{bar(t)}
<div style="grid-area: 1 / 1 / 3 / 2; align-self: end; position: relative; padding: 0 clamp(16px, 11.6%, 168px) clamp(20px, 2.6cqw, 40px)">
<div data-glass style="box-sizing: border-box; padding: 20px 24px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 40px; {glass(t)}">
<p style="flex: 1 1 380px; margin: 0; max-width: 640px; font-size: 19px; line-height: 1.45">{LEDE}</p>
{buttons(t)}
</div>
</div>'''
    return hero(t, inner) + "\n" + worklist(t) + "\n</div>"


# ---------------------------------------------------------------- B: type behind glass
def hero_b():
    t = "day"; n, w = 12, 13
    flute = ("flex: 1 1 0; -webkit-backdrop-filter: blur(7px) brightness(1.05); backdrop-filter: blur(7px) brightness(1.05); "
             "background: linear-gradient(90deg, rgba(255, 255, 255, 0.34) 0%, rgba(255, 255, 255, 0.06) 26%, rgba(0, 0, 0, 0.05) 68%, rgba(0, 0, 0, 0.2) 100%)")
    flutes = "\n".join(f'<div style="{flute}"></div>' for _ in range(n))
    inner = f'''{stage(PIC["emptyD"], "An empty cast concrete wall in daylight, with the sun's edge crossing it")}
{spacer((1100, 300))}
<h1 style="grid-area: 1 / 1; align-self: start; position: relative; margin: {at(.248)} 6% 0 6%; {HEAVY}; font-size: clamp(44px, 7.7cqw, 110px); line-height: 0.92; letter-spacing: -0.01em; color: #141312">Design leadership, measured in outcomes.</h1>
<div aria-hidden="true" style="grid-area: 1 / 1; position: relative; pointer-events: none">
<div data-band="{w}" style="position: absolute; top: 0; bottom: 0; left: 44%; width: {w}%; display: flex; box-shadow: 0 0 40px rgba(0, 0, 0, 0.18); transition: left 0.5s cubic-bezier(.2, .7, .2, 1)">
{flutes}
</div>
</div>
{bar(t, HEAVY + "; font-size: 18px")}
<div style="grid-area: 1 / 1 / 3 / 2; align-self: end; position: relative; display: flex; justify-content: flex-end; padding: 0 6% clamp(20px, 2.6cqw, 40px)">
<div data-glass style="box-sizing: border-box; width: clamp(260px, 30%, 400px); padding: 26px 28px 28px; display: flex; flex-direction: column; gap: 22px; {glass(t)}">
<p style="margin: 0; font-size: 19px; line-height: 1.45">{LEDE}</p>
{buttons(t)}
</div>
</div>'''
    return hero(t, inner) + "\n" + worklist(t, HEAVY + "; font-size: 28px") + "\n</div>"


# ---------------------------------------------------------------- C: wall labels
LABELS = [(11.6, "Komunal", "Deposits, 2024 to 2025"), (26.1, "LinkAja", "Home, 2021 to 2023"),
          (39.8, "Restaurant OS", "Kitchen screen, Lab"), (66.1, "Space station", "Crew wall, Lab")]


def hero_c():
    t = "day"; c = T[t]
    lab = "\n".join(f'''<a data-glass href="#{n.lower().replace(" ", "-")}" style="position: absolute; left: {x}%; top: {at(.8)}; box-sizing: border-box; max-width: 13.8%; min-height: 44px; padding: 9px 14px 10px; text-decoration: none; {glass(t, 14, "rgba(255, 255, 255, 0.5)")}">
<span style="display: block; font-size: 16px; font-weight: 600; line-height: 1.25">{n}</span>
<span style="display: block; font-size: 14px; line-height: 1.3; color: {c['onMuted']}">{m}</span>
</a>''' for x, n, m in LABELS)
    narrow = "\n".join(f'''<a href="#{n.lower().replace(" ", "-")}" style="display: block; padding: 14px 0; border-top: 1px solid {c['rule']}; color: inherit; text-decoration: none">
<span style="display: block; font-size: 17px; font-weight: 600; line-height: 1.25">{n}</span>
<span style="display: block; font-size: 15px; line-height: 1.3; color: {c['muted']}">{m}</span>
</a>''' for x, n, m in LABELS)
    inner = f'''{stage(PIC["rowD"], "Four works lean in a row on a cast concrete wall in daylight: the Komunal and LinkAja apps on phones, a kitchen screen and a crew wall screen")}
<h1 style="grid-area: 1 / 1; align-self: start; position: relative; margin: {at(.275)} 6% 0 11.6%; {SERIF}; font-size: clamp(40px, 6.4cqw, 92px); line-height: 0.98; letter-spacing: -0.01em; color: #141312">Design leadership,<br>measured in outcomes.</h1>
<div class="wide-only" style="grid-area: 1 / 1; position: relative">
{lab}
</div>
{bar(t, SERIF + "; font-size: 24px")}'''
    below = f'''<div class="narrow-only" style="box-sizing: border-box; padding: 20px 24px 0; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 20px">
{narrow}
</div>'''
    return hero(t, inner) + "\n" + below + "\n" + intro(t, "What I do", SERIF + "; font-size: 64px") + "\n</div>"


# ---------------------------------------------------------------- D: the glass column
def hero_d():
    t = "night"; c = T[t]
    rows = "\n".join(f'''<a href="#{n.lower()}" style="display: flex; align-items: baseline; justify-content: space-between; gap: 16px; min-height: 44px; padding: 10px 0; box-sizing: border-box; border-top: 1px solid rgba(255, 255, 255, 0.16); color: inherit; text-decoration: none">
<span style="font-size: 18px; font-weight: 500">{n}</span>
<span style="font-size: 15px; color: {c['onMuted']}">{yrs or role}</span>
</a>''' for n, role, yrs, what in WORK[:4])
    inner = f'''{stage(PIC["phoneN"], "The LinkAja home screen on a phone, leaning on a cast concrete wall at night in one warm light")}
{spacer((1280, 140), (1000, 220), (700, 160))}
{bar(t, SANS + "; font-weight: 600; font-size: 18px")}
<div style="grid-area: 1 / 1 / 3 / 2; align-self: end; position: relative; padding: 0 clamp(16px, 5%, 72px) clamp(20px, 2.6cqw, 40px)">
<div data-glass style="box-sizing: border-box; width: clamp(280px, 34%, 460px); padding: 34px 32px 22px; display: flex; flex-direction: column; gap: 22px; {glass(t, 26)}">
<h1 style="margin: 0; font-weight: 300; font-size: clamp(34px, 3.5cqw, 50px); line-height: 1.06; letter-spacing: -0.015em">Design leadership, measured in outcomes.</h1>
<p style="margin: 0; font-size: 18px; line-height: 1.45; color: {c['onMuted']}">{LEDE}</p>
{buttons(t)}
<div style="margin-top: 6px">
{rows}
</div>
</div>
</div>'''
    return hero(t, inner, "62.5cqw") + "\n</div>"     # the column needs the full height


# ---------------------------------------------------------------- the board of references
def mood():
    W = 2400; BG, INK, MUTED, RULE = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927"
    H3 = "margin: 0 0 12px; font-size: 27px; line-height: 1.3; font-weight: 600"
    P = f"margin: 0; font-size: 26px; line-height: 1.5; color: {INK}"
    H2 = f"margin: 0 0 12px; font-size: 60px; line-height: 1.05; {WIDE}; font-weight: 500"
    fl = ("flex: 1 1 0; -webkit-backdrop-filter: blur(9px) brightness(1.06); backdrop-filter: blur(9px) brightness(1.06); "
          "background: linear-gradient(90deg, rgba(255, 255, 255, 0.26) 0%, rgba(255, 255, 255, 0.05) 26%, rgba(0, 0, 0, 0.08) 68%, rgba(0, 0, 0, 0.26) 100%)")
    PL = "box-sizing: border-box; height: 300px; padding: 28px 30px; display: flex; flex-direction: column; justify-content: flex-end"
    plates = f'''<div style="{PL}; {glass("day")}"><p style="margin: 0; font-size: 34px; font-weight: 600">Milky</p></div>
<div style="{PL}; {glass("night")}"><p style="margin: 0; font-size: 34px; font-weight: 600">Smoked</p></div>
<div style="{PL}; {glass("night", 4, "rgba(255, 255, 255, 0.06)", "rgba(255, 255, 255, 0.38)")}"><p style="margin: 0; font-size: 34px; font-weight: 600">Clear</p></div>
<div style="height: 300px; display: flex; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.4)">{"".join(f'<div style="{fl}"></div>' for _ in range(16))}</div>'''
    notes = [("Milky", "White at 60%, blur 22 px. For bars and plates by day. Near-black text."),
             ("Smoked", "Black at 46%, blur 22 px. The same parts at night. Warm white text."),
             ("Clear", "White at 6%, blur 4 px, a brighter edge. For frames and large words only. Small text needs more tint."),
             ("Fluted", "Sixteen strips, each with its own 9 px blur and a light-to-dark ramp. For scene changes and for type seen through glass.")]
    notes = "\n".join(f'<div><h3 style="{H3}">{a}</h3><p style="{P}; font-size: 24px">{e(b)}</p></div>' for a, b in notes)
    LINE = "Design leadership, measured in outcomes."
    spec = [(WIDE + "; font-weight: 500; font-size: 50px; line-height: 1.04", "Anybody, wide", "A wide grotesk set like a title on the wall. Used on the title wall page.", BG, INK),
            (HEAVY + "; font-size: 54px; line-height: 0.94; letter-spacing: -0.01em", "Archivo, expanded and heavy", "The face the site uses now, very large. Used where the type goes behind fluted glass.", "#B9B5AD", "#141312"),
            (SERIF + "; font-size: 78px; line-height: 0.98; letter-spacing: -0.01em", "Instrument Serif", "A quiet display serif with museum wall labels in a plain sans. Used on the wall labels page.", "#B9B5AD", "#141312"),
            (SANS + "; font-weight: 300; font-size: 58px; line-height: 1.06; letter-spacing: -0.015em", "Hanken Grotesk, light", "Large light text held inside a glass column. Used on the glass column page.", BG, INK)]
    spec = "\n".join(f'''<div style="display: flex; flex-direction: column">
<div style="box-sizing: border-box; height: 380px; padding: 40px 44px; background: {bg}; color: {ink}; border: 1px solid {RULE}; display: flex; align-items: flex-end">
<p style="margin: 0; {face}">{LINE}</p>
</div>
<h3 style="{H3}; margin-top: 20px">{n}</h3>
<p style="{P}; font-size: 24px; color: {MUTED}">{e(note)}</p>
</div>''' for face, n, note, bg, ink in spec)

    def by(k):
        r = REFS[k]; return f'<a href="{e(r["url"])}">{e(r["by"])}</a>' if r.get("url") else e(r["by"])

    def refs(keys):
        return "\n".join(f'''<div style="display: flex; flex-direction: column">
<img src="{REFS[k]['blob']}" alt="{e(REFS[k]['title'])}, by {e(REFS[k]['by'])}" style="width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; border-radius: 3px">
<p style="margin: 14px 0 0; font-size: 24px; line-height: 1.4">{e(REFS[k]['take'])}</p>
<p style="margin: 4px 0 0; font-size: 22px; line-height: 1.4; color: {MUTED}">{by(k)}</p>
</div>''' for k in keys if k in REFS)
    G6 = "display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 40px 28px; margin-top: 32px"
    return f'''<div style="width: {W}px; box-sizing: border-box; padding: 112px 96px 120px; background: {BG}; color: {INK}; {SANS}; display: flex; flex-direction: column">
<h1 style="margin: 0; font-size: 176px; line-height: 0.98; letter-spacing: -0.01em; {WIDE}; font-weight: 500">Glass and type</h1>
<p style="margin: 40px 0 0; max-width: 1560px; font-size: 40px; line-height: 1.35">How the live glass is built and which type goes with it, for the gallery room. The four landing pages beside this board each try one pairing.</p>
<div style="margin-top: 96px">
<h2 style="{H2}">Four kinds of glass</h2>
<p style="{P}; max-width: 1560px; color: {MUTED}">These are live. Each one is drawn over the same render, so what you see through it is the wall behind it.</p>
<div style="position: relative; margin-top: 32px; overflow: hidden">
<img src="{PIC['rowN']}" alt="" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 62%; display: block">
<div style="position: relative; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 48px; padding: 110px 72px">
{plates}
</div>
</div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 48px; margin-top: 32px; padding: 0 72px">
{notes}
</div>
</div>
<div style="margin-top: 88px; padding-top: 48px; border-top: 1px solid {RULE}; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 48px">
<div>
<h3 style="{H3}">Six layers make one plate</h3>
<p style="{P}">A tint, a blur of what is behind it, a hairline edge, a brighter lip along the top, a soft shadow below, and a light that follows the pointer.</p>
</div>
<div>
<h3 style="{H3}">Square, not round</h3>
<p style="{P}">The corners are cut almost square, like sheet glass in a gallery. The references use soft pills and large radii. That is the one thing not taken from them.</p>
</div>
<div>
<h3 style="{H3}">Glass holds words, the wall holds the title</h3>
<p style="{P}">Small text always sits on glass, so it stays readable over any scene. Only the headline is set straight on the wall.</p>
</div>
</div>
<div style="margin-top: 96px; padding-top: 48px; border-top: 1px solid {RULE}">
<h3 style="{H3}">Glass references from the ui-catalogue, and what each one teaches</h3>
<div style="{G6}">
{refs(["HEQY8V", "ZKA1YC", "GRB28E", "9K2V8Q", "RPYYFR", "KY5ABK"])}
</div>
</div>
<div style="margin-top: 112px; padding-top: 48px; border-top: 1px solid {RULE}">
<h2 style="{H2}">Four ways to set the headline</h2>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 32px; margin-top: 36px">
{spec}
</div>
</div>
<div style="margin-top: 96px; padding-top: 48px; border-top: 1px solid {RULE}">
<h3 style="{H3}">Type references from the ui-catalogue, and what each one teaches</h3>
<p style="{P}; max-width: 1560px; color: {MUTED}">The catalogue is searched by its text only, so a type style that nobody described in words can be missed.</p>
<div style="{G6}">
{refs(["4X3GBM", "4G6FTB", "MCEVHV", "NX921B", "MS1ZFE", "K0CHZ6"])}
</div>
</div>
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
const k = r.width ? el.offsetWidth / r.width : 1;
el.style.setProperty('--lx', Math.round((x - r.left) * k) + 'px');
el.style.setProperty('--ly', Math.round((y - r.top) * k) + 'px');
});
const band = root.querySelector('[data-band]');
if (band) {
const r = root.getBoundingClientRect(), w = Number(band.getAttribute('data-band'));
if (r.width) band.style.left = Math.max(0, Math.min(100 - w, (x - r.left) / r.width * 100 - w / 2)).toFixed(2) + '%';
}
});
} };
}
return { move: this.h.move };
}
}'''
STYLE = ("<style>\nbody{margin:0}\na{color:inherit}a:hover{color:inherit;text-decoration:underline}\n"
         "button:focus-visible,a:focus-visible{outline:2px solid currentColor;outline-offset:3px}\n"
         ".wide-only{display:block}.narrow-only{display:none}\n"
         "@container (max-width: 900px){.wide-only{display:none}.narrow-only{display:grid}}\n"
         "@media (prefers-reduced-motion: reduce){*{transition:none !important}}\n</style>")
MSTYLE = "<style>\nbody{margin:0}\na{color:#EDBA85}a:hover{color:#FFD9AE}\n</style>"
PAGES = {  # file: (title, width, body, live)
 "HeroWall.dc.html": ("The title wall", 1440, hero_a, True),
 "HeroFluted.dc.html": ("Type behind glass", 1440, hero_b, True),
 "HeroLabels.dc.html": ("Wall labels", 1440, hero_c, True),
 "HeroColumn.dc.html": ("The glass column", 1440, hero_d, True),
 "GlassType.dc.html": ("Glass and type", 2400, mood, False),
}


def page(f, plain=False):
    title, w, fn, live = PAGES[f]; h = SIZES.get(f, 1400); b = fn(); style = STYLE if live else MSTYLE
    if plain:
        b = b.replace(' onPointerMove="{{ move }}"', "").replace('src="/_blob/', 'src="blob/')
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title}</title>\n{LINKTAG}\n{style}\n</head>\n<body>\n{b}\n</body>\n</html>\n'
    props = json.dumps({"$preview": {"width": w, "height": h}})
    logic = LOGIC if live else "class Component extends DCLogic {\nrenderVals() {\nreturn {};\n}\n}"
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
{style}
</helmet>
{b}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{logic}
</script>
</body>
</html>
'''


os.makedirs(os.path.join(HERE, "project"), exist_ok=True); os.makedirs(os.path.join(HERE, "_plain"), exist_ok=True)
for f in PAGES:
    open(os.path.join(HERE, "project", f), "w").write(page(f))
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(HERE, "_plain", f.replace(".dc.html", ".html")), "w").write(page(f, True))
    print(f, PAGES[f][1], SIZES.get(f, 1400))
