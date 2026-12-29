#!/usr/bin/env python3
"""Writes a project's own page as a walkthrough, not a gallery: what it is, then one chapter for each screen, each with the reason
   for it, the scene, and close views of the parts that matter. A list of the chapters stays in view and marks where you are.
   The first one is the space station. The text and the close views are the site's own (design/tools/build_hifi.py, design/images/lab).
   usage: gen_room.py [plain]"""
import os, sys, html
import gen_landing as L

e = html.escape
PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(20px, 6.7%, 96px); padding-right: clamp(20px, 6.7%, 96px)"
FACTS = [("For", "A crew of seven"), ("Screens", "Crew wall, medic, fire alarm, spacewalk and badge"),
         ("Design system", "Galley, drawn first for the kitchen screen"), ("Data", "Made up, and not tested in real use")]
# a close view: picture, caption, alt, and its shape (width / height)
# a chapter: id, name, why, the lead picture (key, caption, alt, position on a phone, is it a scene), close views, how many across
CHAPTERS = [
 ("crew-wall", "Crew wall", "It hangs where everyone eats, so it has to be useful without telling too much.",
  ("wall", "Seven people, what each is doing, and one reading if they share it.",
   "The crew wall: a card for each of the seven people aboard, with a name, a role, what they are doing and one reading", "50%", False),
  [("d-amber", "Amber means look here. Selin slept 4 hours 10.", "Two cards: Vance is outside with a heart rate of 124, and Selin's short sleep is in amber", "1210 / 700"),
   ("d-share", "One switch for each reading.", "The captain's own page, with a private or crew sees switch for each reading", "870 / 600")], 2),
 ("medic", "Medic", "Only the medic and the patient see it. The ship suggests, and the medic decides.",
  ("medic", "Brandt has pain on the left side. Three ways forward, each with one number.",
   "The medic's screen on the long concrete wall, seen from the right and above: readings, a drawing of the body, and three ways forward", "42%", True),
  [("d-blood", "Vance is bleeding. Who can give, and how far away they are.", "A list of who can give blood, with blood type, place and minutes away, and the steps to follow", "900 / 1359"),
   ("d-blood-stop", "The test disagrees with the badge, so it stops and offers the next person.", "The test shows that Okafor is A pos and the badge was wrong, so the screen stops and moves to Ryanto", "900 / 1359")], 2),
 ("fire-alarm", "Fire alarm", "The same wall, taken over by the alarm. People come first, then the problem.",
  ("fire", "The first three seconds say one thing.",
   "The crew wall in the same spot, now all red: fire in the gym. Its light falls red on the floor", "29%", True),
  [("d-fire2", "One order, and who is still missing.", "The alarm gives one order, stay here and mask on, lists four people not yet safe, and shows the fire on a map of the station", "1000 / 689"),
   ("d-fire3", "All seven are safe, so one person fights the fire.", "All seven are safe, and the wall tells Okafor to put the fire out", "1000 / 689"),
   ("d-fire4", "All clear, with what happened and when.", "All clear, with the times of each step from the alarm to its end", "1000 / 689")], 3),
 ("spacewalk", "Spacewalk", "Both ends of the radio read the same numbers. What runs out first decides when to turn back.",
  ("suit", "Inside: whoever watches sees the whole suit.",
   "The suit display on the long concrete wall, seen close and square on: 3 hours 6 minutes before turning back, around a drawing of the suit", "92%", True),
  [("d-wrist", "Outside: the computer on the wrist, with keys and a dial for a gloved hand.", "The computer on the arm of the space suit, showing the same 3 hours 6 minutes", "1600 / 742")], 1),
 ("badge", "Badge", "For talking inside the station. The ship knows where everyone is, so you call a person and not a room.",
  None,
  [("d-badge", "Hold the key and say a name. Three presses raise the alarm.", "The crew badge, the size of an ID card, with a name, a role, blood type and one key with a finger reader", "1000 / 673"),
   ("d-ways", "Four ways to wear it.", "Four ways to wear the badge: on a cord, with a magnet, with a clip or on a belt", "1000 / 673")], 2),
]
RULES = ["Privacy first: each person chooses what the others see, and the wall says so when someone shares nothing.",
         "Colour only when it means something. Amber is outside the usual range, red is an alarm, and green is checked and safe.",
         "In an alarm, each state gives one order in the largest words on the wall, and everyone is counted before anyone fights the fire.",
         "One design system, Galley, drawn first for the kitchen and then used for the wall, the suit and the badge."]
SOURCES = ("References: NASA-STD-3001 and NASA/SP-2010-3407, the Canadian Urological Association on kidney stones, US Central Command on giving blood, "
           "the screens Territory Studio made for The Martian, and Natural Earth for the map. The people and their readings are made up. "
           "The designs have not been tested in real use and are not medical advice.")
CARD = "box-sizing: border-box; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 24px"


def frame(key, alt, px="50%", scene=True, ratio="16 / 10", cls=""):     # a picture in a rounded frame; a scene comes into focus as it arrives
    fit = "object-fit: cover" if scene else "object-fit: contain"
    return f'''<div class="frame {cls}" style="position: relative; aspect-ratio: {ratio}; overflow: clip; background: #0A0A0B">
<img class="pic{" arrive" if scene else ""}" src="{L.PICS[key]}" alt="{e(alt)}" style="--px: {px}; position: absolute; inset: 0; width: 100%; height: 100%; {fit}; display: block">
</div>'''


def note(text):     # a caption on glass, inside the foot of a frame
    return f'''<p data-glass class="g-night note" style="margin: 0; box-sizing: border-box; padding: 12px 18px; font-size: 17px; line-height: 1.4; {L.glass("night", 18, "18px")}">{e(text)}</p>'''


def view(key, text, alt, ratio):
    return f'''<figure style="margin: 0; padding: 10px 10px 6px; {CARD}">
<img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; aspect-ratio: {ratio}; object-fit: cover; border-radius: 15px; background: #0A0A0B">
<figcaption style="padding: 14px 8px 10px; font-size: 17px; line-height: 1.4">{e(text)}</figcaption>
</figure>'''


def chapter(i, cid, name, why, lead, views, across):
    top = ""
    if lead and not lead[4]:     # a flat capture is shown whole, with its caption under it
        top = view(lead[0], lead[1], lead[2], "2420 / 1668")
    elif lead:
        key, text, alt, px, scene = lead
        top = f'''<div style="position: relative">
{frame(key, alt, px, scene)}
<div class="note-at">{note(text)}</div>
</div>'''
    steps = "\n".join(view(*v) for v in views)
    return f'''<section id="{cid}" class="chap c{i}" aria-labelledby="{cid}-h" style="{PAD}">
<div class="chap-text">
<h2 id="{cid}-h" style="margin: 0; {L.H["h2"]}">{name}</h2>
<p style="margin: 18px 0 0; font-size: 21px; line-height: 1.45">{e(why)}</p>
</div>
<div class="chap-media">
{top}
<div class="views v{across}">
{steps}
</div>
</div>
</section>'''


def page():
    facts = "\n".join(f'''<div style="padding: 4px 0">
<dt style="font-size: 15px; line-height: 1.3; color: var(--soft)">{k}</dt>
<dd style="margin: 4px 0 0; font-size: 17px; line-height: 1.35">{e(v)}</dd>
</div>''' for k, v in FACTS)
    chips = "\n".join(f'<li data-glass class="g-night" style="padding: 8px 16px; font-size: 16px; line-height: 1.2; {L.glass("night", 14, "999px")}; box-shadow: inset 0 1px 0 var(--lip)">{x}</li>' for x in ("Lab", "GUI exploration", "2026"))
    spy = "\n".join(f'<a class="s{i}" href="#{c[0]}">{c[1]}</a>' for i, c in enumerate(CHAPTERS))
    rules = "\n".join(f'<li style="padding: 26px 28px 28px; font-size: 19px; line-height: 1.45; {CARD}">{e(r)}</li>' for r in RULES)
    chaps = "\n".join(chapter(i, *c) for i, c in enumerate(CHAPTERS))
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size; timeline-scope: {", ".join(f"--c{i}" for i in range(len(CHAPTERS)))}">
{L.bar()}
<header style="{PAD}; padding-top: clamp(152px, 12cqw, 176px); padding-bottom: clamp(32px, 4cqw, 56px)">
<ul aria-label="Kind of project" style="margin: 0 0 28px; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 8px">
{chips}
</ul>
<h1 style="margin: 0; max-width: 1180px; {L.H["hero"]}">A space station where the crew chooses what the wall shows.</h1>
<p style="margin: 28px 0 0; max-width: 760px; font-size: 21px; line-height: 1.5">Screens for a crew of seven: a wall in the galley, a screen for the medic, a fire alarm, a display for spacewalks and a badge to talk with. They grew out of the kitchen screen, because both are read from a distance by people with busy hands.</p>
</header>
<div style="{PAD}">
<div style="position: relative">
{frame("crew", "The crew wall leaning on a long concrete wall at night, seen from low down, with one warm light across the wall", "29%", True, "16 / 9", "lead")}
<dl data-glass class="g-night facts" style="margin: 0; box-sizing: border-box; padding: 18px 26px 20px; {L.glass("night")}">
{facts}
</dl>
</div>
</div>
<div class="walk" style="position: relative; padding-top: clamp(72px, 9cqw, 136px)">
{chaps}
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
{frame("kitchen", "A kitchen order screen standing in a lit niche in a dark concrete wall", "47%", True, "16 / 10", "next")}
</div>
</footer>
</div>'''


N = len(CHAPTERS)
STYLE = L.STYLE.replace("</style>", f"""
.frame{{border-radius:clamp(18px,2.4cqw,32px)}}
.facts{{position:absolute;left:16px;right:16px;bottom:16px;display:grid;grid-template-columns:.8fr 1.4fr 1.3fr 1.2fr;gap:8px 32px}}
.note-at{{position:absolute;left:16px;bottom:16px;max-width:calc(100% - 32px)}}
.next-grid{{display:grid;grid-template-columns:5fr 7fr;gap:16px}}
.chap{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start;scroll-margin-top:96px}}
.chap + .chap{{padding-top:clamp(72px,9cqw,136px)}}
.chap-text{{grid-column:1 / span 4;position:sticky;top:120px;padding-right:16px}}
.chap-media{{grid-column:5 / span 8;display:grid;gap:16px}}
.views{{display:grid;gap:16px}}
.v2{{grid-template-columns:repeat(2,minmax(0,1fr))}}.v3{{grid-template-columns:repeat(3,minmax(0,1fr))}}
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
@container (max-width: 900px){{
.chap-text{{grid-column:1 / -1;position:static;padding:0 0 24px}}
.chap-media{{grid-column:1 / -1}}
.facts{{position:static;margin-top:12px;grid-template-columns:repeat(2,minmax(0,1fr))}}
.next-grid{{grid-template-columns:minmax(0,1fr)}}
}}
@container (max-width: 600px){{
.frame.lead{{aspect-ratio:4 / 3 !important}}
.v2,.v3,.rules{{grid-template-columns:minmax(0,1fr)}}
.note-at{{position:static;max-width:none;margin-top:10px}}
.spy-at{{justify-content:flex-start;padding:0 12px}}
}}
</style>""")


def doc(plain=False, key="Room.dc.html", width=1440):
    old = L.STYLE; L.STYLE = STYLE
    try:
        d = L.doc(plain, page(), "Space station", key)
    finally:
        L.STYLE = old
    return d.replace('"width": 1440', f'"width": {width}')


if __name__ == "__main__":
    open(os.path.join(L.HERE, "project", "Room.dc.html"), "w").write(doc())
    open(os.path.join(L.HERE, "project", "RoomPhone.dc.html"), "w").write(doc(False, "RoomPhone.dc.html", 390))
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(L.HERE, "_plain", "Room.html"), "w").write(doc(True))
    print("Room.dc.html", L.SIZES.get("Room.dc.html", 6400), "RoomPhone.dc.html", L.SIZES.get("RoomPhone.dc.html", 9000))
