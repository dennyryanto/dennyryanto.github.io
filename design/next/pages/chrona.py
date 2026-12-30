"""Chrona, from its own repository: the store screens and single pieces of the interface, with the words of its public landing page made shorter."""
import kit as K

PIECES = [[("ch-overlap", 1730, 841, 78, "A suggestion card: Wednesday at 7 works for three of the four people invited"),
           ("ch-birthday", 1520, 451, 100, "A birthday lunch on the calendar, in pink"),
           ("ch-nudge", 1440, 554, 84, "A note that you have not seen Tyler in three weeks, with a button to plan something")],
          [("ch-circlerow", 1630, 321, 92, "A circle of three people, last active five days ago, with a button to plan"),
           ("ch-nlfield", 1630, 341, 92, "A plan typed in Bahasa and English, with the day, time and people picked out in red"),
           ("ch-planned", 1490, 380, 62, "Brunch at Beau, 11:30 to 13:00, on the calendar")]]


def pieces():
    """single parts of the interface laid flat in two rows that run off both edges and drift past each other as the page moves"""
    rows = "\n".join('<div class="pc-row">' + "".join(
        f'<img src="{K.PICS[k]}" alt="{K.e(alt)}" loading="lazy" style="aspect-ratio: {w} / {h}; border-radius: {r / w * 100:.2f}% / {r / h * 100:.2f}%">' for k, w, h, r, alt in row) + "</div>" for row in PIECES)
    return f'<figure class="pieces see" aria-label="Parts of the interface">\n{rows}\n</figure>'


CSS = """
.pieces{margin:0;padding:clamp(28px,4cqw,64px) 0 clamp(48px,7cqw,110px);overflow:clip;display:grid;gap:clamp(14px,2cqw,30px)}
.pc-row{display:flex;align-items:center;justify-content:center;gap:clamp(14px,2cqw,30px);width:118cqw;margin-left:-9cqw}
.pc-row img{display:block;flex:1 1 0;min-width:0;width:0;background:#FBF8F4;box-shadow:0 24px 50px rgba(0,0,0,.45)}
.pc-row:nth-child(2){align-items:flex-start}
@container (max-width: 720px){.pc-row{width:230cqw;margin-left:-65cqw}}
@supports (animation-timeline: view()){@media (prefers-reduced-motion: no-preference){
.pc-row{animation:pc-a linear both;animation-timeline:view()}.pc-row:nth-child(2){animation-name:pc-b}
@keyframes pc-a{from{translate:4cqw 0}to{translate:-4cqw 0}}@keyframes pc-b{from{translate:-4cqw 0}to{translate:4cqw 0}}}}
"""

ASK = [
    K.demo("ai-chrona", "Chrona reads your week and your circle's availability, then drafts the plan in one tap. A second tap sends it.", "side", K.WARM),
    K.shot("ch-ask", "Or ask in your own words. Every suggestion says why: the overlap it found, a place you keep going back to, something a friend mentioned.",
           "A chat with Chrona. A request for a Saturday brunch becomes a draft plan with a time, a place, the reasons and a send button", "phone", "side", K.WARM),
    K.shot("ch-compose", "It launches in Jakarta first, so you can write in Bahasa, English or both. Chrona picks out the day, the time and the people.",
           "The new plan sheet. A sentence in Bahasa and English has filled in the day, the time and two people, with a warning about a clash", "phone", "side", K.WARM),
    pieces(),
]
CIRCLES = [
    K.shot("ch-circle", "A circle stays between plans. It keeps its colour, its last plan and its people, so the next plan starts with one tap.",
           "The Circle screen: a circle called Inner with its last plan and a button to plan again, then three other circles", "phone", "side", K.WARM),
]
INVITES = [
    K.strip([("ch-invites", "Accept, decline or suggest another time", "The Invites screen, with two invitations that each have decline, counter and accept buttons"),
             ("ch-replies", "Four replies in, one time out", "A dinner with one yes, two other times suggested and one no. Chrona suggests the time that suits most people")],
            "Friends answer with a swipe. When they suggest different times, Chrona reads every reply and proposes the one that suits the most people.", K.WARM),
]
CAL = [
    K.strip([("ch-today", "Day", "A day with four plans on a time line and a red line at the time now"),
             ("ch-week", "Week", "A week as a list of days, with free days ready to fill"),
             ("ch-month", "Month", "A month with a dot for each plan, today in red")],
            "The calendar works without the AI. Your own events sit beside the plans you make with friends, and local holidays are already in it.", K.WARM),
]
PULSE = [
    K.shot("ch-pulse", "Pulse is a timeline of your circles. When someone has slipped out of your week, Chrona says so once and offers a plan.",
           "The Pulse screen: a timeline of confirmed plans, with a yellow note that you have not seen Tyler in three weeks", "phone", "side", K.WARM),
    K.fig("The habit loop",
          K.d_loop([("spark", "Plan", "The AI drafts the plan.", False), ("person", "Show up", "The target is more than 60% of plans completed.", False),
                    ("loop", "Repeat", "The target is more than 40% retention.", False)], "Every week"),
          "The North Star is the share of invites sent through Chrona. The two figures are targets, not results."),
]
RULES = [
    K.fig("The engine",
          K.d_merge([("cal", "Your week"), ("people", "When the circle is free"), ("db", "Social memory")],
                    ("spark", "Chrona plans it", "The AI drafts a plan from the three."),
                    ("check", "Invite sent", "In under 120 seconds, and the plan lands on the calendar.")), ""),
    K.fig("What stays private",
          K.d_tiles([("people", "Your circles are yours", "Nobody sees your circle names, colours or members. Invitations go out one by one."),
                     ("clock", "Only free time is shared", "People who share a circle with you see when you are free, and nothing else."),
                     ("person", "Quiet mode is silent", "You can turn yourself off, and nobody is told that you did."),
                     ("chart", "No scores", "There are no streaks, no leaderboards and no comparing people.")], 4), ""),
]

SPEC = {
    "slug": "chrona", "name": "Chrona", "css": CSS,
    "title": "Chrona, a social calendar that drafts the plan for you. Denny Ryanto",
    "desc": "Chrona is a product I co-founded: a social calendar that finds when your friends are free and drafts the plan. Designed and prototyped with multi-agent Claude Code.",
    "hero": ("chrona-hero", K.CARDS["chrona"][3], "70%"), "hero_w": "38cqw",
    "line": "A social calendar that finds when your friends are free, and drafts the plan.",
    "facts": [("Role", "Co-founder, product and design"), ("When", "2025 to now"), ("First city", "Jakarta"), ("Built with", "Multi-agent Claude Code")],
    "intro": "Getting friends in the same place at the same time is hard, and a group chat makes it harder. Chrona reads everyone's week, finds the time they share and drafts the plan. You read it and send it.",
    "changed_h": "How a plan gets made",
    "changed": [("Bring your circle", "Invite your people and connect the calendar you already use."),
                ("Find the overlap", "Chrona checks everyone's week and finds when the group is free."),
                ("Send the plan", "You check the details and send. A yes puts it on the calendar.")],
    "did": ["The design system, with one colour for each circle.", "The AI interaction model: it proposes, it says why, and nothing is sent without your tap.",
            "The working prototype, built with multi-agent Claude Code.", "The app icon and the store screenshots for iPhone and Android."],
    "nav": ["Ask", "Circles", "Invites", "Calendar", "Pulse"],
    "parts": [("ask", "Ask", "Say it the way you would say it to a friend.", ASK),
              ("circles", "Circles", "Your people, grouped the way you see them.", CIRCLES),
              ("invites", "Invites", "Yes, no, or another time, without starting the conversation again.", INVITES),
              ("calendar", "Calendar", "One calendar for your own week and the plans you share.", CAL),
              ("pulse", "Pulse", "A quiet reminder of the people you have not seen.", PULSE),
              ("how", "How it works", "What Chrona uses to make a plan, and what it keeps to itself. The screens come from the prototype and show sample plans and people.", RULES)],
}
