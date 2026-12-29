#!/usr/bin/env python3
"""Writes a project's own page as a walkthrough. The room, the rendered scene, is used once, as the picture that fills the top of
   the page. Inside the page the screens are shown as they are: one part for each screen, with its reason, the screenshot at the
   full width of the page, and closer views with one sentence each. A list of the parts stays in view and marks where you are.
   The first one is the space station. The text and the pictures are the site's own (design/tools/build_hifi.py, design/images/lab).
   usage: gen_room.py [plain]"""
import os, sys, html
import gen_landing as L

e = html.escape
PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(20px, 6.7%, 96px); padding-right: clamp(20px, 6.7%, 96px)"
FACTS = [("Kind", "Lab, GUI exploration, 2026"), ("For", "A crew of seven"), ("Screens", "Crew wall, medic, fire alarm, spacewalk and badge"),
         ("Design system", "Galley, drawn first for the kitchen screen"), ("Data", "Made up, and not tested in real use")]
# a view: picture, caption, alt, and its shape (width / height)
# a part: id, name, why, the leading screenshot (or None; a fifth value of True runs it from edge to edge of the window, cut only
# in its empty margins), closer views, how many across, and whether they are tall
PARTS = [
 ("crew-wall", "Crew wall", "It hangs where everyone eats, so it has to be useful without telling too much.",
  ("wall", "Seven people, what each is doing, and one reading if they share it.",
   "The crew wall: a card for each of the seven people aboard, with a name, a role, what they are doing and one reading", "2420 / 1668"),
  [("d-amber", "Amber means look here. Selin slept 4 hours 10.", "Two cards: Vance is outside with a heart rate of 124, and Selin's short sleep is in amber", "1210 / 700"),
   ("d-share", "One switch for each reading.", "The captain's own page, with a private or crew sees switch for each reading", "1210 / 700")], 2, False),
 ("medic", "Medic", "Only the medic and the patient see it. The ship suggests, and the medic decides.",
  ("s-medic", "Brandt has pain on the left side. Three ways forward, each with one number.",
   "The medic's screen: Brandt's readings, pain on the left side shown on a drawing of the body, and three ways forward, treat here, ask the ground or go home", "1820 / 1254"),
  [("d-blood", "Vance is bleeding. Who can give, and how far away they are.", "A list of who can give blood, with blood type, place and minutes away, and the steps to follow", "900 / 1359"),
   ("d-blood-stop", "The test disagrees with the badge, so it stops and offers the next person.", "The test shows that Okafor is A pos and the badge was wrong, so the screen stops and moves to Ryanto", "900 / 1359")], 2, True),
 ("fire-alarm", "Fire alarm", "The same wall, taken over by the alarm. People come first, then the problem.",
  ("d-fire1", "The first three seconds say one thing.", "The whole wall in red: fire in the gym", "1000 / 689", True),
  [("d-fire2", "One order, and who is still missing.", "The alarm gives one order, stay here and mask on, lists four people not yet safe, and shows the fire on a map of the station", "1000 / 689"),
   ("d-fire3", "All seven are safe, so one person fights the fire.", "All seven are safe, and the wall tells Okafor to put the fire out", "1000 / 689"),
   ("d-fire4", "All clear, with what happened and when.", "All clear, with the times of each step from the alarm to its end", "1000 / 689")], 3, False),
 ("spacewalk", "Spacewalk", "Both ends of the radio read the same numbers. What runs out first decides when to turn back.",
  ("s-suit", "Inside: whoever watches sees the whole suit.",
   "The suit display inside the station: Vance has 3 hours 6 minutes before turning back, with air, heart rate and supplies around a drawing of the suit", "1820 / 1254"),
  [("d-wrist", "Outside: the computer on the wrist, with keys and a dial for a gloved hand.", "The computer on the arm of the space suit, showing the same 3 hours 6 minutes", "1600 / 742")], 1, False),
 ("badge", "Badge", "For talking inside the station. The ship knows where everyone is, so you call a person and not a room.",
  None,
  [("d-badge", "Hold the key and say a name. Three presses raise the alarm.", "The crew badge, the size of an ID card, with a name, a role, blood type and one key with a finger reader", "1000 / 673"),
   ("d-ways", "Four ways to wear it.", "Four ways to wear the badge: on a cord, with a magnet, with a clip or on a belt", "1000 / 673")], 2, False),
]
RULES = ["Privacy first: each person chooses what the others see, and the wall says so when someone shares nothing.",
         "Colour only when it means something. Amber is outside the usual range, red is an alarm, and green is checked and safe.",
         "In an alarm, each state gives one order in the largest words on the wall, and everyone is counted before anyone fights the fire.",
         "One design system, Galley, drawn first for the kitchen and then used for the wall, the suit and the badge."]
SOURCES = ("References: NASA-STD-3001 and NASA/SP-2010-3407, the Canadian Urological Association on kidney stones, US Central Command on giving blood, "
           "the screens Territory Studio made for The Martian, and Natural Earth for the map. The people and their readings are made up. "
           "The designs have not been tested in real use and are not medical advice.")
CARD = "box-sizing: border-box; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1)"


def frame(key, alt, px="50%", ratio="16 / 10", cls=""):     # a rendered room in a rounded frame; it comes into focus as it arrives
    return f'''<div class="frame {cls}" style="position: relative; aspect-ratio: {ratio}; overflow: clip; background: #0A0A0B">
<img class="pic arrive" src="{L.PICS[key]}" alt="{e(alt)}" style="--px: {px}; position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block">
</div>'''


def view(key, text, alt, ratio, big=False):     # a screenshot as it is, on a rounded card, with one sentence under it
    return f'''<figure class="{"shot" if big else "view"}" style="margin: 0; {CARD}">
<img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; aspect-ratio: {ratio}; object-fit: cover; object-position: 50% 0; background: #0A0A0B">
<figcaption>{e(text)}</figcaption>
</figure>'''


def bleed(key, text, alt):     # one screenshot from edge to edge of the window, with its sentence under it in the page's column
    return f'''<figure class="bleed" style="margin: 0">
<img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; object-fit: cover">
<figcaption style="{PAD}">{e(text)}</figcaption>
</figure>'''


def part(i, cid, name, why, lead, views, across, tall):
    wide = bool(lead) and len(lead) > 4
    top = "" if not lead else "" if wide else view(*lead, big=True)
    steps = "\n".join(view(*v) for v in views)
    return f'''<section id="{cid}" class="part c{i}" aria-labelledby="{cid}-h">
<div style="{PAD}">
<div class="part-head">
<h2 id="{cid}-h" style="margin: 0; {L.H["h2"]}">{name}</h2>
<p style="margin: 0">{e(why)}</p>
</div>
{top}
</div>
{bleed(*lead[:3]) if wide else ""}
<div style="{PAD}">
<div class="views v{across}{" tall" if tall else ""}">
{steps}
</div>
</div>
</section>'''


def page():
    facts = "\n".join(f'''<div style="padding: 4px 0">
<dt style="font-size: 15px; line-height: 1.3; color: var(--soft)">{k}</dt>
<dd style="margin: 4px 0 0; font-size: 17px; line-height: 1.35">{e(v)}</dd>
</div>''' for k, v in FACTS)
    spy = "\n".join(f'<a class="s{i}" href="#{c[0]}">{c[1]}</a>' for i, c in enumerate(PARTS))
    rules = "\n".join(f'<li style="padding: 26px 28px 28px; font-size: 19px; line-height: 1.45; {CARD}; border-radius: 24px">{e(r)}</li>' for r in RULES)
    parts = "\n".join(part(i, *c) for i, c in enumerate(PARTS))
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw); timeline-scope: {", ".join(f"--c{i}" for i in range(len(PARTS)))}">
{L.bar()}
<header style="position: relative">
{L.stage("crew", "The crew wall leaning on a long concrete wall at night, seen from low down, with one warm light across the wall", "29%")}
<div class="hero-shade" aria-hidden="true"></div>
<div class="hero-over">
<div style="{PAD}; height: 100%">
<div class="hero-in">
<h1 class="hero-h" style="margin: 0; {L.H["hero"]}; font-size: clamp(30px, 3.3cqw, 52px); text-wrap: balance; color: #F4EEE4">A space station where the crew chooses what the wall shows.</h1>
<dl data-glass class="g-night facts" style="margin: 0; box-sizing: border-box; padding: 18px 26px 20px; {L.glass("night")}">
{facts}
</dl>
</div>
</div>
</div>
</header>
<div style="{PAD}; padding-top: clamp(56px, 7cqw, 104px)">
<p style="margin: 0; max-width: 1040px; font-weight: 300; font-size: clamp(24px, 2.6cqw, 38px); line-height: 1.28; letter-spacing: -0.01em">Screens for a crew of seven: a wall in the galley, a screen for the medic, a fire alarm, a display for spacewalks and a badge to talk with. They grew out of the kitchen screen, because both are read from a distance by people with busy hands.</p>
</div>
<div class="walk" style="position: relative; padding-top: clamp(72px, 9cqw, 136px)">
{parts}
<div class="spy-at">
<nav data-glass class="g-night spy" aria-label="Parts of this project" style="{L.glass("night", 22, "999px")}">
{spy}
</nav>
</div>
</div>
<div style="{PAD}; padding-top: clamp(72px, 9cqw, 136px)">
<h2 style="margin: 0 0 28px; {L.H["h2"]}">Four rules for every screen</h2>
<ul class="rules" style="margin: 0; padding: 0; list-style: none">
{rules}
</ul>
<p style="margin: 32px 0 0; max-width: 900px; font-size: 16px; line-height: 1.5; color: {L.MUTED}">{e(SOURCES)}</p>
</div>
<footer style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: clamp(48px, 6cqw, 88px)">
<div class="next-grid">
<div class="g-night" style="display: flex; flex-direction: column; justify-content: flex-end; padding: clamp(24px, 3cqw, 40px); {CARD}; border-radius: clamp(18px, 2.4cqw, 32px)">
<p style="margin: 0; font-size: 17px; line-height: 1.3; color: var(--soft)">Next project</p>
<p style="margin: 10px 0 0; {L.H["big"]}">Restaurant OS</p>
<p style="margin: 14px 0 28px; font-size: 19px; line-height: 1.45">The kitchen screen of a restaurant system.</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px">
{L.button("night", "Open Restaurant OS", "#restaurant-os")}
{L.button("night", "All work", "#top", False)}
</div>
</div>
{frame("kitchen", "A kitchen order screen standing in a lit niche in a dark concrete wall", "47%", "16 / 10", "next")}
</div>
</footer>
</div>'''


N = len(PARTS)
STYLE = L.STYLE.replace("</style>", f"""
.frame{{border-radius:clamp(18px,2.4cqw,32px)}}
.hero-shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(10,10,11,.62),rgba(10,10,11,.28) 26%,rgba(10,10,11,0) 46%)}}
.hero-over{{position:absolute;inset:0}}
.hero-in{{position:relative;height:100%}}
.hero-h{{position:absolute;left:0;top:clamp(100px,8.4cqw,128px);width:min(92%,1100px)}}
.facts{{position:absolute;left:0;right:0;bottom:clamp(16px,2cqw,28px);display:grid;grid-template-columns:1.25fr .8fr 1.5fr 1.4fr 1.2fr;gap:8px 28px}}
.next-grid{{display:grid;grid-template-columns:5fr 7fr;gap:16px}}
.rest nav[aria-label="Main"]{{display:none !important}}.rest .spy a{{animation:none !important}}
.part{{scroll-margin-top:96px}}
.part + .part{{padding-top:clamp(88px,11cqw,168px)}}
.part-head{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:baseline;margin-bottom:clamp(24px,3cqw,44px)}}
.part-head h2{{grid-column:1 / span 4}}
.part-head p{{grid-column:5 / span 8;font-weight:300;font-size:clamp(22px,2.2cqw,32px);line-height:1.3;letter-spacing:-.005em}}
.shot{{padding:clamp(8px,1cqw,14px);border-radius:clamp(18px,2.4cqw,32px)}}
.shot img{{border-radius:clamp(11px,1.5cqw,20px)}}
.shot figcaption{{padding:16px 10px 8px;font-size:19px;line-height:1.4}}
.bleed img{{height:min(48cqw,80vh)}}
.bleed figcaption{{padding-top:16px;font-size:19px;line-height:1.4}}
.view{{padding:10px 10px 6px;border-radius:24px}}
.view img{{border-radius:15px}}
.view figcaption{{padding:14px 8px 10px;font-size:17px;line-height:1.4}}
.views{{display:grid;gap:16px;margin-top:16px}}
.v2{{grid-template-columns:repeat(2,minmax(0,1fr))}}.v3{{grid-template-columns:repeat(3,minmax(0,1fr))}}
.views.tall{{max-width:920px;margin-left:auto;margin-right:auto}}
.rules{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}}
.spy-at{{position:sticky;bottom:20px;z-index:4;display:flex;justify-content:center;margin-top:clamp(40px,5cqw,72px);padding:0 16px;pointer-events:none}}
.spy{{pointer-events:auto;display:flex;gap:2px;padding:6px;max-width:100%;box-sizing:border-box;overflow-x:auto;scrollbar-width:none}}
.spy::-webkit-scrollbar{{display:none}}
.spy a{{flex:none;display:flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;font-size:16px;font-weight:500;text-decoration:none;white-space:nowrap}}
.spy a:hover{{text-decoration:none;background:rgba(255,255,255,.1)}}
{"".join(f".c{i}{{view-timeline-name:--c{i};view-timeline-axis:block;view-timeline-inset:46% 46%}}" for i in range(N))}
@supports (animation-timeline: view()){{
{"".join(f".spy .s{i}{{animation:spy linear;animation-timeline:--c{i}}}" for i in range(N))}
}}
@keyframes spy{{from,to{{background:var(--solid);color:var(--solidInk)}}}}
@container (max-width: 1180px){{
.hero-shade{{background:linear-gradient(180deg,rgba(10,10,11,.5),rgba(10,10,11,0) 30%)}}
.hero-over,.hero-in{{position:static;height:auto}}
.hero-h{{position:static;width:auto;padding-top:28px}}
.facts{{position:static;margin-top:24px !important;grid-template-columns:repeat(2,minmax(0,1fr))}}
.part-head{{display:block}}
.part-head p{{margin-top:14px !important}}
.next-grid{{grid-template-columns:minmax(0,1fr)}}
}}
@container (max-width: 600px){{
header .stage.wide{{height:125cqw !important}}
.v2,.v3,.rules{{grid-template-columns:minmax(0,1fr)}}
.views.tall{{max-width:none}}
.spy-at{{justify-content:flex-start;padding:0 12px}}
}}
</style>""")


def doc(plain=False, key="Room.dc.html", width=1440, skip=0):
    """skip: leave out that many pixels from the top. The canvas shows at most 8,000 px of a board, so a long page is shown as two
       boards: the page itself, cut where a part begins, and a second board that starts at the same place."""
    b = page()
    if skip: b = f'<div class="rest" style="display: flow-root; height: {L.SIZES[key] - skip}px; overflow: clip"><div style="margin-top: -{skip}px">{b}</div></div>'
    old = L.STYLE; L.STYLE = STYLE
    try:
        d = L.doc(plain, b, "Space station", key)
    finally:
        L.STYLE = old
    d = d.replace('"width": 1440', f'"width": {width}')
    return d.replace(f'"height": {L.SIZES[key]}', f'"height": {L.SIZES[key] - skip}') if skip else d


if __name__ == "__main__":
    P = os.path.join(L.HERE, "project")
    for name, width in (("Room", 1440), ("RoomPhone", 390)):
        open(os.path.join(P, name + ".dc.html"), "w").write(doc(False, name + ".dc.html", width))
        cut = L.SIZES.get(name + ".cut")
        if cut and L.SIZES[name + ".dc.html"] > 8000:
            open(os.path.join(P, name + "End.dc.html"), "w").write(doc(False, name + ".dc.html", width, cut))
            print(name, "board", cut + 100, "then", L.SIZES[name + ".dc.html"] - cut)
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(L.HERE, "_plain", "Room.html"), "w").write(doc(True))
    print("Room.dc.html", L.SIZES.get("Room.dc.html", 6400), "RoomPhone.dc.html", L.SIZES.get("RoomPhone.dc.html", 9000))
