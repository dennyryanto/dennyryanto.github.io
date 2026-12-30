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
             ("ad-january", "One month at a time", "The same list filtered to January 2027: three deposits, Rp 245 million"),
             ("ad-detail", "One deposit", "A deposit of Rp 100.000.000: its certificate at the top, then 61 days left, day 122 of 183, the interest so far and what is paid at maturity"),
             ("ad-due", "Three days left", "The same deposit three days before it matures, with the bar in orange and a line that asks for a decision")],
            "Tracking time deposits shouldn't need a spreadsheet. Each deposit is one bar, from the day it is placed to the day it matures.", K.WARM),
    K.fig("What a colour means",
          K.d_tiles([("flag", "Orange", "A decision is due within 7 days, and nothing else."),
                     ("coins", "Green", "Money earned, always with a plus sign."),
                     ("star", "Gold", "Progress, and one main action on each screen.")], 3), ""),
    bilyet("A time deposit in Indonesia comes with a certificate, the bilyet. On screen it keeps the fine lines and small print of a security document, and its foil strip changes colour as it tilts.",
           "The certificate as a dark card with fine gold lines, tilting slowly while the strip on its right edge changes colour: Acme Bank, bilyet deposito, Rp 100.000.000, 4,25% a year for 6 months, roll over at maturity"),
    K.shot("ad-paper", "The same deposit as a document to keep, in Indonesian.",
           "The top of the paper certificate: Acme Bank, Bilyet Deposito, serial 0417-2606-21, Rp 100.000.000, written out as seratus juta rupiah", "sheet", "side", K.WARM),
]


# ---- the rounds of options: every direction side by side, the chosen one lit
def rounds(title, items, text, cols):
    """an item: (picture, name, what it does, chosen, what the picture shows)"""
    li = "\n".join(f'''<li class="{"lit" if ok else ""}" style="--d: {i}">
<div class="op-pic"><img src="{K.PICS[k]}" alt="{e(alt)}" loading="lazy" width="{K.SIZES[k][0]}" height="{K.SIZES[k][1]}"></div>
<p><strong>{e(n)}{f'<span class="op-ok">{K.icon("check")}Chosen</span>' if ok else ""}</strong><span>{e(t)}</span></p>
</li>''' for i, (k, n, t, ok, alt) in enumerate(items))
    return f'''<figure class="ops see" style="{K.PAD}; --cols: {cols}">
<h3>{e(title)}</h3>
<ul tabindex="0" aria-label="{e(title)}">
{li}
</ul>
<figcaption>{e(text)}</figcaption>
</figure>'''


TRIED = [
    rounds("The deposit card", [
        ("ad-dep0", "Full card", "Everything about the deposit, down to the interest so far.", True, "A tall card with serial, amount, status, bar, dates and an interest line"),
        ("ad-dep1", "Trimmed", "The interest moves up beside the amount.", False, "The same card without its last line"),
        ("ad-dep2", "Days first", "The days left get a column of their own. Large amounts have to shrink.", False, "A card that leads with 3 days in large orange type"),
        ("ad-dep3", "Compact rows", "Five deposits on a screen, but they stop feeling like documents.", False, "A short row with serial, amount, status and a thin bar")],
        "The full card stayed on the phone. The folding phone has a compact one, because its screens are shorter.", 4),
    rounds("The maturity card", [
        ("ad-mat1", "Tidied", "The same card with less repeated. Four sums still compete.", False, "A card with 61 days, a bar, and two columns of money"),
        ("ad-mat2", "Ledger", "One receipt, always open. It is the tallest of the three.", False, "A card with 61 days and four lines of a receipt"),
        ("ad-mat3", "One bar, two readings", "Interest grows with time, so one bar carries both: money above, dates below.", True, "A card with 61 days and one bar with money above it and dates under it")],
        "Two sums before the details, instead of four.", 3),
    rounds("The maturity timeline", [
        ("ad-tl1", "Lens on the left", "Slide the months under a frame. The future runs off to the right.", True, "A strip of months with All 12 in a gold frame on the left"),
        ("ad-tl2", "Month bars", "Every month at once, as tall as the money it holds. Small months nearly disappear.", False, "Seven upright gold bars, one a month, with October in orange"),
        ("ad-tl3", "One quiet row", "The shortest. A month's amount only shows once it is picked.", False, "A row of months with a count under each and one sentence below")],
        "With the lens in the middle, half of the strip stayed empty before the first month.", 3),
    rounds("The lens itself", [
        ("ad-lens1", "Notched frame", "One hairline. The pointer is cut into the frame.", True, "A thin gold frame with a small notch at the top"),
        ("ad-lens2", "Print marks", "Crop marks from the certificate. Decorative without it.", False, "Corner marks around the chosen month"),
        ("ad-lens3", "Dial", "Ruler ticks turn under a needle. One motif too many.", False, "Ruler ticks with a gold needle over the chosen month"),
        ("ad-lens4", "Quiet well", "The calmest, and the least clear that it moves.", False, "The chosen month in a darker sunken box")],
        "", 4),
]

# ---- the folding phone: pick a way to hold it. (key, name, picture, width and height in points, width the layout gets, where the fold is, sign, what happens, what the picture shows)
POSES = [
    ("closed", "Closed", "ad-duo-outer-list", 466, 678, 382, "", "M7 3.5h6.5a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H7Z", "One column. The bars move to the right edge, so the list keeps its height.",
     "The closed phone: the deposit list in one column, with the controls in a strip down the right side"),
    ("tent", "Tent", "ad-duo-tent", 678, 466, 594, "", "M3.5 16 10 4.5 16.5 16", "Still one column. The cards sit two in a row.", "The outer screen on its side: the total and the timeline over two columns of deposit cards"),
    ("flat", "Open", "ad-duo-split", 951, 669, 867, "v", "M2.5 10h15M10 8.5v3", "The list stands beside the deposit, and picking a card changes the right side.", "The open phone: the deposit list on the left and one deposit on the right"),
    ("book", "Book", "ad-duo-book", 951, 669, 867, "v on", "M3 5.5 10 14.5 17 5.5", "Two equal halves, with nothing under the fold.", "The half folded phone: list and deposit in two equal halves on either side of the fold"),
    ("portrait", "Upright", "ad-duo-portrait", 669, 951, 669, "h", "M5 3.5h10a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 15V5A1.5 1.5 0 0 1 5 3.5ZM10 13.8v.1", "One column again. The bars return to the top and the bottom.", "The open phone held upright: the total and the timeline, then deposit cards in two columns"),
    ("laptop", "Laptop", "ad-duo-laptop", 669, 951, 669, "h on", "M5.5 3.5v11h11.5", "The exception. The fold makes two screens: the deposit stands up, and the list lies flat.", "The phone folded like a laptop: one deposit on the upper half and the list on the lower half"),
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
<p>Width left beside the bars, in points</p>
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
       K.fig("What stays when it folds",
             K.d_tiles([("tag", "The chosen deposit", "It is still selected on the other side of the fold."),
                        ("cal", "The month", "A filter stays on until you clear it."),
                        ("layers", "Your place", "The list keeps its scroll position."),
                        ("spark", "No replay", "Folding is a resize. Nothing animates in twice.")], 4), ""),
       ]

CLAUDE = [
    K.fig("My calls, written down",
          K.d_log([("24 Oct", "The window counts as one screen", "With two panes open there is still one gold action. The deposit's own decision keeps it.", "past", 0),
                   ("", "The first deposit is open by default", "Soonest maturity first, so a decision that is due leads.", "past", 0),
                   ("", "An empty month keeps the last deposit", "The list explains why it is empty. The deposit beside it stays.", "past", 0),
                   ("", "No grouped list", "One flat list at any size.", "past", 0),
                   ("26 Oct", "Gold glass bars stay", "They follow the system's order and edge, in the concept's own material.", "past", 0),
                   ("", "The lens moves to the left edge", "It starts right after today.", "past", 0),
                   ("Open", "Should upright already look like laptop?", "Folding from one to the other rearranges the whole screen.", "next", 0)]),
          "Dates are from 2026."),
    K.fig("The rules Claude Code works under",
          K.d_tiles([("doc", "One spec", "It reads the written spec before it writes any code."),
                     ("layers", "One set of values", "Every colour, size and timing comes from one file. No new ones on the side."),
                     ("check", "31 tests", "They check the sums, the layout rule and what is remembered."),
                     ("chat", "Ask, don't guess", "When the spec doesn't cover it, the question comes to me.")], 4), ""),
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
.ops{{margin:0;padding-top:clamp(28px,3.4cqw,52px);padding-bottom:clamp(28px,3.4cqw,52px)}}
.ops h3{{margin:0 0 clamp(18px,2cqw,28px);font-size:clamp(20px,1.7cqw,25px);line-height:1.25;font-weight:600}}
.ops ul{{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:clamp(16px,1.8cqw,28px);margin:0;padding:0;list-style:none;align-items:start}}
.op-pic{{border-radius:clamp(10px,1.1cqw,18px);overflow:hidden;transition:opacity .3s ease}}.op-pic img{{display:block;width:100%;height:auto}}
.ops li:not(.lit) .op-pic{{opacity:.5}}.ops li:not(.lit):hover .op-pic{{opacity:1}}
.ops li.lit .op-pic{{box-shadow:0 0 0 1px rgba(255,255,255,.7),0 24px 50px -20px #000}}
.ops li p{{margin:16px 0 0;font-size:16px;line-height:1.45;color:{K.SOFT}}}.ops li strong{{display:flex;flex-wrap:wrap;align-items:center;gap:4px 12px;margin-bottom:4px;font-size:17px;line-height:1.35;font-weight:600;color:#F4EEE4}}
.op-ok{{display:inline-flex;align-items:center;gap:4px;font-size:15px;font-weight:500}}.op-ok .ic{{width:17px;height:17px}}
.ops figcaption{{max-width:780px;margin-top:clamp(20px,2.2cqw,32px);font-size:18px;line-height:1.45;color:{K.SOFT}}}.ops figcaption:empty{{display:none}}
.proj-acme-deposito .lg time{{white-space:nowrap}}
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
.ops ul{{display:flex;margin:0 calc(0px - clamp(24px,6.7cqw,96px));padding:4px clamp(24px,6.7cqw,96px);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain}}.ops ul::-webkit-scrollbar{{display:none}}.ops li{{flex:none;width:min(76cqw,330px);scroll-snap-align:center}}}}
@media (prefers-reduced-motion: reduce){{.hd *{{transition:none !important}}}}
'''

SPEC = {
    "slug": "acme-deposito", "name": "Acme Deposito",
    "title": "Acme Deposito, a time deposit concept for a folding phone. Denny Ryanto",
    "desc": "A time deposit concept for a phone and iPhone Duo. The layout follows the width of the window, never the device. Designed with Claude Code.",
    "hero": ("acme-hero", K.CARDS["acme-deposito"][3], "77%"),
    "line": "A time deposit concept that follows the window, not the device.",
    "hero_w": "33cqw",
    "facts": [("What", "Concept for a fictional bank"), ("When", "October 2026"), ("Made with", "Claude Code"), ("Data", "Illustrative")],
    "intro": "iPhone Duo folds, so one screen can be held in six ways. I used it to see how fast I could try out designs with Claude Code, and which calls still had to be mine. One rule holds it together: the layout follows the width of the window.",
    "did_h": "What holds in every position",
    "did": ["Below 713 points there is one column. From 713 points the list stands beside the deposit.",
            "Each deposit is one bar, from the day it is placed to the day it matures.",
            "Orange means a decision is due within 7 days, and nothing else.",
            "One gold action on each screen, also when two panes are open."],
    "css": CSS,
    "nav": ["Phone", "Options", "Folding", "Claude Code"],
    "parts": [("phone", "On a phone", "The list, one month of it, one deposit, and the days before it matures.", PHONE),
              ("options", "Tried and chosen", "Claude Code drew the directions side by side, with the same data in each. I picked.", TRIED),
              ("folding", "Six ways to hold it", "Pick one. The layout only looks at the width it is given.", DUO),
              ("claude-code", "Working with Claude Code", "It drafts the screens. The decisions are dated and stay with me.", CLAUDE)],
    "after": f'<div class="prose" style="{K.PAD}"><div><p>Acme Bank is fictional, and the deposits are made up. This is a concept, not affiliated with Apple or any bank. iPhone Duo is a product of Apple. The folding phone here was drawn for this page and uses none of Apple’s artwork.</p></div></div>',
}
