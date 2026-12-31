#!/usr/bin/env python3
"""Writes landing A, the doorway: an empty wall with the headline and a doorway of light, the only picture that fills the window.
   The headline is wide, bold and made of smoked glass: real text that shows, inside its letters, the door picture as the glass
   sees it (bake_glass.py makes that picture). Type is one family, Mona Sans: wide for headings and names, regular for the rest.
   The projects follow as short bands the full width of the page, each sliding over the one before so the names pile up.
   usage: gen_landing.py [plain]   (plain also writes _plain/Landing.html, with the handler hole removed, to look at locally)"""
import json, sys, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
PICS = json.load(open(os.path.join(HERE, "landing_pics.json")))     # door, linkaja, komunal, kitchen, crew -> /_blob/<id>
SIZES = json.load(open(os.path.join(HERE, "sizes.json")))
e = html.escape
# Mona Sans is the face of the site. Hanken Grotesk and Unbounded stay in the link for the boards made before it was chosen.
LINKTAG = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900'
           '&amp;family=Hanken+Grotesk:wght@300..700&amp;family=Unbounded:wght@200..900&amp;display=swap">')
SANS = "font-family: 'Mona Sans', sans-serif"
HEAD = "font-family: 'Mona Sans', sans-serif; font-stretch: 125%; font-weight: 400"     # headings, names and the wordmark: the wide cut of the same family
H = {  # the sizes the heading face is used at
 "hero": f"{HEAD}; font-size: clamp(30px, 4.3cqw, 62px); line-height: 1.08; letter-spacing: -0.01em",
 "big": f"{HEAD}; font-size: clamp(26px, 3.5cqw, 50px); line-height: 1.12; letter-spacing: -0.01em",
 "h2": f"{HEAD}; font-size: clamp(24px, 2.4cqw, 35px); line-height: 1.18; letter-spacing: -0.008em",
 "label": f"{HEAD}; font-weight: 500; font-size: 30px; line-height: 1.12; letter-spacing: -0.008em",
 "row": f"{HEAD}; font-size: 25px; line-height: 1.2; letter-spacing: -0.005em",
 "name": f"{HEAD}; font-weight: 600; font-size: 16px",
}
# the headline of the door: the bold weight of the wide cut, made of glass (class glass-h, on a wall with class on-wall)
# a line of facts under a text (role and years): the narrow cut, medium, smaller, so it does not read as more of the text above it
FACT = "font-stretch: 80%; font-weight: 500; letter-spacing: 0.012em"
GLASS_H = "font-family: 'Mona Sans', sans-serif; font-stretch: 125%; font-weight: 700; line-height: 1.03; letter-spacing: 0"
PAGE, INK, MUTED, RULE = "#0D0D0E", "#F1E9DD", "#A69E93", "#2B2927"
# The smoked plate is a grey a little lighter than a dark wall, not a black: black glass on a dark wall drew as a black disc,
# and it has to hold without the blur of what is behind it too. back is what the smoked plate does to what is behind it:
# it pulls it towards a dark grey, so a dark wall comes out a little lighter and a pale floor much darker, and pale words read on both.
SHEEN = "linear-gradient(180deg, rgba(255, 255, 255, calc(.16 * var(--sheen, 1))), rgba(255, 255, 255, calc(.02 * var(--sheen, 1))) 55%, rgba(255, 255, 255, calc(.08 * var(--sheen, 1))))"     # light on the top edge of a plate, and a little off the foot
G = {  # the two plates of glass: smoked for night rooms and the bar, milky for day rooms
 "night": dict(tint="rgba(48, 46, 43, 0.62)", edge="rgba(255, 255, 255, 0.26)", lip="rgba(255, 255, 255, 0.3)", shade="rgba(0, 0, 0, 0.4)",
               glow="rgba(255, 255, 255, 0.12)", on="#F4EEE4", soft="#CFC7BB", solid="#F1E9DD", solidInk="#141312", back="contrast(.6) brightness(.8)"),
 "day": dict(tint="rgba(255, 255, 255, 0.62)", edge="rgba(255, 255, 255, 0.7)", lip="rgba(255, 255, 255, 0.9)", shade="rgba(40, 36, 30, 0.22)",
             glow="rgba(255, 255, 255, 0.5)", on="#141312", soft="#34312D", solid="#141312", solidInk="#F4EEE4", sheen=".5", back="brightness(1)"),
}
# name, picture, light, where the label sits, where the work is in the picture (for the crop on a phone), what, who and when, alt
ROOMS = [("LinkAja", "linkaja", "day", "left", "68%", "Self-service flows cut customer-service cost by up to 80%, for 70M+ users.",
          "Product Design Lead, 2021 to 2023", "The LinkAja home screen on a phone, leaning on a concrete wall above a ledge, in daylight"),
         ("Komunal", "komunal", "day", "left", "64%", "Three teams on one design system and one sprint. Deposit completion rose from about 43% to 55%.",
          "Senior Manager, Product Design and PM oversight, 2024 to 2025", "The Komunal deposit screen on a phone, standing in the corner of two concrete walls, in daylight"),
         ("Restaurant OS", "kitchen", "night", "left", "47%", "One restaurant on three screens. The AI proposes, and a person decides.",
          "Lab", "A kitchen order screen standing in a lit niche in a dark concrete wall"),
         ("Space station", "crew", "night", "right", "29%", "Screens for a crew of seven. Each person chooses what the others see.",
          "Lab", "A crew status screen leaning on a long concrete wall at night, seen from low down, with one warm light across the wall")]
REST = [("Dash and Lumio", "The product company I founded. Dash is a restaurant ordering platform, live across 30+ chains with about 200,000 diners a month. Lumio turns signage screens into revenue across 150+ locations.",
         "Founder and director, VP of Design, 2016 to 2024. From 2021 I switched to advisory roles, as commissioner on its board."),
        ("Chrona", "A social calendar that drafts the plan for you, built with multi-agent Claude Code.", "Co-founder, 2025 to now"),
        ("Decision desk", "A workflow that cleans siloed data and puts one clear call in front of the operator.", "Client work as an independent consultant, 2025 to now"),
        ("Hardware builds", "Personal builds made with Claude Code: an e-ink athlete panel, shoe labels and a Garmin cockpit concept.", "Lab"),
        ("Appsindo", "A software house and agency. Apps for Genki Sushi, Foodhall, Summarecon Malls and MATA2.", "Lead UI/UX Designer, 2011 to 2016")]
SAY = "Product design leader and builder in Jakarta, open to Head or AVP roles. Fifteen years across fintech, enterprise and consumer platforms."
MAIL, LINKEDIN, RESUME = "denny.ryanto@gmail.com", "https://linkedin.com/in/denny-ryanto", "https://dennyryanto.github.io/denny-ryanto-resume.pdf"


R = {"s": "8px", "m": "12px", "l": "16px"}     # corners: small parts and pictures, rows and choosers, cards and frames
PILL = "22px"     # buttons and the pieces of the bar are 44 px high and fully round at the ends, so they match the round sign buttons
# a band of the cascade is a wide cut of the same room (worlds.py, shot band-<room>), three times as wide as it is high, with the
# work right of the middle. The number is how wide the words may run on the wall before they reach the work.
BAND = {"linkaja": "42cqw", "komunal": "42cqw", "kitchen": "32cqw", "crew": "34cqw"}
VEIL = {"komunal": ".52", "linkaja": ".2"}     # how far the wall under the words is lifted, so the small grey line stays readable


def glass(t, blur=22, r=R["l"]):     # goes with class g-<t>, which sets the colours; r is the corner
    return ("background: radial-gradient(260px circle at var(--lx, 24%) var(--ly, 0%), var(--glow), rgba(255, 255, 255, 0) 70%), " + SHEEN + ", var(--tint); "
            f"-webkit-backdrop-filter: blur({blur}px) saturate(1.3) var(--back, brightness(1)); backdrop-filter: blur({blur}px) saturate(1.3) var(--back, brightness(1)); "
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
IC = {"go": "M7.5 4.5 13 10l-5.5 5.5", "back": "M12.5 4.5 7 10l5.5 5.5", "down": "M10 4v12M5 11l5 5 5-5", "save": "M10 3.5v9M6.2 8.8 10 12.5l3.8-3.7M4 13.5v2a1 1 0 0 0 1 1h10a1 1 0 0 0 1-1v-2", "out": "M6 14 14 6M7.5 6H14v6.5",
      # signs that say what a thing is: a letter for getting in touch, four squares for all the work
      "mail": "M4.5 5h11A1.5 1.5 0 0 1 17 6.5v7a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 3 13.5v-7A1.5 1.5 0 0 1 4.5 5ZM3.6 6.7 10 11l6.4-4.3",
      "up": "M10 16V4M5 9l5-5 5 5", "check": "M4.5 10.5l3.6 3.6L15.5 6.2",
      "copy": "M8.5 7h6A1.5 1.5 0 0 1 16 8.5v6a1.5 1.5 0 0 1-1.500 1.500h-6A1.5 1.5 0 0 1 7 14.500v-6A1.5 1.5 0 0 1 8.500 7ZM4 12.500v-7A1.5 1.5 0 0 1 5.500 4h7",
      "grid": "M4 4h4.5v4.5H4zM11.5 4H16v4.5h-4.5zM4 11.5h4.5V16H4zM11.5 11.5H16V16h-4.5z"}


def icon(k):
    return f'<svg class="ic ic-{k}" viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="{1.7 if k in ("mail", "grid", "copy") else 2}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IC[k]}"/></svg>'


def sign(ic, label="", href=None, cls=""):
    """A round button that carries a sign and no words. It only moves you: down the page, on to the next thing, to all the work.
       Its name is read out by a screen reader and shown beside it when it is pointed at. With no href it is a mark on something
       that is itself the link, such as a band of the cascade."""
    if href is None:
        return f'<span class="rb {cls}" aria-hidden="true">{icon(ic)}</span>'
    return f'<a class="rb {cls}" href="{href}" aria-label="{e(label)}" data-tip="{e(label)}">{icon(ic)}</a>'


def word(label, href, ic="mail"):
    """The one kind of button that keeps its words: filled, as high as the round ones and round at the ends, with a sign before
       the words that says what it is."""
    return f'<a class="wb" href="{href}" aria-label="{e(label)}">{icon(ic)}<span>{label}</span></a>'


def quiet(label, href, ic="down", cls=""):
    """A second button with words, for the bar: a glass pill as high as the others, so it does not compete with the filled one."""
    return f'<a class="qb {cls}" href="{href}"><span>{label}</span>{icon(ic)}</a>'


def button(t, label, href, solid=True, ic="go"):
    """Two of the three kinds of button. solid: the one main action of a screen, filled, with its arrow after the label.
       Otherwise an inline action: the words and an arrow, with no box. A back arrow goes before the words."""
    inner = f"{icon(ic)}<span>{label}</span>" if ic == "back" else f"<span>{label}</span>{icon(ic)}"
    return f'<a class="{"btn" if solid else "lnk"}{" lead" if ic == "back" else ""}" href="{href}">{inner}</a>'


def cell(label, href, ic="go", note=""):     # the third kind: a row with its arrow at the far end, alone or in a list
    n = f'<span class="cell-note">{note}</span>' if note else ""
    return f'<a class="cell" href="{href}"><span>{label}</span>{n}{icon(ic)}</a>'


# the site icon, D and R as two boxes, in the colour of the text around it. The same shapes as in design/next/tools/favicon.py.
# At rest it is the icon alone. Pointed at, tapped or reached with the keyboard, the name comes out beside it; the icon itself never changes.
def mark(href, label):
    return (f'<a data-glass class="g-night bar-dr" href="{href}" aria-label="{label}" style="{glass("night", 22, PILL)}; {H["name"]}">'
            '<svg viewBox="0 4 32 24" aria-hidden="true"><path d="M0 6A2 2 0 0 1 2 4H4A12 12 0 0 1 4 28H2A2 2 0 0 1 0 26Z"/><path d="M18 6A2 2 0 0 1 20 4H24.3A7.7 7.7 0 0 1 28 18.45L32 28H20A2 2 0 0 1 18 26Z"/></svg>'
            '<span class="dr-w" aria-hidden="true"><i>Denny Ryanto</i></span></a>')


def bar(kind="home", links=None, signs=None):
    """Three pieces on one line, all 44 px high: the name, the links with the current one marked, and the actions. The actions
       are round signs (signs: icon, name, href) and then Get in touch, the one button with words. kind is home or project;
       when the window is too narrow for all three, the links drop to the foot of the window as a dock.
       links: (label, href) in order, link i is marked while the section with class c<i> is in the middle of the window."""
    links = links or [("Work", "#work"), ("More work", "#more"), ("Contact", "#contact")]
    a = "\n".join(f'<a class="s{i}" href="{h}" style="--k: {i}">{x}</a>' for i, (x, h) in enumerate(links))
    # first the mark: on the landing it leads to the top, on every other page to the landing. Then, inside a project, the way back:
    # to the list of work, at the place the reader left it
    name = '<div class="bar-lead">' + (mark("#top", "Denny Ryanto, to the top") if kind == "home" else mark("index.html", "Denny Ryanto, home") +
            f'<a data-glass class="g-night bar-name bar-back" href="index.html#work" aria-label="All work" style="{glass("night", 22, PILL)}">{icon("back")}<span>All work</span></a>') + "</div>"
    r = "\n".join([sign(ic, label, h) for ic, label, h in (signs or []) if kind == "home" or ic != "grid"] + ([quiet("Resume", RESUME, "save", "bar-cv")] if kind == "home" else []) + [word("Get in touch", "#contact")])
    return f'''<a class="skip" href="#{"work" if kind == "home" else "main"}">Skip to the work</a>
<div class="bar-at" style="position: sticky; top: 0; z-index: 5; height: 0">
<div class="bar-veil" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
<div class="bar-veil foot veil-{kind}" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="bar bar-{kind}">
{name}
<nav data-glass class="g-night bar-links" aria-label="{"Main" if kind == "home" else "Parts of this project"}" style="{glass("night", 22, PILL)}">
{a}
</nav>
<div class="bar-right g-night">
{r}
</div>
</div>
</div>'''


DOOR_ALT = "An empty cast concrete wall at night. Warm light falls through a tall doorway on the right and across the floor"
GLASS_TOP = .33     # where the headline starts, as a part of the picture's height from its top
WALL_DRIFT, GLASS_DRIFT = .16, .23     # over one height of the door scrolled: how far the wall lags, and the picture in the letters
DOOR_EDGE = .65     # where the doorway starts, as a part of the picture's width from its left
DOOR_X = "63%"     # on a narrow window the picture is cut tall; this keeps the wall on the left and the doorway on the right


HEADLINE = ("I lead design that", "moves the numbers.")     # chosen by the owner from the headline board; the live site says "Design leadership, measured in outcomes."


# the edges of the glass letters: what light does to a thick, clear letter. Drawn from the shape of the text alone, so it is worked out
# once and stays put while the wall slides behind it. A bright edge toward the doorway, a fainter one on the far side, the far wall of
# the letter darker, a thin rim and a soft shadow on the wall. The second is the same for the smaller letters of a phone.
EDGE = """<svg width="0" height="0" style="position: absolute" aria-hidden="true">
<filter id="gh-l" x="-5%" y="-10%" width="110%" height="130%" color-interpolation-filters="sRGB">
<feOffset in="SourceAlpha" dx="1.10" dy="1.30" result="ao"/><feComposite in="SourceAlpha" in2="ao" operator="out" result="ac"/><feColorMatrix in="ac" values="0 0 0 0 1  0 0 0 0 0.97  0 0 0 0 0.9  0 0 0 0.78 0" result="a"/>
<feOffset in="SourceAlpha" dx="-0.90" dy="-1.00" result="zo"/><feComposite in="SourceAlpha" in2="zo" operator="out" result="zc"/><feColorMatrix in="zc" values="0 0 0 0 0.93  0 0 0 0 0.96  0 0 0 0 1  0 0 0 0.3 0" result="z"/>
<feOffset in="SourceAlpha" dx="0" dy="5.0" result="d"/><feGaussianBlur in="d" stdDeviation="9.0" result="d2"/><feComposite in="d2" in2="SourceAlpha" operator="out" result="d3"/><feColorMatrix in="d3" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .3 0" result="shade"/>
<feMerge><feMergeNode in="shade"/><feMergeNode in="z"/><feMergeNode in="a"/></feMerge></filter>
<filter id="gh-s" x="-5%" y="-10%" width="110%" height="130%" color-interpolation-filters="sRGB">
<feOffset in="SourceAlpha" dx="0.77" dy="0.91" result="ao"/><feComposite in="SourceAlpha" in2="ao" operator="out" result="ac"/><feColorMatrix in="ac" values="0 0 0 0 1  0 0 0 0 0.97  0 0 0 0 0.9  0 0 0 0.78 0" result="a"/>
<feOffset in="SourceAlpha" dx="-0.63" dy="-0.70" result="zo"/><feComposite in="SourceAlpha" in2="zo" operator="out" result="zc"/><feColorMatrix in="zc" values="0 0 0 0 0.93  0 0 0 0 0.96  0 0 0 0 1  0 0 0 0.3 0" result="z"/>
<feOffset in="SourceAlpha" dx="0" dy="3.5" result="d"/><feGaussianBlur in="d" stdDeviation="6.3" result="d2"/><feComposite in="d2" in2="SourceAlpha" operator="out" result="d3"/><feColorMatrix in="d3" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .3 0" result="shade"/>
<feMerge><feMergeNode in="shade"/><feMergeNode in="z"/><feMergeNode in="a"/></feMerge></filter></svg>"""


def hero(glass=True, lines=None):
    """The door: the one picture that fills the window. The words stand on the wall, and one round arrow leads down.
       glass: the headline is wide, bold and made of smoked glass. It carries a second picture, the door as the glass sees
       it, cut to its letters (background-clip: text) and laid by calc exactly over the door picture, so the headline is real
       text and wraps by itself. Three things move, so the light plays on the glass:
       parallax, the wall moves more slowly than the page and the headline, so the letters travel over the wall;
       refraction, the picture inside the letters moves a little further than the wall does, and sideways;
       reflection, a streak of the doorway's warm light lies on the letters beside the door and slides along them.
       Scrolling drives all three through --sc, 0 with the door's top at the top of the window and 1 when the door has left,
       set on the door by the script (SCROLL_JS); the pointer adds to them through --mx and --my. A CSS scroll timeline did
       the same until a still board of the canvas drew it at its end, with the picture pushed down.
       Without glass it is the plain headline the boards before 2026-12-29 used."""
    if not glass:
        return f'''<header class="door plain" style="position: relative">
{stage("door", DOOR_ALT, "80%")}
<div class="on-wall g-night" style="--top: {at(.44)}">
<h1 style="margin: 0; {H["hero"]}; color: #F4EEE4">{e(" ".join(HEADLINE))}</h1>
<p class="door-say">{SAY}</p>
{sign("down", "See the work", "#work", "tip-side")}
</div>
</header>'''
    words = " ".join(f"<span>{e(x)}</span>" for x in (lines or HEADLINE))
    return f'''<header class="door" style="position: relative; --fx: {int(DOOR_X[:-1]) / 100}">
{stage("door", DOOR_ALT, DOOR_X)}
<div class="on-wall glass-wall g-night" style="--top: {at(GLASS_TOP)}">
<div class="gh" style="{GLASS_H}"><h1 data-glass class="glass-h" style="--glass: url({PICS.get("door-clear", PICS["door-glass"])})">{words}</h1><div class="gh-edge" aria-hidden="true">{words}</div></div>
{EDGE}
<p class="door-say">{SAY}</p>
{sign("down", "See the work", "#work", "tip-side")}
</div>
</header>'''


def band(i, n, name, pic, t, side, px, what, who, alt):
    """One project of the cascade: a short picture the full width of the page with its words on the wall. The whole band opens
       the room. Its top line holds the name and a round arrow, and stays in view when the next band slides over the rest."""
    slug = name.lower().replace(" ", "-")
    return f'''<a class="band g-{t}" id="{slug}" href="#{slug}-case" style="--i: {i}; --n: {n}; --tw: {BAND[pic]}; --veil: {VEIL.get(pic, 0)}; view-timeline-name: --f{i}; --ft: --f{i + 1}">
<img class="pic band-wide" src="{PICS["band-" + pic]}" alt="{e(alt)}">
<img class="pic band-tall" src="{PICS[pic]}" alt="" loading="lazy" style="--px: {px}">
<span class="band-veil"></span>
<div class="band-text">
<h2 class="band-name"><span style="{HEAD}; font-weight: 600">{name}</span> <span class="band-who">{e(who)}</span></h2>
<p class="band-what">{e(what)}</p>
<span class="vh">Read the case study</span>
</div>
{sign("go")}
</a>'''


REST_PICS = {}      # a teaser picture for a row of the list: name -> (file, the part of it to show)


def page():
    rooms = "\n".join(band(i, len(ROOMS), *r) for i, r in enumerate(ROOMS))
    rest = "\n".join(f'''<a class="rest-row" href="#{n.lower().replace(" ", "-")}" style="position: relative; display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 32px; padding: 22px 44px 22px 0; border-top: 1px solid {RULE}; color: inherit; text-decoration: none">
<span style="flex: 1 1 260px; {H["row"]}">{n}</span>
<span style="flex: 2 1 320px; font-size: 20px; line-height: 1.4">{e(what)}</span>
<span style="flex: 1 1 240px; font-size: 16px; line-height: 1.4; color: {MUTED}">{e(who)}</span>
{icon("go")}{f'<span class="rest-pic" aria-hidden="true"><img src="{REST_PICS[n][0]}" alt="" loading="lazy" decoding="async" style="object-position: {REST_PICS[n][1]}"></span>' if n in REST_PICS else ""}
</a>''' for n, what, who in REST)
    PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {PAGE}; color: {INK}; {SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw); timeline-scope: --c0, --c1, --c2, --f0, --f1, --f2, --f3, --f4, --f5, --f6">
{bar()}
{hero()}
<main id="main">
<div id="about" style="{PAD}; padding-top: clamp(64px, 9cqw, 136px); padding-bottom: clamp(16px, 3cqw, 40px)">
<p style="margin: 0; max-width: 1040px; font-weight: 300; font-size: clamp(26px, 2.9cqw, 42px); line-height: 1.25; letter-spacing: -0.01em">Fifteen years across four companies: a software house, the product company I founded, an e-wallet used by 70M+ people and a regulated fintech. I sit on the board of the company I founded, and since 2025 I consult on product and AI design, and I build my own ideas too.</p>
</div>
<div id="work" class="c0 cascade">
{rooms}
</div>
<div id="more" class="c1" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: 40px">
<h2 style="margin: 0 0 28px; {H["h2"]}">More work</h2>
{rest}
</div>
</main>
{closing("c2")}
</div>'''


FOOT = [("Work", [("LinkAja", "linkaja.html"), ("Komunal", "komunal.html"), ("Dash and Lumio", "dash-lumio.html"), ("Decision desk", "ai.html"), ("Chrona", "chrona.html")]),
        ("Lab", [("Restaurant OS", "restaurant-os.html"), ("Space station", "space-station.html"), ("Acme Deposit", "acme-deposit.html"), ("All builds", "lab.html")]),
        ("About", [("Timeline", "about.html#timeline"), ("Earlier work", "about.html#earlier-work"), ("Capabilities", "about.html#capabilities"), ("Clients", "about.html#clients")])]


def closing(cls=""):
    """The foot of every page, one plate of glass in parts (option C of the footer board, gen_foot.py): what he is open to, every page of
       the site, and three wide cells to reach him. The address can also be copied, because a mail link does nothing for many people."""
    PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
    cols = "".join(f'<li><p>{h}</p><ul>' + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in ls) + "</ul></li>" for h, ls in FOOT)
    way = lambda ic, n, note, u: f'<a class="fc-way" href="{u}"><span class="fc-n">{n}</span><span class="fc-note">{note}</span>{icon(ic)}</a>'
    copy = f'''<button type="button" class="rb ft-copy" data-copy="{MAIL}" aria-label="Copy the address" data-tip="Copy the address">{icon("copy")}{icon("check")}</button>'''
    return f'''<footer id="contact" class="{cls} closing g-night"><canvas class="folds folds-foot" aria-hidden="true"></canvas><div class="ft" style="{PAD}">
<div class="fc-at"><div class="fc-plate see">
<div class="fc-say"><p style="margin: 0; {H["big"]}; text-wrap: balance">Open to a Head or AVP of Product Design role in Jakarta.</p><p class="fc-why">A role where design owns outcomes, across fintech, platform or consumer products.</p></div>
<nav aria-label="All pages" class="fc-nav"><ul class="ft-cols">
{cols}
</ul></nav>
<div class="fc-ways"><div class="fc-mail">{way("mail", "Email", MAIL, "mailto:" + MAIL)}{copy}</div>{way("out", "LinkedIn", "denny-ryanto", LINKEDIN)}{way("save", "Resume", "PDF", RESUME)}</div>
</div></div>
<div class="ft-end"><span>Jakarta, Indonesia</span>{quiet("Back to top", "#top", "up")}</div>
</div></footer>'''


# how far the door has left the window, as --sc on the door; S holds the state (the component on the canvas, a plain object elsewhere)
SCROLL_JS = r'''const sc = () => {
if (S.sraf || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
S.sraf = requestAnimationFrame(() => {
S.sraf = 0;
if (!S.door || !S.door.isConnected) S.door = document.querySelector('.door:not(.plain)') || [...document.querySelectorAll('*')].map((el) => el.shadowRoot && el.shadowRoot.querySelector('.door:not(.plain)')).find(Boolean);
if (!S.door) return;
const r = S.door.getBoundingClientRect();
S.door.style.setProperty('--sc', (r.height ? Math.min(1, Math.max(0, -r.top / r.height)) : 0).toFixed(4));
});
};
window.addEventListener('scroll', sc, { passive: true, capture: true });
window.addEventListener('resize', sc);'''
# The bar's current link as one travelling lens. Link i is current while a section with class c<i> crosses the middle of the window,
# the same rule as the scroll timeline it replaces. window.LENS, when set, is the three.js drawing of the lens (lens/lens.js).
NAV_JS = r'''(() => {
const nav = document.querySelector('.bar-links'); if (!nav) return;
const links = [...nav.querySelectorAll('a')]; if (!links.length) return;
const still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const lens = document.createElement('i'); lens.className = 'bar-lens'; lens.setAttribute('aria-hidden', 'true'); lens.style.opacity = 0; nav.prepend(lens);
nav.classList.add('lens-on');
const secs = links.map((a, i) => [...document.querySelectorAll('.c' + i)]);
let cur = -2, gl = null, raf = 0;
// when every link fits, the row cannot scroll at all: the moving lens overshoots the last link and must not be able to push the words aside
const fits = () => { const z = links[links.length - 1]; return z.offsetLeft + z.offsetWidth <= nav.clientWidth + 1; };
const place = (jump) => { const a = links[cur];
if (!a) { lens.style.opacity = 0; if (gl) gl.to(null); return; }
if (jump) lens.style.transition = 'none';
lens.style.setProperty('--x', a.offsetLeft + 'px'); lens.style.setProperty('--w', a.offsetWidth + 'px'); lens.style.opacity = '';
if (jump) { lens.getBoundingClientRect(); lens.style.transition = ''; }
if (gl) gl.to(a.offsetLeft, a.offsetWidth, jump);
if (fits()) nav.scrollLeft = 0; else nav.scrollTo({ left: a.offsetLeft - (nav.clientWidth - a.offsetWidth) / 2, behavior: still || jump ? 'auto' : 'smooth' }); };
const pick = () => { const m = window.innerHeight / 2; let n = -1;
secs.forEach((els, i) => els.forEach((el) => { const r = el.getBoundingClientRect(); if (r.top <= m && r.bottom > m) n = i; }));
if (n === cur) return;
const first = cur === -2; cur = n; links.forEach((a, i) => { a.classList.toggle('on', i === n); if (i === n) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); place(first); };
const more = () => { nav.classList.toggle('fit', fits()); nav.classList.toggle('more', !fits() && nav.scrollWidth - nav.clientWidth - nav.scrollLeft > 6); };
nav.addEventListener('scroll', more, { passive: true }); window.addEventListener('resize', more); more(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { more(); place(true); });
const on = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; pick(); }); };
window.addEventListener('scroll', on, { passive: true }); window.addEventListener('resize', () => { on(); place(true); });
pick(); if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => place(true));
if (!still && window.LENS) { const load = () => import(window.LENS).then((m) => { gl = m.mount(nav); nav.classList.add('lens-gl'); place(true); }).catch(() => {});
if (document.readyState === 'complete') load(); else window.addEventListener('load', load); }
})();'''
LOGIC = r'''class Component extends DCLogic {
renderVals() {
if (!this.h) {
const S = this;
try {
SCROLL_JS_HERE
} catch (err) {}
this.h = { move: (e) => {
if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
const root = e.currentTarget, x = e.clientX, y = e.clientY;
if (this.raf) return;
this.raf = requestAnimationFrame(() => {
this.raf = 0;
root.style.setProperty('--mx', (x / window.innerWidth * 2 - 1).toFixed(3));
root.style.setProperty('--my', (y / window.innerHeight * 2 - 1).toFixed(3));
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
}'''.replace("SCROLL_JS_HERE", SCROLL_JS)
STYLE = f"""<style>
body{{margin:0}}
.g-night{{{gvars("night")}}}
.g-day{{{gvars("day")}}}
a{{color:inherit}}a:hover{{color:inherit;text-decoration:underline}}
a:focus-visible{{outline:2px solid currentColor;outline-offset:3px}}
.wb:focus-visible{{outline-color:var(--solid)}}
.skip{{position:absolute;left:12px;top:-80px;z-index:9;padding:12px 18px;border-radius:22px;background:#F1E9DD;color:#141312;font:600 16px 'Mona Sans',sans-serif;text-decoration:none}}
.skip:focus{{top:12px}}
.qb{{flex:none;box-sizing:border-box;display:inline-flex;align-items:center;gap:6px;height:44px;padding:0 14px 0 18px;border-radius:22px;color:var(--on);background:{SHEEN},var(--tint);-webkit-backdrop-filter:blur(22px) saturate(1.3) var(--back,brightness(1));backdrop-filter:blur(22px) saturate(1.3) var(--back,brightness(1));border:1px solid var(--edge);box-shadow:inset 0 1px 0 var(--lip),0 10px 28px var(--shade);font:600 16px 'Mona Sans',sans-serif;white-space:nowrap;text-decoration:none}}
.qb:hover{{color:var(--on);text-decoration:none}}
.qb .ic{{width:18px;height:18px}}
.closing{{position:relative;overflow:clip;padding-top:clamp(56px,7cqw,112px);padding-bottom:clamp(20px,2cqw,32px)}}
.closing::before{{content:"";position:absolute;inset:auto -10% -30cqw;height:60cqw;background:radial-gradient(50% 50% at 60% 50%,rgba(255,214,160,.17),rgba(214,150,92,0) 72%);pointer-events:none}}
.ft,.fc-at{{position:relative}}.fc-plate{{position:relative}}
.ft-copy{{padding:0;cursor:pointer;font:inherit}}.ft-copy .ic-check,.ft-copy.done .ic-copy{{display:none}}.ft-copy.done .ic-check{{display:block}}
.ft-cols{{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:32px 24px;margin:0;padding:0;list-style:none}}.ft-cols ul{{margin:0;padding:0;list-style:none}}
.ft-cols p{{margin:0 0 8px;padding:6px 0;font-size:16px;line-height:24px;color:{MUTED}}}
.ft-cols a{{display:block;padding:6px 0;font-size:17px;line-height:24px;color:{INK};text-decoration:none;transition:opacity .2s ease}}.ft-cols a:hover{{text-decoration:underline;text-underline-offset:4px}}
.ft-end{{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:clamp(20px,2cqw,32px);font-size:16px;line-height:24px;color:{MUTED}}}
.fc-plate{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,6fr);border:1px solid rgba(255,255,255,.16);border-radius:{R["l"]};overflow:clip;background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03) 45%,rgba(255,226,184,.07));box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}}
.fc-say,.fc-nav{{padding:clamp(24px,3cqw,44px)}}.fc-nav{{border-left:1px solid rgba(255,255,255,.12)}}
.fc-why{{margin:18px 0 0;max-width:32em;font-size:clamp(17px,1.35cqw,20px);line-height:1.45;color:#B5ADA1}}
.fc-ways{{grid-column:1 / -1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.12)}}
.fc-way{{position:relative;display:grid;gap:4px;padding:24px 60px 26px clamp(24px,3cqw,44px);color:{INK};text-decoration:none;transition:background .2s ease}}
.fc-way:hover{{background:rgba(255,255,255,.07);color:{INK};text-decoration:none}}.fc-way .ic{{position:absolute;right:24px;top:26px}}.fc-n{{font-size:19px;line-height:26px;font-weight:600}}.fc-note{{font-size:16px;line-height:22px;color:#B5ADA1}}
.fc-ways > * + *{{border-left:1px solid rgba(255,255,255,.12)}}.fc-mail{{position:relative}}.fc-mail .fc-way{{height:100%;box-sizing:border-box;padding-right:118px}}.fc-mail .fc-way .ic{{right:80px}}.fc-mail .ft-copy{{position:absolute;right:16px;top:16px}}
@media (prefers-reduced-motion: no-preference){{html.js .fc-plate{{transition:opacity .8s ease,transform .9s cubic-bezier(.2,.7,.2,1)}}html.js .fc-plate:not(.in){{opacity:0;transform:translateY(36px)}}}}
@container (max-width: 1000px){{.fc-plate{{grid-template-columns:minmax(0,1fr)}}.fc-nav{{border-left:0;border-top:1px solid rgba(255,255,255,.12)}}}}
@container (max-width: 760px){{.fc-ways{{grid-template-columns:minmax(0,1fr)}}.fc-ways > * + *{{border-left:0;border-top:1px solid rgba(255,255,255,.12)}}.fc-way{{padding-top:16px;padding-bottom:16px}}.fc-way .ic,.fc-mail .fc-way .ic{{top:18px}}.fc-mail .ft-copy{{top:16px}}}}
@container (max-width: 560px){{.ft-cols{{grid-template-columns:1fr 1fr}}.ft-cols > li:last-child{{grid-column:1 / -1}}.ft-cols > li:last-child ul{{display:grid;grid-template-columns:1fr 1fr;column-gap:24px}}.ft-cols a{{padding:10px 0}}}}
.pic{{object-position:50% 100%}}
/* the page blurs little by little as it slides under the bar: layers of growing blur, each masked to end higher than the last,
   and a dark tint over them. --v is how far it has come in, 0 at the top of the page (script in kit.py). The opacity sits on the
   layers, because on their parent it would cut them off from the page behind. foot = the same under the links at a phone's foot */
.bar-veil{{position:absolute;left:0;right:0;top:0;height:116px;pointer-events:none}}
.bar-veil i{{position:absolute;inset:0;opacity:var(--v,1)}}
.bar-veil i:nth-child(1){{-webkit-backdrop-filter:blur(1.5px);backdrop-filter:blur(1.5px);-webkit-mask-image:linear-gradient(#000 70%,transparent);mask-image:linear-gradient(#000 70%,transparent)}}
.bar-veil i:nth-child(2){{-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);-webkit-mask-image:linear-gradient(#000 45%,transparent 80%);mask-image:linear-gradient(#000 45%,transparent 80%)}}
.bar-veil i:nth-child(3){{-webkit-backdrop-filter:blur(9px);backdrop-filter:blur(9px);-webkit-mask-image:linear-gradient(#000 20%,transparent 60%);mask-image:linear-gradient(#000 20%,transparent 60%)}}
.bar-veil i:last-child{{background:linear-gradient(rgba(13,13,13,.62),rgba(13,13,13,.36) 45%,rgba(13,13,13,0))}}
.bar-veil.foot{{display:none;top:calc(100vh - 124px);top:calc(100dvh - 124px);height:124px;transform:scaleY(-1)}}
.bar-veil.foot i:nth-child(3){{-webkit-mask-image:none;mask-image:none;-webkit-backdrop-filter:none;backdrop-filter:none}}
@media (prefers-reduced-transparency: reduce){{.bar-veil i{{-webkit-backdrop-filter:none !important;backdrop-filter:none !important}}.bar-veil i:last-child{{background:linear-gradient(#0D0D0D 55%,rgba(13,13,13,0))}}}}
@container (max-width: 720px){{.bar-veil.veil-home{{display:block}}.bar-veil{{height:96px}}.bar-veil.foot{{height:124px}}}}
@container (max-width: 1120px){{.bar-veil.veil-project{{display:block}}}}
.bar{{position:absolute;left:24px;right:24px;top:20px;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:12px;pointer-events:none}}
.bar > *{{pointer-events:auto}}
.bar a{{text-decoration:none}}.bar a:hover{{text-decoration:none}}
.bar-back{{gap:6px;padding:0 20px 0 12px !important;font-size:16px;font-weight:600;text-decoration:none;color:inherit}}.bar-back .ic{{transition:translate .2s ease}}.bar-back:hover .ic{{translate:-3px 0}}
.bar-name{{justify-self:start;box-sizing:border-box;display:flex;align-items:center;height:44px;padding:0 20px;white-space:nowrap}}
.bar-lead{{justify-self:start;display:flex;gap:8px}}
.bar-dr{{box-sizing:border-box;display:flex;align-items:center;height:44px;padding:0 9px;color:inherit;white-space:nowrap;-webkit-tap-highlight-color:transparent;transition:padding var(--t)}}
.bar-dr,.bar-dr *{{--t:.55s cubic-bezier(.3,.9,.25,1)}}
.bar-dr svg{{flex:none;display:block;width:24px;height:18px;fill:currentColor}}
.dr-w{{display:block;width:0;overflow-x:clip;overflow-y:visible;transition:width var(--t)}}
.dr-w i{{display:block;width:max-content;padding-left:10px;font-style:normal;opacity:0;translate:-12px 0;transition:opacity .2s ease,translate var(--t)}}
.bar-dr.open{{padding:0 19px 0 15px}}.bar-dr.open .dr-w{{width:var(--w,8.2em)}}.bar-dr.open .dr-w i{{opacity:1;translate:0 0;transition:opacity .35s ease .12s,translate var(--t)}}
.bar-back > span{{display:inline-block;max-width:80px;overflow:hidden;transition:max-width var(--t,.45s),opacity .25s ease}}
@container (max-width: 570px){{.bar-lead:has(.open) .bar-back{{gap:0;padding:0 12px !important}}.bar-lead:has(.open) .bar-back > span{{max-width:0;opacity:0}}.bar-project:has(.bar-dr.open) .bar-right .wb{{gap:0;padding:0 12px}}.bar-project:has(.bar-dr.open) .bar-right .wb > span{{max-width:0;opacity:0;overflow:hidden}}}}
@container (max-width: 389px){{.bar-home:has(.bar-dr.open) .bar-right .wb{{gap:0;padding:0 12px}}.bar-home:has(.bar-dr.open) .bar-right .wb > span{{max-width:0;opacity:0;overflow:hidden}}}}
@container (min-width: 1121px) and (max-width: 1180px){{.bar-lead:has(.open) .bar-back{{gap:0;padding:0 12px !important}}.bar-lead:has(.open) .bar-back > span{{max-width:0;opacity:0}}}}
@media (prefers-reduced-motion: reduce){{.bar-dr,.bar-dr *,.bar-back > span{{transition:none !important}}}}
.bar-links{{position:relative;box-sizing:border-box;display:flex;gap:2px;padding:4px;max-width:100%;overflow-x:auto;scrollbar-width:none}}
/* the current link, once the script runs: one lens of clear glass that travels between the links (NAV_JS). Without the script the
   links keep the filled mark of the scroll timeline below. bar-gl is the same lens drawn by lens/lens.js when it has loaded */
.bar-lens{{position:absolute;z-index:0;left:0;top:4px;bottom:4px;width:var(--w,0px);translate:var(--x,0px) 0;border-radius:999px;pointer-events:none;background:linear-gradient(rgba(255,255,255,.26),rgba(255,255,255,.1));box-shadow:inset 0 1px 0 rgba(255,255,255,.62),inset 0 -1px 0 rgba(255,255,255,.16),0 4px 14px rgba(0,0,0,.3);transition:translate .6s cubic-bezier(.3,1.4,.5,1),width .6s cubic-bezier(.3,1.4,.5,1),opacity .3s ease}}
.bar-links.fit{{overflow:clip}}
.bar-gl{{position:absolute;z-index:0;left:0;top:0;pointer-events:none}}
.lens-gl .bar-lens{{background:none;box-shadow:none}}
.bar-links.lens-on a{{position:relative;z-index:1;animation:none;background:none;color:rgba(244,238,228,.74);transition:color .3s ease}}
.bar-links.lens-on a:hover{{color:#fff}}.bar-links.lens-on a.on{{color:#fff}}
@media (prefers-reduced-motion: reduce){{.bar-lens{{transition:none}}}}
/* the bar arrives when a page loads: each piece fades in and settles a few pixels down, the name first */
@media (prefers-reduced-motion: no-preference){{
.bar > *{{animation:bar-in .7s cubic-bezier(.2,.7,.2,1) backwards}}
.bar > .bar-lead{{animation-delay:.15s}}.bar > .bar-links{{animation-delay:.3s}}.bar > .bar-right{{animation-delay:.45s}}
.bar-links a{{animation:bar-word .5s ease backwards;animation-delay:calc(.5s + var(--k,0) * 60ms)}}
}}
@keyframes bar-in{{from{{opacity:0;translate:0 -10px}}to{{opacity:1;translate:0 0}}}}
@keyframes bar-word{{from{{opacity:0;translate:0 6px}}to{{opacity:1;translate:0 0}}}}
.bar-links::-webkit-scrollbar{{display:none}}
.bar-links a{{flex:none;display:flex;align-items:center;height:34px;padding:0 15px;border-radius:17px;font-size:16px;font-weight:500;white-space:nowrap}}
.bar-links a:hover{{background:rgba(255,255,255,.1)}}
.bar-right{{justify-self:end;display:flex;gap:8px}}
/* with a pointer and room, the two buttons with words rest as circles and open when pointed at or reached by keyboard */
@media (hover: hover) and (pointer: fine){{@container (min-width: 981px){{
.bar-right :is(.qb,.wb){{gap:0;padding:0 12px;min-width:44px;justify-content:center;transition:padding .35s cubic-bezier(.2,.7,.2,1),gap .35s cubic-bezier(.2,.7,.2,1),box-shadow .18s ease-out}}
.bar-right .qb{{padding:0 13px}}
.bar-right :is(.qb,.wb) > span{{display:inline-block;max-width:0;opacity:0;overflow:hidden;transition:max-width .4s cubic-bezier(.2,.7,.2,1),opacity .25s ease}}
.bar-right .wb:is(:hover,:focus-visible){{gap:8px;padding:0 20px 0 16px}}.bar-right .qb:is(:hover,:focus-visible){{gap:6px;padding:0 14px 0 18px}}
.bar-right :is(.qb,.wb):is(:hover,:focus-visible) > span{{max-width:140px;opacity:1}}
}}}}
.rb{{position:relative;flex:none;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:50%;color:var(--on);background:{SHEEN},var(--tint);-webkit-backdrop-filter:blur(22px) saturate(1.3) var(--back,brightness(1));backdrop-filter:blur(22px) saturate(1.3) var(--back,brightness(1));border:1px solid var(--edge);box-shadow:inset 0 1px 0 var(--lip),0 10px 28px var(--shade);text-decoration:none;transition:background .18s ease-out,color .18s ease-out}}
a.rb:active,.band:active .rb,.next-grid:active .rb{{background:var(--solid);color:var(--solidInk);border-color:var(--solid);text-decoration:none}}
@media (hover: hover){{a.rb:hover,.band:hover .rb,.next-grid:hover .rb{{background:var(--solid);color:var(--solidInk);border-color:var(--solid);text-decoration:none}}}}
.rb .ic-go{{margin-left:1px}}
.rb::after{{content:attr(data-tip);position:absolute;top:calc(100% + 8px);right:0;padding:7px 13px;border-radius:17px;background:rgba(16,15,14,.9);border:1px solid rgba(255,255,255,.16);color:#F4EEE4;font:500 14px/1.3 'Mona Sans',sans-serif;white-space:nowrap;opacity:0;transform:translateY(-4px);transition:opacity .15s ease-out,transform .15s ease-out;pointer-events:none}}
span.rb::after{{content:none}}
.rb.tip-side::after{{top:50%;right:auto;left:calc(100% + 10px);transform:translate(-4px,-50%)}}
a.rb:hover::after,a.rb:focus-visible::after{{opacity:1;transform:none}}
a.rb.tip-side:hover::after,a.rb.tip-side:focus-visible::after{{transform:translate(0,-50%)}}
.wb{{flex:none;box-sizing:border-box;display:inline-flex;align-items:center;gap:8px;height:44px;padding:0 20px 0 16px;border-radius:22px;background:var(--solid);color:var(--solidInk);font:600 16px 'Mona Sans',sans-serif;white-space:nowrap;text-decoration:none;box-shadow:0 8px 24px rgba(0,0,0,.22);transition:box-shadow .18s ease-out}}
.wb:hover{{color:var(--solidInk);text-decoration:none;box-shadow:0 8px 24px rgba(0,0,0,.22),0 0 0 4px rgba(128,128,128,.34)}}
.wb .ic{{width:20px;height:20px}}
.vh{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
.bar-do{{box-sizing:border-box;display:flex;align-items:center;gap:6px;height:48px;padding:0 12px 0 18px;border-radius:{R["m"]};font-size:16px;font-weight:600;white-space:nowrap;background:var(--solid);color:var(--solidInk);border:1px solid var(--solid)}}
.bar-do.bar-quiet{{padding:0 18px 0 10px}}
.bar-do .ic{{width:18px;height:18px}}
.ic{{flex:none;transition:transform .18s ease-out}}
@media (hover: hover){{a:hover > .ic-go,.band:hover .ic-go,.next-grid:hover .rb .ic-go{{transform:translateX(3px)}}a:hover > .ic-back{{transform:translateX(-3px)}}a:hover > .ic-down{{transform:translateY(3px)}}a:hover > .ic-out{{transform:translate(2px,-2px)}}}}
.btn,.lnk,.cell{{box-sizing:border-box;align-items:center;font:600 17px 'Mona Sans',sans-serif;text-decoration:none}}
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
.rest-row:active,.rest-row:focus-visible{{background:var(--row);box-shadow:0 0 0 100vmax var(--row);clip-path:inset(0 -100vmax)}}
.rest-row{{--row:rgba(255,255,255,.07);-webkit-tap-highlight-color:transparent}}
/* the tint of a touch, in place of the blue of Android. Large picture links show none, their arrow or picture answers */
html{{-webkit-tap-highlight-color:rgba(255,255,255,.09)}}.next-grid,.lab-card{{-webkit-tap-highlight-color:transparent}}.lab-card:active .lab-pic img{{scale:1.03}}
@media (hover: hover){{.rest-row:hover{{background:var(--row);box-shadow:0 0 0 100vmax var(--row);clip-path:inset(0 -100vmax)}}}}
.bar-do:hover{{color:var(--solidInk)}}.bar-quiet:hover{{color:var(--on)}}
.c0{{view-timeline-name:--c0}}.c1{{view-timeline-name:--c1}}.c2{{view-timeline-name:--c2}}.c3{{view-timeline-name:--c3}}.c4{{view-timeline-name:--c4}}
.c0,.c1,.c2,.c3,.c4{{view-timeline-axis:block;view-timeline-inset:50% 50%}}
@supports (animation-timeline: view()){{
@media (max-height: 2400px){{
.bar-links .s0{{animation:spy linear;animation-timeline:--c0}}.bar-links .s1{{animation:spy linear;animation-timeline:--c1}}.bar-links .s2{{animation:spy linear;animation-timeline:--c2}}.bar-links .s3{{animation:spy linear;animation-timeline:--c3}}.bar-links .s4{{animation:spy linear;animation-timeline:--c4}}
}}
}}
@keyframes spy{{from,to{{background:var(--solid);color:var(--solidInk)}}}}
@container (max-width: 720px){{
.bar-home{{left:12px;right:12px;top:12px;grid-template-columns:1fr auto}}
.bar-home .bar-links{{position:absolute;left:50%;transform:translateX(-50%);top:calc(min(100vh, 215cqw) - 88px);top:calc(min(100dvh, 215cqw) - 88px - env(safe-area-inset-bottom, 0px));max-width:calc(100cqw - 24px)}}
.bar-home .bar-links a{{height:44px;border-radius:22px}}
.closing{{padding-bottom:calc(112px + env(safe-area-inset-bottom, 0px))}}
}}
@container (max-width: 980px){{.bar-cv{{display:none}}}}
/* on the narrowest phones the name and the words do not fit side by side, so the mail button is a circle, as it is on a desktop */
@container (max-width: 359px){{:is(.bar-home,.bar-project) .bar-right .wb{{gap:0;padding:0 12px}}:is(.bar-home,.bar-project) .bar-right .wb > span{{max-width:0;opacity:0;overflow:hidden}}}}
@container (max-width: 359px){{.bar-home .bar-links a{{padding:0 12px}}}}
@container (max-width: 1120px){{
.bar-project{{left:12px;right:12px;top:12px;grid-template-columns:1fr auto}}
.bar-project .bar-links{{position:absolute;left:50%;transform:translateX(-50%);top:calc(min(100vh, 215cqw) - 88px);top:calc(min(100dvh, 215cqw) - 88px - env(safe-area-inset-bottom, 0px));max-width:calc(100cqw - 24px)}}
.bar-project .bar-links a{{height:44px;border-radius:22px}}
.closing.in-project{{padding-bottom:calc(112px + env(safe-area-inset-bottom, 0px))}}
}}
@container (max-width: 520px){{
.bar-project .bar-right > .rb{{display:none}}
.bar-project .bar-links{{gap:0}}.bar-project .bar-links a{{padding:0 6px;font-size:14px}}
}}
@container (max-width: 380px){{
/* the fade at the dock's end says there is more to scroll to; it is only there while there is (the script sets .more) */
.bar-project .bar-links.more{{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent)}}
}}
.on-wall{{position:absolute;left:clamp(24px,6.7%,96px);top:var(--top);width:58%}}
.door-say{{margin:clamp(14px,1.5cqw,22px) 0 clamp(20px,2cqw,30px);max-width:34em;font-size:clamp(17px,1.4cqw,20px);line-height:1.45;color:#DDD5C9}}
.door{{--f:.5;--L:clamp(24px,6.7cqw,96px);--PW:calc(var(--P)*1.6);--gx:calc((100cqw - var(--PW))*var(--f) - var(--L));--gy:calc(var(--P)*-{GLASS_TOP})}}
.glass-wall{{left:var(--L);right:var(--L);width:auto}}
/* the words twice, side by side in one box: the headline, whose background is cut to its letters, and a hidden copy that draws the edges.
   The copy must stay outside the headline: a browser cuts the background to every word inside it, and drew the headline twice */
.gh{{--pad:.25em;position:relative;margin:calc(var(--pad)*-1);font-size:clamp(44px,6.667cqw,128px);color:#F4EEE4}}
.gh > *{{margin:0;padding:var(--pad);font:inherit;font-stretch:inherit;letter-spacing:inherit}}.glass-h{{--mx:0;--my:0}}
.gh span{{display:block}}
/* on a phone the two halves run on, so no word is left alone on a line */
@container (max-width: 560px){{.gh span{{display:inline}}}}
.glass-wall .door-say{{margin-top:clamp(18px,1.7cqw,26px)}}
@supports ((-webkit-background-clip:text) or (background-clip:text)){{
.glass-h{{position:relative;
--bx:calc(var(--gx) + var(--pad) + .10em);--by:calc(var(--gy) + var(--pad) - .13em);
--sx:calc(var(--gx) + var(--pad) + var(--PW)*{DOOR_EDGE} - 33cqw);
background-image:linear-gradient(104deg,rgba(255,240,214,0) 22%,rgba(255,244,224,.16) 40%,rgba(255,250,240,.5) 50%,rgba(255,244,224,.16) 60%,rgba(255,240,214,0) 78%),linear-gradient(180deg,rgba(255,255,255,.10),rgba(255,255,255,0) 55%),var(--glass);
background-repeat:no-repeat;background-size:32cqw 100%,auto,var(--PW) var(--P);
background-position:calc(var(--sx) - 95cqw*var(--sc,0)) 0,0 0,calc(var(--bx) - 3cqw*var(--sc,0)) calc(var(--by) + var(--H)*{GLASS_DRIFT}*var(--sc,0));
-webkit-background-clip:text;background-clip:text;color:transparent}}
.gh-edge{{position:absolute;inset:0;pointer-events:none;-webkit-user-select:none;user-select:none;color:#fff;filter:url(#gh-l)}}
@container (max-width: 900px){{.gh-edge{{filter:url(#gh-s)}}}}
}}
@supports not ((-webkit-background-clip:text) or (background-clip:text)){{.gh-edge{{display:none}}}}
@media (prefers-reduced-motion: reduce){{.glass-h{{--mx:0;--my:0}}}}
@media (prefers-reduced-motion: no-preference){{
.gh{{animation:focus 1.1s cubic-bezier(.2,.7,.2,1) .15s backwards}}
.glass-wall > :not(.gh){{animation:fade 1.1s ease-out .3s both}}
.door .stage .pic{{translate:0 calc(var(--H)*{WALL_DRIFT}*var(--sc,0))}}
}}
@keyframes focus{{from{{opacity:0;filter:blur(22px)}}to{{opacity:1;filter:blur(0)}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
.cascade{{--S:72px;--T:76px;--B:33.3333cqw;margin-top:clamp(48px,8cqw,120px)}}
.band{{position:relative;display:block;height:var(--B);overflow:clip;background:#1A1918;color:var(--on);text-decoration:none;-webkit-tap-highlight-color:transparent;box-shadow:0 -1px 0 rgba(255,255,255,.14),0 -14px 36px rgba(0,0,0,.3)}}
.band:hover{{color:var(--on);text-decoration:none}}
.band:focus-visible{{outline-offset:-4px}}
.band > .pic{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 50%;display:block}}
.band > .band-soft{{opacity:0;pointer-events:none}}
.band > .band-tall,.band-veil{{display:none}}
.band.g-day .band-veil{{display:block;position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(238,234,228,var(--veil,0)) 0,rgba(238,234,228,var(--veil,0)) calc(var(--tw) + 6%),rgba(238,234,228,0) calc(var(--tw) + 26%))}}
.band-text{{position:absolute;left:clamp(24px,6.7%,96px);top:0;width:var(--tw)}}
.band-name{{margin:0;height:var(--S);display:flex;align-items:baseline;gap:4px 16px;padding-top:25px;box-sizing:border-box;white-space:nowrap;font-size:20px;line-height:24px}}
.band-name > span:first-child{{font-size:20px}}
.band-who{{font-size:16px;font-weight:400;line-height:24px;color:var(--soft)}}
.band-what{{margin:6px 0 0;font-size:clamp(22px,2.1cqw,30px);font-weight:500;line-height:1.2;letter-spacing:-0.012em;text-wrap:balance}}
.band > .rb{{position:absolute;right:24px;top:calc((var(--S) - 44px) / 2)}}
@container (max-width: 1100px){{
.band-name{{display:block;padding-top:13px}}
.band-name > span{{display:block}}.band-name > span:first-child{{line-height:24px}}
.band-who{{font-size:14px;line-height:20px}}
}}
@container (max-width: 800px){{.band-who{{font-size:13px}}}}
@media (min-height: 520px) and (max-height: 2400px){{
.band{{position:sticky;top:calc(var(--T) + var(--i) * var(--S));margin-bottom:calc((var(--n) - 1 - var(--i)) * var(--S))}}
.band + .band{{margin-top:calc((var(--i) - var(--n)) * var(--S))}}
}}
.hero-plate{{position:absolute;left:clamp(24px,6.7%,96px);bottom:clamp(20px,2.6cqw,40px);width:clamp(320px,36%,500px)}}
.label{{position:absolute;bottom:clamp(20px,2.6cqw,40px);width:clamp(300px,30%,420px)}}
.label-left{{left:clamp(24px,6.7%,96px)}}.label-right{{right:clamp(24px,6.7%,96px)}}
@container (max-width: 820px){{
.pic{{object-position:var(--px) 100%}}
.door.plain .on-wall{{position:static;width:auto;padding:28px 24px 0}}
.door:not(.plain){{--H:max(480px,min(100vh,215cqw));--P:max(var(--H),62.5cqw);--f:var(--fx)}}
.glass-wall .door-say{{max-width:54cqw}}
.door.plain .stage{{height:112cqw !important}}
.cascade{{--B:max(33.3333cqw,300px)}}
}}
@container (max-width: 720px){{
.cascade{{--S:68px;--T:68px;--B:128cqw}}
.band > .band-wide{{display:none}}
.band > .band-tall{{display:block;object-position:var(--px) 100%}}
.band-text{{left:24px;right:64px;width:auto}}
.band.g-day .band-veil{{background:linear-gradient(180deg,rgba(238,234,228,.62) 0,rgba(238,234,228,.5) 28%,rgba(238,234,228,0) 46%)}}
.band.g-night .band-veil{{display:block;position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,17,16,.86) 0,rgba(18,17,16,.62) 26%,rgba(18,17,16,0) 44%)}}
.band-name{{padding-top:10px;white-space:normal}}
.band-name > span:first-child{{font-size:18px;line-height:22px}}
.band-who{{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;font-size:13px;line-height:16px;white-space:normal}}
.band-what{{margin:4px -40px 0 0;font-size:19px;line-height:1.22;text-wrap:wrap}}
.band > .rb{{right:12px}}
/* on a phone a band is one drawing: picture, shade, words and arrow together, with nothing in it that fades. With a soft picture fading in
   between them the words were a layer of their own, and a phone left them out for a few frames as the last band docked */
.band{{will-change:transform}}
/* no live glass behind the arrows of the stack on a phone: six at once, and what is behind them is soft already */
.band > .rb{{-webkit-backdrop-filter:none;backdrop-filter:none}}
}}
@container (max-width: 600px){{
.stage.wide{{height:80cqw !important}}
}}
@supports (animation-timeline: view()){{
@media (prefers-reduced-motion: no-preference){{
.pic.arrive{{animation:arrive linear both;animation-timeline:view();animation-range:entry 0% entry 78%;will-change:filter,transform}}
/* on a phone the next project's picture only settles into place: a live blur of 30px is too much to ask of it */
@media (max-width: 720px){{.pic.arrive{{animation-name:settle;will-change:transform}}}}
/* a band opens sharp; its picture goes out of focus as the next band slides over it, so the strip that is left reads as a label.
   The soft picture is a small copy that is already blurred and only fades in (build.py): five live blurs at once made a phone stutter */
.band > .band-soft{{animation:fold cubic-bezier(.2,.6,.4,1) both;animation-timeline:var(--ft);animation-range:entry 45% cover 52%}}
}}
}}
@keyframes settle{{from{{transform:scale(1.09)}}to{{transform:scale(1)}}}}
@keyframes fold{{to{{opacity:1}}}}
@keyframes arrive{{from{{filter:blur(30px) brightness(.62) saturate(.8);transform:scale(1.09)}}60%{{filter:blur(7px) brightness(.9) saturate(.95);transform:scale(1.03)}}to{{filter:blur(0) brightness(1) saturate(1);transform:scale(1)}}}}
@media (prefers-reduced-motion: reduce){{*{{transition:none !important}}}}
</style>"""


def doc(plain=False, b=None, title="The doorway", key="Landing.dc.html", width=1440):
    b = b or page()
    if plain:
        if title == "The doorway": title = "Denny Ryanto, product design leader in Jakarta"
        body = LOGIC[LOGIC.index("move: (e) => {") + len("move: (e) => {"):LOGIC.index("} };")].replace("this.raf", "S.raf")
        b = b.replace(' onPointerMove="{{ move }}"', "") + "\n<script>\n(() => { const S = { raf: 0 };\n" + SCROLL_JS + "\ndocument.getElementById('top').addEventListener('pointermove', (e) => {" + body + "}); })();\n</script>"
        b = b.replace('src="/_blob/', 'src="blob/').replace('url(/_blob/', 'url(blob/')
        return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title}</title>\n{LINKTAG}\n{STYLE}\n</head>\n<body>\n{b}\n</body>\n</html>\n'
    props = json.dumps({"$preview": {"width": width, "height": SIZES.get(key, 6400)}})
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
    open(os.path.join(HERE, "project", "LandingPhone.dc.html"), "w").write(doc(title="The doorway on a phone", key="LandingPhone.dc.html", width=390))     # the same page in a narrow frame
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(HERE, "_plain", "Landing.html"), "w").write(doc(True))
    print("Landing.dc.html", SIZES.get("Landing.dc.html", 6400))
