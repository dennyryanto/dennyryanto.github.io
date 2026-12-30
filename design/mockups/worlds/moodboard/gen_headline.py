#!/usr/bin/env python3
"""Writes the board of wordings for the headline of the door: each one set in the glass headline at its real size, in a 1440
   window and on a phone, so the lines and where they cross the doorway can be judged, not only the words.
   usage: gen_headline.py [plain]"""
import os, sys, html
import gen_landing as L

e = html.escape
KEY, TITLE = "Headline.dc.html", "The headline: five wordings"
OPTS = [
 ("A", ("Design leadership,", "measured in outcomes."), "On your live site",
  "It names the field and the promise. Nobody acts in it, so it reads as a motto."),
 ("B", ("I lead design that", "moves the numbers."), "Chosen, on the landing now",
  "A full sentence with you in it. The bands under it give the numbers, so it does not have to."),
 ("C", ("Design strategy,", "turned into results."), "",
  "From your own sentence on the site, \u201cI\u2019ve turned design strategy into P&L results\u201d."),
 ("D", ("I build design teams", "that deliver results."), "",
  "Puts the team first. From \u201crebuilt how teams design, plan and ship\u201d."),
 ("E", ("Lower cost,", "higher conversion."), "",
  "The two outcomes your site names. The most concrete and the least about you. It is not a sentence."),
]
TOP = f"width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size"
PICK = ('<span style="display: inline-block; margin-left: 14px; padding: 3px 12px 4px; border-radius: 8px; background: #F1E9DD; color: #141312; '
        'font-size: 18px; font-weight: 600; vertical-align: 4px">{}</span>')


def opt(k, lines, tag, why):
    words = " ".join(lines)
    return f'''<section style="margin-top: 72px">
<h2 style="margin: 0 0 8px; {L.HEAD}; font-weight: 500; font-size: 34px; line-height: 1.2; letter-spacing: -0.008em">{k}. {e(words)}{PICK.format(e(tag)) if tag else ""}</h2>
<p style="margin: 0 0 24px; max-width: 1100px; font-size: 22px; line-height: 1.45; color: #D8D0C4">{e(why)}</p>
<div style="display: flex; gap: 40px; align-items: flex-start">
<div style="{TOP}; flex: none; width: 1440px; --H: 900px; --P: max(var(--H), 62.5cqw)">
{L.hero(True, lines)}
</div>
<div style="{TOP}; flex: none; width: 390px; --H: 838px; --P: max(var(--H), 62.5cqw)">
{L.hero(True, lines)}
</div>
</div>
</section>'''


def page():
    return f'''<div class="mock" style="box-sizing: border-box; width: 1990px; padding: 64px 60px 80px; background: {L.PAGE}; color: {L.INK}; {L.SANS}">
<h1 style="margin: 0 0 14px; {L.HEAD}; font-size: 62px; line-height: 1.08; letter-spacing: -0.01em">The headline</h1>
<p style="margin: 0; max-width: 1200px; font-size: 26px; line-height: 1.45">Five wordings, each set in the glass headline at its real size, in a 1440 window and on a phone. The line under it is the same in all five. Every wording uses words from your site and adds no fact.</p>
{"".join(opt(*o) for o in OPTS)}
</div>'''


if __name__ == "__main__":
    b = page()
    open(os.path.join(L.HERE, "project", KEY), "w").write(L.doc(False, b, TITLE, KEY, 1990))
    if len(sys.argv) > 1 and sys.argv[1] == "plain": open(os.path.join(L.HERE, "_plain", "Headline.html"), "w").write(L.doc(True, b, TITLE, KEY, 1990))
    print(KEY, L.SIZES.get(KEY, 6400))
