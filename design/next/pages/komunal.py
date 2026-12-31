import kit as K
from kit import e, icon


# the same offer card, as each of the three teams ships it: a specimen in the product's own colours
def offer(team, where, own=""):
    promo = '<span class="ds-promo">Promo</span>' if team == "Marketing" and own else ""
    return f"""<li class="see{" ds-own ds-" + team.lower() if own else ""}" style="--d: {('Product', 'Engineering', 'Marketing').index(team)}">
<p class="ds-team"><strong>{team}</strong><span>{where}</span></p>
<div class="ds-card" aria-hidden="true">{promo}
<p class="ds-bank">{icon("bank")}BPR Artha Sejahtera</p>
<p class="ds-amt">Rp10.000.000</p>
<p class="ds-min">minimum penempatan</p>
<div class="ds-row"><span><i>Bunga</i>6,75%</span><span><i>Tenor</i>12 Bulan</span></div>
<div class="ds-tags"><span>E-Deposito</span><span>ARO</span></div>
<p class="ds-btn">Ajukan deposito</p>
</div>
{f'<p class="ds-tok">{own}</p>' if own else ""}
</li>"""


DS = f"""<div class="ds">
<p class="sp-label ds-when">Before</p>
<ul class="ds-three">
{offer("Product", "App", "Its own blue and corners")}
{offer("Engineering", "Web app", "A darker blue, sharper corners")}
{offer("Marketing", "Website", "A purple, a gradient and a pink tag")}
</ul>
<p class="sp-label ds-when">After</p>
<ul class="ds-three">
{offer("Product", "App")}
{offer("Engineering", "Web app")}
{offer("Marketing", "Website")}
</ul>
<div class="ds-join" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="ds-lib">
<div class="ds-lib-name"><strong>Komunal DS</strong><span>One library for design, code and the website</span></div>
<div class="ds-set"><p>Colour</p><div class="ds-sw"><i style="background: #3395FB"></i><i style="background: #2B7BEE"></i><i style="background: #14233F"></i><i style="background: #8C96A8"></i><i style="background: #E9EFFD"></i><i style="background: #1FA971"></i></div></div>
<div class="ds-set"><p>Type</p><div class="ds-ty"><b>Aa</b><span>Aa</span></div></div>
<div class="ds-set"><p>Radius</p><div class="ds-rad"><i style="border-radius: 6px 0 0 0"></i><i style="border-radius: 9px 0 0 0"></i><i style="border-radius: 12px 0 0 0"></i></div></div>
<div class="ds-set"><p>Components</p><div class="ds-cmp"><span class="ds-btn">Primary</span><span class="ds-tag">Tag</span></div></div>
</div>
</div>"""


def lanes(label, name, note, rows, form, marks, lit):
    days = "".join(f"<span>{d}</span>" for d in ("W1", "2", "3", "4", "5", "W2", "7", "8", "9", "10"))
    body = ""
    for i, (team, intake, bar, asks) in enumerate(rows):
        dots = "".join(f'<i class="ask" style="left: {a}%"></i>' for a in asks)
        body += (f'<li style="--d: {i}"><span class="sy-team">{team}</span><span class="sy-in">{intake}</span>'
                 f'<span class="sy-track">{"<i class=sy-bar></i>" if bar else ""}{dots}</span><span class="sy-done">{icon("check") if bar else icon("x")}</span></li>')
    m = "".join(f'<span style="left: {x}%">{e(t)}</span>' for x, t in marks)
    return f"""<div class="sy{" lit" if lit else ""}">
<p class="sp-label">{label}</p><p class="sp-name">{e(name)}</p>
<div class="sy-grid">
<div class="sy-head"><span></span><span>{form}</span><span class="sy-days">{days}</span><span>Done</span></div>
<ol>{body}</ol>
<div class="sy-marks"><span></span><span></span><span class="sy-m">{m}</span><span></span></div>
</div>
<p class="sp-foot">{e(note)}</p>
</div>"""


SYNC = ('<div class="sy-two">'
        + lanes("Before", "Only Engineering runs sprints", "Asks arrive on any day and through any channel. The design backlog lives in chats and DMs.",
                [("Marketing", "Chat", False, (18, 47, 73)), ("Product", "DM", False, (9, 38, 62, 88)), ("Engineering", "Tickets", True, (28, 66))], "Intake", [], False)
        + lanes("After", "One sprint, three departments", "Asks now wait for the next sprint instead of breaking the current one.",
                [("Marketing", "Form", True, ()), ("Product", "Form", True, ()), ("Engineering", "Form", True, ())], "Intake", [(0, "Cut-off, planning"), (100, "Review, retro")], True)
        + "</div>")

SHIFTS = [
    K.fig("Four shifts in 17 months",
          K.d_shift([("layers", "Design system", "Three versions of the same parts", "One library"),
                     ("bolt", "Delivery", "Web releases took weeks", "Days"),
                     ("people", "Operating model", "One of three teams ran sprints", "Three in sync"),
                     ("coins", "Product", "People left at the payment step", "About 12 points up")]),
          "Throughout, personal data, data governance and customer agreements were kept in line with ISO 27001 and the rules of OJK, Indonesia's financial regulator."),
]

PLACE = "The example is a 12-month deposit of Rp750,000,000, sent from Mandiri bank at 10:15."
FUNDING = [
    K.fig("Before: lock first, then wait",
          K.d_flow([("doc", "Virtual account issued", "Checkout gives the customer a one-time account number to pay into. The amount and the payment method are locked in.", False),
                    ("bank", "Transfer rejected", "In the bank app, the amount is over this account's transfer limit.", False),
                    ("clock", "Funds never arrive", "The system keeps waiting for the money, for three days or more.", False),
                    ("lock", "Locked out", "No new deposit until customer service steps in. The customer drops off.", "bad")]),
          PLACE + " Checkout locked the amount and the method, then waited for money that a transfer limit could block."),
    K.fig("After: check every way to pay first",
          K.d_check([("Virtual account, Permata bank", "Interbank payments are capped at Rp25M", False), ("Virtual account, Mandiri bank", "The app caps a virtual account at Rp30M a day", False),
                     ("BI-FAST, instant transfer", "At most Rp250M a transfer", False), ("RTGS, large same-day transfer", "Rp100M and up, before 15:00", True)])
          + '<div style="height: 20px"></div>'
          + K.d_flow([("route", "Route check", "Amount, bank and time are checked against every way to pay. Nothing is locked.", False),
                      ("go", "One clear step", "Send via RTGS before 15:00, and it lands the same day.", False),
                      ("check", "Funds received", "Matched to this placement, the same day, before the cut-off.", False),
                      ("coins", "Deposit active", "Rp750,000,000 at 6.75% a year.", True)]),
          "The same placement after the revamp. The app recommends the one transfer method that works for this amount, bank and time, and locks nothing until the funds land. Limits follow published bank rules and change over time."),
    K.demo("komunal-shipped-flow", "As shipped: a product is picked, the amount is checked as it is typed, one transfer method is recommended, and the deposit starts when the funds are detected.",
           "lead", K.BLUE),
    K.fig("Deposit placement funnel, DepositoBPR, a representative 30 days",
          K.d_cols([("Open app", 100, "100%", "12,840", False), ("Register", 84, "84%", "10,790", False), ("Verify identity", 71, "71%", "9,120", False),
                    ("Fund", 61, "61%", "7,830", False), ("Complete", 55, "55%", "7,060", True)], ["84%", "85%", "86%", "90%"]),
          "The share of people who reach each step after the revamp. The rise from about 43% to 55% is actual. The volumes and the step rates are illustrative, and the steps before the revamp are under NDA."),
    K.fig("Placement volume after the revamp, indexed to launch",
          K.d_line([100, 103, 106, 109, 113, 116], ["Month 1", "Month 6"], "Month 1: index 100", "Month 6: 116", [100, 110], base=92),
          "Placement volume grew by about 3% a month, 16% over six months. The index is illustrative, under NDA."),
]

SYSTEM = [
    K.fig("The same offer card, before and after one library", DS,
          "All three teams now build from one library, with one type scale, one palette and one set of corners. The cards are drawn here to show the idea."),
]

DELIVERY = [
    K.fig("Web delivery, from Sanity to Framer",
          K.d_split(("Before", "Sanity", [("tool", "A legacy platform."), ("people", "Every change depended on a developer."), ("clock", "A release took weeks.")], ""),
                    ("After", "Framer", [("pen", "From design straight to the web."), ("check", "Shipped by the design team."), ("bolt", "A release takes days.")], "")), ""),
    K.fig("One request form, one cut-off, one two-week sprint", SYNC,
          "Marketing, Product and Engineering plan, build and review on the same two weeks. The picture shows the pattern, not a real sprint."),
]

CSS = """
.ds-three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,2cqw,28px);margin:0;padding:0;list-style:none}
.ds-team{display:flex;justify-content:space-between;gap:8px;max-width:300px;margin:0 0 10px;font-size:16px;line-height:1.3}.ds-team span{color:#CFC7BB}
.ds-card{box-sizing:border-box;max-width:300px;padding:16px;border-radius:16px;background:#fff;color:#14233F;font-size:13px;line-height:1.3}
.ds-card p{margin:0}
.ds-when{margin:0 0 14px !important}.ds-three + .ds-when{margin-top:36px !important}
.ds-card{position:relative}.ds-promo{position:absolute;top:-9px;right:14px;padding:3px 9px;border-radius:999px;background:#C93A60;color:#fff;font-size:12px;font-weight:700}
.ds-bank{display:flex;gap:8px;align-items:center;font-weight:600;font-size:13.5px}.ds-bank .ic{width:16px;height:16px;color:#2B7BEE}
.ds-amt{margin-top:12px !important;font-weight:700;font-size:21px;color:#2B7BEE}
.ds-min{color:#6B7689;font-size:12.5px}
.ds-row{display:flex;gap:20px;margin-top:10px;font-weight:600}.ds-row i{display:block;font-style:normal;font-weight:400;color:#6B7689;font-size:12px}
.ds-tags{display:flex;gap:6px;margin-top:10px}.ds-tags span,.ds-tag{padding:3px 9px;border-radius:999px;background:#E9EFFD;color:#2B7BEE;font-size:12px;font-weight:600}
.ds-btn{margin-top:12px !important;padding:9px 12px;border-radius:10px;background:#2B7BEE;color:#fff;font-size:13px;font-weight:600;text-align:center}
.ds-tok{margin:10px 0 0;font-size:13.5px;line-height:1.45;color:#CFC7BB;font-variant-numeric:tabular-nums}
.ds-own .ds-card{border-radius:var(--r)}.ds-own :is(.ds-amt,.ds-bank .ic,.ds-tags span){color:var(--c)}.ds-own .ds-btn{background:var(--b,var(--c));border-radius:var(--br,var(--r))}.ds-own .ds-tags span{border-radius:var(--br,var(--r))}
.ds-product{--c:#2468C4;--r:8px}.ds-engineering{--c:#1F45B0;--r:4px}.ds-engineering .ds-amt{font-weight:800}.ds-marketing{--c:#5061CC;--r:26px;--br:999px;--b:linear-gradient(90deg,#5061CC,#C93A60)}
.ds-join{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,2cqw,28px);height:34px}
.ds-join i{margin-left:150px;width:1px;height:100%;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.5))}
.ds-lib{display:grid;grid-template-columns:minmax(0,3fr) repeat(4,minmax(0,2fr));gap:20px;align-items:center;box-sizing:border-box;padding:20px 22px;border-radius:12px;background:#F1E9DD;color:#141312}
.ds-lib-name strong{display:block;font-size:19px;line-height:1.2}.ds-lib-name span{display:block;margin-top:4px;font-size:14.5px;line-height:1.35;color:#3A3631}
.ds-set p{margin:0 0 8px;font-size:13.5px;color:#5A544C}
.ds-sw{display:flex;gap:4px}.ds-sw i{width:22px;height:22px;border-radius:6px;box-shadow:inset 0 0 0 1px rgba(20,19,18,.12)}
.ds-ty{display:flex;gap:10px;align-items:baseline}.ds-ty b{font-size:22px;line-height:1}.ds-ty span{font-size:16px}
.ds-rad{display:flex;gap:8px}.ds-rad i{width:22px;height:22px;border:solid #141312;border-width:2px 0 0 2px;box-sizing:border-box}
.ds-cmp{display:flex;gap:8px;align-items:center}.ds-cmp .ds-btn{margin:0 !important;padding:5px 12px}
.sy-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(10px,1.6cqw,24px)}
.sy{box-sizing:border-box;padding:clamp(18px,2.2cqw,30px);border:1px solid rgba(255,255,255,.16);border-radius:12px}
.sy.lit{border-color:rgba(241,233,221,.7)}
.sy-grid{font-size:14.5px;line-height:1.3}
.sy-head,.sy ol li,.sy-marks{display:grid;grid-template-columns:92px 56px minmax(0,1fr) 40px;column-gap:10px;align-items:center}
.sy-head{padding-bottom:8px;color:#CFC7BB;font-size:13px}.sy-head span:last-child{text-align:center}
.sy-days{display:grid;grid-template-columns:repeat(10,1fr)}.sy-days span{text-align:center}
.sy ol{margin:0;padding:0;list-style:none}
.sy ol li{height:40px;border-top:1px solid rgba(255,255,255,.1)}
.sy-team{font-weight:600;font-size:15px}.sy-in{color:#CFC7BB}
.sy-track{position:relative;height:100%;background:repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 1px,rgba(0,0,0,0) 1px 10%)}
.sy-bar{position:absolute;left:0;right:0;top:12px;height:16px;border-radius:5px;background:rgba(241,233,221,.3);transform-origin:0 50%}
.sy.lit .sy-bar{background:#F1E9DD}
.ask{position:absolute;top:50%;width:11px;height:11px;margin:-5.5px 0 0 -5.5px;border-radius:50%;border:2px solid #F1E9DD;background:#0D0D0E;box-sizing:border-box}
.sy-done{display:grid;place-items:center;color:#CFC7BB}.sy.lit .sy-done{color:#F1E9DD}
.sy-marks{height:26px}.sy-m{position:relative;height:100%;color:#CFC7BB;font-size:13px}
.sy-m span{position:absolute;top:6px;white-space:nowrap}.sy-m span:last-child{transform:translateX(-100%)}
@media (prefers-reduced-motion: no-preference){
html.js .see:not(.in) .sy-bar{transform:scaleX(0)}html.js .see .sy-bar{transition:transform 1s cubic-bezier(.2,.7,.2,1) calc(var(--d) * 120ms + 200ms)}
html.js .see:not(.in) .ask{transform:scale(0)}html.js .see .ask{transition:transform .4s cubic-bezier(.2,.7,.2,1) .9s}
html.js .see.in .sy:not(.lit) .ask{animation:askpulse 2.4s ease-in-out 1.4s infinite}
}
@keyframes askpulse{0%,100%{box-shadow:0 0 0 0 rgba(241,233,221,0)}50%{box-shadow:0 0 0 6px rgba(241,233,221,.14)}}
@container (max-width: 900px){
.sy-two{grid-template-columns:minmax(0,1fr)}
.ds-lib{grid-template-columns:repeat(2,minmax(0,1fr))}.ds-lib-name{grid-column:1 / -1}
.ds-join i{margin-left:50%}
}
@container (max-width: 600px){
.ds-three{display:flex;gap:12px;margin:0 -16px;padding:0 16px 6px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.ds-three li{flex:none;width:68%;scroll-snap-align:center}
.ds-three{padding-top:10px}.ds-join{display:none}.sy.lit .sy-marks{height:46px}.sy.lit .sy-m span:last-child{top:26px}.ds-lib{margin-top:18px}
.sy-head,.sy ol li,.sy-marks{grid-template-columns:86px 0 minmax(0,1fr) 26px;column-gap:6px}.sy-in,.sy-head span:nth-child(2){visibility:hidden}
.sy-days span:not(:first-child):not(:nth-child(6)){visibility:hidden}
}
"""

SPEC = {
    "slug": "komunal", "name": "Komunal Indonesia",
    "title": "Komunal, three teams on one design system and one sprint. Denny Ryanto",
    "desc": "As Senior Manager of Product Design at Komunal I moved Product, Engineering and Marketing onto one design system and one sprint, and deposit completion rose by about 12 points.",
    "hero": ("komunal", K.CARDS["komunal"][3], "64%"),
    "line": "Three teams on one design system and one sprint. Deposit completion rose from about 43% to 55%.",
    "hero_w": "41cqw",
    "facts": [("Role", "Senior Manager, Product Design and PM oversight"), ("When", "Jun 2024 to Nov 2025"), ("Company", "A regulated Indonesian fintech, with a marketplace app for deposits"),
              ("Scope", "Design system, web delivery, sprint, funding flow"), ("Team", "2 designers, a product manager and a product owner")],
    "intro": "Komunal's app, DepositoBPR, lets people open time deposits at rural banks, which usually pay more interest than commercial banks. Large transfers hit bank limits, and customers were locked out. In 17 months I redesigned that flow, and moved three teams onto one design system and one sprint.",
    "changed": [("43% to 55%", "The share of people who open the app and finish a deposit. It now checks transfer limits first."),
                ("Weeks to days", "Web releases, now shipped by design in Framer."),
                ("One system", "Shared by Product, Engineering and Marketing."),
                ("One sprint", "Two weeks long, for three departments.")],
    "did": ["Created the company's first shared design system: one source of foundations, components and tokens for Product, Engineering and Marketing.",
            "Championed the move from the legacy Sanity platform to Framer for web components, which cut release cycles from weeks to days.",
            "Led 2 designers, managed a product manager and a product owner, and put Marketing, Product and Engineering on one two-week sprint, with one request form, one cut-off and shared ceremonies.",
            "Led UX audits and a redesign of the funding flow, which lifted DepositoBPR deposit completion by about 12 percentage points."],
    "nav": ["Shifts", "Funding", "System", "Delivery"],
    "parts": [("shifts", "Four shifts", "What was wrong in each area, and what it became.", SHIFTS),
              ("funding", "Funding flow", "Checkout used to lock the amount and the method, then wait for money that a transfer limit could block. The revamp first checks which transfer methods can carry the amount.", FUNDING),
              ("system", "Design system", "The company's first shared system. Three teams had been drawing the same parts three ways.", SYSTEM),
              ("delivery", "Delivery", "A faster way to ship the website, and one sprint for the three departments.", DELIVERY)],
    "css": CSS,
}
