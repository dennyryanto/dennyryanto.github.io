#!/usr/bin/env python3
"""Writes a project's own page, the room that "Enter this room" opens: one place, and the camera moves for each screen.
   The first one is the space station on the long wall. The text is the site's own (design/tools/build_hifi.py).
   usage: gen_room.py [plain]"""
import os, sys, html
import gen_landing as L

e = html.escape
PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
# picture, where the label sits, where the work is in the picture (for a phone), name, why, what the picture shows, alt
SCENES = [("crew", "right", "29%", "Crew wall", "It hangs where everyone eats, so it has to be useful without telling too much.",
           "Seven people, what each is doing, and one reading if they share it.",
           "The crew wall leaning on a long concrete wall at night, seen from low down, with a card for each of the seven people aboard"),
          ("medic", "right", "42%", "Medic", "Only the medic and the patient see it. The ship suggests, and the medic decides.",
           "Brandt has pain on the left side. Three ways forward, each with one number.",
           "The medic's screen on the same wall, seen from the right and above: readings, a drawing of the body, and three ways forward"),
          ("suit", "left", "92%", "Spacewalk", "Both ends of the radio read the same numbers. What runs out first decides when to turn back.",
           "Inside: whoever watches sees the whole suit.",
           "The suit display on the same wall, seen close and square on: 3 hours 6 minutes before turning back, around a drawing of the suit")]
RULES = ["Privacy first: each person chooses what the others see, and the wall says so when someone shares nothing.",
         "Colour only when it means something. Amber is outside the usual range, red is an alarm, and green is checked and safe.",
         "In an alarm, each state gives one order in the largest words on the wall, and everyone is counted before anyone fights the fire.",
         "One design system, Galley, drawn first for the kitchen and then used for the wall, the suit and the badge."]


def scene(pic, side, px, name, why, shows, alt, first=False):
    return f'''<section id="{pic}" style="position: relative; margin-top: {"0" if first else "clamp(48px, 8cqw, 120px)"}">
{L.stage(pic, alt, px, True)}
<div class="label label-{side}">
<div data-glass class="g-night" style="box-sizing: border-box; padding: 22px 24px 24px; {L.glass("night")}">
<h2 style="margin: 0; {L.SERIF}; font-size: 44px; line-height: 1">{name}</h2>
<p style="margin: 12px 0 0; font-size: 19px; line-height: 1.45">{e(why)}</p>
<p style="margin: 8px 0 0; font-size: 16px; line-height: 1.4; color: var(--soft)">{e(shows)}</p>
</div>
</div>
</section>'''


def page():
    rules = "\n".join(f'<li style="padding: 20px 0; border-top: 1px solid {L.RULE}; font-size: 20px; line-height: 1.45">{e(r)}</li>' for r in RULES)
    s = [scene(*x, first=(i == 0)) for i, x in enumerate(SCENES)]
    return f'''<div id="top" onPointerMove="{{{{ move }}}}" style="width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw)">
{L.bar()}
<header style="{PAD}; padding-top: clamp(140px, 14cqw, 200px); padding-bottom: clamp(48px, 6cqw, 88px)">
<p style="margin: 0 0 20px; font-size: 18px; line-height: 1.4; color: {L.MUTED}">Space station. Lab, GUI exploration, 2026.</p>
<h1 style="margin: 0; max-width: 1100px; {L.SERIF}; font-size: clamp(44px, 6.1cqw, 96px); line-height: 0.98; letter-spacing: -0.01em">A space station where the crew chooses what the wall shows.</h1>
<p style="margin: 32px 0 0; max-width: 760px; font-size: 21px; line-height: 1.5">Screens for a crew of seven: a wall in the galley, a screen for the medic, a fire alarm, a display for spacewalks and a badge to talk with. They grew out of the kitchen screen, because both are read from a distance by people with busy hands.</p>
</header>
{s[0]}
<div style="{PAD}; padding-top: clamp(64px, 8cqw, 120px); padding-bottom: clamp(8px, 2cqw, 24px); display: flex; flex-wrap: wrap; gap: 24px 64px">
<h2 style="flex: 1 1 260px; margin: 0; {L.SERIF}; font-size: clamp(34px, 3.4cqw, 48px); line-height: 1.1">Four rules for every screen</h2>
<ul style="flex: 2 1 480px; margin: 0; padding: 0; list-style: none">
{rules}
</ul>
</div>
{s[1]}
{s[2]}
<div style="{PAD}; padding-top: clamp(64px, 8cqw, 120px); padding-bottom: 24px">
<p style="margin: 0; max-width: 760px; font-size: 20px; line-height: 1.5; color: {L.MUTED}">Still to come to this wall: the fire alarm, the wrist computer and the badge.</p>
</div>
<footer class="g-night" style="{PAD}; padding-top: clamp(48px, 6cqw, 88px); padding-bottom: clamp(64px, 8cqw, 120px); display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 32px">
<p style="margin: 0; {L.SERIF}; font-size: clamp(40px, 5cqw, 72px); line-height: 1">Next room: Restaurant OS</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px">
{L.button("night", "Enter the next room", "#restaurant-os")}
{L.button("night", "Back to the doorway", "#top", False)}
</div>
</footer>
</div>'''


if __name__ == "__main__":
    key = "Room.dc.html"
    open(os.path.join(L.HERE, "project", key), "w").write(L.doc(False, page(), "Space station", key))
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(L.HERE, "_plain", "Room.html"), "w").write(L.doc(True, page(), "Space station", key))
    print(key, L.SIZES.get(key, 6400))
