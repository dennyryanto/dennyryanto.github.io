import base64, pathlib, re

import kit as K

e = K.e


# ---- the certificate, live: the card from the mockup (A2-detail.html), with its three loops in step: tilt, foil strip, sheen
CARD = pathlib.Path(__file__).parent.parent / "shots/acme/card"
data = lambda name, kind: f"data:{kind};base64," + base64.b64encode((CARD / name).read_bytes()).decode()
svg = lambda name: data(name, "image/svg+xml")
IC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{}</svg>'


def bilyet(text, alt):
    print_line = " · ".join(["ACME BANK · BILYET DEPOSITO · TIDAK DAPAT DIPERJUALBELIKAN · NON-NEGOTIABLE"] * 2) + " · ACME BANK"
    rows = [("Rate", "4,25% p.a.", ""), ("Tenor", "6 months", ""),
            ("On maturity", IC.format('<path d="M3 12a9 9 0 0 1 9-9 9.75 9.75 0 0 1 6.74 2.74L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-9 9 9.75 9.75 0 0 1-6.74-2.74L3 16"/><path d="M8 16H3v5"/>') + "Roll over", "b"),
            ("Atas nama", "Denny Ryanto", "two"), ("Issued", "21 Jun 2026", "")]
    cells = "".join(f'<span class="{c}"><i>{k}</i><b>{v}</b></span>' for k, v, c in rows)
    card = f'''<div class="by" role="img" aria-label="{e(alt)}"><div class="by-card" aria-hidden="true">
<img class="by-mesh" src="{svg("gl-mesh.svg")}" alt=""><img class="by-rose" src="{svg("gl-rosette.svg")}" alt="">
<i class="by-foil"></i><i class="by-sheen"></i>
<div class="by-in">
<div class="by-top"><img src="{svg("acme-mark.svg")}" alt=""><p><b>Acme Bank</b><span>BILYET DEPOSITO</span></p><em>0417-2606-21</em><i>{IC.format('<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>')}</i></div>
<div class="by-sum"><small>{print_line}</small><span>Nominal</span><strong><u>Rp</u>100.000.000</strong><span class="by-it">Terbilang: seratus juta rupiah</span></div>
<div class="by-dl">{cells}</div>
</div></div></div>'''
    row = K.shot("ad-paper", text, alt, "plain", "side", K.WARM)          # the same row as any other screen, with the card in place of the picture
    out, n = re.subn(r"<img [^>]*>", lambda m: card, row, count=1)
    assert n == 1
    return out

PHONE = [
    K.strip([("ad-list", "Every deposit, soonest first", "My deposits: Rp 945.000.000 in 12 deposits, a maturity timeline by month, and a list where the first deposit matures in 3 days and needs a decision"),
             ("ad-january", "Only what matures in January", "The same list filtered to January 2027: three deposits, Rp 245 million"),
             ("ad-detail", "One deposit up close", "A deposit of Rp 100.000.000: its certificate at the top, then 61 days left, day 122 of 183, the interest so far and what is paid at maturity"),
             ("ad-due", "The same deposit, three days before it ends", "The same deposit three days before it matures, with the bar in orange and a line that asks for a decision")],
            "The person in this example has 12 deposits, worth Rp 945 million (on screen, jt means million). The first one matures in 3 days, so it asks for a decision.", K.WARM),
    K.fig("What a colour means",
          K.d_tiles([("flag", "Orange", "You need to decide within 7 days."),
                     ("coins", "Green", "Interest you have earned."),
                     ("star", "Gold", "How far along a deposit is, and the main button.")], 3), ""),
    bilyet("A time deposit in Indonesia comes with a certificate, the bilyet. On screen it keeps the fine lines and small print of a security document, and its foil strip changes colour as it tilts.",
           "The certificate as a dark card with fine gold lines, tilting slowly while the strip on its right edge changes colour: Acme Bank, bilyet deposito, Rp 100.000.000, 4,25% a year for 6 months, roll over at maturity"),
    K.shot("ad-paper", "The same certificate as a PDF to keep, in Indonesian.",
           "The top of the paper certificate: Acme Bank, Bilyet Deposito, serial 0417-2606-21, Rp 100.000.000, written out as seratus juta rupiah", "sheet", "side", K.WARM),
]


# ---- one thing before and after, side by side: nothing to choose
def pair(title, text, items):
    """an item: (picture, what it is, what the picture shows)"""
    li = "\n".join(f'''<li><img src="{K.PICS[k]}" alt="{e(alt)}" loading="lazy" width="{K.SIZES[k][0]}" height="{K.SIZES[k][1]}"><p>{e(t)}</p></li>''' for k, t, alt in items)
    return f'''<figure class="ops see" style="{K.PAD}">
<h3>{e(title)}</h3>
<figcaption>{e(text)}</figcaption>
<ul>
{li}
</ul>
</figure>'''


# ---- a card and its parts: the card lies in the middle, a line runs from each part to its words, and the buttons under it change its state
ANATOMY = []


def anatomy(k, title, text, width, states, parts, opens={}):
    """states: (key, name, picture, {part: (moved down, grown)}, what the picture shows); parts: (name, what it does, side, top and bottom in points of the 358 wide card);
    opens: {part: state}, the state a part needs on a phone, where the words come one at a time"""
    css = [f".an-{k}{{--aw:{width};" + "".join(f"--a{i}:{a};--b{i}:{b};" for i, (_, _, _, a, b) in enumerate(parts)) + "}"]
    for j, (sk, _, pic, moved, _) in enumerate(states):
        on = f'.an-{k}:has(input[value="{k}-{sk}"]:checked)'
        w, h = K.SIZES[pic]
        css.append(f"{on}{{--ah:{h / w * 358:.0f}}}{on} .an-{sk}{{opacity:1;visibility:visible}}")
        for i, (_, _, _, a, b) in enumerate(parts):
            d, g = moved.get(i, (0, 0))
            css.append(f"{on}{{--a{i}:{a + d};--b{i}:{b + d + g}}}" if d or g else "")
    for i in range(len(parts)):
        for on in (f'.an-{k}:has(.an-p{i} input:checked)', f'.an-{k}:has(.an-p{i}:hover)'):
            rule = f"{on}{{--a:var(--a{i});--b:var(--b{i});--lit:1}}"
            css.append(f"@media (hover: hover){{{rule}}}" if "hover" in on else rule)
        css.append(f".an-{k} .an-p{i}{{--y:calc((var(--a{i}) + min(var(--b{i}), var(--a{i}) + 96)) / 2)}}")
    # on a phone a state that is much taller than the first one slides up inside the same card, so the words under it stay in sight
    tall = lambda pic: K.SIZES[pic][1] / K.SIZES[pic][0] * 358
    base = tall(states[0][2])
    for sk, _, pic, *_ in states:
        if tall(pic) > base + 100:
            css.append(f'@container (max-width: 719.9px){{.an-{k}:has(input[value="{k}-{sk}"]:checked){{--ah:{base:.0f};--up:{tall(pic) - base:.0f}}}.an-{k} label:has([value="{k}-{sk}"]){{display:none}}'
                       f'.an-{k}:has(input[value="{k}-{sk}"]:checked) .an-pick label:first-of-type{{background:rgba(255,255,255,.16);box-shadow:inset 0 0 0 1px rgba(255,255,255,.28)}}}}')
    ANATOMY.append("".join(css))
    pics = "\n".join(f'<img class="an-{sk}" src="{K.PICS[p]}" alt="{e(alt)}" loading="lazy" width="{K.SIZES[p][0]}" height="{K.SIZES[p][1]}">' for sk, _, p, _, alt in states)
    tags = "\n".join(f'<label class="an-p an-p{i} {side}"><input type="radio" name="an-{k}-part" value="{i}"{f' data-opens="{k}-{opens[i]}"' if i in opens else ""}><strong>{e(n)}</strong><span>{e(t)}</span></label>' for i, (n, t, side, _, _) in enumerate(parts))
    pick = "\n".join(f'<label><input type="radio" name="an-{k}" value="{k}-{sk}"{"" if j else " checked"}><span>{e(n)}</span></label>' for j, (sk, n, *_) in enumerate(states))
    return f"""<figure class="an an-{k} see" style="{K.PAD}">
<h3>{e(title)}</h3>
<figcaption>{e(text)}</figcaption>
<div class="an-in">
<div class="an-card">
{pics}
<i class="an-box" aria-hidden="true"></i></div>
<fieldset class="an-pick"><legend>State of the card</legend>
{pick}
</fieldset>
<div class="an-parts" role="radiogroup" aria-label="Parts of the card">
{tags}
</div>
</div>
</figure>"""


TRIED = [
    anatomy("dep", "The deposit card", "In the list, each deposit is one card. It says which deposit it is, how long is left and what it has earned.", 460, [
        ("due", "Decision due", "ad-dep-due", {}, "A deposit of Rp 50.000.000 that matures in 3 days, with its status and bar in orange"),
        ("run", "Still running", "ad-dep-run", {}, "A deposit of Rp 40.000.000 that matures in 19 days, with its bar in gold")], [
        ("Serial number", "The bank's number for this deposit, also on its certificate.", "l", 14, 37),
        ("What happens next", "At the end the money rolls over into a new deposit, or is paid out.", "r", 38, 58),
        ("Status", "The days left. It turns orange when you need to decide.", "l", 110, 131),
        ("The bar", "It fills from the day the money goes in to the day it matures.", "r", 133, 171),
        ("Interest so far", "What the deposit has earned, before tax.", "l", 189, 215)]),
    anatomy("mat", "The maturity card", "Open a deposit, and this card says how long is left and how much you will get.", 430, [
        ("run", "61 days", "ad-mat-run", {}, "The maturity card at 61 days: day 122 of 183, interest so far, what is paid at maturity, and tax folded away"),
        ("due", "3 days", "ad-mat-due", {1: (0, 18), 2: (18, 18), 3: (18, 18), 4: (18, 18)}, "The same card at 3 days, in orange, with a line that asks for a decision before 20 December"),
        ("tax", "Tax open", "ad-mat-tax", {4: (0, 283)}, "The same card with tax opened: principal, gross interest, 20% tax, net interest and what is received")], [
        ("Days left", "The largest number, so you read it first.", "l", 12, 82),
        ("Status", "Which day you are on. Near the end, it asks you to decide.", "r", 99, 121),
        ("One bar, two readings", "Interest grows with time, so one bar shows both: money above, dates below.", "l", 133, 221),
        ("What you receive", "Your money plus the interest, after tax.", "r", 248, 294),
        ("Tax and net interest", "Folded away at first. Open it to see how it adds up.", "l", 314, 362)], {4: "tax"}),
    pair("The maturity timeline", "Above the list, this strip shows how much money comes free each month. Pick a month, and the list below keeps only those deposits.", [
        ("ad-tl-all", "At first, all 12 deposits are in the list.", "The strip of months with All 12 in a thin gold frame, and below it the heading Active deposits"),
        ("ad-tl-jan", "With January picked, the list has three.", "The same strip with January in the frame, and below it the heading Maturing in January 2027, 3 deposits")]),
]

# ---- the folding phone: pick a way to hold it. (key, name, picture, width and height in points, width the layout gets, where the fold is, sign, what happens, what the picture shows)
POSES = [
    ("closed", "Closed", "ad-duo-outer-list", 466, 678, 382, "", "M7 3.5h6.5a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H7Z", "One column, as on any phone. The controls sit on the right edge, so the list keeps its height.",
     "The closed phone: the deposit list in one column, with the controls in a strip down the right side"),
    ("tent", "Tent", "ad-duo-tent", 678, 466, 594, "", "M3.5 16 10 4.5 16.5 16", "On its side. Still one column, with the cards two in a row.", "The outer screen on its side: the total and the timeline over two columns of deposit cards"),
    ("flat", "Open", "ad-duo-split", 951, 669, 867, "v", "M2.5 10h15M10 8.5v3", "Wide enough for both: the list on the left, and the deposit you picked on the right.", "The open phone: the deposit list on the left and one deposit on the right"),
    ("book", "Book", "ad-duo-book", 951, 669, 867, "v on", "M3 5.5 10 14.5 17 5.5", "Half folded. Two equal halves, with nothing hidden in the fold.", "The half folded phone: list and deposit in two equal halves on either side of the fold"),
    ("portrait", "Upright", "ad-duo-portrait", 669, 951, 669, "h", "M5 3.5h10a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 15V5A1.5 1.5 0 0 1 5 3.5ZM10 13.8v.1", "One column again, with the controls back at the top and the bottom.", "The open phone held upright: the total and the timeline, then deposit cards in two columns"),
    ("laptop", "Laptop", "ad-duo-laptop", 669, 951, 669, "h on", "M5.5 3.5v11h11.5", "The exception. The deposit stands up in front of you, and the list lies flat below it.", "The phone folded like a laptop: one deposit on the upper half and the list on the lower half"),
]
LO, HI, LINE = 340, 920, 713
at = lambda w: f"{(w - LO) / (HI - LO) * 100:.2f}%"


def holds():
    pick = "\n".join(f'<label class="hd-l"><input type="radio" name="hold" value="{k}"{" checked" if k == "flat" else ""}><svg viewBox="0 0 20 20" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ic}"/></svg><span>{n}</span></label>'
                     for k, n, _, _, _, _, _, ic, _, _ in POSES)
    pics = "\n".join(f'<img class="hd-{k}" src="{K.PICS[p]}" alt="{e(alt)}" loading="lazy">' for k, _, p, *_, alt in POSES)
    says = "\n".join(f'<p class="hd-{k}">{e(t)}</p>' for k, *_, t, _ in POSES)
    nums = "".join(f'<b class="hd-{k}">{w}</b>' for k, _, _, _, _, w, *_ in POSES)
    return f'''<figure class="hd see" style="{K.PAD}">
<div class="hd-in">
<div class="hd-stage"><div class="hd-dev"><div class="hd-scr">
{pics}
<i class="hd-fold" aria-hidden="true"></i></div></div></div>
<div class="hd-side">
<fieldset class="hd-pick"><legend>How the phone is held</legend>
{pick}
</fieldset>
<div class="hd-say" aria-live="polite">
{says}
</div>
</div>
<div class="hd-rule">
<p>A list and an open deposit need 713 points of width to stand side by side. Below that, you see one at a time.</p>
<div class="hd-track"><i class="hd-zone one">One column</i><i class="hd-zone two">List beside deposit</i><i class="hd-line"><span>{LINE}</span></i><i class="hd-mark">{nums}</i></div>
</div>
</div>
</figure>'''


def pose_css():
    out = []
    for k, _, _, w, h, aw, fold, *_ in POSES:
        on = f'.hd:has(input[value="{k}"]:checked)'
        r = {"closed": "16 95 95 16", "tent": "16 16 95 95"}.get(k, "82 82 82 82").split()
        out.append(f'{on}{{--w:{w};--h:{h};--at:{at(aw)};' + "".join(f"--r{i}:{x};" for i, x in enumerate(r)) + "}"
                   + f'{on} .hd-{k}{{opacity:1;visibility:visible}}'
                   + (f'{on} .hd-fold{{opacity:{.7 if "on" in fold else .3};' + ("background:linear-gradient(90deg,rgba(0,0,0,0) 44%,rgba(0,0,0,.5) 49.6%,rgba(255,255,255,.12) 50.2%,rgba(255,255,255,0) 54%)}" if fold[0] == "v"
                      else "background:linear-gradient(180deg,rgba(0,0,0,0) 44%,rgba(0,0,0,.5) 49.6%,rgba(255,255,255,.12) 50.2%,rgba(255,255,255,0) 54%)}") if fold else ""))
    return "".join(out)


DUO = [holds(),
       K.fig("What you keep when it folds",
             K.d_tiles([("tag", "The deposit you picked", "It is still open."),
                        ("cal", "The month you chose", "The list stays on it until you clear it."),
                        ("layers", "Your place in the list", "It doesn't jump back to the top."),
                        ("spark", "A calm screen", "Folding only changes the size. Nothing animates in again.")], 4), ""),
       ]

CLAUDE = [
    K.fig("My calls, written down",
          K.d_log([("24 Oct", "One main button on each screen", "On a wide screen two could be gold: New deposit, and the one that decides what happens at the end. Only the second is, because that decision comes first.", "past", 0),
                   ("", "Start with the next one to mature", "A wide screen always has a deposit open. The first is the one that needs you soonest.", "past", 0),
                   ("", "One list, no sections", "I dropped a version that grouped deposits by how soon they mature.", "past", 0),
                   ("26 Oct", "My own gold buttons, in Apple's places", "They sit where iPhone Duo puts its controls, but keep the look of this concept.", "past", 0),
                   ("", "The month frame sits on the left", "In the middle, it left an empty space after today's date.", "past", 0),
                   ("Open", "Should the upright phone show the deposit above the list?", "Today that only happens once you half fold it, so everything on the screen moves.", "next", 0)]),
          "Dates are from 2026."),
    K.fig("The rules Claude Code works under",
          K.d_tiles([("doc", "One brief", "It reads my brief before it writes any code."),
                     ("layers", "One set of values", "Every colour, size and timing comes from one file. No new ones on the side."),
                     ("check", "31 tests", "They check the sums, the layout and what is kept after a fold."),
                     ("chat", "Ask, don't guess", "When the brief doesn't cover it, the question comes to me.")], 4), ""),
]

CSS = f'''
@font-face{{font-family:"By";src:url({data("geist.woff2", "font/woff2")}) format("woff2");font-weight:100 900}}
@font-face{{font-family:"By Mono";src:url({data("geist-mono.woff2", "font/woff2")}) format("woff2");font-weight:100 900}}
.shell.plain:has(.by),.shell.plain:has(.by) .shot{{overflow:visible;background:none;box-shadow:none;border-radius:0}}
.by{{container-type:inline-size;font-family:"By",sans-serif;font-variation-settings:normal;font-stretch:100%;letter-spacing:0;color:#F2EEE6}}
.by-card{{--p:calc(100cqw / 358);position:relative;box-sizing:border-box;overflow:hidden;border:1px solid rgba(201,169,98,.38);border-radius:calc(16*var(--p));background:linear-gradient(155deg,#1D1B17 0%,#121110 55%,#0E0D0C 100%);box-shadow:0 calc(18*var(--p)) calc(32*var(--p)) calc(-20*var(--p)) rgba(0,0,0,.9);transform:perspective(calc(900*var(--p)))}}
.by-card *{{box-sizing:border-box}}.by-card img{{display:block;max-width:none;border-radius:0;background:none}}.by-card i,.by-card em{{font-style:normal}}.by-card u{{text-decoration:none}}
.by-card .by-mesh{{position:absolute;inset:0;width:100%;height:100%;opacity:.25}}
.by-card .by-rose{{position:absolute;right:calc(-84*var(--p));top:calc(14*var(--p));width:calc(264*var(--p));height:calc(264*var(--p));opacity:.4}}
.by-foil{{position:absolute;top:0;bottom:0;right:calc(3*var(--p));width:calc(10*var(--p));overflow:hidden;opacity:.38}}
.by-foil::before{{content:"";position:absolute;left:0;top:0;width:100%;height:320%;background:linear-gradient(180deg,#E9D29A,#9FE3CF,#B9C4FF,#F4C4E0,#E9D29A,#9FE3CF);transform:translateY(-20.6%)}}
.by-sheen{{position:absolute;inset:0;overflow:hidden}}
.by-sheen::before{{content:"";position:absolute;left:0;top:0;width:260%;height:100%;background:linear-gradient(110deg,rgba(233,210,154,0) 38%,rgba(233,210,154,.16) 50%,rgba(233,210,154,0) 62%);transform:translateX(-43%)}}
.by-in{{position:relative;display:flex;flex-direction:column;gap:calc(16*var(--p));padding:calc(16*var(--p))}}
.by-top{{display:flex;align-items:center;gap:calc(10*var(--p))}}.by-top img{{width:calc(28*var(--p));height:calc(28*var(--p))}}
.by-top p{{flex:1;display:grid;gap:calc(2*var(--p));margin:0;font-size:calc(13*var(--p));line-height:calc(16*var(--p))}}.by-top p b{{font-weight:600}}.by-top p span{{font-size:calc(11*var(--p));line-height:calc(14*var(--p));letter-spacing:.08em;color:#A39E94}}
.by-top em{{font:400 calc(11*var(--p))/calc(14*var(--p)) "By Mono",monospace;letter-spacing:.04em;color:#E3C88A}}
.by-top i{{display:grid;place-items:center;width:calc(28*var(--p));height:calc(28*var(--p));margin:0 calc(-4*var(--p)) 0 calc(-4*var(--p));border:1px solid rgba(233,210,154,.35);border-radius:50%;background:rgba(242,238,230,.07);color:#E3C88A}}.by-top i svg{{width:calc(13*var(--p));height:calc(13*var(--p))}}
.by-sum{{display:grid;gap:calc(4*var(--p));font-size:calc(12*var(--p));line-height:calc(16*var(--p));color:#A39E94}}
.by-sum small{{min-width:0;overflow:hidden;white-space:nowrap;font:400 calc(5*var(--p))/calc(6*var(--p)) "By Mono",monospace;letter-spacing:.1em;color:#B39556}}
.by-sum strong{{font:500 calc(40*var(--p))/calc(52*var(--p)) "By Mono",monospace;letter-spacing:-.03em;white-space:nowrap;color:#F2EEE6}}.by-sum u{{margin-right:calc(6*var(--p));font:500 calc(22*var(--p))/1 "By",sans-serif;letter-spacing:0;vertical-align:calc(7*var(--p));color:#E3C88A}}
.by-it{{font-style:italic}}
.by-dl{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:calc(12*var(--p));padding-top:calc(12*var(--p));border-top:1px solid rgba(201,169,98,.22)}}
.by-dl span{{display:grid;gap:calc(2*var(--p))}}.by-dl .two{{grid-column:span 2}}.by-dl i{{font-size:calc(12*var(--p));line-height:calc(16*var(--p));color:#A39E94}}
.by-dl b{{display:flex;align-items:center;gap:calc(5*var(--p));font-size:calc(15*var(--p));line-height:calc(20*var(--p));font-weight:500}}.by-dl .b b{{font-weight:600}}.by-dl svg{{width:calc(14*var(--p));height:calc(14*var(--p))}}
@container (min-width: 981px){{.by{{width:90%}}}}
@media (prefers-reduced-motion: no-preference){{
.by-card{{animation:by-tilt 6s ease-in-out infinite}}.by-foil::before{{animation:by-foil 6s ease-in-out infinite}}.by-sheen::before{{animation:by-sheen 6s ease-in-out infinite}}
@keyframes by-tilt{{0%,100%{{transform:perspective(calc(900*var(--p))) rotateX(2deg) rotateY(-5deg)}}50%{{transform:perspective(calc(900*var(--p))) rotateX(-2deg) rotateY(5deg)}}}}
@keyframes by-foil{{0%,100%{{transform:translateY(-6.875%)}}50%{{transform:translateY(-61.875%)}}}}
@keyframes by-sheen{{0%,100%{{transform:translateX(-55.385%)}}50%{{transform:translateX(-6.154%)}}}}
}}
.an{{margin:0;padding-top:clamp(28px,3.4cqw,52px);padding-bottom:clamp(28px,3.4cqw,52px)}}
.an h3{{margin:0 0 8px;font-size:clamp(20px,1.7cqw,25px);line-height:1.25;font-weight:600}}
.an figcaption{{max-width:780px;margin:0 0 clamp(20px,2.2cqw,32px);font-size:18px;line-height:1.45;color:{K.SOFT}}}
.an legend{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}.an fieldset{{margin:0;padding:0;border:0;min-width:0}}
.an-in{{--w:min(var(--aw) * 1px, 33cqw);--p:calc(var(--w) / 358);position:relative;box-sizing:border-box;display:grid;justify-items:center;gap:clamp(24px,2.4cqw,36px);padding:clamp(28px,4cqw,60px) 0 clamp(24px,3cqw,40px);border:1px solid rgba(255,255,255,.1);border-radius:28px;background:radial-gradient(90% 80% at 50% 0%,rgba(255,240,215,.07),rgba(255,255,255,.015))}}
.an-card{{position:relative;width:var(--w);height:calc(var(--ah) * var(--p));border-radius:calc(16 * var(--p));overflow:hidden;box-shadow:0 30px 60px -24px #000;transition:height .5s cubic-bezier(.3,.7,.2,1)}}
.an-card img{{position:absolute;left:0;top:0;width:100%;height:auto;translate:0 calc(var(--up,0) * -1 * var(--p));opacity:0;visibility:hidden;transition:opacity .35s ease,visibility 0s .35s}}
.an-box{{position:absolute;left:calc(6 * var(--p));right:calc(6 * var(--p));top:calc((var(--a,0) - var(--up,0)) * var(--p));height:calc((var(--b,100) - var(--a,0)) * var(--p));border-radius:calc(9 * var(--p));box-shadow:0 0 0 1px rgba(244,238,228,.75),0 0 0 2000px rgba(8,8,8,.66);opacity:var(--lit,0);pointer-events:none;transition:opacity .25s ease,top .35s cubic-bezier(.3,.7,.2,1),height .35s cubic-bezier(.3,.7,.2,1)}}
.an-pick{{display:flex;gap:4px;padding:4px !important;border-radius:999px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(255,255,255,.12)}}
.an-pick label{{position:relative;display:grid;place-items:center;min-height:44px;padding:0 20px;border-radius:999px;font-size:16px;line-height:1.2;white-space:nowrap;cursor:pointer;transition:background .25s ease}}.an-pick label:hover{{background:rgba(255,255,255,.06)}}
.an-pick label:has(:checked){{background:rgba(255,255,255,.16);box-shadow:inset 0 0 0 1px rgba(255,255,255,.28)}}
.an input{{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}}.an label:has(:focus-visible){{outline:2px solid currentColor;outline-offset:2px}}
.an-p{{position:relative;display:block;cursor:pointer;font-size:17px;line-height:1.4;color:{K.SOFT}}}.an-p strong{{display:block;margin-bottom:2px;font-size:18px;line-height:1.35;font-weight:600;color:#F4EEE4}}.an-p span{{display:block}}
@container (min-width: 1240px){{
.an-parts{{position:absolute;inset:0;pointer-events:none}}
.an-p{{--gap:clamp(40px,4.6cqw,76px);position:absolute;top:calc(clamp(28px,4cqw,60px) + var(--y) * var(--p) - 12px);width:calc((100% - var(--w)) / 2 - var(--gap) - clamp(20px,2.4cqw,36px));pointer-events:auto;transition:top .5s cubic-bezier(.3,.7,.2,1)}}
.an-p.l{{right:calc(50% + var(--w) / 2 + var(--gap));text-align:right}}.an-p.r{{left:calc(50% + var(--w) / 2 + var(--gap))}}
.an-p::before{{content:"";position:absolute;top:12px;width:calc(var(--gap) - 12px);height:1px;background:currentColor;opacity:.55;transition:opacity .25s ease}}.an-p.l::before{{left:calc(100% + 12px)}}.an-p.r::before{{right:calc(100% + 12px)}}
.an-p::after{{content:"";position:absolute;top:10px;width:5px;height:5px;border-radius:50%;background:#F4EEE4}}.an-p.l::after{{left:calc(100% + var(--gap) - 3px)}}.an-p.r::after{{right:calc(100% + var(--gap) - 3px)}}
.an-p:hover::before,.an-p:has(:checked)::before{{opacity:1}}
}}
@container (max-width: 1239.9px){{
.an-p{{box-sizing:border-box;padding:12px 16px;border-radius:14px}}.an-p:has(:checked){{background:rgba(255,255,255,.09);box-shadow:inset 0 0 0 1px rgba(255,255,255,.22)}}
.an-pick label{{padding:0 14px}}
}}
/* a tablet: the card on the left, its words beside it */
@container (min-width: 720px) and (max-width: 1239.9px){{.an-in{{--w:min(var(--aw) * 1px, 43cqw);grid-template-columns:auto minmax(0,1fr);grid-template-rows:auto 1fr;align-items:start;gap:20px 24px;padding:28px}}.an-parts{{grid-area:1 / 2 / span 2 / 3}}}}
/* a phone: the words are one row to swipe right under the card, and the part they are about lights up (kit.py) */
@container (max-width: 719.9px){{
.an-in{{--w:min(var(--aw) * 1px, 100cqw - 2 * clamp(24px,6.7cqw,96px) - 34px);grid-template-columns:minmax(0,1fr);gap:14px;padding:16px 0 14px}}
.an-parts{{order:1;display:flex;gap:8px;width:100%;box-sizing:border-box;padding:1px 12% !important;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}}.an-parts::-webkit-scrollbar{{display:none}}
.an-p{{flex:none;width:100%;scroll-snap-align:center}}.an-pick{{order:2}}
}}
@media (prefers-reduced-motion: reduce){{.an *{{transition:none !important}}}}
{"".join(ANATOMY)}
.ops{{margin:0;padding-top:clamp(28px,3.4cqw,52px);padding-bottom:clamp(28px,3.4cqw,52px)}}
.ops h3{{margin:0 0 8px;font-size:clamp(20px,1.7cqw,25px);line-height:1.25;font-weight:600}}
.ops ul{{display:grid;grid-template-columns:repeat(2,minmax(0,450px));gap:clamp(20px,2.4cqw,36px);margin:0;padding:0;list-style:none}}
.ops li img{{display:block;width:100%;height:auto;border-radius:20px;box-shadow:0 0 0 1px rgba(255,255,255,.12)}}.ops li p{{margin:14px 0 0;font-size:17px;line-height:1.45;color:{K.SOFT}}}
.ops figcaption{{max-width:780px;margin:0 0 clamp(20px,2.2cqw,32px);font-size:18px;line-height:1.45;color:{K.SOFT}}}
.proj-acme-deposit .lg time{{white-space:nowrap}}
.hd{{margin:0;--ease:cubic-bezier(.3,.7,.2,1)}}
.hd-in{{display:grid;grid-template-columns:minmax(0,1fr) clamp(260px,25cqw,330px);gap:clamp(24px,3.4cqw,52px);align-items:center;box-sizing:border-box;padding:clamp(20px,3cqw,44px);border:1px solid rgba(255,255,255,.1);border-radius:28px;background:radial-gradient(60% 70% at 36% 45%,rgba(200,140,70,.17),rgba(0,0,0,0) 75%),rgba(255,255,255,.03)}}
.hd-stage{{container-type:inline-size;min-width:0}}
.hd-dev{{--u:min(100cqw / 985,.72px);height:calc(985 * var(--u));display:grid;place-items:center}}
.hd-scr{{position:relative;box-sizing:border-box;width:calc((var(--w) + 22) * var(--u));height:calc((var(--h) + 22) * var(--u));border:calc(11 * var(--u)) solid #060606;border-radius:calc(var(--r0) * var(--u)) calc(var(--r1) * var(--u)) calc(var(--r2) * var(--u)) calc(var(--r3) * var(--u));background:#060606;overflow:hidden;box-shadow:0 0 0 1.5px #5b5650,0 40px 80px -24px #000;transition:width .7s var(--ease),height .7s var(--ease),border-radius .7s var(--ease)}}
.hd-scr img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;visibility:hidden;transition:opacity .45s ease,visibility 0s .45s}}.hd-fold{{position:absolute;inset:0;opacity:0;pointer-events:none;transition:opacity .5s ease}}
.hd-pick{{display:grid;gap:4px;margin:0;padding:0;border:0;min-width:0}}.hd-pick legend{{padding:0 0 12px;font-size:17px;font-weight:600;color:{K.SOFT}}}
.hd-l{{position:relative;display:flex;align-items:center;gap:14px;min-height:46px;padding:0 16px;border-radius:14px;font-size:18px;cursor:pointer;transition:background .25s ease}}.hd-l:hover{{background:rgba(255,255,255,.06)}}
.hd-l input{{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;cursor:pointer}}
.hd-l:has(:checked){{background:rgba(255,255,255,.13);box-shadow:inset 0 0 0 1px rgba(255,255,255,.28)}}.hd-l:has(:focus-visible){{outline:2px solid currentColor;outline-offset:2px}}
.hd-say{{display:grid;margin-top:22px}}.hd-say p{{grid-area:1 / 1;margin:0;font-size:18px;line-height:1.45;opacity:0;visibility:hidden}}
.hd-rule{{grid-column:1 / -1}}.hd-rule > p{{margin:0 0 44px;font-size:17px;line-height:1.3;color:{K.SOFT}}}
.hd-track{{position:relative;height:34px;margin-bottom:26px}}
.hd-zone{{position:absolute;top:0;bottom:0;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:16px;line-height:1.1;text-align:center;border-top:3px solid rgba(255,255,255,.28)}}
.hd-zone.one{{left:0;width:{at(LINE)}}}.hd-zone.two{{left:{at(LINE)};right:0;border-top-color:rgba(255,255,255,.65)}}
.hd-line{{position:absolute;left:{at(LINE)};top:-9px;height:21px;width:2px;margin-left:-1px;background:#F4EEE4}}.hd-line span{{position:absolute;top:36px;left:50%;translate:-50% 0;font-style:normal;font-size:16px;font-weight:600}}
.hd-mark{{position:absolute;left:var(--at);top:-7px;width:17px;height:17px;margin-left:-8.5px;border-radius:50%;background:#F4EEE4;box-shadow:0 0 0 5px rgba(14,14,13,.9);transition:left .7s var(--ease)}}
.hd-mark b{{position:absolute;bottom:22px;left:50%;translate:-50% 0;font-style:normal;font-size:20px;line-height:1;opacity:0;visibility:hidden}}
{pose_css()}
@container (max-width: 980px){{.hd-in{{grid-template-columns:minmax(0,1fr)}}.hd-pick{{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}}.hd-l{{justify-content:center;gap:10px;padding:0 8px}}}}
@container (max-width: 720px){{.hd-in{{padding:20px 16px}}.hd-l{{flex-direction:column;gap:4px;min-height:64px;font-size:16px}}.hd-zone{{font-size:15px;align-items:flex-start;padding-top:14px}}.lg time{{font-size:16px;padding-top:5px}}
.ops ul{{grid-template-columns:minmax(0,1fr)}}}}
@media (prefers-reduced-motion: reduce){{.hd *{{transition:none !important}}}}
'''

SPEC = {
    "slug": "acme-deposit", "name": "Acme Deposit",
    "title": "Acme Deposit, a time deposit concept for a folding phone. Denny Ryanto",
    "desc": "A banking concept that shows when each time deposit matures and what you get back, on a phone and on one that folds. Designed with Claude Code.",
    "hero": ("acme-hero", K.CARDS["acme-deposit"][3], "77%"),
    "line": "A banking concept that shows when each time deposit ends, and what you get back.",
    "hero_w": "33cqw",
    "facts": [("What", "Clickable concept, fictional bank"), ("When", "2026"), ("Made with", "My brief, Claude Code"), ("Data", "Illustrative")],
    "intro": "A time deposit, <i lang=\"id\">deposito</i> in Indonesian, is money you leave with a bank for a set number of months, at a fixed rate. When it matures, you take it out or roll it over into a new one. Keeping track of several shouldn't need a spreadsheet, so this concept puts them all on one screen.",
    "changed_h": "What it tells you",
    "changed": [("When", "The day each deposit matures, with the next one on top."),
                ("What to decide", "Which deposits need an answer this week: roll over, or pay out."),
                ("How much", "What you receive at the end, after interest and tax.")],
    "did_h": "What I wanted to try",
    "did": ["Showing time and interest together. Each deposit is one bar that fills until the day it matures.",
            "Fitting the same screens on iPhone Duo, a phone that folds.",
            "Designing with Claude Code: how much it can draft, and which calls stay mine."],
    "css": CSS,
    "nav": ["Phone", "Cards", "Folding", "Claude Code"],
    "parts": [("phone", "On a phone", "Every deposit on one screen, with the next one to mature on top. These are pictures from a clickable mockup, where you can pick a month or open a deposit.", PHONE),
              ("cards", "The cards, part by part", "Two cards do most of the work. This is what each part of them is for.", TRIED),
              ("folding", "Six ways to hold it", "iPhone Duo is a phone that folds, so the same screens have to fit six shapes. The width decides: a narrow screen gets one column, a wide one shows the list beside the open deposit.", DUO),
              ("claude-code", "Working with Claude Code", "I wrote the brief, and Claude Code drafted the screens from it. What to keep was my call, and each call is written down with its date.", CLAUDE)],
    "after": f'<div class="prose" style="{K.PAD}"><div><p>Acme Bank is fictional, and the deposits are made up. This is a concept, not affiliated with Apple or any bank. iPhone Duo is a product of Apple. The folding phone here was drawn for this page and uses none of Apple’s artwork.</p></div></div>',
}
