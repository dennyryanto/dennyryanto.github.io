#!/usr/bin/env python3
"""Writes a project's own page as a walkthrough. The room, the rendered scene, is used once, as the picture that fills the top of
   the page. Inside the page nothing is rendered: each screenshot has a row of its own, in a drawn shell on a drawn wall, and the
   wall, the shell and the sentence move at different speeds as the page scrolls. The fire alarm is one line of four moments that
   moves sideways while the page scrolls. The parts of the project are the links in the bar and mark where you are.
   The first one is the space station. The text and the pictures are the site's own (design/tools/build_hifi.py, design/images/lab).
   usage: gen_room.py [plain]"""
import os, sys, html
import gen_landing as L

e = html.escape
PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(20px, 6.7%, 96px); padding-right: clamp(20px, 6.7%, 96px)"
FACTS = [("Kind", "Lab, GUI exploration, 2026"), ("For", "A crew of seven"), ("Screens", "Crew wall, medic, fire alarm, spacewalk and badge"),
         ("Design system", "Galley, drawn first for the kitchen screen"), ("Data", "Made up, and not tested in real use")]
COOL, RED, GREEN = "rgba(150, 190, 255, 0.13)", "rgba(226, 48, 38, 0.42)", "rgba(40, 170, 96, 0.34)"
# a row: picture, sentence, alt, width and height of the picture, shell (wall: a thin frame, as a screen on a wall; tab: a tablet;
# sheet: a drawing, no frame), place (lead: the full width of the page, sentence under it; side: sentence beside it), light behind it
# a part: id, name, why, rows. The part named in REEL shows its rows on one line that moves sideways.
PARTS = [
 ("crew-wall", "Crew wall", "It hangs where everyone eats, so it has to be useful without telling too much.", [
  ("wall", "Seven people, what each is doing, and one reading if they share it.",
   "The crew wall: a card for each of the seven people aboard, with a name, a role, what they are doing and one reading", 1800, 1241, "wall", "lead", COOL),
  ("d-amber", "Amber means look here. Selin slept 4 hours 10.", "Two cards: Vance is outside with a heart rate of 124, and Selin's short sleep is in amber", 1210, 700, "wall", "side", COOL),
  ("d-share", "One switch for each reading.", "The captain's own page, with a private or crew sees switch for each reading", 870, 600, "wall", "side", COOL)]),
 ("medic", "Medic", "Only the medic and the patient see it. The ship suggests, and the medic decides.", [
  ("s-medic", "Brandt has pain on the left side. Three ways forward, each with one number.",
   "The medic's screen: Brandt's readings, pain on the left side shown on a drawing of the body, and three ways forward, treat here, ask the ground or go home", 1820, 1254, "tab", "lead", COOL),
  ("d-blood", "Vance is bleeding. Who can give, and how far away they are.", "A list of who can give blood, with blood type, place and minutes away, and the steps to follow", 900, 1359, "tab", "side", COOL),
  ("d-blood-stop", "The test disagrees with the badge, so it stops and offers the next person.", "The test shows that Okafor is A pos and the badge was wrong, so the screen stops and moves to Ryanto", 900, 1359, "tab", "side", COOL)]),
 ("fire-alarm", "Fire alarm", "The same wall, taken over by the alarm. People come first, then the problem.", [
  ("d-fire1", "The first three seconds say one thing.", "The whole wall in red: fire in the gym", 2400, 1654, "bleed", "lead", RED),
  ("d-fire2", "One order, and who is still missing.", "The alarm gives one order, stay here and mask on, lists four people not yet safe, and shows the fire on a map of the station", 1000, 689, "wall", "lead", RED),
  ("d-fire3", "All seven are safe, so one person fights the fire.", "All seven are safe, and the wall tells Okafor to put the fire out", 1000, 689, "wall", "lead", RED),
  ("d-fire4", "All clear, with what happened and when.", "All clear, with the times of each step from the alarm to its end", 1000, 689, "wall", "lead", GREEN)]),
 ("spacewalk", "Spacewalk", "Both ends of the radio read the same numbers. What runs out first decides when to turn back.", [
  ("s-suit", "Inside: whoever watches sees the whole suit.",
   "The suit display inside the station: Vance has 3 hours 6 minutes before turning back, with air, heart rate and supplies around a drawing of the suit", 1820, 1254, "wall", "lead", COOL),
  ("d-wrist", "Outside: the computer on the wrist, with keys and a dial for a gloved hand.", "The computer on the arm of the space suit, showing the same 3 hours 6 minutes", 1600, 742, "sheet", "side", COOL)]),
 ("badge", "Badge", "For talking inside the station. The ship knows where everyone is, so you call a person and not a room.", [
  ("d-badge", "Hold the key and say a name. Three presses raise the alarm.", "The crew badge, the size of an ID card, with a name, a role, blood type and one key with a finger reader", 1000, 673, "sheet", "side", COOL),
  ("d-ways", "Four ways to wear it.", "Four ways to wear the badge: on a cord, with a magnet, with a clip or on a belt", 1000, 673, "sheet", "side", COOL)]),
]
REEL = "fire-alarm"
# single things cut out of the lab's own pages (grab_parts.js) and laid flat at an angle, running off the edge of the page.
# part id: sentence, then for each thing: picture, alt, width, left, top (all in hundredths of the page width), turn in degrees,
# how far it moves with the scroll
SPREAD = {"badge": ("Every badge says who to call. The name comes first and largest, because it is what people say to reach you.", [
    ("b-okafor", "Okafor's badge: pilot, Nigeria, blood type O neg, number 2", 27, 33, -9, -21, 1.6),
    ("b-selin", "Selin's badge: robotics, Turkey, blood type A neg, number 4", 29, 40, 39, 13, 2.4),
    ("b-vance", "Vance's badge: engineer, United States, blood type B pos, number 3", 25, 84, 41, -31, 2),
    ("b-ryanto", "The captain's badge: D. Ryanto, Indonesia, blood type O pos, number 1, with the key and its finger reader on the right", 60, 50, 6, -8, 4.2)])}
RULES = ["Privacy first: each person chooses what the others see, and the wall says so when someone shares nothing.",
         "Colour only when it means something. Amber is outside the usual range, red is an alarm, and green is checked and safe.",
         "In an alarm, each state gives one order in the largest words on the wall, and everyone is counted before anyone fights the fire.",
         "One design system, Galley, drawn first for the kitchen and then used for the wall, the suit and the badge."]
SOURCES = ("References: NASA-STD-3001 and NASA/SP-2010-3407, the Canadian Urological Association on kidney stones, US Central Command on giving blood, "
           "the screens Territory Studio made for The Martian, and Natural Earth for the map. The people and their readings are made up. "
           "The designs have not been tested in real use and are not medical advice.")
CARD = "box-sizing: border-box; background: rgba(255, 255, 255, 0.045); border: 1px solid rgba(255, 255, 255, 0.1)"


def frame(key, alt, px="50%", ratio="16 / 10", cls=""):     # a rendered room in a frame; only the door to the next project uses it
    return f'''<div class="frame {cls}" style="position: relative; aspect-ratio: {ratio}; overflow: clip; background: #0A0A0B">
<img class="pic arrive" src="{L.PICS[key]}" alt="{e(alt)}" style="--px: {px}; position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block">
</div>'''


def row(k, flip, key, text, alt, w, h, shell, place, glow):     # one screenshot on a line of its own: a drawn wall, the shell, the sentence
    tall = h > w
    if shell == "bleed":
        return f'''<figure class="ex bleed" style="margin: 0; --k: {k}">
<img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; object-fit: contain">
<figcaption class="par-cap" style="{PAD}">{e(text)}</figcaption>
</figure>'''
    cls = " ".join(x for x in (place, "flip" if flip and place == "side" else "", "tallshot" if tall else "") if x)
    return f'''<figure class="ex" style="margin: 0; --k: {k}; --glow: {glow}">
<div class="ex-wall par-far" aria-hidden="true"></div>
<div class="ex-in {cls}" style="{PAD}">
<div class="ex-col" style="--r: {w / h:.4f}">
<div class="shell {shell} par-near"><img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; aspect-ratio: {w} / {h}"></div>
</div>
<figcaption class="par-cap">{e(text)}</figcaption>
</div>
</figure>'''


def spread(text, things):     # a table seen from above
    t = "\n".join(f'''<img class="thing" src="{L.PICS[k]}" alt="{e(alt)}" style="width: {w}cqw; left: {x}cqw; top: {y}cqw; --rot: {rot}deg; --dy: {dy}cqw">''' for k, alt, w, x, y, rot, dy in things)
    return f'''<figure class="ex spread" style="margin: 0">
{t}
<figcaption class="par-cap" style="{PAD}"><span>{e(text)}</span></figcaption>
</figure>'''


def part(i, cid, name, why, rows):
    out, flip = [], False
    if cid in SPREAD: out.append(spread(*SPREAD[cid]))
    for k, r in enumerate(rows):
        out.append(row(k, flip, *r))
        if r[6] == "side": flip = not flip
    body = "\n".join(out)
    if cid == REEL:
        body = f'''<div class="reel" style="--n: {len(rows)}">
<div class="reel-pin">
<div class="reel-wall" aria-hidden="true"></div>
<div class="reel-track">
{body}
</div>
<div class="reel-line" aria-hidden="true"><i></i></div>
</div>
</div>'''
    return f'''<section id="{cid}" class="part c{i}" aria-labelledby="{cid}-h">
<div style="{PAD}">
<div class="part-head">
<h2 id="{cid}-h" style="margin: 0; {L.H["h2"]}">{name}</h2>
<p style="margin: 0">{e(why)}</p>
</div>
</div>
{body}
</section>'''


def page():
    facts = "\n".join(f'''<div style="padding: 4px 0">
<dt style="font-size: 15px; line-height: 1.3; color: var(--soft)">{k}</dt>
<dd style="margin: 4px 0 0; font-size: 17px; line-height: 1.35">{e(v)}</dd>
</div>''' for k, v in FACTS)
    rules = "\n".join(f'<li style="padding: 24px 26px 26px; font-size: 19px; line-height: 1.45; {CARD}; border-radius: {L.R["l"]}">{e(r)}</li>' for r in RULES)
    parts = "\n".join(part(i, *c) for i, c in enumerate(PARTS))
    bar = L.bar("project", [(c[1], "#" + c[0]) for c in PARTS], [("All work", "#top", False), ("Next project", "#next", True)])
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw); timeline-scope: {", ".join(f"--c{i}" for i in range(len(PARTS)))}">
{bar}
<header class="hero" style="position: relative">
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
<div class="walk" style="padding-top: clamp(72px, 9cqw, 136px)">
{parts}
</div>
<div class="after" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px)">
<h2 style="margin: 0 0 28px; {L.H["h2"]}">Four rules for every screen</h2>
<ul class="rules" style="margin: 0; padding: 0; list-style: none">
{rules}
</ul>
<p style="margin: 32px 0 0; max-width: 900px; font-size: 16px; line-height: 1.5; color: {L.MUTED}">{e(SOURCES)}</p>
</div>
<footer id="next" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: clamp(48px, 6cqw, 88px)">
<div class="next-grid">
<div class="g-night" style="display: flex; flex-direction: column; justify-content: flex-end; padding: clamp(24px, 3cqw, 40px); {CARD}; border-radius: {L.R["l"]}">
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
MOVE = "@media (prefers-reduced-motion: no-preference) and (max-height: 2400px)"     # not in a frame as tall as the page, where nothing scrolls
STYLE = L.STYLE.replace("</style>", f"""
.frame{{border-radius:{L.R["l"]}}}
.hero-shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(10,10,11,.62),rgba(10,10,11,.28) 26%,rgba(10,10,11,0) 46%)}}
.hero-over{{position:absolute;inset:0}}
.hero-in{{position:relative;height:100%}}
.hero-h{{position:absolute;left:0;top:clamp(100px,8.4cqw,128px);width:min(92%,1100px)}}
.facts{{position:absolute;left:0;right:0;bottom:clamp(16px,2cqw,28px);display:grid;grid-template-columns:1.25fr .8fr 1.5fr 1.4fr 1.2fr;gap:8px 28px}}
.next-grid{{display:grid;grid-template-columns:5fr 7fr;gap:16px}}
.rest .bar-at{{display:none !important}}
.part{{scroll-margin-top:96px}}
.part + .part{{padding-top:clamp(88px,11cqw,168px)}}
.part-head{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:baseline;margin-bottom:clamp(24px,3cqw,44px)}}
.part-head h2{{grid-column:1 / span 4}}
.part-head p{{grid-column:5 / span 8;font-weight:300;font-size:clamp(22px,2.2cqw,32px);line-height:1.3;letter-spacing:-.005em}}
.ex{{position:relative;overflow:clip;padding:clamp(44px,6.4cqw,100px) 0;background:#131312}}
.ex + .ex{{margin-top:3px}}
.ex-wall{{position:absolute;left:0;right:0;top:-12%;bottom:-12%;pointer-events:none;background:
radial-gradient(70% 55% at 26% 6%,rgba(255,224,188,.1),rgba(255,224,188,0) 72%),
radial-gradient(circle at 50% 50%,rgba(0,0,0,.55) 0 3px,rgba(255,255,255,.05) 3.5px 4.5px,rgba(0,0,0,0) 5px) 0 0 / 300px 220px,
repeating-linear-gradient(90deg,rgba(255,255,255,.045) 0 1px,rgba(0,0,0,0) 1px 600px),
repeating-linear-gradient(0deg,rgba(0,0,0,.4) 0 1px,rgba(0,0,0,0) 1px 440px),
linear-gradient(180deg,#1D1C1A,#131312 70%,#0F0F0E)}}
.ex-in{{position:relative}}
.ex-col{{position:relative;width:min(100%,calc(74vh * var(--r)));margin:0 auto}}
.ex-col::before{{content:"";position:absolute;inset:-22% -16%;background:radial-gradient(closest-side,var(--glow),rgba(0,0,0,0));pointer-events:none}}
.shell{{position:relative;box-sizing:border-box;background:#050505;border:1px solid rgba(255,255,255,.16);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 44px 80px -28px rgba(0,0,0,.85),0 10px 24px -10px rgba(0,0,0,.6)}}
.shell img{{background:#0A0A0B}}
.shell.wall{{padding:clamp(5px,.7cqw,10px);border-radius:10px}}.shell.wall img{{border-radius:3px}}
.shell.tab{{padding:clamp(8px,1.15cqw,17px);border-radius:clamp(14px,1.7cqw,24px)}}.shell.tab img{{border-radius:clamp(4px,.5cqw,7px)}}
.shell.sheet{{padding:0;border-radius:6px;overflow:clip}}
.ex figcaption{{position:relative}}
.lead figcaption{{width:min(100%,calc(74vh * var(--r)));margin:26px auto 0;font-size:21px;line-height:1.4}}
.ex-in.lead{{--r:1.45}}
.ex-in.side{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:center}}
.side .ex-col{{grid-column:1 / span 8;grid-row:1}}
.side figcaption{{grid-column:9 / span 4;grid-row:1;font-weight:300;font-size:clamp(21px,2.05cqw,29px);line-height:1.3;letter-spacing:-.005em}}
.side.flip .ex-col{{grid-column:5 / span 8}}.side.flip figcaption{{grid-column:1 / span 4}}
.side.tallshot .ex-col{{grid-column:2 / span 5;width:min(100%,calc(78vh * var(--r)),34cqw)}}.side.tallshot figcaption{{grid-column:8 / span 4}}
.side.tallshot.flip .ex-col{{grid-column:7 / span 5}}.side.tallshot.flip figcaption{{grid-column:2 / span 4}}
.bleed{{padding:0;background:#D82A23}}
.bleed img{{height:min(48cqw,80vh)}}
.bleed figcaption{{position:absolute;left:0;right:0;bottom:clamp(16px,2cqw,28px);font-size:19px;line-height:1.4;color:#fff}}
.spread{{padding:0;height:min(56cqw,96vh);background:radial-gradient(60% 80% at 70% 30%,rgba(255,224,188,.1),rgba(255,224,188,0) 70%),linear-gradient(180deg,#1A1918,#111110)}}
.thing{{position:absolute;height:auto;transform:rotate(var(--rot));filter:drop-shadow(0 1.2cqw 1.6cqw rgba(0,0,0,.6))}}
.spread figcaption{{position:absolute;left:0;right:0;bottom:clamp(20px,3cqw,44px)}}
.spread figcaption span{{display:block;width:min(100%,30ch);font-weight:300;font-size:clamp(21px,2.05cqw,29px);line-height:1.3;letter-spacing:-.005em;text-shadow:0 0 24px #111110}}
.reel-wall,.reel-line{{display:none}}
.rules{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
@supports (animation-timeline: view()){{
{MOVE}{{
.par-far{{animation:far linear both;animation-timeline:view()}}
.par-near{{animation:near linear both;animation-timeline:view()}}
.par-cap{{animation:cap linear both;animation-timeline:view()}}
.thing{{animation:thing linear both;animation-timeline:view()}}
.hero{{view-timeline-name:--hero;view-timeline-axis:block}}
.hero .pic{{animation:heropic linear both;animation-timeline:--hero;animation-range:exit 0% exit 100%}}
.hero .hero-h{{animation:herotext linear both;animation-timeline:--hero;animation-range:exit 0% exit 70%}}
}}
}}
@keyframes far{{from{{transform:translateY(-8%)}}to{{transform:translateY(8%)}}}}
@keyframes near{{from{{transform:translateY(2.6cqw)}}to{{transform:translateY(-2.6cqw)}}}}
@keyframes cap{{from{{transform:translateY(5.5cqw)}}to{{transform:translateY(-5.5cqw)}}}}
@keyframes thing{{from{{transform:translateY(var(--dy)) rotate(calc(var(--rot) - 2.5deg))}}to{{transform:translateY(calc(0cqw - var(--dy))) rotate(calc(var(--rot) + 2.5deg))}}}}
@keyframes heropic{{to{{transform:translateY(16%) scale(1.05)}}}}
@keyframes herotext{{to{{transform:translateY(-7cqw);opacity:0}}}}
@container (max-width: 1180px){{
.hero-shade{{background:linear-gradient(180deg,rgba(10,10,11,.5),rgba(10,10,11,0) 30%)}}
.hero-over,.hero-in{{position:static;height:auto}}
.hero-h{{position:static;width:auto;padding-top:28px;animation:none !important}}
.facts{{position:static;margin-top:24px !important;grid-template-columns:repeat(2,minmax(0,1fr))}}
.part-head{{display:block}}
.part-head p{{margin-top:14px !important}}
.next-grid{{grid-template-columns:minmax(0,1fr)}}
}}
@container (max-width: 900px){{
.ex-in.side{{display:block}}
.side figcaption,.lead figcaption{{width:auto;margin:22px 0 0;font-size:19px;font-weight:400;line-height:1.4;letter-spacing:0}}
.side.tallshot .ex-col{{width:min(100%,calc(78vh * var(--r)),420px)}}
.par-cap{{animation:none !important}}
}}
@container (max-width: 600px){{
header .stage.wide{{height:125cqw !important}}
.rules{{grid-template-columns:minmax(0,1fr)}}
.bleed img{{height:68.9cqw}}
.spread{{height:auto;padding-top:96cqw}}
.spread figcaption{{position:static;padding-top:0;padding-bottom:28px}}
.thing{{scale:1.55;translate:8cqw 16cqw}}
.bleed figcaption{{position:static;padding-top:14px;padding-bottom:16px}}
}}
@supports (animation-timeline: view()){{
@media (prefers-reduced-motion: no-preference) and (min-height: 600px) and (max-height: 2400px){{
@container (min-width: 900px){{
.reel{{height:calc(100vh + (var(--n) - 1) * 85vh);view-timeline-name:--reel;view-timeline-axis:block}}
.reel-pin{{position:sticky;top:0;height:100vh;overflow:clip;background:#131312}}
.reel-wall{{display:block;position:absolute;top:0;bottom:0;left:0;width:calc(100cqw + (var(--n) - 1) * 22cqw);background:
radial-gradient(40% 60% at 58% 4%,rgba(255,224,188,.1),rgba(255,224,188,0) 72%),
radial-gradient(circle at 50% 50%,rgba(0,0,0,.55) 0 3px,rgba(255,255,255,.05) 3.5px 4.5px,rgba(0,0,0,0) 5px) 0 0 / 300px 220px,
repeating-linear-gradient(90deg,rgba(255,255,255,.045) 0 1px,rgba(0,0,0,0) 1px 600px),
repeating-linear-gradient(0deg,rgba(0,0,0,.4) 0 1px,rgba(0,0,0,0) 1px 440px),
linear-gradient(180deg,#1D1C1A,#131312 70%,#0F0F0E);animation:reelwall linear both;animation-timeline:--reel;animation-range:contain 0% contain 100%}}
.reel-track{{position:relative;display:flex;height:100%;width:calc(var(--n) * 100cqw);animation:reel linear both;animation-timeline:--reel;animation-range:contain 0% contain 100%}}
.reel .ex{{flex:none;box-sizing:border-box;width:100cqw;height:100%;margin:0;padding:104px 0 56px;background:none;display:flex;flex-direction:column;justify-content:center}}
.reel .ex.bleed{{padding:0;background:#D82A23}}
.reel .bleed img{{height:100%}}
.reel .ex-wall{{display:none}}
.reel .ex-col,.reel .lead figcaption{{width:min(100%,calc((100vh - 290px) * var(--r)))}}
.reel .lead figcaption{{font-weight:300;font-size:clamp(21px,2.05cqw,29px);line-height:1.3;letter-spacing:-.005em}}
.reel .bleed figcaption{{bottom:52px}}
.reel .par-near{{animation:none}}
.reel .par-cap{{animation:capx linear both;animation-timeline:--reel;animation-range:contain 0% contain 100%}}
.reel-line{{display:block;position:absolute;left:clamp(20px,6.7%,96px);right:clamp(20px,6.7%,96px);bottom:24px;height:2px;background:rgba(255,255,255,.16)}}
.reel-line i{{display:block;height:100%;background:#F1E9DD;transform-origin:0 50%;animation:reelline linear both;animation-timeline:--reel;animation-range:contain 0% contain 100%}}
}}
}}
}}
@keyframes reel{{to{{transform:translateX(calc((1 - var(--n)) * 100cqw))}}}}
@keyframes reelwall{{to{{transform:translateX(calc((1 - var(--n)) * 22cqw))}}}}
@keyframes capx{{from{{transform:translateX(calc(var(--k) * 14cqw))}}to{{transform:translateX(calc((var(--k) + 1 - var(--n)) * 14cqw))}}}}
@keyframes reelline{{from{{transform:scaleX(calc(1 / var(--n)))}}to{{transform:scaleX(1)}}}}
</style>""")


def doc(plain=False, key="Room.dc.html", width=1440, skip=0, take=0):
    """skip, take: show only that stretch of the page. The canvas shows at most 8,000 px of a board, so a long page is shown as
       several boards: the page itself, cut where a row begins, and boards that carry on from there."""
    b = page()
    if skip: b = f'<div class="rest" style="display: flow-root; height: {take}px; overflow: clip"><div style="margin-top: -{skip}px">{b}</div></div>'
    old = L.STYLE; L.STYLE = STYLE
    try:
        d = L.doc(plain, b, "Space station", key)
    finally:
        L.STYLE = old
    d = d.replace('"width": 1440', f'"width": {width}')
    return d.replace(f'"height": {L.SIZES[key]}', f'"height": {take}') if skip else d


if __name__ == "__main__":
    P = os.path.join(L.HERE, "project")
    for name, width in (("Room", 1440), ("RoomPhone", 390)):
        total = L.SIZES[name + ".dc.html"]
        cuts = [0] + L.SIZES.get(name + ".cuts", []) + [total]
        open(os.path.join(P, name + ".dc.html"), "w").write(doc(False, name + ".dc.html", width))
        tails = ["End"] if len(cuts) == 3 else ["Mid", "End"] if len(cuts) == 4 else []
        for t, a, z in zip(tails, cuts[1:], cuts[2:]):
            open(os.path.join(P, name + t + ".dc.html"), "w").write(doc(False, name + ".dc.html", width, a, z - a))
        print(name, "boards", [z - a for a, z in zip(cuts, cuts[1:])])
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(L.HERE, "_plain", "Room.html"), "w").write(doc(True))
