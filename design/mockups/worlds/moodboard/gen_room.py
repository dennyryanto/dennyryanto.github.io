#!/usr/bin/env python3
"""Writes a project's own page as a walkthrough. The room, the rendered scene, is used once, as the picture that fills the top of
   the page. Inside the page nothing is rendered: each screenshot has a row of its own, in a drawn shell on a drawn wall, and the
   wall, the shell and the sentence move at different speeds as the page scrolls. The fire alarm is one line of four moments that
   moves sideways while the page scrolls. The Badge part opens with one badge cut out of the lab page, with its light drawn live. The parts of the project are the links in the bar and mark where you are.
   The first one is the space station. The text and the pictures are the site's own (design/tools/build_hifi.py, design/images/lab).
   usage: gen_room.py [plain]"""
import math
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
  ("d-fire1", "The first three seconds say one thing.", "The whole wall in red: fire in the gym", 2420, 1668, "bleed", "lead", RED),
  ("d-fire2", "One order, and who is still missing.", "The alarm gives one order, stay here and mask on, lists four people not yet safe, and shows the fire on a map of the station", 2420, 1668, "wall", "lead", RED),
  ("d-fire3", "All seven are safe, so one person fights the fire.", "All seven are safe, and the wall tells Okafor to put the fire out", 2420, 1668, "wall", "lead", RED),
  ("d-fire4", "All clear, with what happened and when.", "All clear, with the times of each step from the alarm to its end", 2420, 1668, "wall", "lead", GREEN)]),
 ("spacewalk", "Spacewalk", "Both ends of the radio read the same numbers. What runs out first decides when to turn back.", [
  ("s-suit", "Inside: whoever watches sees the whole suit.",
   "The suit display inside the station: Vance has 3 hours 6 minutes before turning back, with air, heart rate and supplies around a drawing of the suit", 1820, 1254, "wall", "lead", COOL)]),
 ("badge", "Badge", "For talking inside the station. The ship knows where everyone is, so you call a person and not a room.", [
  ("d-talk", "Ryanto holds the key and talks to Okafor. The wall draws the voice and counts the seconds.",
   "The crew wall while the captain talks to Okafor by badge: a moving graph of the voice, the words Let go to listen, and a count of seconds", 2420, 1668, "wall", "lead", COOL),
  ("d-badge", "Hold the key and say a name. Three presses raise the alarm.", "The crew badge from the front, 86 by 55 mm, between its two sides, 5 mm thick: the switch for Quiet on one and the key for talking, with the finger reader in it, on the other. Below it, what the key does: hold, let go, press once, press three times", 2480, 1668, "sheet", "side", COOL),
  ("d-yes", "The ship says an order back as a question. A yes counts only with your finger on the key, and after 20 seconds without one nothing changes.", "Six screens of the badge. The ship asks Turn on scrubber 2, the finger is read, and it is done, signed with a name and a time. Below them: finger not read, someone else's finger, and no answer", 2960, 2000, "sheet", "side", COOL),
  ("d-finger", "Your finger gives your orders. If it is damp, dry or in a glove, an order needs the code at a wall.", "Three cases for the finger reader, your finger, not read and someone else's, with what each may do: talk, ask the ship, give an order, raise the alarm", 2480, 1668, "sheet", "side", COOL),
  ("d-ways", "Four ways to wear it.", "Four ways to wear the badge: on a cord, with a magnet, with a clip or on a belt", 2480, 1668, "sheet", "side", COOL)]),
]
REEL = "fire-alarm"
# one thing cut out of the lab's own page (grab_parts.js) and laid flat, turned a little, its lower left corner cut by the edge of
# the screen: the captain's badge on its cord. Its whole front is a screen, so each state is a picture of its own, and the page
# shows the one chosen beside it. Over the picture the page dims the light strip in time for the two states whose light moves.
# a state: the lab's name for it, what happens, the colour of the light (w white, b blue, a amber, r red, none for off), how the
# light moves (voice, flash or not at all), whether the key is lit, as the lab lights it while it is held or asked for
STATES = [("At rest", "Who you are. No light.", "", "", False),
          ("You talk", "Hold the key, say a name. White.", "w", "", True),
          ("Someone talks", "Let go to listen. Blue, moving.", "b", "voice", False),
          ("A voice waits", "Quiet is on. Blue, still.", "b", "", False),
          ("The ship asks", "Hold the key, then say yes. Blue, moving.", "b", "voice", True),
          ("A notice", "For everyone. Amber.", "a", "", False),
          ("Alarm", "Three presses raise it. Red, flashing.", "r", "flash", False),
          ("Charge it", "Amber.", "a", "", False)]
SHOWN = 4     # the state on show before anyone chooses: the one with the light, the finger and the arrow at the key
LAMP = {"w": "#fff", "b": "#7fd3e6", "a": "#ffb938", "r": "#ff4b44"}
BADGE = ("The captain's badge, seen from above, on its cord. The whole front is a screen with one strip of light along the top and a line of words under it. The key is on the right side",
         "One badge each, the size of an ID card. Its whole front is a screen, with one light along the top and a line that says what it means.",
         "The finger reader is in the key. A yes to the ship counts only while your finger is on it, so an order by badge needs no spoken code.")
# The badge is not a render and is not shot from an angle: it lies flat and is seen from straight above, turned a little on the
# table. The page gives the flat cut-out its depth with what a thing on a table has: a bevelled edge that catches the light, glass
# over the face, a key set into it, a light that glows onto the table, and three shadows that say how thick it is.
RZ = 8                             # turned on the table by this many degrees
BH = 385 / 602                     # the cut-out's height over its width: the lab draws the badge 602 by 385

def proj(u, v):
    """where a point of the badge lands on the screen, in percent of the box the badge was laid out in: u, v across and down the
    face from 0 to 1. The same sum as the CSS transform in .bdg-obj."""
    a = math.radians(RZ)
    x, y = u - .5, (v - .5) * BH
    return (.5 + x * math.cos(a) - y * math.sin(a)) * 100, (BH / 2 + x * math.sin(a) + y * math.cos(a)) / BH * 100

# the cord of the lab's "on a cord" page: a holder with two clips above the top edge and two loops that run off the page. It is
# drawn in the badge's own units (648 by 414) and turns with the badge.
_LOOPS = ("M100 -16C98 -60 60 -92 -40 -104S-470 -120 -700 -104", "M548 -16C552 -100 470 -142 300 -150S-250 -168 -700 -150")
def _tube(d): return (f'<path d="{d}" stroke="#08090a" stroke-width="16"/><path d="{d}" stroke="#26282d" stroke-width="12.5"/>'
                      f'<path d="{d}" stroke="#3b3d44" stroke-width="7" transform="translate(-1.2 -2)"/>'
                      f'<path d="{d}" stroke="rgba(0,0,0,.34)" stroke-width="11.5" stroke-dasharray="2.4 4.2" stroke-linecap="butt"/>'
                      f'<path d="{d}" stroke="rgba(255,255,255,.34)" stroke-width="1.8" transform="translate(-2.4 -4)"/>')
def _clip(x): return (f'<rect x="{x - 24}" y="-34" width="48" height="50" rx="6" fill="url(#clipface)" stroke="#0a0a0b" stroke-width="2"/>'
                      f'<rect x="{x - 22}" y="-32.5" width="44" height="3" rx="1.5" fill="rgba(255,255,255,.5)"/>'
                      f'<rect x="{x - 11}" y="-23" width="22" height="15" rx="2" fill="#050506" stroke="rgba(255,255,255,.2)" stroke-width="1.5"/>')
_SVG = '<svg class="bdg-cord {c}" viewBox="-700 -330 1348 744" fill="none" stroke-linecap="round" aria-hidden="true">{b}</svg>'
CORD = (_SVG.format(c="shade", b="".join(f'<path d="{d}" stroke="#000" stroke-width="19"/>' for d in _LOOPS))
        + _SVG.format(c="", b='<defs><linearGradient id="clipface" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#74767e"/><stop offset=".3" stop-color="#3d3f45"/><stop offset="1" stop-color="#1d1e22"/></linearGradient></defs>'
                      + "".join(_tube(d) for d in _LOOPS) + _clip(100) + _clip(548)))
# The computer on the wrist gets the same treatment as the badge, and no frame: the arm of the suit is cut out of the lab page
# without the computer (grab_parts.js), comes in from the edge of the screen and lies flat, turned a little. The computer is laid
# on it as a layer of its own, so the page can put shadows between the two, glass over the screen and a raised edge on the keys.
# The dial turns the pages, so the pages can be chosen: name, what it shows, picture.
WZ = -4                            # the arm is turned by this many degrees
AH = 900 / 1873                    # the arm's height over its width
PAGES = [("Time", "Turn back in counts down, and Outside for counts up.", "w-time"),
         ("Body", "Helmet CO2, heart and warmth, each beside its usual range.", "w-body"),
         ("Outside", "Time to sunset, the orbit, and how hot the handrail is.", "w-outside"),
         ("Job", "One step at a time, with its part lit in the drawing.", "w-job"),
         ("Way back", "How far the airlock is, and which rail leads to it.", "w-back")]
WRIST = ("The computer on the arm of the space suit, seen from straight above. The arm comes in from the edge of the page. The screen shows 3 hours 6 minutes before turning back, and beside it are two keys and a thumb dial",
         "Outside: the computer on the wrist, with keys and a dial for a gloved hand.")
# a caption: where it points on the arm's picture (across and down, 0 to 1), up or down, which way its words run, how long its line
# is (in arm widths) in a wide window and on a phone, where two captions share a level and one has to stand clear of the other,
# the words
WTAGS = [(.216, .06, "up", "l", .06, .06, "Strapped to the arm of the suit"),
         (.668, .298, "up", "r", .14, .21, "Two keys, named on the screen"),
         (.7443, .493, "dn", "r", .25, .25, "A thumb dial turns the pages"),
         (.17, .783, "dn", "l", .13, .13, "Large type, read at arm's length through a visor")]

# the lines and labels over a picture are hidden until this is pressed: it sits by the picture and shows all of them at once (the press is in next/kit.py)
def notes(what):
    return (f'<button type="button" class="nt" aria-pressed="false" aria-label="Notes on {e(what)}"><svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M10 3.6v6.2"/><circle cx="10" cy="12.4" r="1.9"/><path d="M4 3.6h12"/></svg>Notes</button>')

NOTES_CSS = """
.nt{appearance:none;display:inline-flex;align-items:center;justify-content:center;gap:8px;box-sizing:border-box;min-height:44px;padding:0 18px 0 14px;margin:0;border:1px solid rgba(255,255,255,.2);border-radius:999px;background:rgba(255,255,255,.07);color:#F4EEE4;font:inherit;font-size:16px;line-height:1;font-weight:500;letter-spacing:0;white-space:nowrap;cursor:pointer;transition:background .25s ease,color .25s ease}
.nt:hover{background:rgba(255,255,255,.14)}.nt[aria-pressed="true"]{background:#F1EADF;border-color:#F1EADF;color:#141312}.nt:focus-visible{outline:2px solid #F4EEE4;outline-offset:3px}
html:not(.js) .nt{display:none}
:is(.wst-tag,.bdg-tag){opacity:0;visibility:hidden;transition:opacity .3s ease,visibility 0s .3s}
:is(.wst,.bdg):has(.nt[aria-pressed="true"]) :is(.wst-tag,.bdg-tag){opacity:1;visibility:visible;transition:opacity .4s ease}
@media (prefers-reduced-motion: reduce){:is(.nt,.wst-tag,.bdg-tag){transition:none !important}}
"""

def projw(u, v):
    """the same as proj(), for the arm"""
    a = math.radians(WZ)
    x, y = u - .5, (v - .5) * AH
    return (.5 + x * math.cos(a) - y * math.sin(a)) * 100, (AH / 2 + x * math.sin(a) + y * math.cos(a)) / AH * 100

# The voice graph is the lab's own (voicePath in Crew-iPad-talk): columns of 3 px, 3 px apart, mirrored round a middle line, 25
# columns a second, and the same sum for each column. The screen is taken without it (grab_parts.js) and the page draws it over
# the picture as one long strip that steps to the left behind a window, so it moves without a script. The count of seconds is
# a strip of ten pictures from the lab page, stepped once a second. Both start again after ten seconds.
VW, VH, VP = 93, 81, 250           # columns in the window, its height, columns in one round of the loop
VBOX = (630.25, 282.5, 555, 81)    # where the graph stands on the lab page, which is 1210 by 834
CBOX = (907.75 - 180, 475.5, 360, 112)     # where the count stands: its middle, and the width of the strip's pictures
SHOWS = 4                          # the second on show when nothing moves, as in the lab's picture

def voice_strip():
    half = (VH / 3 - 1) / 2
    def hsh(k):
        x = math.sin(k * 12.9898) * 43758.5453
        return x - math.floor(x)
    def cells(j):     # how many cells a column rises from the middle; near the join of the loop the voice drops, as between words
        k = j % VP + 40 + 37
        swell = max(0, math.sin(k * .23) * .65 + math.sin(k * .09 + 1.7) * .55)
        join = min(1, (j % VP + 1) / 8, (VP - j % VP) / 8)
        return math.floor(half * min(1, swell) * (.3 + .7 * hsh(k)) * join + .5)
    n = VP + VW
    d = "".join(f"M{j * 6} {(half - c) * 3:g}h3v{(2 * c + 1) * 3}h-3z" for j, c in ((j, cells(j)) for j in range(n)))
    return f'<svg viewBox="0 0 {n * 6 - 3} {VH}" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/></svg>'

def talk_live():     # what the page draws over the picture of the talk screen
    (x, y, w, h), (cx, cy, cw, ch) = VBOX, CBOX
    return (f'<span class="vox" aria-hidden="true" style="left: {x / 12.10:.3f}%; top: {y / 8.34:.3f}%; width: {w / 12.10:.3f}%; height: {h / 8.34:.3f}%">{voice_strip()}</span>'
            f'<span class="vox-n" aria-hidden="true" style="left: {cx / 12.10:.3f}%; top: {cy / 8.34:.3f}%; width: {cw / 12.10:.3f}%; height: {ch / 8.34:.3f}%"><img src="{L.PICS["d-talk-count"]}" alt=""></span>')

GLYPH = '<svg viewBox="0 0 96 96" fill="none" stroke="currentColor" stroke-width="4.5" aria-hidden="true"><path d="M48 44V64M48 71V84M39 84V46A9 9 0 0 1 57 46V60M57 68V84M30 66V46A18 18 0 0 1 66 46V84M30 73V80M21 74V46A27 27 0 0 1 75 46V54M75 61V76M12 52V46A36 36 0 0 1 84 46V68M12 59V68"/></svg>'
# the picture key, the rule, what it means here, what the picture shows
RULES = [("rule-1", "Privacy first", "Each person chooses what the others see, and the wall says so when someone shares nothing.", "Two crew cards side by side. Moreau shows 6 hours 50 of sleep. Brandt's card says shares nothing"),
         ("rule-2", "Colour only when it means something", "Amber is outside the usual range, red is an alarm, and green is checked and safe.", "Selin's short sleep in amber, a fire alarm in red and an all clear in green"),
         ("rule-3", "One order at a time", "In an alarm, each state gives one order in the largest words on the wall, and everyone is counted before anyone fights the fire.", "The fire alarm says stay here, mask on, and counts 3 of 7 people safe"),
         ("rule-4", "One design system", "Galley was drawn first for the kitchen and then used for the wall, the suit and the badge.", "Four details in one style: a kitchen ticket, a crew card, the suit's turn back time and the badge")]
SOURCES = ("References: NASA-STD-3001 and NASA/SP-2010-3407, the Canadian Urological Association on kidney stones, US Central Command on giving blood, "
           "the screens Territory Studio made for The Martian, Meta's Muse Charm for a badge that is all screen, and Natural Earth for the map. The people and their readings are made up. "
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
<div class="shell {shell} par-near"><div class="shot"><img src="{L.PICS[key]}" alt="{e(alt)}" style="display: block; width: 100%; aspect-ratio: {w} / {h}">{talk_live() if key == "d-talk" else ""}</div></div>
</div>
<figcaption class="par-cap">{e(text)}</figcaption>
</div>
</figure>'''


def lit(code):
    return "".join(f'<i class="{c}"></i>' if c != " " else "<i></i>" for c in code)


def when(k, tail=""):
    """the selector for "state k is on show": chosen, or nothing chosen yet and k is the one shown first"""
    return f'.bdg:has(input[value="{k}"]:checked){tail}' + (f', .bdg:not(:has(input:checked)){tail}' if k == SHOWN else "")


def bdg_rules():
    """for each state: its picture, the colour its light throws on the table, and the key lit where the lab lights it"""
    out = []
    for k, (_, _, c, _, key) in enumerate(STATES):
        out.append(f'{when(k, f" .s{k}")}{{opacity:1}}')
        if c: out.append(f'{when(k)}{{--lc:{LAMP[c]}}}')
        if key: out.append(f'{when(k, " .bdg-key")}{{background:linear-gradient(90deg,#b9bac0,#fff 60%,#d7d8dc);box-shadow:0 0 calc(var(--bw) * .014) rgba(255,255,255,.55),calc(var(--bw) * .003) calc(var(--bw) * .006) calc(var(--bw) * .008) rgba(0,0,0,.7)}}')
    return "\n".join(out)


def bdg_moves():
    """the light of a voice flickers and the light of an alarm flashes, in the lab's own steps: a dark veil over the strip does
    it on the picture, and the glow on the table follows"""
    out = []
    for k, (_, _, _, move, _) in enumerate(STATES):
        if move:
            t = "1.4s" if move == "voice" else "1.2s"
            out.append(f'{when(k, " .bdg-dim")}{{animation:bdveil{move} {t} steps(1) infinite}}')
            out.append(f'{when(k, " .bdg-sp")}{{animation:bd{move} {t} steps(1) infinite}}')
    return "\n".join(out)


def badge():     # the badge on a table, seen from above, and beside it the states of its screen, which can be chosen
    alt, say, note = BADGE
    screens = "\n".join(f'<img class="bdg-scr s{k}" src="{L.PICS[f"b-s{k}"]}" alt="">' for k in range(len(STATES)))
    tl, tk, tc = proj(.36, .044), proj(1.004, .5), proj(.2, -.2)     # the middle of the light, the middle of the key, between the loops
    states = "\n".join(f'''<label class="st st{k}"><input type="radio" name="bdg-light" value="{k}"><span class="mini" aria-hidden="true"><i{f' class="{c}"' if c else ""}></i></span><span class="st-n">{n}</span><span class="st-d">{e(d)}</span></label>''' for k, (n, d, c, _, _) in enumerate(STATES))
    return f'''<figure class="ex bdg" style="margin: 0">
<div class="bdg-in" style="{PAD}">
<div class="bdg-stage">
<div class="bdg-box">
<div class="bdg-obj">
<i class="bdg-sh far" aria-hidden="true"></i><i class="bdg-sh mid" aria-hidden="true"></i><i class="bdg-sh near" aria-hidden="true"></i>
<i class="bdg-sp" aria-hidden="true"></i>
{CORD}
<i class="bdg-key" aria-hidden="true"></i>
<div class="bdg-face" role="img" aria-label="{e(alt)}">
{screens}
<svg class="bdg-dim" viewBox="0 0 588 20" preserveAspectRatio="none" aria-hidden="true"><path d="M4.2 20A37 37 0 0 1 37 0H551A37 37 0 0 1 583.8 20Z"/></svg>
<i class="bdg-glass" aria-hidden="true"></i>
<i class="bdg-edge" aria-hidden="true"></i>
</div>
</div>
<span class="bdg-tag tg-key" style="left: {tk[0]:.2f}%; top: {tk[1]:.2f}%"><span>The key talks and reads your finger</span></span>
</div>
</div>
<figcaption class="bdg-side">
<p class="bdg-say" style="margin: 0">{e(say)}</p>
{notes("the badge")}
<fieldset class="bdg-states" style="margin: 0; min-width: 0">
<legend>Choose a state to see the screen</legend>
{states}
</fieldset>
<p class="bdg-note" style="margin: 0">{e(note)}</p>
</figcaption>
</div>
</figure>'''


def wrist():     # the computer on the arm of the suit, with no frame: the arm comes in from the edge of the screen
    alt, say = WRIST
    pics = "\n".join(f'<img class="p{k}" src="{L.PICS[key]}" alt="{e(alt) if k == 0 else ""}">' for k, (_, _, key) in enumerate(PAGES))
    tags = "\n".join(f'<span class="wst-tag {d} {side}" style="left: {x:.2f}%; top: {y:.2f}%; --ln: {ln}; --lp: {lp}"><span>{e(t)}</span></span>'
                     for (x, y), d, side, ln, lp, t in ((projw(u, v), d, side, ln, lp, t) for u, v, d, side, ln, lp, t in WTAGS))
    pages = "\n".join(f'<label class="pg pg{k}"><input type="radio" name="wst-page" value="{k}"><span>{n}</span></label>' for k, (n, _, _) in enumerate(PAGES))
    says = "\n".join(f'<p class="wst-d d{k}" style="margin: 0">{e(d)}</p>' for k, (_, d, _) in enumerate(PAGES))
    return f'''<figure class="ex wst" style="margin: 0">
<div class="wst-stage">
<div class="wst-box">
<div class="wst-obj">
<img class="wst-arm" src="{L.PICS["w-arm"]}" alt="">
<i class="wst-round" aria-hidden="true" style="-webkit-mask-image: url({L.PICS["w-arm"]}); mask-image: url({L.PICS["w-arm"]})"></i>
<div class="wst-unit">
<i class="wst-sh far" aria-hidden="true"></i><i class="wst-sh mid" aria-hidden="true"></i><i class="wst-sh near" aria-hidden="true"></i>
<div class="wst-face">
{pics}
<i class="wst-glass" aria-hidden="true"></i>
<i class="wst-key k1" aria-hidden="true"></i><button type="button" class="wst-dial" aria-label="Turn the dial to the next page"><i aria-hidden="true"></i></button><i class="wst-key k2" aria-hidden="true"></i>
<i class="wst-edge" aria-hidden="true"></i>
</div>
</div>
</div>
{tags}
</div>
</div>
{notes("the wrist computer")}
<figcaption class="wst-side" style="{PAD}">
<p class="wst-say" style="margin: 0">{e(say)}</p>
<fieldset class="wst-pages" style="margin: 0; min-width: 0">
<legend>Drag the dial on the wrist, or pick a page</legend>
<div class="wst-row">
{pages}
</div>
{says}
</fieldset>
</figcaption>
</figure>'''


def part(i, cid, name, why, rows):
    out, flip = [], False
    if cid == "badge": out.append(badge())
    for k, r in enumerate(rows):
        out.append(row(k, flip, *r))
        if r[6] == "side": flip = not flip
    if cid == "spacewalk": out.append(wrist())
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
<dt style="font-size: 15px; line-height: 1.3; color: #E8E0D4">{k}</dt>
<dd style="margin: 4px 0 0; font-size: 17px; font-weight: 600; line-height: 1.35">{e(v)}</dd>
</div>''' for k, v in FACTS)
    rules = "\n".join(f'''<li class="rule see" style="--d: {i % 2}; {CARD}; border-radius: {L.R["l"]}">
<img src="{L.PICS[k]}" alt="{e(alt)}" loading="lazy">
<h3>{e(t)}</h3>
<p>{e(r)}</p>
</li>''' for i, (k, t, r, alt) in enumerate(RULES))
    parts = "\n".join(part(i, *c) for i, c in enumerate(PARTS))
    bar = L.bar("project", [(c[1], "#" + c[0]) for c in PARTS], [("grid", "All work", "#top"), ("go", "Next: Restaurant OS", "#next")])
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
<main id="main">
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
</main>
<footer id="next" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: clamp(48px, 6cqw, 88px)">
<a class="next-grid g-night" href="#restaurant-os">
<div style="position: relative; display: flex; flex-direction: column; justify-content: flex-end; padding: clamp(24px, 3cqw, 40px); {CARD}; border-radius: {L.R["l"]}">
<p style="margin: 0; font-size: 17px; line-height: 1.3; color: var(--soft)">Next project</p>
<p style="margin: 10px 0 0; {L.H["big"]}">Restaurant OS</p>
<p style="margin: 14px 0 28px; font-size: 19px; line-height: 1.45">One restaurant on three screens. The AI proposes, and a person decides.</p>
{L.sign("go")}
</div>
{frame("kitchen", "A kitchen order screen standing in a lit niche in a dark concrete wall", "47%", "16 / 10", "next")}
</a>
</footer>
{L.closing("in-project")}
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
.next-grid{{display:grid;grid-template-columns:5fr 7fr;gap:16px;color:var(--on);text-decoration:none}}
.next-grid:hover{{color:var(--on);text-decoration:none}}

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
.shot{{position:relative}}
.vox{{position:absolute;overflow:hidden;-webkit-clip-path:polygon(0 48%,7.6% 0,92.4% 0,100% 48%,100% 52%,92.4% 100%,7.6% 100%,0 52%);clip-path:polygon(0 48%,7.6% 0,92.4% 0,100% 48%,100% 52%,92.4% 100%,7.6% 100%,0 52%)}}
.vox svg{{display:block;width:calc(100% * {(VP + VW) * 6 - 3} / {VW * 6 - 3});height:100%;fill:#7fd3e6}}
.vox-n{{position:absolute;overflow:hidden}}
.shot .vox-n img{{display:block;width:100%;height:1000%;border-radius:0;background:none;transform:translateY(-{SHOWS * 10}%)}}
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
{NOTES_CSS}.bdg{{background:radial-gradient(46% 70% at 26% 48%,rgba(255,232,204,.13),rgba(255,232,204,0) 72%),radial-gradient(60% 80% at 30% 20%,rgba(255,224,188,.1),rgba(255,224,188,0) 70%),linear-gradient(180deg,#1A1918,#111110)}}
.bdg{{position:relative;padding:0;--bw:min(50cqw,calc(58vh * 1.565));--rad:calc(var(--bw) * .0731)}}
.bdg-in{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-content:center;min-height:calc(var(--bw) * 1.2);padding-top:48px;padding-bottom:48px}}
.bdg-stage{{position:absolute;left:calc(var(--bw) * -.018);top:calc(var(--bw) * .37);width:var(--bw)}}
.bdg-box{{position:relative;aspect-ratio:602 / 385;--dy:2.4cqw}}
.bdg-obj{{position:absolute;inset:0;transform:rotate({RZ}deg)}}
.bdg-obj > *{{position:absolute;inset:0}}
.bdg-sh{{border-radius:var(--rad);background:#000}}
.bdg-sh.near{{inset:-.25%;opacity:.95;filter:blur(calc(var(--bw) * .005))}}
.bdg-sh.mid{{inset:1.6% -2% -4.4% 2%;opacity:.88;filter:blur(calc(var(--bw) * .012))}}
.bdg-sh.far{{inset:4% -6% -13% 5%;opacity:.7;filter:blur(calc(var(--bw) * .05))}}
.bdg-obj > .bdg-cord{{inset:auto;left:-108.02%;top:-79.71%;width:208.02%;height:179.71%;overflow:visible;pointer-events:none}}
.bdg-obj > .bdg-cord.shade{{transform:translate(1%,2.6%);opacity:.62;filter:blur(calc(var(--bw) * .011))}}
.bdg-obj > .bdg-sp{{inset:auto;left:2.78%;top:-11%;width:94.44%;height:20%;background:color-mix(in srgb,var(--lc,transparent) 50%,transparent);filter:blur(calc(var(--bw) * .034))}}
.bdg-obj > .bdg-key{{inset:auto;left:calc(100% - 1px);top:27.53%;width:.85%;height:44.94%;border-radius:0 calc(var(--bw) * .005) calc(var(--bw) * .005) 0;background:linear-gradient(90deg,#4b4d55,#a9aab1 60%,#5c5e66);box-shadow:calc(var(--bw) * .003) calc(var(--bw) * .006) calc(var(--bw) * .008) rgba(0,0,0,.7)}}
.bdg-face{{border-radius:var(--rad);overflow:hidden;background:#000}}
.bdg-scr{{position:absolute;inset:0;display:block;width:100%;height:100%;opacity:0}}
.bdg-dim{{position:absolute;left:1.163%;top:1.818%;width:97.674%;height:5.195%;fill:#000;opacity:0}}
.bdg-face::before{{content:"";position:absolute;inset:0;z-index:1;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.1' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E");background-size:calc(var(--bw) * .22);opacity:.07;mix-blend-mode:overlay;pointer-events:none}}
.bdg-edge{{position:absolute;inset:0;z-index:2;border-radius:var(--rad);padding:calc(var(--bw) * .0085);background:linear-gradient(128deg,rgba(255,255,255,.95),rgba(255,255,255,.34) 20%,rgba(255,255,255,.04) 44%,rgba(0,0,0,.45) 68%,rgba(0,0,0,.88));-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none}}
.bdg-glass{{position:absolute;inset:0;z-index:2;background:linear-gradient(128deg,rgba(255,255,255,.11),rgba(255,255,255,.03) 24%,rgba(255,255,255,0) 42%),linear-gradient(112deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.035) 38%,rgba(255,255,255,.085) 46%,rgba(255,255,255,.035) 54%,rgba(255,255,255,0) 62%),radial-gradient(90% 120% at 100% 100%,rgba(0,0,0,.34),rgba(0,0,0,0) 60%);background-size:100% 100%,260% 100%,100% 100%;background-position:0 0,38% 0,0 0;background-repeat:no-repeat;pointer-events:none}}
.bdg i.w{{background:#fff;color:#fff}}.bdg i.b{{background:#7fd3e6;color:#7fd3e6}}.bdg i.r{{background:#ff4b44;color:#ff4b44}}.bdg i.a{{background:#ffb938;color:#ffb938}}
{bdg_rules()}
.bdg-tag{{position:absolute;width:0;height:0;font-size:clamp(13px,1.1cqw,16px);line-height:1.3;white-space:nowrap;color:#CFC7BB;--len:calc(var(--bw) * .1)}}
.bdg-tag::before{{content:"";position:absolute;left:0;width:1px;height:var(--len);background:currentColor;opacity:.6}}
.bdg-tag::after{{content:"";position:absolute;left:-2px;top:-2.5px;width:5px;height:5px;border-radius:50%;background:currentColor}}
.bdg-tag > span{{position:absolute;padding:3px 9px;border-radius:9px;background:rgba(14,13,12,.74);color:#F4EEE4}}
.tg-light{{--len:calc(var(--bw) * .052)}}
.tg-light::before{{bottom:0}}
.tg-light > span{{left:0;bottom:calc(var(--len) + 6px)}}
.tg-key{{--len:calc(var(--bw) * .37)}}
.tg-key::before{{top:0}}
.tg-key > span{{right:0;top:calc(var(--len) + 6px)}}
.tg-cord::before, .tg-cord::after{{display:none}}
.tg-cord > span{{left:0;top:0}}
.bdg-side{{position:relative;grid-column:9 / span 4;display:flex;flex-direction:column;gap:22px}}
.bdg-say{{font-weight:300;font-size:clamp(21px,2.05cqw,29px);line-height:1.3;letter-spacing:-.005em}}
.bdg-states{{display:flex;flex-direction:column;gap:2px;padding:6px;border:1px solid rgba(255,255,255,.1);border-radius:{L.R["l"]};background:rgba(255,255,255,.045)}}
.bdg-states legend{{padding:0 8px;font-size:15px;line-height:1.3;color:#CFC7BB}}
.st{{position:relative;display:grid;grid-template-columns:44px minmax(0,1fr);column-gap:14px;row-gap:1px;align-items:center;min-height:44px;padding:8px 12px;border-radius:{L.R["s"]};cursor:pointer}}
.st input{{position:absolute;opacity:0;width:1px;height:1px;margin:0}}
.st:hover{{background:rgba(255,255,255,.06)}}
.st:has(:checked), .bdg:not(:has(input:checked)) .st{SHOWN}{{background:rgba(255,255,255,.13);box-shadow:inset 0 0 0 1px rgba(255,255,255,.28)}}
.st:has(:focus-visible){{outline:2px solid currentColor;outline-offset:2px}}
.mini{{grid-row:1 / span 2;display:flex;height:9px}}
.mini i{{flex:1;box-sizing:border-box;border:1px solid rgba(255,255,255,.4);border-radius:5px 5px 0 0}}
.mini i[class]{{border-color:transparent}}
.st-n{{font-size:17px;line-height:1.3;font-weight:600}}
.st-d{{grid-column:2;font-size:15px;line-height:1.35;color:#CFC7BB}}
.bdg-note{{font-size:16px;line-height:1.45;color:#CFC7BB}}
.wst{{position:relative;padding:0;--aw:min(94cqw,150vh);background:radial-gradient(46% 62% at 42% 46%,rgba(255,232,204,.13),rgba(255,232,204,0) 72%),radial-gradient(60% 80% at 20% 10%,rgba(255,224,188,.08),rgba(255,224,188,0) 70%),linear-gradient(180deg,#1A1918,#111110)}}
.wst-stage{{position:relative;width:var(--aw);margin-left:calc(var(--aw) * -.03);padding:calc(var(--aw) * var(--pt,.03) + 40px) 0 calc(var(--aw) * .05 + 56px)}}
.wst-box{{position:relative;aspect-ratio:1873 / 900;--dy:2cqw}}
.wst-obj{{position:absolute;inset:0;transform:rotate({WZ}deg)}}
.wst-arm{{position:absolute;inset:0;display:block;width:100%;height:100%;filter:drop-shadow(calc(var(--aw) * .003) calc(var(--aw) * .006) calc(var(--aw) * .005) rgba(0,0,0,.9)) drop-shadow(calc(var(--aw) * .016) calc(var(--aw) * .034) calc(var(--aw) * .034) rgba(0,0,0,.62))}}
.wst-round{{position:absolute;inset:0;-webkit-mask-size:100% 100%;mask-size:100% 100%;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;background:linear-gradient(180deg,rgba(255,255,255,0) 10%,rgba(255,255,255,.085) 24%,rgba(255,255,255,.03) 44%,rgba(0,0,0,0) 56%,rgba(0,0,0,.42) 86%,rgba(0,0,0,.6));pointer-events:none}}
.wst-unit{{position:absolute;left:11.212%;top:19.222%;width:66.204%;height:60.444%;--ur:calc(var(--aw) * .0022)}}
.wst-unit > *{{position:absolute;inset:0}}
.wst-sh{{border-radius:var(--ur);background:#000}}
.wst-sh.near{{inset:-.3%;opacity:.95;filter:blur(calc(var(--aw) * .003))}}
.wst-sh.mid{{inset:1.6% -1.2% -4% 1.2%;opacity:.88;filter:blur(calc(var(--aw) * .009))}}
.wst-sh.far{{inset:5% -3.6% -13% 3.6%;opacity:.66;filter:blur(calc(var(--aw) * .03))}}
.wst-face{{border-radius:var(--ur);overflow:hidden;background:#26282d}}
.wst-face > *{{position:absolute}}
.wst-face img{{inset:0;display:block;width:100%;height:100%;opacity:0;transition:opacity .16s linear}}
.wst-face::before{{content:"";position:absolute;inset:0;z-index:1;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.1' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='240' height='240' filter='url(%23n)'/%3E%3C/svg%3E");background-size:calc(var(--aw) * .14);opacity:.06;mix-blend-mode:overlay;pointer-events:none}}
.wst-glass{{left:1.855%;top:4.228%;width:76.774%;height:91.176%;z-index:2;box-shadow:inset calc(var(--aw) * .0016) calc(var(--aw) * .0032) calc(var(--aw) * .005) rgba(0,0,0,.9),inset calc(var(--aw) * -.0006) calc(var(--aw) * -.0012) calc(var(--aw) * .002) rgba(255,255,255,.14);background:linear-gradient(128deg,rgba(255,255,255,.075),rgba(255,255,255,.02) 22%,rgba(255,255,255,0) 40%),linear-gradient(112deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.03) 38%,rgba(255,255,255,.07) 46%,rgba(255,255,255,.03) 54%,rgba(255,255,255,0) 62%),radial-gradient(90% 120% at 100% 100%,rgba(0,0,0,.26),rgba(0,0,0,0) 60%);background-size:100% 100%,260% 100%,100% 100%;background-position:0 0,38% 0,0 0;background-repeat:no-repeat;pointer-events:none}}
.wst-key, .wst-dial{{left:79.919%;width:18.065%;z-index:2;pointer-events:none}}
.wst-dial{{pointer-events:auto;appearance:none;margin:0;padding:0;border:0;color:inherit;font:inherit;cursor:grab;touch-action:none;overflow:hidden}}.wst-dial.on{{cursor:grabbing}}
/* the roller is drawn as a drum: the ridges are even around it, so towards both sides they crowd together and turn away from the
   light. This is it at rest; the script in kit.py draws the same drum turned */
.wst-dial i{{position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgb(11,11,12) 0.00%,rgb(23,23,24) 0.11%,rgb(14,14,15) 0.24%,rgb(2,2,3) 0.30%,rgb(6,6,7) 0.92%,rgb(54,54,55) 0.96%,rgb(50,50,52) 1.72%,rgb(27,27,29) 2.15%,rgb(4,5,5) 2.33%,rgb(11,11,12) 3.73%,rgb(92,92,95) 3.81%,rgb(79,79,83) 5.19%,rgb(42,42,45) 5.90%,rgb(7,7,8) 6.18%,rgb(15,16,17) 8.32%,rgb(132,132,135) 8.43%,rgb(107,108,113) 10.37%,rgb(56,57,61) 11.35%,rgb(9,9,11) 11.73%,rgb(19,20,22) 14.51%,rgb(168,168,172) 14.64%,rgb(133,134,139) 17.08%,rgb(68,69,74) 18.28%,rgb(11,11,13) 18.74%,rgb(23,23,26) 22.06%,rgb(197,197,201) 22.22%,rgb(152,153,160) 25.06%,rgb(77,78,84) 26.43%,rgb(12,13,15) 26.95%,rgb(25,26,29) 30.68%,rgb(217,217,221) 30.87%,rgb(164,165,172) 33.99%,rgb(83,84,89) 35.49%,rgb(13,14,16) 36.05%,rgb(26,27,30) 40.05%,rgb(224,224,229) 40.25%,rgb(167,168,175) 43.54%,rgb(83,84,90) 45.10%,rgb(13,14,16) 45.69%,rgb(25,26,29) 49.80%,rgb(220,220,225) 50.00%,rgb(160,161,168) 53.34%,rgb(79,80,86) 54.90%,rgb(12,13,15) 55.49%,rgb(23,24,27) 59.56%,rgb(204,204,208) 59.75%,rgb(145,146,152) 63.00%,rgb(71,72,77) 64.51%,rgb(11,12,13) 65.08%,rgb(20,21,24) 68.95%,rgb(177,177,181) 69.13%,rgb(123,124,129) 72.17%,rgb(60,60,65) 73.57%,rgb(9,10,11) 74.09%,rgb(17,17,19) 77.62%,rgb(143,143,146) 77.78%,rgb(97,97,101) 80.49%,rgb(46,47,50) 81.72%,rgb(7,8,9) 82.17%,rgb(12,13,14) 85.22%,rgb(104,104,106) 85.36%,rgb(67,68,71) 87.64%,rgb(31,32,34) 88.65%,rgb(5,5,6) 89.02%,rgb(8,8,9) 91.46%,rgb(65,65,67) 91.57%,rgb(39,40,41) 93.33%,rgb(18,18,19) 94.10%,rgb(3,3,3) 94.37%,rgb(4,4,4) 96.12%,rgb(32,32,32) 96.19%,rgb(16,17,17) 97.37%,rgb(7,7,7) 97.85%,rgb(1,1,1) 98.01%,rgb(1,1,2) 99.00%,rgb(11,11,12) 99.04%,rgb(8,8,9) 99.58%,rgb(4,4,5) 99.76%,rgb(1,1,1) 99.81%,rgb(1,1,2) 100.00%,rgb(11,11,12) 100.00%)}}
.wst-dial i::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.7),rgba(0,0,0,0) 20%,rgba(255,255,255,.1) 40%,rgba(0,0,0,0) 62%,rgba(0,0,0,.78)),linear-gradient(180deg,rgba(0,0,0,.62),rgba(0,0,0,0) 9%,rgba(0,0,0,0) 91%,rgba(0,0,0,.55));box-shadow:inset 0 0 0 calc(var(--aw) * .0014) #0B0C0E,inset calc(var(--aw) * .004) 0 calc(var(--aw) * .006) rgba(0,0,0,.85),inset calc(var(--aw) * -.004) 0 calc(var(--aw) * .006) rgba(0,0,0,.85)}}
.wst-dial::after{{content:"";position:absolute;inset:0;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,0);transition:box-shadow .2s ease}}.wst-dial:hover::after,.wst-dial.on::after{{box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.55)}}
.wst-dial:focus-visible{{outline:2px solid #F4EEE4;outline-offset:3px}}
.wst-key{{height:26.471%;background:linear-gradient(158deg,rgba(255,255,255,.13),rgba(255,255,255,.02) 38%,rgba(0,0,0,.2));box-shadow:calc(var(--aw) * .0016) calc(var(--aw) * .0034) calc(var(--aw) * .004) rgba(0,0,0,.8),0 0 0 1px rgba(0,0,0,.5),inset 1px 1px 0 rgba(255,255,255,.3),inset -1px calc(var(--aw) * -.0018) 0 rgba(0,0,0,.5)}}
.wst-key.k1{{top:4.228%}}.wst-key.k2{{top:68.934%}}
.wst-dial{{isolation:isolate;top:33.64%;height:32.353%;border-radius:calc(var(--aw) * .003);background:#0B0C0E}}
.wst-edge{{inset:0;z-index:3;border-radius:var(--ur);padding:calc(var(--aw) * .0036);background:linear-gradient(128deg,rgba(255,255,255,.9),rgba(255,255,255,.3) 20%,rgba(255,255,255,.04) 44%,rgba(0,0,0,.45) 68%,rgba(0,0,0,.88));-webkit-mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0);pointer-events:none}}
.wst:not(:has(input:checked)) .wst-face .p0, .wst:has(input[value="0"]:checked) .wst-face .p0, .wst:has(input[value="1"]:checked) .wst-face .p1, .wst:has(input[value="2"]:checked) .wst-face .p2, .wst:has(input[value="3"]:checked) .wst-face .p3, .wst:has(input[value="4"]:checked) .wst-face .p4{{opacity:1}}
.wst:not(:has(input:checked)) .d0, .wst:has(input[value="0"]:checked) .d0, .wst:has(input[value="1"]:checked) .d1, .wst:has(input[value="2"]:checked) .d2, .wst:has(input[value="3"]:checked) .d3, .wst:has(input[value="4"]:checked) .d4{{display:block}}
.wst-tag{{position:absolute;width:0;height:0;font-size:clamp(13px,1.1cqw,16px);line-height:1.3;white-space:nowrap;color:#CFC7BB;--len:calc(var(--aw) * var(--ln))}}
.wst-tag::before{{content:"";position:absolute;left:0;width:1px;height:var(--len);background:currentColor;opacity:.6}}
.wst-tag::after{{content:"";position:absolute;left:-2px;top:-2.5px;width:5px;height:5px;border-radius:50%;background:currentColor}}
.wst-tag > span{{position:absolute;text-shadow:0 0 8px rgba(0,0,0,.9),0 1px 2px rgba(0,0,0,.8)}}
.wst-tag.up::before{{bottom:0}}.wst-tag.up > span{{bottom:calc(var(--len) + 6px)}}
.wst-tag.dn::before{{top:0}}.wst-tag.dn > span{{top:calc(var(--len) + 6px)}}
.wst-tag.l > span{{left:0}}.wst-tag.r > span{{right:0}}
.wst-side{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;align-items:start;padding-bottom:clamp(44px,6.4cqw,100px)}}
.wst-say{{grid-column:1 / span 5;font-weight:300;font-size:clamp(21px,2.05cqw,29px);line-height:1.3;letter-spacing:-.005em}}
.wst > .nt{{position:absolute;top:calc(var(--aw) * .458 + 40px);right:clamp(20px,6.7cqw,96px);z-index:3}}.bdg-side > .nt{{align-self:flex-start}}
.wst-pages{{grid-column:7 / span 6;padding:0;border:0}}
.wst-pages legend{{padding:0 8px 8px;font-size:15px;line-height:1.3;color:#CFC7BB}}
.wst-row{{display:flex;gap:2px;padding:6px;border:1px solid rgba(255,255,255,.1);border-radius:{L.R["l"]};background:rgba(255,255,255,.045)}}
.pg{{position:relative;flex:1 1 auto;display:flex;align-items:center;justify-content:center;min-height:44px;padding:0 8px;border-radius:{L.R["s"]};font-size:16px;line-height:1.3;font-weight:600;white-space:nowrap;cursor:pointer}}
.pg input{{position:absolute;opacity:0;width:1px;height:1px;margin:0}}
.pg:hover{{background:rgba(255,255,255,.06)}}
.pg:has(:checked), .wst:not(:has(input:checked)) .pg0{{background:rgba(255,255,255,.13);box-shadow:inset 0 0 0 1px rgba(255,255,255,.28)}}
.pg:has(:focus-visible){{outline:2px solid currentColor;outline-offset:2px}}
.wst-d{{display:none;padding:12px 8px 0;font-size:16px;line-height:1.45;color:#CFC7BB}}
@media (prefers-reduced-motion: no-preference){{
{bdg_moves()}
.vox svg{{animation:vox {VP / 25:g}s steps({VP // 2}) infinite}}
.shot .vox-n img{{animation:voxn {VP / 25:g}s steps(10) infinite}}
}}
@keyframes vox{{to{{transform:translateX(-{VP * 6 / ((VP + VW) * 6 - 3) * 100:.4f}%)}}}}
@keyframes voxn{{from{{transform:translateY(0)}}to{{transform:translateY(-100%)}}}}
@keyframes bdvoice{{0%{{opacity:1}}30%{{opacity:.55}}50%{{opacity:.9}}80%{{opacity:.65}}}}
@keyframes bdflash{{0%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes bdveilvoice{{0%{{opacity:0}}30%{{opacity:.45}}50%{{opacity:.1}}80%{{opacity:.35}}}}
@keyframes bdveilflash{{0%{{opacity:0}}50%{{opacity:.65}}}}
.reel-wall,.reel-line{{display:none}}
.rules{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}}
.rule{{overflow:clip;padding:0 0 28px}}.rule img{{display:block;width:100%;aspect-ratio:5 / 3;border-bottom:1px solid rgba(255,255,255,.1)}}
.rule h3{{margin:24px clamp(20px,2cqw,28px) 8px;font-family:'Mona Sans',sans-serif;font-stretch:125%;font-weight:400;font-size:clamp(21px,1.9cqw,27px);line-height:1.2;letter-spacing:-.006em}}
.rule p{{margin:0 clamp(20px,2cqw,28px);max-width:34em;font-size:18px;line-height:1.45;color:#CFC7BB}}
@supports (animation-timeline: view()){{
{MOVE}{{
.par-far{{animation:far linear both;animation-timeline:view()}}
.par-near{{animation:near linear both;animation-timeline:view()}}
.par-cap{{animation:cap linear both;animation-timeline:view()}}
.bdg-box{{animation:bdgmove linear both;animation-timeline:view()}}
.bdg-glass{{animation:bdgglare linear both;animation-timeline:view()}}
.wst-box{{animation:bdgmove linear both;animation-timeline:view()}}
.wst-glass{{animation:bdgglare linear both;animation-timeline:view()}}
.hero{{view-timeline-name:--hero;view-timeline-axis:block}}
.hero .pic{{animation:heropic linear both;animation-timeline:--hero;animation-range:exit 0% exit 100%}}
.hero .hero-h{{animation:herotext linear both;animation-timeline:--hero;animation-range:exit 0% exit 70%}}
}}
}}
@keyframes far{{from{{transform:translateY(-8%)}}to{{transform:translateY(8%)}}}}
@keyframes near{{from{{transform:translateY(2.6cqw)}}to{{transform:translateY(-2.6cqw)}}}}
@keyframes cap{{from{{transform:translateY(5.5cqw)}}to{{transform:translateY(-5.5cqw)}}}}
@keyframes bdgmove{{from{{transform:translateY(var(--dy))}}to{{transform:translateY(calc(0cqw - var(--dy)))}}}}
@keyframes bdgglare{{from{{background-position:0 0,4% 0,0 0}}to{{background-position:0 0,78% 0,0 0}}}}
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
.bdg{{--bw:min(92cqw,620px)}}
.wst{{--aw:min(120cqw,900px);--pt:.09}}
.wst-stage{{margin-left:calc(var(--aw) * -.078)}}
.wst-tag{{--len:calc(var(--aw) * var(--lp))}}
.wst-side{{display:flex;flex-direction:column;gap:22px}}
.wst > .nt{{position:relative;top:auto;right:auto;display:flex;margin:0 auto 22px}}.wst-pages{{order:-1}}.bdg-side > .nt{{order:-2;align-self:center}}
.wst-say{{font-size:21px;font-weight:400;line-height:1.35;letter-spacing:0}}
.pg{{font-size:15px;padding:0 4px}}
.bdg-in{{display:block;min-height:0;padding-top:0}}
.bdg-stage{{position:relative;left:auto;top:auto;margin-left:calc(0px - clamp(20px, 6.7cqw, 96px) - var(--bw) * .018);padding:calc(var(--bw) * .4) 0 calc(var(--bw) * .27)}}
.tg-cord > span{{top:calc(var(--bw) * -.075)}}
.bdg-side{{margin-top:0;gap:20px}}
.bdg-states{{order:-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px}}
.st{{display:flex;flex-direction:column;align-items:flex-start;gap:4px;padding:10px 10px 11px}}
.mini{{width:44px;margin-bottom:3px}}
.st-n{{font-size:16px}}.st-d{{font-size:14px;line-height:1.3}}
.bdg-say{{font-size:21px;font-weight:400;line-height:1.35;letter-spacing:0}}
.ex-in.side{{display:block}}
.side figcaption,.lead figcaption{{width:auto;margin:22px 0 0;font-size:19px;font-weight:400;line-height:1.4;letter-spacing:0}}
.side.tallshot .ex-col{{width:min(100%,calc(78vh * var(--r)),420px)}}
.par-cap{{animation:none !important}}
}}
@container (max-width: 600px){{
header .stage.wide{{height:125cqw !important}}
.rules{{grid-template-columns:minmax(0,1fr)}}
.bleed img{{height:68.9cqw}}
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
