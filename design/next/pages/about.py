import kit as K
import tools3d
from kit import e, icon

ROLES = [("Appsindo", "Lead UI/UX Designer at a software house", "Jul 2011 to Sep 2016", "#earlier-work"),
         ("Dash and Lumio", "Founder and director, VP of Design", "Nov 2016 to Oct 2024", "dash-lumio.html"),
         ("Dash and Lumio", "Commissioner (board)", "Jan 2021 to now", "dash-lumio.html#board"),
         ("LinkAja", "Product Design Lead at an e-wallet", "Sep 2021 to Jun 2023", "linkaja.html"),
         ("Komunal", "Senior Manager, Product Design and PM Oversight", "Jun 2024 to Nov 2025", "komunal.html"),
         ("Independent", "Product and AI Design Consultant", "Nov 2025 to now", "ai.html")]


def roles():
    """the roles as plain rows, no bars (asked for by the owner): name, role, dates. The whole row is the link"""
    # a second role at the same company sits under the first one, and its name is there for screen readers only
    same = lambda i: ' class="ro-same"' if i and ROLES[i][0] == ROLES[i - 1][0] else ""
    li = "".join(f'<li{same(i)} style="--d: {i}"><a href="{h}"><strong>{e(n)}</strong><span class="ro-r">{e(r)}</span><span class="ro-d">{e(d)}</span>{icon("go")}</a></li>' for i, (n, r, d, h) in enumerate(ROLES))
    return f'<div style="{K.PAD}"><ol class="ro see">{li}</ol></div>'


OLD = [("ap-genki", "Genki Sushi", "A four-module queuing system: kiosk, queue display, manager and mobile reservations for peak-hour demand.",
        "A tablet with a yellow screen that asks for the number of customers, beside a thermal printer with a queue ticket coming out"),
       ("ap-foodhall", "Foodhall", "Self-service grocery: customer app, kiosk, runner and pickup modules for checkout without queues.",
        "An upright self-checkout kiosk with avocados, peppers and broccoli in the basket and the total to pay. A phone on its left shows the shop with photos of fresh food, and a phone on its right shows the order being prepared, with its pick up number"),
       ("ap-summarecon", "Summarecon Malls", "A receipt-to-points rewards app, removing on-site queues and adding spend insights for the malls.",
        "Three phone screens of a mall rewards app: the home screen with a membership card, points, stamps and an offer from a bakery, a shop receipt read by the camera, and the list of receipts sent with the points for each"),
       ("ap-mata2", "MATA2", "Cinema schedules, reviews and ticketing in one app, praised by local tech press.",
        "Three dark phone screens of a cinema app: a film page scrolled to its run time, synopsis and cast, the showtimes of three cinemas as rings on a clock, like the countdown circle at the start of a film, with the sky turning from day to night and a small train at the time now, and a paid ticket with the film's poster")]


MORE = {"ap-genki": [("ap-genki-staff", "The queue display on a wall screen: A27 goes to table 12, two more numbers with their tables, and the next four. Beside it the queue manager on a tablet, with the waiting groups sorted by size"),
                     ("ap-genki", "A tablet with a yellow screen that asks how many people, beside a thermal printer with a ticket for number A27 coming out"),
                     ("ap-genki-guest", "Three phone screens for the guest: booking a table on a month drawn as a sushi belt, where each plate is a day with tables left, waiting in line as A27, and the table that is ready")]}     # several pictures: the project takes the full width, its first picture too


def earlier():
    pic = lambda k, alt: f'''<div class="shell photo"><div class="shot"><img src="{K.PICS[k]}" alt="{e(alt)}" loading="lazy" style="display: block; width: 100%; aspect-ratio: {K.SIZES[k][0]} / {K.SIZES[k][1]}"></div></div>'''
    cells = "\n".join(f'''<li class="see{" two" if k in MORE else ""}" style="--d: {i}">
{"".join(pic(*m) for m in MORE.get(k, [(k, alt)]))}
<p><strong>{e(name)}</strong><span>{e(line)}</span></p>
</li>''' for i, (k, name, line, alt) in enumerate(OLD))
    return f'<div class="ew-wrap" style="{K.PAD}"><ul class="ew">{cells}</ul></div>'


CAPS = [("flag", "Leadership", ["Transformation leadership", "Product strategy and discovery", "Product management oversight", "Delivery operating models (Agile, Scrum, PRD standards)",
                                "Stakeholder management", "Corporate governance", "Business development", "Mentoring"]),
        ("pen", "Design", ["Design systems", "UX strategy and audits", "Information architecture", "User research", "Prototyping", "Accessibility", "UI and UX design"]),
        ("spark", "AI and emerging tech", ["Agentic orchestration", "Agentic workflows and automation", "AI-native SDLC", "AI feature strategy", "AI-assisted prototyping",
                                           "Prompt engineering", "Model Context Protocol (MCP)"])]


def caps():
    cols = "\n".join(f'<li style="--d: {i}"><p class="cp-h">{icon(ic)}<strong>{e(name)}</strong></p><ul>' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul></li>"
                     for i, (ic, name, items) in enumerate(CAPS))
    return f'<ul class="cp">{cols}</ul>'


MARKS = [("lg-ismaya", "Ismaya Group"), ("lg-sogo", "SOGO"), ("lg-map", "MAP"), ("lg-philips", "Philips"), ("lg-dana", "DANA"), ("lg-tokopedia", "Tokopedia"),
         ("lg-netflix", "Netflix"), ("lg-jasamarga", "Jasamarga"), ("lg-summarecon", "Summarecon"), ("lg-lafayette", "Galeries Lafayette"), ("lg-genki", "Genki Sushi"), ("lg-rainbow", "Rainbow")]


def marks():
    return '<ul class="mk">' + "".join(f'<li style="--d: {i}"><img src="{K.PICS[k]}" alt="{e(n)}" loading="lazy" width="{K.SIZES[k][0]}" height="{K.SIZES[k][1]}"></li>' for i, (k, n) in enumerate(MARKS)) + "</ul>"


SPEC = {
    "slug": "about", "name": "About",
    "title": "About Denny Ryanto, product design leader in Jakarta",
    "desc": "Fifteen years across four companies: Appsindo, Dash and Lumio, LinkAja and Komunal. Now a product and AI design consultant, open to a Head or AVP of Product Design role in Jakarta.",
    "hero": None,
    "line": "A designer and builder at heart.",
    "facts": [("Experience", "15+ years in digital product and transformation"), ("Now", "Product and AI design consultant"), ("Board", "Commissioner, Dash and Lumio"),
              ("Education", "B.A. Graphic Design, Pelita Harapan University"), ("Open to", "Head or AVP roles in Jakarta")],
    "intro": f'<img class="me" src="{K.PICS["me"]}" alt="Denny Ryanto" width="96" height="96">I have led product design for fifteen years, and founded a product company along the way. '
             "I lead with outcomes: lower cost to serve, higher conversion, and products used by tens of millions. "
             "I also like to build. With AI I now take my own ideas from Figma to a working GitHub repo, so I can test one before I ask a team to build it.",
    "mid": tools3d.html() + tools3d.JS,      # right after "from Figma to a working GitHub repo"
    "changed_h": "In short",
    "changed": [("15+ years", "In digital product and transformation, across fintech, enterprise and consumer products."),
                ("Four companies", "Appsindo, Dash and Lumio, LinkAja and Komunal. Independent since 2025."),
                ("Three certificates", "From Anthropic: AI-Native SDLC Playbook, Claude Code 101, and AI Fluency: Framework and Foundations."),
                ("B.A. Graphic Design", "Pelita Harapan University, 2004 to 2008.")],
    "nav": ["Timeline", "Earlier work", "Capabilities", "Clients"],
    "parts": [("timeline", "Timeline", "Six roles since 2011. Each one opens its project.", [roles()]),
              ("earlier-work", "Earlier work", "Appsindo Technology is a software house and agency that designs and builds apps for its clients. Four of the products I designed there, from 2011 to 2016.", [earlier()]),
              ("capabilities", "Capabilities", "What I lead, what I design, and how I work with AI.", [K.fig("Three groups", caps(), "")]),
              ("clients", "Clients and brands", "Brands I have designed for.", [K.fig("Twelve brands", marks(), "")])],
    "css": tools3d.CSS + ".lead-in .t3d{margin-top:clamp(20px,3cqw,44px)}"
           ".ro{margin:0;padding:0;list-style:none;border-bottom:1px solid rgba(255,255,255,.14)}.ro li{border-top:1px solid rgba(255,255,255,.14)}"
           ".ro a{display:grid;grid-template-columns:calc((100% + 24px) / 3 - 24px) minmax(0,1fr) auto 20px;column-gap:24px;align-items:baseline;padding:15px 0;color:inherit;text-decoration:none}"
           ".ro strong{font-size:20px;line-height:1.3;font-weight:600;font-stretch:112%}.ro-r{font-size:17px;line-height:1.35}.ro-d{min-width:176px;text-align:right;font-size:16px;line-height:1.35;color:#B9B2A7}.ro .ic{align-self:center;color:#B9B2A7;transition:transform .2s ease}"
           ".ro li.ro-same{border-top:0}.ro-same a{position:relative;padding-top:0}.ro-same strong{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.ro-r{grid-column:2}@media (hover:hover){.ro a:hover .ic{transform:translateX(4px);color:inherit}.ro a:hover strong{text-decoration:underline;text-underline-offset:4px}.ro-same a:hover .ro-r{text-decoration:underline;text-underline-offset:4px}}"
           "@container (max-width: 760px){.ro a{grid-template-columns:minmax(0,1fr);row-gap:2px;padding:12px 0}.ro .ro-same a{padding-top:0}.ro strong{font-size:18px}.ro-d{min-width:0;text-align:left;font-size:14px}.ro-r{grid-column:1;font-size:15.5px;color:#D9D2C7}.ro .ic{display:none}}"
           ".me{display:block;width:96px;height:96px;margin:0 0 28px;border-radius:50%;object-fit:cover}"
           ".ew-wrap{padding-top:clamp(36px,4.4cqw,64px);padding-bottom:clamp(36px,4.4cqw,64px)}"
           ".ew{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,3.4cqw,48px) 24px;margin:0;padding:0;list-style:none}"
           ".ew .two{grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px}.ew .two>.shell{margin-top:24px}.ew .two>.shell:first-child{grid-column:1/-1;margin-top:0}"
           ".ew p{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);column-gap:24px;margin:18px 0 0;font-size:17px;line-height:1.42}"
           ".ew strong{font-size:19px;line-height:1.3;font-weight:600}.ew span{color:#B9B2A7}"
           # a picture here casts no shadow: the one the shells carry fell across the words under it
           ".ew .shell.photo{box-shadow:0 0 0 1px rgba(255,255,255,.12) !important}.ew .shell.photo::before,.ew .shell.photo::after{box-shadow:none !important}.ew p{position:relative;z-index:1}"
           # the brands come in once, one after another, when the section comes into view: the tile rises, its logo sharpens and lights up, then it rests
           "@media (prefers-reduced-motion: no-preference){html.js .see:not(.in) .mk li{opacity:0}"
           "html.js .see.in .mk li{animation:mk-tile .8s cubic-bezier(.2,.8,.2,1) calc(var(--d) * 85ms + 80ms) backwards}html.js .see.in .mk img{animation:mk-logo 1.5s cubic-bezier(.3,.7,.2,1) calc(var(--d) * 85ms + 240ms) backwards}}"
           "@keyframes mk-tile{from{opacity:0;transform:translateY(28px) scale(.92)}}"
           "@keyframes mk-logo{0%{opacity:0;scale:.72;filter:brightness(0) invert(1) blur(10px)}45%{opacity:1;scale:1;filter:brightness(0) invert(1) blur(0)}65%{opacity:1}}"
           ".mk li,.mk img{transition:border-color .2s ease,opacity .2s ease}"
           ".mk li:hover{border-color:rgba(255,255,255,.34)}.mk li:hover img{opacity:1}"
           ".cp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 24px;margin:0;padding:0;list-style:none}"
           ".cp-h{display:flex;gap:10px;align-items:center;margin:0 0 12px;font-size:18px;line-height:1.3}.cp-h strong{font-weight:600}.cp-h .ic{color:#B9B2A7}"
           ".cp ul{margin:0;padding:0;list-style:none}.cp ul li{padding:10px 0;border-top:1px solid rgba(255,255,255,.12);font-size:16.5px;line-height:1.35;color:#D9D2C7}"
           ".mk{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}"
           ".mk li{display:grid;place-items:center;aspect-ratio:16 / 9;border:1px solid rgba(255,255,255,.1);border-radius:12px}"
           ".mk img{display:block;width:auto;height:auto;max-width:58%;max-height:44%;object-fit:contain;filter:brightness(0) invert(1);opacity:.66}"
           "@container (max-width: 1000px){.cp{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:36px}.mk{grid-template-columns:repeat(4,minmax(0,1fr))}}"
           "@container (max-width: 720px){.ew,.ew .two{grid-template-columns:minmax(0,1fr)}.ew .two>.shell{margin-top:16px}.ew p{grid-template-columns:minmax(0,1fr);row-gap:6px}}"
           "@container (max-width: 560px){.cp{grid-template-columns:minmax(0,1fr)}.mk{grid-template-columns:repeat(3,minmax(0,1fr))}}",
}
