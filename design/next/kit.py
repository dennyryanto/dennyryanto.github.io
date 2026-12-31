"""The parts a project page of the new site is made of. build.py lays a page out from a SPEC (see pages/linkaja.py).

A page is a walkthrough: the rendered room as its hero with the outcome as its headline, the facts on a glass plate, what
changed and what I did, then chapters. A chapter holds blocks, each on a line of its own:

    shot    one screen in a drawn shell on a concrete wall, its sentence beside or under it
    strip   several phone screens on one wall
    demo    one of the looping demos from design/stageshow, in the place of a screen
    fig     a drawing made by the page (chart, flow, before and after, shares, tiles), which builds once when it scrolls in

Screens sit on a wall and are lit; drawings sit on the page. The site has no accent colour: in a drawing the thing that
matters is lit (a light plate with dark words) and the rest is drawn in line.
"""
import html, os, re
import gen_landing as L
import gen_room as R

e = html.escape
PICS, SIZES, NEXT = {}, {}, {}


class Pics(dict):
    pass


COOL, WARM, RED, GREEN, BLUE = "rgba(150, 190, 255, 0.13)", "rgba(255, 214, 170, 0.14)", "rgba(226, 48, 38, 0.3)", "rgba(40, 170, 96, 0.28)", "rgba(60, 130, 255, 0.26)"
PAD = R.PAD
SOFT = "#CFC7BB"

# signs used in drawings and lists, 20 by 20, drawn in line like the arrows of the bar
IC = dict(L.IC, **{
    "check": "M4.5 10.5 8.5 14.5 15.5 6",
    "x": "M5.5 5.5 14.5 14.5M14.5 5.5 5.5 14.5",
    "plus": "M10 4.5v11M4.5 10h11",
    "minus": "M4.5 10h11",
    "expand": "M4 8V4h4M16 8V4h-4M4 12v4h4M16 12v4h-4",
    "chat": "M4.5 4.5h11A1.5 1.5 0 0 1 17 6v6a1.5 1.5 0 0 1-1.5 1.5H9L5.5 16.5v-3h-1A1.5 1.5 0 0 1 3 12V6a1.5 1.5 0 0 1 1.5-1.5Z",
    "person": "M10 10a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM4 16.5c.6-2.6 3-4 6-4s5.4 1.4 6 4",
    "people": "M7.5 9.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5ZM2.5 16c.5-2.2 2.4-3.5 5-3.5s4.5 1.3 5 3.5M13.5 9.5a2.5 2.5 0 0 0 0-5M15 12.7c1.4.5 2.2 1.6 2.5 3.3",
    "agent": "M4.5 11V9.5a5.5 5.5 0 0 1 11 0V11M4.5 11h2v4h-2zM13.5 11h2v4h-2zM15.5 15v.5a2 2 0 0 1-2 2H11",
    "bot": "M10 3v2.5M5.5 5.5h9A1.5 1.5 0 0 1 16 7v6a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 4 13V7a1.5 1.5 0 0 1 1.5-1.5ZM7.5 9.5v1.5M12.5 9.5v1.5",
    "shield": "M10 3 4.5 5v4.5c0 3.4 2.3 6 5.5 7.5 3.2-1.5 5.5-4.1 5.5-7.5V5Z",
    "chart": "M4 16V4M4 16h12M7 13l3-4 2.5 2L16 6",
    "bars": "M5 16v-5M10 16V5M15 16V9",
    "layers": "M10 3.5 3.5 7 10 10.5 16.5 7ZM3.5 10.5 10 14l6.5-3.5M3.5 13.5 10 17l6.5-3.5",
    "clock": "M10 17a7 7 0 1 0 0-14 7 7 0 0 0 0 14ZM10 6v4l2.5 2",
    "bolt": "M11 3 5 11h4.5L9 17l6-8h-4.5Z",
    "cal": "M5 5h10a1.5 1.5 0 0 1 1.5 1.5v8A1.5 1.5 0 0 1 15 16H5a1.5 1.5 0 0 1-1.5-1.5v-8A1.5 1.5 0 0 1 5 5ZM3.5 8.5h13M7 3.5V6M13 3.5V6",
    "phone": "M7 3h6a1.5 1.5 0 0 1 1.5 1.5v11A1.5 1.5 0 0 1 13 17H7a1.5 1.5 0 0 1-1.5-1.5v-11A1.5 1.5 0 0 1 7 3ZM9 14.5h2",
    "screen": "M4 4.5h12A1.5 1.5 0 0 1 17.5 6v6.5A1.5 1.5 0 0 1 16 14H4a1.5 1.5 0 0 1-1.5-1.5V6A1.5 1.5 0 0 1 4 4.5ZM7.5 17h5M10 14v3",
    "doc": "M6 3h5.5L15 6.5V15.5A1.5 1.5 0 0 1 13.5 17H6a1.5 1.5 0 0 1-1.5-1.5v-11A1.5 1.5 0 0 1 6 3ZM11.5 3v3.5H15M7.5 10.5h5M7.5 13.5h5",
    "coins": "M10 9c3 0 5.5-1 5.5-2.5S13 4 10 4 4.5 5 4.5 6.5 7 9 10 9ZM4.5 6.5V10c0 1.5 2.5 2.5 5.5 2.5s5.5-1 5.5-2.5V6.5M4.5 10v3.5C4.5 15 7 16 10 16s5.5-1 5.5-2.5V10",
    "bank": "M3.5 8 10 4l6.5 4M4.5 8h11M5.5 8v6M8.5 8v6M11.5 8v6M14.5 8v6M3.5 16h13M4.5 14h11",
    "cpu": "M6.5 5h7A1.5 1.5 0 0 1 15 6.5v7a1.5 1.5 0 0 1-1.5 1.5h-7A1.5 1.5 0 0 1 5 13.5v-7A1.5 1.5 0 0 1 6.5 5ZM8 8h4v4H8zM8 2.5V5M12 2.5V5M8 15v2.5M12 15v2.5M2.5 8H5M2.5 12H5M15 8h2.5M15 12h2.5",
    "db": "M10 8c3 0 5.5-.9 5.5-2.25S13 3.5 10 3.5 4.5 4.4 4.5 5.75 7 8 10 8ZM4.5 5.75v8.5c0 1.35 2.5 2.25 5.5 2.25s5.5-.9 5.5-2.25v-8.5M4.5 10c0 1.35 2.5 2.25 5.5 2.25s5.5-.9 5.5-2.25",
    "cloud": "M6 15.5a3.5 3.5 0 0 1-.4-7 4.5 4.5 0 0 1 8.7-.8A3.9 3.9 0 0 1 14.5 15.5Z",
    "tag": "M3.5 4.5v5l7.5 7 5.5-5.5-7-7.5h-5ZM6.8 7.3h.1",
    "compass": "M10 17a7 7 0 1 0 0-14 7 7 0 0 0 0 14ZM12.8 7.2l-1.4 4.2-4.2 1.4 1.4-4.2Z",
    "route": "M5.5 15.5a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM14.5 8.5a2 2 0 1 0 0-4 2 2 0 0 0 0 4ZM7.5 13.5h3a2 2 0 0 0 2-2v-1a2 2 0 0 1 2-2",
    "split": "M4 10h4.5M8.5 10c2.5 0 2.5-4.5 5-4.5H16M8.5 10c2.5 0 2.5 4.5 5 4.5H16M14 3.5l2 2-2 2M14 12.5l2 2-2 2",
    "loop": "M15.5 8A6 6 0 0 0 4.6 7M4.5 12a6 6 0 0 0 10.9 1M15.5 4v4h-4M4.5 16v-4h4",
    "eye": "M2.5 10S5.3 5 10 5s7.5 5 7.5 5-2.8 5-7.5 5-7.5-5-7.5-5ZM10 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z",
    "lock": "M6 9.5h8A1.5 1.5 0 0 1 15.5 11v4A1.5 1.5 0 0 1 14 16.5H6A1.5 1.5 0 0 1 4.5 15v-4A1.5 1.5 0 0 1 6 9.5ZM7 9.5V7a3 3 0 0 1 6 0v2.5",
    "spark": "M10 3.5 11.6 8.4 16.5 10l-4.9 1.6L10 16.5l-1.6-4.9L3.5 10l4.9-1.6Z",
    "pen": "M4 16l.8-3.4L13.5 3.9a1.4 1.4 0 0 1 2 0l.6.6a1.4 1.4 0 0 1 0 2L7.4 15.2Z",
    "flag": "M5 17V4M5 4.5h9.5L12.5 8l2 3.5H5",
    "cart": "M3 4h2l1.8 8.5h7.7L16 6.5H6M8 16.2h.1M13.5 16.2h.1",
    "wifi": "M3.5 8.5a9.5 9.5 0 0 1 13 0M6 11.3a6 6 0 0 1 8 0M8.4 14a2.4 2.4 0 0 1 3.2 0",
    "run": "M12 5.2a1.2 1.2 0 1 0 0-2.4 1.2 1.2 0 0 0 0 2.4ZM7 9.5 10 7l2.5 2.5L15 10M10 7l-1 4.5 2.5 2V17M9 11.5 7.5 14 4.5 14.5",
    "star": "M10 3.5l2 4.2 4.5.6-3.3 3.2.8 4.5L10 13.9 6 16l.8-4.5L3.5 8.3 8 7.7Z",
    "tool": "M12.5 3.5a3.5 3.5 0 0 0-3.3 4.7L3.5 14l2.5 2.5 5.8-5.7a3.5 3.5 0 0 0 4.4-4.4l-2.2 2.1-1.9-.5-.5-1.9 2.1-2.2a3.5 3.5 0 0 0-1.2-.4Z",
    "cap": "M2.5 8 10 4.5 17.5 8 10 11.5ZM5.5 9.5V13c1.2 1 2.7 1.5 4.5 1.5s3.3-.5 4.5-1.5V9.5",
})
L.IC.update(IC)


def icon(k, size=20):
    return f'<svg class="ic ic-{k}" viewBox="0 0 20 20" width="{size}" height="{size}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{IC[k]}"/></svg>'


# ---------------------------------------------------------------- blocks

def shot(key, text, alt, shell="tab", place="side", glow=COOL):
    """one screen on the wall. shell: wall (a screen hung on a wall), tab (a tablet), phone, browser (a window), sheet (no frame)"""
    w, h = SIZES[key]
    out = R.row(0, False, key, text, alt, w, h, shell, place, glow)
    if shell == "browser":
        out = out.replace('<div class="shot">', '<div class="win" aria-hidden="true"><i></i><i></i><i></i></div><div class="shot">', 1)
    return out.replace('class="ex-in side', 'class="ex-in {FLIP} side') if place == "side" else out


def strip(items, text, glow=COOL, shell="phone", cls="", note=""):
    """several screens of the same kind side by side on one wall; items: (picture, label, alt). On a phone the strip moves sideways."""
    cells = "\n".join(f'''<li class="see" style="--d: {i}">
<div class="shell {shell}"><div class="shot"><img src="{PICS[k]}" alt="{e(alt)}" loading="lazy" style="display: block; width: 100%; aspect-ratio: {SIZES[k][0]} / {SIZES[k][1]}"></div></div>
<p>{e(label)}</p>
</li>''' for i, (k, label, alt) in enumerate(items))
    return f'''<figure class="ex strip {cls}" style="margin: 0; --glow: {glow}; --n: {len(items)}">
<div class="ex-wall par-far" aria-hidden="true"></div>
<div class="strip-in" style="{PAD}">
<ul class="strip-row">
{cells}
</ul>
<figcaption>{e(text)}{f'<span class="demo-note">{e(note)}</span>' if note else ""}</figcaption>
</div>
</figure>'''


DEMOS = {  # the looping demos (design/stageshow): design sizes, the width under which the narrow design is used, what it shows
    "linkaja-routing": ((598, 470), (358, 450), 560, "The LinkAja support chat offers its options as an inline card. A tap on a transaction complaint is routed to an agent and lands in the agent queue"),
    "linkaja-home": ((358, 736), (358, 736), 0, "The LinkAja home screen as it ships today, from a screenshot of the live app"),
    "komunal-shipped-flow": ((820, 750), (358, 736), 620, "A deposit placed in the DepositoBPR app, from the product list to the success screen"),
    "ai-decision-desk": ((1064, 520), (358, 560), 640, "A workflow run, from four data sources to a reorder decision ready to approve"),
    "ai-chrona": ((560, 790), (358, 736), 540, "Chrona drafts and sends a birthday brunch plan in two taps"),
}


BARE = {"linkaja-routing": ("cut", "cut"), "komunal-shipped-flow": ("whole", "whole"), "ai-decision-desk": (None, "cut"), "ai-chrona": ("whole", "whole"),
        "linkaja-home": ("whole", "whole")}
FADE = "linear-gradient(#000 calc(100% - 88px),rgba(0,0,0,0))"


def demo(id, text, place="lead", glow=COOL, note=""):
    wide, compact, below, alt = DEMOS[id]
    posters = "".join(f'<img class="ss-poster ss-poster-{k}" alt="" loading="lazy" src="stageshow/posters/{id}-{k}.webp">'
                      for k in ("wide", "compact") if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "stageshow", "posters", f"{id}-{k}.webp")))
    only = "ss-wide" not in posters and "poster-wide" not in posters
    rule = (f'[data-ss="{id}"] .ss-frame{{max-width:{compact[0]}px;aspect-ratio:{compact[0]} / {compact[1]}}}[data-ss="{id}"] .ss-poster-compact{{display:block}}' if only else
            f'[data-ss="{id}"] .ss-frame{{max-width:{wide[0]}px;aspect-ratio:{wide[0]} / {wide[1]}}}'
            f'@container (max-width: {below - .02:.2f}px){{[data-ss="{id}"] .ss-frame{{max-width:{compact[0]}px;aspect-ratio:{compact[0]} / {compact[1]}}}[data-ss="{id}"] .ss-poster-wide{{display:none}}[data-ss="{id}"] .ss-poster-compact{{display:block}}}}')
    # a demo whose stage is a phone and nothing else stands on the wall like every other phone: no dark panel behind it,
    # no plate, and where the stage cuts the phone short its foot fades out. BARE: (wide, compact) -> None, "whole" or "cut"
    bw, bc = BARE.get(id, (None, None))
    def bare(kind): return (f'[data-ss="{id}"] .ss-stage{{background:transparent !important}}'
                            + (f'[data-ss="{id}"] > *{{-webkit-mask-image:{FADE};mask-image:{FADE}}}' if kind == "cut" else ""))
    off = f'.demo-plate:has(> [data-ss="{id}"]){{box-shadow:none}}'
    if only or bw: rule += bare(bc if only else bw) + off
    elif bc: rule += f'@container (max-width: {below - .02:.2f}px){{{bare(bc)}}}@container (max-width: {below / .866:.0f}px){{{off}}}'
    if bw and bc and not only and bw != bc: rule += f'@container (max-width: {below - .02:.2f}px){{[data-ss="{id}"] > *{{-webkit-mask-image:{FADE if bc == "cut" else "none"};mask-image:{FADE if bc == "cut" else "none"}}}}}'
    r = (compact if only else wide)
    n = f'<span class="demo-note">{e(note)}</span>' if note else ""
    return f'''<figure class="ex demo" style="margin: 0; --glow: {glow}">
<style>{rule}</style>
<div class="ex-wall par-far" aria-hidden="true"></div>
<div class="ex-in {"{FLIP} " if place == "side" else ""}{place}{" tallshot" if r[1] > r[0] else ""}" style="{PAD}">
<div class="ex-col demo-col" style="--r: {r[0] / r[1]:.4f}; --dw: {r[0]}px">
<div class="demo-plate"><div class="ss-mount" data-ss="{id}" role="img" aria-label="{e(alt)}"><div class="ss-frame">{posters}</div></div></div>
</div>
<figcaption class="par-cap">{e(text)}{n}</figcaption>
</div>
</figure>'''


def fig(title, body, text="", cls=""):
    """a drawing on the page, with a name above it and a sentence under it"""
    cap = f'<figcaption>{e(text)}</figcaption>' if text else ""
    return f'''<figure class="fig see {cls}" style="{PAD}">
<div class="fig-in">
<h3>{e(title)}</h3>
{body}
{cap}
</div>
</figure>'''


def text(html_):
    """a paragraph or two between blocks, in the measure of the page"""
    return f'<div class="prose" style="{PAD}"><div>{html_}</div></div>'


# ---------------------------------------------------------------- drawings

GRAD = [0]


def d_line(pts, x_labels, start, end, y_marks, unit="", base=0):
    """a line falling or rising over time, drawn as one smooth curve with a tick for each point along the foot.
       pts: values, y from base at the foot to a little over the largest mark at the top.
       start, end: what the first and last points say. y_marks: values with a rule across."""
    top = base + (max(max(y_marks), max(pts)) - base) * 1.1
    n = len(pts) - 1
    xy = [(i / n * 100, 100 - (v - base) / (top - base) * 100) for i, v in enumerate(pts)]
    d = f"M{xy[0][0]:.2f} {xy[0][1]:.2f}"
    for i in range(n):                                        # a curve through every point: each bend leans on its two neighbours
        p0, p1, p2, p3 = xy[max(i - 1, 0)], xy[i], xy[i + 1], xy[min(i + 2, n)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}"
    area = d + " L100 100 L0 100 Z"
    marks = "".join(f'<div class="ln-mark" style="bottom: {(m - base) / (top - base) * 100:.2f}%"><span>{m}{unit}</span></div>' for m in y_marks)
    xs = f'<span><i>{e(x_labels[0])}</i><b>{e(start)}</b></span><span><i>{e(x_labels[-1])}</i><b>{e(end)}</b></span>'
    (x0, y0), (x1, y1) = xy[0], xy[-1]
    up = y1 < y0
    GRAD[0] += 1; g = f"lng{GRAD[0]}"
    return f'''<div class="ln{" up" if up else ""}">
<div class="ln-plot">
{marks}
<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1E9DD" stop-opacity=".2"/><stop offset="1" stop-color="#F1E9DD" stop-opacity="0"/></linearGradient></defs><path d="{area}" fill="url(#{g})"/><path class="ln-path" d="{d}"/></svg>
<div class="ln-drop" style="left: {x1:.2f}%; top: {y1:.2f}%"></div>
<div class="ln-dot" style="left: {x0:.2f}%; top: {y0:.2f}%"></div>
<div class="ln-dot lit" style="left: {x1:.2f}%; top: {y1:.2f}%"></div>
<div class="ln-tag" style="left: {x0:.2f}%; top: {y0:.2f}%">{e(start)}</div>
<div class="ln-tag lit end" style="left: {x1:.2f}%; top: {y1:.2f}%">{e(end)}</div>
</div>
<div class="ln-ticks" aria-hidden="true">{"<i></i>" * (n + 1)}</div>
<div class="ln-x">{xs}</div>
</div>'''


def d_flow(steps, cls=""):
    """steps as marks on one rail, left to right; the lit step is the only plate. A step: (sign, name, what, lit). On a phone the rail runs down."""
    out = []
    for i, (ic, name, what, lit) in enumerate(steps):
        out.append(f'<li class="fl-step{" lit" if lit is True else " bad" if lit == "bad" else ""}" style="--d: {i}"><span class="fl-ic">{icon(ic)}</span><strong>{e(name)}</strong><span>{e(what)}</span></li>')
    return f'<ol class="fl {cls}" style="--n: {len(steps)}">' + "\n".join(out) + "</ol>"


def d_many(sources, steps, end, cls=""):
    """several sources run together into one line of steps and end in one plate. sources: [(sign, name)], steps: [(sign, name, what)], end: (sign, name, what)"""
    chips = "".join(f'<li style="--d: {i}">{icon(ic)}{e(n)}</li>' for i, (ic, n) in enumerate(sources))
    def fan(xs, c): return (f'<svg class="mn-fan {c}" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">'
                            + "".join(f'<path d="M{x} 0 C{x} 26 50 14 50 40" />' for x in xs) + "</svg>")
    n = len(sources)
    mid = "".join(f'<li style="--d: {i}">{icon(ic)}<span><strong>{e(nm)}</strong>{e(t)}</span></li>' for i, (ic, nm, t) in enumerate(steps))
    return (f'<div class="mn {cls}" style="--n: {n}; --m: {len(steps)}"><ul class="mn-src">{chips}</ul>'
            + fan([(i + .5) * 100 / n for i in range(n)], "w") + fan((25, 75), "s")
            + f'<ol class="mn-mid">{mid}</ol><div class="mn-stem" aria-hidden="true"></div>'
            f'<div class="mn-end"><span class="fl-ic">{icon(end[0])}</span><p><strong>{e(end[1])}</strong>{e(end[2])}</p></div></div>')


def d_split(a, b, cls=""):
    """before and after, side by side. Each: (label, name, [(sign, line)], foot). The second is lit."""
    def col(lit, label, name, rows, foot, k):
        r = "\n".join(f'<li style="--d: {i + k}">{icon(ic)}<span>{t}</span></li>' for i, (ic, t) in enumerate(rows))
        f = f'<p class="sp-foot">{e(foot)}</p>' if foot else ""
        return f'<div class="sp-col{" lit" if lit else ""}"><p class="sp-label">{e(label)}</p><p class="sp-name">{e(name)}</p><ul>{r}</ul>{f}</div>'
    return f'<div class="sp {cls}">{col(False, *a, 0)}<div class="sp-go" aria-hidden="true">{icon("go")}</div>{col(True, *b, 2)}</div>'


def d_bars(rows, cls=""):
    """bars across, longest at the top. A row: (name, share of the full width in percent, value, note, lit)"""
    r = "\n".join(f'''<li class="{"lit" if lit else ""}" style="--w: {w}%; --d: {i}">
<span class="br-name">{e(name)}</span>
<span class="br-track"><i></i></span>
<span class="br-val">{e(val)}</span>
{f'<span class="br-note">{e(note)}</span>' if note else ""}
</li>''' for i, (name, w, val, note, lit) in enumerate(rows))
    return f'<ol class="br {cls}">{r}</ol>'


def d_check(rows):
    """things tried against a rule, one a row: (name, rule, passes). The one that passes is lit."""
    r = "\n".join(f'<li class="{"lit" if ok else ""}" style="--d: {i}"><strong>{e(n)}</strong><span>{e(rule)}</span>{icon("check" if ok else "x")}</li>' for i, (n, rule, ok) in enumerate(rows))
    return f'<ul class="ck">{r}</ul>'


def d_cols(cols, between=None):
    """a funnel: stages side by side, each as tall as its share and narrowing to the next one: (name, percent, value, small
       line, lit). between: what stands between one stage and the next (a rate), one fewer than the stages"""
    out = []
    for i, (name, p, val, small, lit) in enumerate(cols):
        q = cols[i + 1][1] if i + 1 < len(cols) else p        # the height it narrows to: the next stage's
        a, b, c, f = 50 - p / 2, 50 + p / 2, 50 - q / 2, 50 + q / 2
        path = f"M0 {a:.2f} L52 {a:.2f} C78 {a:.2f} 76 {c:.2f} 100 {c:.2f} L100 {f:.2f} C76 {f:.2f} 78 {b:.2f} 52 {b:.2f} L0 {b:.2f} Z"
        out.append(f'''<li class="{"lit" if lit else ""}" style="--d: {i}">
<div class="cl-top"><strong>{e(val)}</strong><span>{e(small)}</span></div>
<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{path}"/></svg>
<p>{e(name)}</p>
</li>''')
    b = ""
    if between:
        b = '<ul class="cl-between" aria-label="From one step to the next">' + "".join(f"<li>{e(x)}</li>" for x in between) + "</ul>"
    return f'<div class="cl" style="--n: {len(cols)}"><ol>' + "\n".join(out) + f"</ol>{b}</div>"


def d_loop(steps, back):
    """steps that come round again: (sign, name, what, lit), and what the way back says"""
    return f'<div class="lp">{d_flow(steps)}<div class="lp-back" aria-hidden="true"><i></i><span>{icon("loop")}{e(back)}</span></div></div>'


def d_merge(ins, mid, out):
    """several things go into one, and one thing comes out: ins [(sign, name)], mid (sign, name, what), out (sign, name, what)"""
    a = "".join(f'<li style="--d: {i}">{icon(ic)}<span>{e(n)}</span></li>' for i, (ic, n) in enumerate(ins))
    return f'''<div class="mg">
<ul class="mg-in">{a}</ul>
<div class="mg-go" aria-hidden="true">{icon("go")}</div>
<div class="mg-mid"><span class="fl-ic">{icon(mid[0])}</span><strong>{e(mid[1])}</strong><span>{e(mid[2])}</span></div>
<div class="mg-go" aria-hidden="true">{icon("go")}</div>
<div class="mg-out"><span class="fl-ic">{icon(out[0])}</span><strong>{e(out[1])}</strong><span>{e(out[2])}</span></div>
</div>'''


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def when(t):
    """a year or "YYYY-MM" as a place on the line of years, and as words"""
    if isinstance(t, str):
        y, m = (int(x) for x in t.split("-"))
        return y + (m - 1) / 12, f"{MONTHS[m - 1]} {y}"
    return float(t), str(t)


def d_log(rows):
    """what happened in order, each at its time. A row: (time, name, what, state) with state "past", "now" or "next", and
    minutes since the row before, which sets how far apart the two stand"""
    out = []
    for i, (t, name, what, state, gap) in enumerate(rows):
        out.append(f'''<li class="{state}" style="--gap: {gap}; --d: {i}">
{f'<span class="lg-gap">{gap} min later</span>' if gap else ""}
<time>{e(t)}</time><i aria-hidden="true"></i>
<div><strong>{e(name)}</strong>{f"<span>{e(what)}</span>" if what else ""}</div>
</li>''')
    return '<ol class="lg">' + "\n".join(out) + "</ol>"


def d_ruler(lanes, marks=(0, 4, 8, 12, 16, 20, 24)):
    """one day as a ruler of half hours. A lane: (name, what, from hour, to hour, kind) with kind "ticks" (one mark each half hour
    in that range, the rest of the day left faint) or "line" (a dotted line the whole day)"""
    rows = []
    for name, what, a, b, kind in lanes:
        if kind == "ticks":
            body = "".join(f'<i class="{"on" if a * 2 <= h <= b * 2 else ""}" style="--d: {h}"></i>' for h in range(49))
        else:
            body = '<b></b>'
        rows.append(f'<div class="rl-lane {kind}"><p><strong>{e(name)}</strong><span>{e(what)}</span></p><div class="rl-track">{body}</div></div>')
    scale = "".join(f'<span style="left: {m / 24 * 100:.3f}%">{m:02d}:00</span>' for m in marks)
    return f'<div class="rl">{"".join(rows)}<div class="rl-lane scale" aria-hidden="true"><p></p><div class="rl-track">{scale}</div></div></div>'


def d_career(rows, first, last, cls=""):
    """jobs on one line of years: a row for each job, its name and role, its bar and its dates, in the order they began. The years stand on
    a small ruler down the left side; a row under the pointer lights the years it covers there. On a narrow window the same jobs are a list
    with the ruler down its side. A row: (from, to or None for now, lane, name, role, link)"""
    span = last - first
    at = lambda x: f"{(x - first) / span * 100:.3f}%"
    bars, items = [], []
    for i, (a, b, lane, name, role, href) in enumerate(sorted(rows, key=lambda r: when(r[0])[0])):
        (a, an), (end, bn) = when(a), when(b) if b else (last, "now")
        say = f"{an} to {bn}"
        bars.append(f'<a class="cr-row" href="{href}" data-a="{a:.3f}" data-b="{end:.3f}" style="--a: {at(a)}; --w: {(end - a) / span * 100:.3f}%; --d: {i}">'
                    f'<span class="cr-name"><strong>{e(name)}</strong><span>{e(role)}</span></span>'
                    f'<span class="cr-track"><i class="cr-bar{" open" if b is None else ""}"></i></span><time>{say}</time>{icon("go")}</a>')
        items.append(f'<li style="--d: {i}"><i class="cr-yr">{int(a)}</i><a href="{href}"><span><strong>{e(name)}</strong><span>{e(role)}</span><time>{say}</time></span>{icon("go")}</a></li>')
    ticks = "".join(f'<i class="{"y" if q % 2 == 0 else ""}" style="top: {at(first + q / 2)}"></i>' for q in range(int(span * 2) + 1))
    years = "".join(f'<b class="{"" if (y - first) % 4 == 0 else "q"}" style="top: {at(y)}">{y}</b>' for y in range(first, int(last) + 1))
    return (f'<div class="cr {cls}" style="--step: {4 / span * 100:.4f}%"><div class="cr-wide" data-first="{first}"><div class="cr-ruler" aria-hidden="true">{ticks}{years}<u></u></div>'
            f'<div class="cr-rows">{"".join(bars)}</div></div><ol class="cr-list">{"".join(items)}</ol></div>')


def d_share(parts):
    """one bar split in shares. A part: (percent, name, [things], sign, lit)"""
    bar = "".join(f'<div class="sh-part{" lit" if lit else ""}" style="flex: {p} 1 0; --d: {i}"><strong>{p}%</strong></div>' for i, (p, name, things, ic, lit) in enumerate(parts))
    cols = "".join(f'<div class="sh-col" style="flex: {max(p, 34)} 1 0">{icon(ic)}<p class="sh-name">{e(name)}</p><ul>' + "".join(f"<li>{e(t)}</li>" for t in things) + "</ul></div>"
                   for p, name, things, ic, lit in parts)
    return f'<div class="sh"><div class="sh-bar">{bar}</div><div class="sh-cols">{cols}</div></div>'


def d_tiles(items, cols=3, cls=""):
    """cells with a sign, a name and a line. An item: (sign, name, line) or (sign, name, line, lit)"""
    c = "\n".join(f'<li class="{"lit" if len(it) > 3 and it[3] else ""}" style="--d: {i}">{icon(it[0])}<strong>{e(it[1])}</strong>{f"<span>{it[2]}</span>" if it[2] else ""}</li>' for i, it in enumerate(items))
    return f'<ul class="tl {cls}" style="--cols: {cols}">{c}</ul>'


def d_shift(rows):
    """a table of shifts: what it was, an arrow, what it became. A row: (sign, area, from, to)"""
    r = "\n".join(f'''<li style="--d: {i}">
<span class="sf-area">{icon(ic)}{e(area)}</span>
<span class="sf-from">{e(a)}</span>
<span class="sf-go" aria-hidden="true">{icon("go")}</span>
<span class="sf-to">{e(b)}</span>
</li>''' for i, (ic, area, a, b) in enumerate(rows))
    return f'<ul class="sf">{r}</ul>'


def d_years(rows, first, last):
    """jobs on one scale of years. A row: (from, to or None for now, name, role, line or "", link or None); a time is a year or "YYYY-MM" """
    span = last - first
    out = []
    for i, (a, b, name, role, line, href) in enumerate(rows):
        ys = f'{str(a)[:4]} to {str(b)[:4] if b else "now"}'      # on a narrow screen the years stand beside the name
        (a, an), (end, bn) = when(a), when(b) if b else (last, "now")
        nm = f'<a href="{href}">{e(name)}{icon("go")}</a>' if href else e(name)
        left, right = (a - first) / span, (last - end) / span      # the dates go after the bar, or before it, or inside it: wherever there is room
        out.append(f'''<li class="{"" if right >= .3 else "late" if left >= .3 else "late inside"}" style="--a: {(a - first) / span * 100:.2f}%; --w: {(end - a) / span * 100:.2f}%; --d: {i}">
<div class="yr-text"><p class="yr-name">{nm}<span class="yr-short" aria-hidden="true">{ys}</span></p><p class="yr-role">{e(role)}</p>{f"""<p class="yr-line">{e(line)}</p>""" if line else ""}</div>
<div class="yr-track"><i class="{"open" if b is None else ""}"></i><span>{an} to {bn}</span></div>
</li>''')
    ticks = "".join(f'<span style="left: {(y - first) / span * 100:.2f}%">{y}</span>' for y in range(first, last + 1) if (y - first) % 3 == 0)
    return f'<div class="yr" style="--step: {3 / span * 100:.4f}%"><div class="yr-scale" aria-hidden="true"><div>{ticks}</div></div><ol>' + "\n".join(out) + "</ol></div>"


# ---------------------------------------------------------------- the page

# what a door to a project says, wherever it stands: name, sentence, picture of its room, what the picture shows, where the work is in it
CARDS = {
    "linkaja": ("LinkAja", "Self-service flows cut customer-service cost by up to 80%, for 70M+ users.", "linkaja",
                "The LinkAja home screen on a phone, leaning on a concrete wall above a ledge, in daylight", "68%"),
    "komunal": ("Komunal", "Three teams on one design system and one sprint. Deposit completion rose from about 43% to 55%.", "komunal",
                "The Komunal deposit screen on a phone, standing in the corner of two concrete walls, in daylight", "64%"),
    "dash-lumio": ("Dash and Lumio", "The product company I founded. Restaurant ordering across 30+ chains, and signage screens across 150+ locations.", "dash",
                   "The Dash table menu on a tablet, leaning on a concrete wall above a bench, in warm evening light", "58%"),
    "ai": ("Decision desk", "A workflow that cleans siloed data and puts one clear call in front of the operator.", "desk",
           "A workflow canvas on a wide screen, leaning on a concrete bench at night, with one band of cool light across the wall", "48%"),
    "chrona": ("Chrona", "A social calendar that finds when your friends are free, and drafts the plan.", "chrona-hero",
               "The Chrona day view on a phone, with a suggested birthday brunch at the top, leaning on a concrete wall above a block, in late sun", "62%"),
    "restaurant-os": ("Restaurant OS", "One restaurant on three screens. The AI proposes, and a person decides.", "kitchen",
                      "A kitchen order screen standing in a lit niche in a dark concrete wall", "47%"),
    "space-station": ("Space station", "Screens for a crew of seven. Each person chooses what the others see.", "crew",
                      "A crew status screen leaning on a long concrete wall at night, seen from low down, with one warm light across the wall", "29%"),
    "acme-deposit": ("Acme Deposit", "A banking concept that keeps track of time deposits, on a phone that folds.", "acme-hero",
                      "The deposit list and one deposit on a half folded phone, standing open like a book on a concrete step in warm lamp light", "68%"),
    "lab": ("Lab", "Personal builds made with Claude Code: an e-ink athlete panel, shoe labels and a Garmin cockpit concept.", "cockpit",
            "The Garmin cockpit concept on a phone, standing against a dark concrete pier, with warm light on the wall behind", "50%"),
}


def part(i, cid, name, why, blocks):
    out, flip = [], False
    for b in blocks:
        if "{FLIP}" in b:
            b = b.replace("{FLIP}", "flip" if flip else ""); flip = not flip
        out.append(b)
    body = "\n".join(out)
    return f'''<section id="{cid}" class="part c{i}" aria-labelledby="{cid}-h">
<div style="{PAD}">
<div class="part-head">
<h2 id="{cid}-h" style="margin: 0; {L.H["h2"]}">{e(name)}</h2>
<p style="margin: 0">{e(why)}</p>
</div>
</div>
{body}
</section>'''


def door(slug):
    name, line, pic, alt, px = CARDS[slug]
    if pic not in PICS: pic = "door"     # a room that is not rendered yet
    return f'''<footer id="next" style="{PAD}; padding-top: clamp(72px, 9cqw, 136px); padding-bottom: clamp(48px, 6cqw, 88px)">
<a class="next-grid g-night" href="{slug}.html">
<div style="position: relative; display: flex; flex-direction: column; justify-content: flex-end; padding: clamp(24px, 3cqw, 40px); {R.CARD}; border-radius: {L.R["l"]}">
<p style="margin: 0; font-size: 17px; line-height: 1.3; color: var(--soft)">Next project</p>
<p style="margin: 10px 0 0; {L.H["big"]}">{e(name)}</p>
<p style="margin: 14px 0 28px; font-size: 19px; line-height: 1.45">{e(line)}</p>
{L.sign("go")}
</div>
{R.frame(pic, alt, px, "16 / 10", "next")}
</a>
</footer>'''


# the lab builds with AI inside the product itself. Every build was made with AI, so that alone does not earn the tag
WITH_AI = {"Restaurant OS", "Space station"}


def ai_tag(name):
    """a small tag after the name of a build that has AI in it"""
    late = ' style="--late: -1.5s"' if name == "Space station" else ""     # two tags in sight never move in step
    return f' <span class="ai-tag"{late}><i class="ai-glow"></i><i class="ai-fill"></i><i class="ai-rim"></i>{icon("spark")}AI<span class="vh"> in the product</span></span>' if name in WITH_AI else ""


def lab_cards(rows, cls=""):
    """picture cards that each open a build: (name, line, picture, its focus, link, what the picture shows)"""
    return f'<div class="lab-cards {cls}">\n' + "\n".join(f'''<a class="lab-card see" href="{h}" style="--d: {i}"><span class="lab-pic"><img src="{src}" alt="{e(alt)}" loading="lazy" style="object-position: {pos}"></span>
<strong>{e(n)}{ai_tag(n)}</strong><span class="lab-line">{e(line)}</span></a>''' for i, (n, line, src, pos, h, alt) in enumerate(rows)) + "\n</div>"


def lead_grid(changed_h, changed, did_h, did):
    """two columns: numbers with a line each, and a checked list"""
    c = "\n".join(f'<li class="see" style="--d: {i}"><strong>{e(n)}</strong><span>{e(t)}</span></li>' for i, (n, t) in enumerate(changed))
    d = "\n".join(f'<li>{icon("check")}<span>{t}</span></li>' for t in did)
    return f'''<div style="{PAD}"><div class="lead-grid">
<div class="lead-col"><h3>{e(changed_h)}</h3><ul class="changed">{c}</ul></div>
<div class="lead-col"><h3>{e(did_h)}</h3><ul class="did">{d}</ul></div>
</div></div>'''


def page(S):
    slug = S["slug"]
    facts = "\n".join(f'''<div style="padding: 4px 0">
<dt style="font-size: 15px; line-height: 1.3; color: #E8E0D4">{k}</dt>
<dd style="margin: 4px 0 0; font-size: 17px; font-weight: 600; line-height: 1.35">{e(v)}</dd>
</div>''' for k, v in S["facts"])
    parts = "\n".join(part(i, *c) for i, c in enumerate(S["parts"]))
    nxt = NEXT.get(slug)
    signs = [("grid", "All work", "index.html#work")] + ([("go", "Next: " + CARDS[nxt][0], "#next")] if nxt else [])
    nav = S.get("nav") or [c[1] for c in S["parts"]]
    bar = L.bar("project", [(n, "#" + c[0]) for n, c in zip(nav, S["parts"])][:5], signs)
    plain = S["hero"] is None            # a page that is not a project has no rendered scene: its top is type on the page
    pic, alt, px = S["hero"] or ("door", "", "50%")
    if pic not in PICS: pic = "door"     # a room that is not rendered yet
    if plain:
        import folds
        top = f'''<header class="hero hero-plain">
{folds.HEAD}
<div style="{PAD}">
<p class="hero-kicker">{e(S["name"])}</p>
<h1 style="margin: 0; {L.H["hero"]}; font-size: clamp(44px, 7.4cqw, 116px); line-height: .98; letter-spacing: -0.02em; text-wrap: balance; color: #F4EEE4">{e(S["line"])}</h1>
<dl class="hp-facts" style="--fc: {len(S["facts"])}">
{chr(10).join(f"<div><dt>{k_}</dt><dd>{e(v)}</dd></div>" for k_, v in S["facts"])}
</dl>
</div>
</header>'''
    changed = "\n".join(f'<li class="see" style="--d: {i}"><strong>{e(n)}</strong><span>{e(t)}</span></li>' for i, (n, t) in enumerate(S.get("changed", [])))
    did = "\n".join(f'<li>{icon("check")}<span>{t}</span></li>' for t in S.get("did", []))
    lead = f'''<section class="lead-in" style="{PAD}" aria-label="Summary">
<p class="lead-p">{S["intro"]}</p>
{S.get("mid", "")}
<div class="lead-grid">
{f'<div class="lead-col"><h2>{e(S.get("changed_h", "What changed"))}</h2><ul class="changed">{changed}</ul></div>' if changed else ""}
{f'<div class="lead-col"><h2>{e(S.get("did_h", "What I did"))}</h2><ul class="did">{did}</ul></div>' if did else ""}
</div>
</section>'''
    if not plain:
        top = f'''<header class="hero" style="position: relative">
{L.stage(pic, alt, px)}
<div class="hero-shade" aria-hidden="true"></div>
<div class="hero-over">
<div style="{PAD}; height: 100%">
<div class="hero-in">
<div class="hero-h" style="{"--hw: " + S["hero_w"] if S.get("hero_w") else ""}">
<p class="hero-kicker">{e(S["name"])}</p>
<h1 style="margin: 0; {L.H["hero"]}; font-size: clamp(30px, 3.3cqw, 52px); text-wrap: balance; color: #F4EEE4">{e(S["line"])}</h1>
</div>
<dl data-glass class="g-night facts" style="margin: 0; box-sizing: border-box; padding: 18px 26px 20px; {L.glass("night")}; --fc: {len(S["facts"])}">
{facts}
</dl>
</div>
</div>
</div>
</header>'''
    return f'''<div id="top" class="proj proj-{slug}" style="width: 100%; background: {L.PAGE}; color: {L.INK}; {L.SANS}; container-type: inline-size; --H: clamp(max(560px, 55cqw), 62.5cqw, 100vh); --P: max(var(--H), 62.5cqw); timeline-scope: {", ".join(f"--c{i}" for i in range(5))}">
{bar}
{top}
<main id="main">
{lead}
{S.get("index", "")}
{parts}
{S.get("after", "")}
</main>
{door(nxt) if nxt else ""}
{L.closing("in-project")}
<dialog class="zoom" aria-label="The screen at full size"><div class="zoom-pan"><img alt=""></div><div class="zoom-ctl"><button type="button" class="rb" data-z="out" aria-label="Smaller">{icon("minus")}</button><button type="button" class="rb" data-z="in" aria-label="Larger">{icon("plus")}</button><form method="dialog"><button class="rb" aria-label="Close">{icon("x")}</button></form></div></dialog>
</div>'''


# ---------------------------------------------------------------- styles and behaviour

MOVE = "@media (prefers-reduced-motion: no-preference)"
EASE = "cubic-bezier(.2,.7,.2,1)"
CSS = f"""
.ic{{flex:none}}
.hero-kicker{{margin:0 0 10px;font-size:clamp(16px,1.3cqw,19px);line-height:1.3;font-weight:600;color:#F4EEE4}}
.proj .facts{{grid-template-columns:repeat(var(--fc,5),minmax(0,1fr))}}
.proj .hero-h{{width:min(92%,var(--hw,1100px))}}
@container (max-width: 1180px){{.proj .hero-h{{width:auto}}}}
.hero-plain{{padding:clamp(132px,13cqw,208px) 0 clamp(20px,3cqw,44px)}}
.hero-plain h1{{max-width:13ch}}
.hp-facts{{display:grid;grid-template-columns:repeat(var(--fc,5),minmax(0,1fr));gap:0 28px;margin:clamp(48px,6cqw,96px) 0 0;border-top:1px solid rgba(255,255,255,.2)}}
.hp-facts > div{{padding:18px 0 0}}
.hp-facts dt{{font-size:15px;line-height:1.3;color:{SOFT}}}
.hp-facts dd{{margin:4px 0 0;font-size:17px;font-weight:600;line-height:1.35}}
@container (max-width:820px){{.hp-facts{{grid-template-columns:repeat(2,minmax(0,1fr))}}.hp-facts > div{{padding:14px 0;border-bottom:1px solid rgba(255,255,255,.12)}}.hp-facts{{border-top-color:rgba(255,255,255,.12)}}}}
.lead-in{{padding-top:clamp(56px,7cqw,104px);padding-bottom:clamp(72px,9cqw,136px)}}
.lead-in:has(+ #builds){{padding-bottom:clamp(8px,1cqw,16px)}}.lead-p{{margin:0;max-width:1040px;font-weight:300;font-size:clamp(24px,2.6cqw,38px);line-height:1.26;letter-spacing:-.01em}}
.lead-grid{{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:24px;row-gap:48px;margin-top:clamp(48px,6cqw,88px)}}
.lead-col:first-child{{grid-column:1 / span 6}}.lead-col:last-child{{grid-column:8 / span 5}}.lead-col:only-child{{grid-column:1 / span 8}}
:is(.lead-col h2,.lead-col h3){{margin:0 0 18px;font-size:17px;line-height:1.3;font-weight:600;color:{SOFT}}}
.changed,.did{{margin:0;padding:0;list-style:none}}
.changed li{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:24px;align-items:baseline;padding:18px 0;border-top:1px solid {L.RULE}}}
.changed li:last-child{{border-bottom:1px solid {L.RULE}}}
.changed strong{{{L.HEAD};font-weight:600;font-size:clamp(24px,2.3cqw,34px);line-height:1.1;letter-spacing:-.01em}}
.changed span{{font-size:18px;line-height:1.4;color:{SOFT}}}
.did li{{display:flex;gap:14px;padding:13px 0;border-top:1px solid {L.RULE};font-size:18px;line-height:1.42}}
.did li:last-child{{border-bottom:1px solid {L.RULE}}}
.did .ic{{margin-top:3px;color:{SOFT}}}
.did b,.prose b{{font-weight:600}}
.prose{{padding-top:clamp(36px,4.4cqw,64px);padding-bottom:clamp(36px,4.4cqw,64px)}}
.prose > div{{max-width:780px;margin-left:calc((100% + 24px) / 12 * 4)}}
.prose p{{margin:0;font-size:20px;line-height:1.5}}.prose p + p{{margin-top:16px}}
.prose ul{{margin:16px 0 0;padding:0 0 0 20px;font-size:19px;line-height:1.5}}.prose li + li{{margin-top:8px}}
.next-grid .frame{{min-height:100%}}

.shell.phone{{padding:clamp(6px,.75cqw,11px);border-radius:clamp(28px,3.1cqw,46px)}}.shell.phone img{{border-radius:clamp(22px,2.45cqw,36px)}}
.shell.browser{{padding:0;border-radius:12px;overflow:clip;background:#1B1B1C}}.shell.browser img{{border-radius:0}}
.win{{display:flex;gap:7px;align-items:center;height:clamp(22px,2.3cqw,34px);padding:0 clamp(10px,1cqw,15px);background:#232324;border-bottom:1px solid rgba(255,255,255,.08)}}
.win i{{width:clamp(7px,.72cqw,10px);height:clamp(7px,.72cqw,10px);border-radius:50%;background:rgba(255,255,255,.2)}}
.shell.eink{{padding:clamp(10px,1.6cqw,24px);border-radius:8px;background:#E9E7E2;border-color:rgba(255,255,255,.5);box-shadow:inset 0 1px 0 #fff,inset 0 -2px 0 rgba(0,0,0,.18),0 44px 80px -28px rgba(0,0,0,.85),0 10px 24px -10px rgba(0,0,0,.6)}}.shell.eink img{{border-radius:2px;background:#DAD8D2}}
.shell.plain{{padding:0;border:0;background:none;box-shadow:none}}.shell.plain img{{background:none}}
.side.tallshot.phone-s .ex-col{{width:min(100%,calc(78vh * var(--r)),27cqw)}}
.zoom-b{{position:absolute;right:10px;bottom:10px;z-index:3;display:grid;place-items:center;width:40px;height:40px;padding:0;border:1px solid rgba(255,255,255,.22);border-radius:50%;background:rgba(14,13,12,.72);color:#F4EEE4;cursor:pointer;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);opacity:0;transition:opacity .2s}}
.shell:hover .zoom-b,.zoom-b:focus-visible{{opacity:1}}
@media (hover: none){{.zoom-b{{opacity:1}}}}
.shell.phone .zoom-b{{right:16px;bottom:16px}}
.zoom{{width:100vw;height:100dvh;max-width:none;max-height:none;margin:0;padding:0;border:0;background:rgba(8,8,8,.94);color:#F4EEE4}}
.zoom::backdrop{{background:#080808}}
.zoom form{{display:flex;margin-left:12px}}
.zoom .rb{{border:1px solid rgba(255,255,255,.22);background:rgba(30,29,27,.9);color:#F4EEE4;cursor:pointer}}
.zoom-pan{{box-sizing:border-box;width:100%;height:100%;padding:16px 16px 84px;overflow:auto;display:flex;overscroll-behavior:contain;scrollbar-width:none}}.zoom-pan::-webkit-scrollbar{{display:none}}
.zoom-ctl{{position:absolute;left:50%;bottom:max(20px,env(safe-area-inset-bottom));transform:translateX(-50%);z-index:1;display:flex;gap:8px}}.zoom-ctl .rb:disabled{{opacity:.4;cursor:default}}
.zoom-pan img{{display:block;flex:none;max-width:none;width:var(--zw,auto);height:auto;margin:auto;cursor:zoom-in;-webkit-user-select:none;user-select:none;-webkit-user-drag:none}}.zoom-pan img.at-max{{cursor:zoom-out}}

.strip-in{{position:relative}}
.strip-row{{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:clamp(16px,2.4cqw,36px);margin:0 auto;padding:0;list-style:none;max-width:calc(var(--n) * 300px)}}
.strip-row p{{margin:16px 0 0;font-size:17px;line-height:1.35;text-align:center;color:#E8E0D4}}
.strip figcaption{{max-width:780px;margin:clamp(28px,3.4cqw,48px) auto 0;font-size:21px;line-height:1.4;text-align:center}}
.strip.wide .strip-row{{max-width:none}}

.demo-col{{width:min(100%,calc(var(--dw) * var(--dz,1))) !important}}
.demo-plate{{zoom:var(--dz,1)}}
@container (min-width: 1100px){{.demo .lead .demo-col{{--dz:1.3}}}}
.demo .ex-in.lead{{--r:1}}
.demo .lead figcaption{{width:min(100%,780px);text-align:center}}
.demo-plate{{position:relative;border-radius:{L.R["l"]};overflow:clip;box-shadow:0 44px 80px -28px rgba(0,0,0,.85),0 10px 24px -10px rgba(0,0,0,.6)}}
.demo-note{{display:block;margin-top:10px;font-size:15px;line-height:1.4;font-weight:400;letter-spacing:0;color:{SOFT}}}
.ss-mount{{container-type:inline-size;min-width:0}}
.ss-frame{{position:relative;width:100%;margin-inline:auto}}
.ss-poster{{position:absolute;inset:0;width:100%;height:100%;display:block}}
.ss-poster-compact{{display:none}}
.side.tallshot .demo-col{{grid-column:2 / span 5}}.side.tallshot.flip .demo-col{{grid-column:7 / span 5}}

.fig{{padding-top:clamp(28px,3.4cqw,52px);padding-bottom:clamp(28px,3.4cqw,52px)}}
.fig-in{{box-sizing:border-box;padding:clamp(20px,3cqw,44px);border:1px solid rgba(255,255,255,.1);border-radius:{L.R["l"]};background:radial-gradient(circle,rgba(255,255,255,.075) 1px,rgba(0,0,0,0) 1.3px) 0 0 / 24px 24px,rgba(255,255,255,.03)}}
.fig h3{{margin:0 0 clamp(20px,2.6cqw,36px);font-size:17px;line-height:1.3;font-weight:600;color:{SOFT}}}
.fig figcaption{{max-width:780px;margin-top:clamp(20px,2.6cqw,36px);font-size:18px;line-height:1.45;color:{SOFT}}}
.fig .ic{{width:20px;height:20px}}
.lit{{--plate:#F1E9DD;--plateInk:#141312}}

.ln-plot{{position:relative;height:clamp(220px,26cqw,360px);margin:8px 0 0 44px}}
.ln-plot svg{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
.ln-path{{fill:none;stroke:#F1E9DD;stroke-width:2.5;vector-effect:non-scaling-stroke;stroke-linecap:round;stroke-linejoin:round}}
.ln-plot svg{{clip-path:inset(-10% 0 -10% 0)}}
.ln-drop{{position:absolute;bottom:0;width:0;border-left:1px dashed rgba(241,233,221,.45)}}
.ln-ticks{{display:flex;justify-content:space-between;margin:0 0 0 44px;height:7px;border-top:1px solid rgba(255,255,255,.3)}}
.ln-ticks i{{width:1px;height:6px;background:rgba(255,255,255,.3)}}
.ln-mark{{position:absolute;left:0;right:0;height:0;border-top:1px dashed rgba(255,255,255,.14)}}
.ln-mark span{{position:absolute;right:calc(100% + 10px);top:-9px;font-size:14px;line-height:18px;color:{SOFT}}}
.ln-dot{{position:absolute;width:11px;height:11px;margin:-5.5px 0 0 -5.5px;border-radius:50%;background:#0D0D0E;border:2px solid #F1E9DD;box-sizing:border-box}}
.ln-dot.lit{{background:#F1E9DD;box-shadow:0 0 0 6px rgba(241,233,221,.16)}}
.ln-tag{{position:absolute;transform:translate(14px,-130%);padding:6px 12px;border-radius:9px;border:1px solid rgba(255,255,255,.2);background:#151514;font-size:15px;line-height:1.3;white-space:nowrap}}
.ln-tag.lit{{font-weight:600}}
.ln-tag.end{{transform:translate(calc(-100% - 14px),28%)}}
.ln-x{{display:flex;justify-content:space-between;margin:12px 0 0 44px;font-size:14px;line-height:1.3;color:{SOFT}}}

.fl{{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:0 20px;margin:0;padding:0;list-style:none}}
.fl-step{{position:relative;box-sizing:border-box;min-width:0;padding:54px 0 0}}
.fl-step::before{{content:"";position:absolute;left:36px;right:-20px;top:17.5px;height:1px;background:rgba(255,255,255,.24);transform-origin:0 0}}
.fl-step:last-child::before{{display:none}}.fl-step:has(+ .lit)::before{{right:-3px}}
.fl-step strong{{display:block;font-stretch:125%;font-size:18px;line-height:1.25;font-weight:500}}
.fl-step > span:last-child{{display:block;margin-top:5px;font-size:15.5px;line-height:1.4;color:{SOFT}}}
.fl-ic{{display:grid;place-items:center;width:36px;height:36px;margin-bottom:8px;border-radius:50%;background:rgba(255,255,255,.08)}}
.fl .fl-ic{{position:absolute;left:0;top:0;margin:0;box-sizing:border-box;border:1px solid rgba(255,255,255,.24);background:#1C1B19}}
.fl-step.lit{{margin:-15px 0 0 -17px;padding:68px 16px 18px;border-radius:{L.R["m"]}}}
.fl-step.lit .fl-ic{{left:16px;top:14px;background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.4);color:#FFFBF4}}
.fl-step.lit > span:last-child{{color:#E9E1D5}}
/* the lit step is a box with room around its sign, so its line starts further in; it leaves the box and goes on to the next sign */
.fl-step.lit::before{{left:52px;right:-21px;top:31.5px}}
.mn-src{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:12px}}
.mn-src li{{display:flex;align-items:center;gap:8px;padding:10px 14px;border:1px solid rgba(255,255,255,.16);border-radius:22px;font-size:15.5px;line-height:1.2;background:rgba(255,255,255,.04)}}
.mn svg.ic{{flex:none}}
.mn-fan{{display:block;width:100%;height:56px;overflow:visible}}.mn-fan path{{fill:none;stroke:rgba(255,255,255,.4);stroke-width:1;vector-effect:non-scaling-stroke}}
.mn-fan.s{{display:none}}
.mn-mid{{list-style:none;margin:0;padding:0;position:relative;display:grid;grid-template-columns:repeat(var(--m),minmax(0,1fr));gap:12px}}
.mn-mid::before{{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:rgba(255,255,255,.4)}}
.mn-mid li{{position:relative;display:flex;gap:10px;align-items:flex-start;padding:12px 14px;border-radius:{L.R["m"]};background:#1C1B19;border:1px solid rgba(255,255,255,.12);font-size:15.5px;line-height:1.4;color:{SOFT}}}
.mn-mid svg{{margin-top:2px;color:#F4EEE4}}.mn-mid strong{{display:block;font-stretch:125%;font-weight:500;font-size:17px;color:#F4EEE4}}
.mn-stem{{width:1px;height:22px;margin:0 auto;background:rgba(255,255,255,.4)}}
.mn-end{{display:flex;gap:14px;align-items:flex-start;max-width:560px;margin:0 auto;padding:22px 24px;border-radius:16px}}
.mn-end .fl-ic{{flex:none;margin:0;background:rgba(255,255,255,.14);border-color:rgba(255,255,255,.4);color:#FFFBF4}}
.mn-end p{{margin:0;font-size:16px;line-height:1.4;color:#E9E1D5}}.mn-end strong{{display:block;margin-bottom:4px;font-stretch:125%;font-weight:600;font-size:26px;line-height:1.15;color:#FFFBF4}}

.sp{{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);gap:clamp(10px,1.6cqw,24px);align-items:stretch}}
.sp-col{{box-sizing:border-box;padding:clamp(18px,2.2cqw,30px);border:1px solid rgba(255,255,255,.16);border-radius:{L.R["m"]}}}

.sp-label{{margin:0;font-size:15px;line-height:1.3;font-weight:600;color:{SOFT}}}.sp-col.lit .sp-label{{color:#E9E1D5}}
.sp-name{{margin:6px 0 16px;{L.HEAD};font-weight:600;font-size:clamp(20px,1.9cqw,27px);line-height:1.18;letter-spacing:-.005em}}
.sp-col ul{{margin:0;padding:0;list-style:none}}
.sp-col li{{display:flex;gap:12px;padding:11px 0;border-top:1px solid rgba(255,255,255,.12);font-size:17px;line-height:1.4}}
.sp-col.lit li{{border-top-color:rgba(255,255,255,.2)}}
.sp-col li .ic{{margin-top:2px;opacity:.75}}
.sp-foot{{margin:14px 0 0;font-size:15.5px;line-height:1.4;color:{SOFT}}}.sp-col.lit .sp-foot{{color:#E9E1D5}}
.sp-go{{display:grid;place-items:center;color:{SOFT}}}

.br{{margin:0;padding:0;list-style:none}}
.br li{{display:grid;grid-template-columns:minmax(120px,3fr) minmax(0,8fr) 64px;column-gap:16px;align-items:center;padding:9px 0}}
.br-name{{font-size:17px;line-height:1.3}}
.br-track{{display:block;height:34px;border-radius:6px;background:rgba(255,255,255,.05)}}
.br-track i{{display:block;width:var(--w);height:100%;border-radius:6px;background:rgba(241,233,221,.3);transform-origin:0 50%}}
.br li.lit .br-track i{{background:#F1E9DD}}
.br-val{{font-size:19px;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums;text-align:right}}
.br-note{{grid-column:2 / span 2;margin-top:4px;font-size:14.5px;line-height:1.35;color:{SOFT}}}

.sh-bar{{display:flex;gap:4px;height:clamp(56px,6cqw,84px)}}
.sh-part{{display:flex;align-items:center;box-sizing:border-box;min-width:0;padding:0 clamp(12px,1.6cqw,22px);border:1px solid rgba(255,255,255,.22);border-radius:{L.R["s"]};transform-origin:0 50%}}

.sh-part strong{{{L.HEAD};font-weight:600;font-size:clamp(22px,2.4cqw,34px);line-height:1}}
.sh-cols{{display:flex;gap:4px;margin-top:18px}}
.sh-col{{box-sizing:border-box;min-width:0;padding:0 clamp(12px,1.6cqw,22px) 0 0}}
.sh-col .ic{{color:{SOFT}}}
.sh-name{{margin:8px 0 8px;font-size:18px;line-height:1.3;font-weight:600}}
.sh-col ul{{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none;font-size:15px;line-height:1.3}}
.sh-col li{{padding:5px 11px;border:1px solid rgba(255,255,255,.18);border-radius:999px}}

.tl{{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:12px;margin:0;padding:0;list-style:none}}
.tl li{{display:flex;flex-direction:column;gap:6px;box-sizing:border-box;padding:18px 18px 20px;border:1px solid rgba(255,255,255,.14);border-radius:{L.R["m"]}}}
.tl li .ic{{margin-bottom:8px;color:{SOFT}}}
.tl strong{{font-size:18px;line-height:1.25;font-weight:600}}
.tl li > span{{font-size:16px;line-height:1.42;color:{SOFT}}}
.tl li.lit > span,.tl li.lit .ic{{color:#E9E1D5}}

.sf{{margin:0;padding:0;list-style:none}}
.sf li{{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,4fr) 32px minmax(0,4fr);column-gap:16px;align-items:center;padding:14px 0;border-top:1px solid rgba(255,255,255,.12)}}
.sf li:last-child{{border-bottom:1px solid rgba(255,255,255,.12)}}
.sf-area{{display:flex;gap:12px;align-items:center;font-size:17px;line-height:1.3;font-weight:600}}.sf-area .ic{{color:{SOFT}}}
.sf-from{{font-size:17px;line-height:1.35;color:{SOFT}}}
.sf-go{{display:grid;place-items:center;color:{SOFT}}}
.sf-to{{justify-self:start;padding:8px 14px;border-radius:9px;font-size:17px;line-height:1.3;font-weight:600}}

.yr{{position:relative}}
.yr-scale{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:24px;margin-bottom:6px}}
.yr-scale > div{{grid-column:2;position:relative;height:22px;font-size:14px;line-height:22px;color:{SOFT}}}
.yr-scale span{{position:absolute;transform:translateX(-50%)}}.yr-scale span:first-child{{transform:none}}
.yr ol{{margin:0;padding:0;list-style:none}}
.yr li{{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);column-gap:24px;align-items:center;padding:14px 0;border-top:1px solid rgba(255,255,255,.12)}}.yr-short{{display:none}}.yr li{{position:relative}}.yr-name a::after{{content:"";position:absolute;inset:0;z-index:1}}
.yr-name{{margin:0;{L.HEAD};font-weight:600;font-size:22px;line-height:1.2}}
.yr-name a{{display:inline-flex;gap:8px;align-items:center;color:inherit;text-decoration:none}}.yr-name a:hover{{text-decoration:underline;text-underline-offset:4px}}
.yr-role{{margin:4px 0 0;font-size:16.5px;line-height:1.35}}
.yr-line{{margin:4px 0 0;font-size:15.5px;line-height:1.4;color:{SOFT}}}
.yr-track{{position:relative;height:44px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.1) 0 1px,rgba(0,0,0,0) 1px var(--step))}}
.yr-track i{{position:absolute;left:var(--a);width:var(--w);top:16px;height:12px;border-radius:6px;background:#F1E9DD;transform-origin:0 50%}}
.yr-track i.open{{border-radius:6px 0 0 6px;background:linear-gradient(90deg,#F1E9DD 70%,rgba(241,233,221,.35))}}
.yr-track span{{position:absolute;left:calc(var(--a) + var(--w) + 10px);top:11px;font-size:14px;line-height:22px;white-space:nowrap;color:{SOFT}}}
.yr li.late .yr-track span{{left:auto;right:calc(100% - var(--a) + 10px)}}
.yr li.inside .yr-track span{{right:calc(100% - var(--a) - var(--w));top:1px}}.yr li.inside .yr-track i{{top:27px}}

.ln-x span{{display:block}}.ln-x i{{font-style:normal}}.ln-x b{{display:none;font-weight:600;color:#F1E9DD}}
.ln.up .ln-tag{{transform:translate(14px,40%)}}.ln.up .ln-tag.end{{transform:translate(calc(-100% - 14px),-135%)}}
.fl-step.bad .fl-ic{{background:#0D0D0E;border:1px dashed rgba(255,255,255,.5)}}.fl-step:has(+ .bad)::before{{background:none;border-top:1px dashed rgba(255,255,255,.4)}}
.ck{{margin:0;padding:0;list-style:none}}
.ck li{{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr) 36px;column-gap:16px;align-items:center;min-height:52px;padding:6px 8px 6px 18px;border:1px solid rgba(255,255,255,.14);border-radius:{L.R["s"]};font-size:17px;line-height:1.35}}
.ck li + li{{margin-top:6px}}
.ck strong{{font-weight:600}}.ck span{{color:{SOFT}}}
.ck .ic{{justify-self:center;color:{SOFT}}}
.ck li.lit span,.ck li.lit .ic{{color:#FFFBF4}}
.ck li:not(.lit) strong{{text-decoration:line-through;text-decoration-color:rgba(255,255,255,.4);text-decoration-thickness:1px}}
.cl ol{{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:3px;margin:0;padding:0;list-style:none}}
.cl li{{display:flex;flex-direction:column;min-width:0}}
.cl li svg{{display:block;width:100%;height:clamp(150px,17cqw,236px)}}
.cl li path{{fill:rgba(241,233,221,.24)}}.cl li:nth-child(2) path{{fill:rgba(241,233,221,.28)}}.cl li:nth-child(3) path{{fill:rgba(241,233,221,.33)}}.cl li:nth-child(4) path{{fill:rgba(241,233,221,.39)}}
.cl li.lit path{{fill:#F1E9DD}}
.cl-top{{padding-bottom:6px}}
.cl-top strong{{display:block;{L.HEAD};font-weight:600;font-size:clamp(20px,2.2cqw,30px);line-height:1.1}}
.cl-top span{{display:block;margin-top:3px;font-size:14.5px;line-height:1.3;color:{SOFT}}}
.cl li p{{margin:6px 0 0;padding:10px 8px 0 0;border-top:1px solid rgba(255,255,255,.3);font-size:16px;line-height:1.3}}
.cl li.lit p{{font-weight:600}}
.cl-between{{display:grid;grid-template-columns:repeat(calc(var(--n) * 2),minmax(0,1fr));margin:12px 0 0;padding:0;list-style:none}}
.cl-between li{{grid-column:span 2;justify-self:center;padding:4px 11px;border:1px solid rgba(255,255,255,.2);border-radius:999px;font-size:14.5px;line-height:1.3;color:{SOFT}}}
.cl-between li:first-child{{grid-column:2 / span 2}}
.cl-between li:last-child{{border-color:#F1E9DD;color:#F1E9DD}}

.bar-project .bar-links{{transition:opacity .3s ease,translate .4s {EASE}}}
@container (max-width: 1120px){{html.js #top:not(.past) .bar-project .bar-links{{opacity:0;pointer-events:none;translate:0 16px}}.bar-veil.foot i{{transition:opacity .3s ease}}html.js #top:not(.past) .veil-project i{{opacity:0}}}}
.shell.eink{{padding:clamp(7px,.9cqw,14px);border-radius:clamp(9px,1cqw,15px);background:linear-gradient(170deg,#F3F1EC,#D9D5CD);border:0;box-shadow:inset 0 1px 0 #fff,inset 0 -1px 0 rgba(0,0,0,.18),0 30px 60px rgba(0,0,0,.45)}}.shell.eink .shot{{outline:1px solid rgba(0,0,0,.45);background:#E2E0D8}}.shell.eink img{{border-radius:0;mix-blend-mode:multiply}}
.shell.photo{{padding:0;border-radius:{L.R["m"]};overflow:clip}}.shell.photo img{{border-radius:0}}
.lp-back{{position:relative;height:44px;margin:0 8%}}
.lp-back i{{position:absolute;inset:0 0 18px;border:1px solid rgba(255,255,255,.3);border-top:0;border-radius:0 0 14px 14px}}
.lp-back span{{position:absolute;left:50%;bottom:4px;transform:translateX(-50%);display:flex;gap:8px;align-items:center;padding:3px 12px;background:#141413;font-size:15px;line-height:1.3;color:{SOFT};white-space:nowrap}}
.mg{{display:grid;grid-template-columns:minmax(0,4fr) auto minmax(0,4fr) auto minmax(0,4fr);gap:clamp(8px,1.4cqw,20px);align-items:center}}
.mg-in{{display:flex;flex-direction:column;gap:8px;margin:0;padding:0;list-style:none}}
.mg-in li{{display:flex;gap:12px;align-items:center;padding:13px 16px;border:1px solid rgba(255,255,255,.16);border-radius:{L.R["m"]};font-size:17px;line-height:1.3;font-weight:600}}
.mg-in .ic{{color:{SOFT}}}
.mg-mid,.mg-out{{display:flex;flex-direction:column;gap:6px;box-sizing:border-box;padding:20px;border:1px solid rgba(255,255,255,.3);border-radius:{L.R["m"]}}}
.mg-mid strong,.mg-out strong{{font-size:19px;line-height:1.25;font-weight:600}}
.mg-mid > span:last-child,.mg-out > span:last-child{{font-size:16px;line-height:1.4;color:{SOFT}}}
.mg-out > span:last-child{{color:#E9E1D5}}
.mg-go{{display:grid;place-items:center;color:{SOFT}}}

.lg{{margin:0;padding:0;list-style:none;max-width:860px}}
.lg li{{position:relative;display:grid;grid-template-columns:66px 28px minmax(0,1fr);column-gap:14px;align-items:start;padding-top:calc(var(--gap) * 3px + 26px)}}
.lg li:first-child{{padding-top:0}}
.lg li::before{{content:"";position:absolute;left:93.5px;top:0;bottom:0;width:1px;background:rgba(255,255,255,.2)}}
.lg li:first-child::before{{top:14px}}.lg li:last-child::before{{bottom:auto;height:calc(var(--gap) * 3px + 26px + 14px)}}
.lg time{{padding-top:3px;font-size:19px;line-height:1.3;font-weight:600;font-variant-numeric:tabular-nums;text-align:right;color:{SOFT}}}
.lg i{{position:relative;justify-self:center;width:11px;height:11px;margin-top:9px;border-radius:50%;background:#141413;border:1px solid rgba(255,255,255,.5);box-sizing:border-box}}
.lg div{{display:flex;flex-direction:column;gap:3px;padding:2px 0 0}}
.lg strong{{font-size:19px;line-height:1.3;font-weight:600}}.lg div span{{font-size:16px;line-height:1.42;color:{SOFT}}}
.lg .lg-gap{{position:absolute;left:122px;top:calc((var(--gap) * 3px + 26px) / 2 - 9px);font-size:13.5px;line-height:18px;color:#8E877D}}
.lg li.past strong{{font-weight:500;color:{SOFT}}}.lg li.past i{{background:rgba(255,255,255,.5);border-color:transparent}}
.lg li.now i{{width:15px;height:15px;margin-top:7px;background:#F1E9DD;border-color:#F1E9DD;box-shadow:0 0 0 5px rgba(241,233,221,.16)}}
.lg li.now time{{color:#F4EEE4}}
.lg li.now{{padding-top:calc(var(--gap) * 3px + 38px)}}.lg li.now .lg-gap{{top:calc((var(--gap) * 3px + 38px - 10px) / 2 - 9px)}}
.lg li.now + li{{padding-top:calc(var(--gap) * 3px + 38px)}}.lg li.now + li .lg-gap{{top:calc((var(--gap) * 3px + 38px + 12px) / 2 - 9px)}}
.lg li.now div{{margin:-10px 0 -12px;padding:12px 16px 14px;border-radius:{L.R["m"]}}}.lg li.now div span{{color:#E9E1D5}}
.rl{{display:flex;flex-direction:column;gap:18px}}
.rl-lane{{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);column-gap:24px;align-items:center}}
.rl-lane p{{display:flex;flex-direction:column;gap:2px;margin:0}}.rl-lane strong{{font-size:18px;line-height:1.3;font-weight:600}}.rl-lane p span{{font-size:15.5px;line-height:1.4;color:{SOFT}}}
.rl-track{{position:relative;height:44px}}
.rl-lane.ticks .rl-track{{display:flex;justify-content:space-between;align-items:flex-end}}
.rl-lane.ticks i{{flex:none;width:2px;height:10px;border-radius:1px;background:rgba(255,255,255,.2)}}
.rl-lane.ticks i.on{{height:34px;background:#F1E9DD}}.rl-lane.ticks i.on:nth-child(2n+1){{height:44px}}
.rl-lane.line .rl-track{{height:20px}}
.rl-lane.line b{{position:absolute;left:0;right:0;top:9px;height:2px;background:repeating-linear-gradient(90deg,#F1E9DD 0 2px,rgba(0,0,0,0) 2px calc(100% / 288))}}
.rl-lane.scale{{margin-top:-8px}}.rl-lane.scale .rl-track{{height:20px;font-size:14px;line-height:20px;color:{SOFT}}}
.rl-lane.scale span{{position:absolute;transform:translateX(-50%)}}.rl-lane.scale span:first-child{{transform:none}}.rl-lane.scale span:last-child{{transform:translateX(-100%)}}
/* the highlighted step of a diagram: a piece of clear glass with a warm light behind it, the same glass as the bar */
:is(.ln-tag.lit,.fl-step.lit,.mn-end,.sp-col.lit,.sh-part.lit,.tl li.lit,.sf-to,.ck li.lit,.mg-out,.lg li.now div){{border:1px solid rgba(255,255,255,.3);color:#FFFBF4;
background:radial-gradient(120% 180% at 0% 0%,rgba(255,231,196,.34),rgba(255,231,196,0) 62%),linear-gradient(180deg,rgba(255,255,255,.2),rgba(255,255,255,.07));
-webkit-backdrop-filter:blur(8px) saturate(1.4);backdrop-filter:blur(8px) saturate(1.4);
box-shadow:inset 0 1px 0 rgba(255,255,255,.6),inset 0 -1px 0 rgba(255,255,255,.12),inset 0 0 22px rgba(255,236,208,.08),0 12px 32px rgba(0,0,0,.38),0 0 56px rgba(255,222,178,.12)}}
.mg-out .fl-ic{{background:rgba(255,255,255,.14)}}
/* picture cards of the lab: on the landing and at the top of the lab page */
.lab-cards{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}}
.lab-card{{display:flex;flex-direction:column;color:inherit;text-decoration:none}}.lab-card:hover{{text-decoration:none}}
.lab-pic{{display:block;aspect-ratio:4 / 3;border-radius:14px;overflow:clip;background:#1B1B1C;margin-bottom:16px}}
.lab-pic img{{display:block;width:100%;height:100%;object-fit:cover;transition:scale .7s cubic-bezier(.2,.7,.2,1)}}.lab-card:hover .lab-pic img,.lab-card:focus-visible .lab-pic img{{scale:1.045}}
.lab-card strong{{font-family:'Mona Sans',sans-serif;font-stretch:125%;font-weight:400;font-size:clamp(20px,1.9cqw,26px);line-height:1.2;letter-spacing:-.006em}}
/* the same measures as the "New" badge on the tools (tools3d.py), so both have the same round ends; the one pixel of outline is taken off the room inside */
.ai-tag{{display:inline-flex;align-items:center;gap:3px;margin-left:8px;padding:3px 8px 3px 6px;border:1px solid rgba(255,255,255,.2);border-radius:99px;isolation:isolate;vertical-align:middle;position:relative;top:-1px;font-family:'Mona Sans',sans-serif;font-stretch:100%;font-size:13px;line-height:1.2;font-weight:600;letter-spacing:0;white-space:nowrap;color:#F1E9DD}}
.ai-tag .ic{{width:14px;height:14px;flex:none;fill:currentColor}}
/* a light in the colours people know from AI runs around the tag and leaves a soft glow: a ring cut out of a turning wheel of colour, and a blurred copy behind.
   The only bright colour on the site, and only here */
.ai-tag i{{position:absolute;overflow:hidden;border-radius:inherit;pointer-events:none}}
.ai-tag .ai-fill{{inset:0;z-index:-1;background:rgba(18,17,16,.8)}}
.ai-tag .ai-glow{{inset:-5px;z-index:-2;filter:blur(5px);opacity:.62}}
.ai-tag .ai-rim{{inset:-1px;padding:1.25px;-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box exclude,linear-gradient(#000 0 0)}}
.ai-tag :is(.ai-rim,.ai-glow)::before{{content:"";position:absolute;left:50%;top:50%;width:calc(100% + 40px);aspect-ratio:1;translate:-50% -50%;rotate:80deg;background:conic-gradient(transparent 0 34%,#7B8CFF 52%,#FF9A5C 72%,#F07BD8 84%,transparent 88%)}}
@keyframes ai-turn{{from{{rotate:0turn}}to{{rotate:1turn}}}}
@media (prefers-reduced-motion: no-preference){{.ai-tag :is(.ai-rim,.ai-glow)::before{{animation:ai-turn 3.6s linear var(--late,0s) infinite}}}}
@container (max-width: 640px){{.ai-tag .ai-glow{{inset:-4px;filter:blur(4px)}}.ai-tag{{padding:2px 6px 2px 4px;font-size:11px}}.ai-tag .ic{{width:12px;height:12px}}}}
.lab-line{{margin-top:6px;font-size:17px;line-height:1.4;color:#CFC7BB;max-width:28em}}
.lab-cards.six{{row-gap:clamp(36px,4cqw,56px)}}
.lab-cards.two{{grid-template-columns:repeat(2,minmax(0,1fr));margin-bottom:clamp(36px,4cqw,56px)}}.lab-cards.two .lab-pic{{aspect-ratio:16 / 10}}
@container (max-width: 860px){{.lab-cards,.lab-cards.two{{grid-template-columns:minmax(0,1fr);gap:36px}}.lab-cards .lab-pic,.lab-cards.two .lab-pic{{aspect-ratio:3 / 2}}}}
.cr-wide{{display:grid;grid-template-columns:62px minmax(0,1fr);column-gap:28px}}.cr-rows{{border-bottom:1px solid {L.RULE}}}
.cr-ruler{{position:relative;margin:8px 0}}
.cr-ruler i{{position:absolute;right:0;width:7px;height:1px;background:rgba(255,255,255,.28);transition:background .25s ease,width .35s cubic-bezier(.2,.7,.2,1)}}.cr-ruler i.y{{width:12px;background:rgba(255,255,255,.5)}}
.cr-ruler i.in{{background:#fff;width:11px}}.cr-ruler i.y.in{{width:18px}}
.cr-ruler b{{position:absolute;left:0;margin-top:-9px;font-size:13.5px;line-height:18px;font-weight:500;color:{SOFT};transition:opacity .25s ease,color .25s ease}}.cr-ruler b.q{{opacity:0}}
.cr-ruler.on b{{opacity:0}}.cr-ruler.on b.in{{opacity:1;color:#fff}}
.cr-ruler u{{position:absolute;right:-8px;width:2px;border-radius:1px;background:#fff;top:var(--a,0%);height:var(--w,0%);opacity:0;transition:top .45s cubic-bezier(.2,.7,.2,1),height .45s cubic-bezier(.2,.7,.2,1),opacity .25s ease}}.cr-ruler.on u{{opacity:1}}
.cr-row{{display:grid;grid-template-columns:clamp(250px,27cqw,360px) minmax(0,1fr) 178px 24px;align-items:stretch;min-height:62px;border-top:1px solid {L.RULE};color:inherit;text-decoration:none}}
.cr-name{{display:flex;flex-direction:column;justify-content:center;gap:3px;padding:10px 20px 10px 0}}
.cr-name strong{{font-stretch:125%;font-size:17px;line-height:1.2;font-weight:600}}.cr-name span{{font-size:14.5px;line-height:1.3;color:{SOFT}}}
.cr-track{{position:relative;background:linear-gradient(90deg,rgba(255,255,255,.1) 1px,rgba(255,255,255,0) 1px) 0 0 / var(--step) 100%}}
.cr-bar{{position:absolute;left:var(--a);width:var(--w);top:50%;height:12px;margin-top:-6px;border-radius:6px;background:#CFC7BB;transition:background .2s ease}}
.cr-bar.open{{border-radius:6px 0 0 6px;background:linear-gradient(90deg,#CFC7BB 30%,rgba(207,199,187,.12))}}
.cr-row time{{align-self:center;padding-left:20px;font-size:14.5px;line-height:19px;color:{SOFT};transition:color .25s ease}}.cr-row:is(:hover,:focus-visible) time{{color:#F4EEE4}}
.cr-row > .ic{{align-self:center;justify-self:end;color:{SOFT};transition:color .2s ease,transform .2s ease}}
.cr-row:hover .cr-bar,.cr-row:focus-visible .cr-bar{{background:#fff}}.cr-row:hover .cr-bar.open,.cr-row:focus-visible .cr-bar.open{{background:linear-gradient(90deg,#fff 30%,rgba(255,255,255,.14))}}
.cr-row:hover > .ic,.cr-row:focus-visible > .ic{{color:#fff;transform:translateX(3px)}}
/* the row under the pointer comes forward and the others step back; the years it covers do the same on the scale below (script) */
.cr-row{{transition:opacity .25s ease}}.cr-name{{transform-origin:0 50%;transition:scale .3s cubic-bezier(.2,.7,.2,1)}}
.cr-rows:has(.cr-row:is(:hover,:focus-visible)) .cr-row:not(:hover,:focus-visible){{opacity:.55}}.cr-row:hover{{text-decoration:none}}
.cr-row:is(:hover,:focus-visible) .cr-name{{scale:1.06}}.cr-row:is(:hover,:focus-visible) .cr-name span{{color:#F4EEE4}}.cr-row:is(:hover,:focus-visible) .cr-bar{{scale:1 1.3}}
@media (prefers-reduced-motion: reduce){{.cr-wide *{{transition:none !important}}}}
.cr-list{{display:none;margin:0;padding:0;list-style:none}}
.cr-list li{{position:relative;padding-left:84px}}.cr-list li::before{{content:"";position:absolute;left:46px;top:0;bottom:0;width:22px;background:linear-gradient(rgba(255,255,255,.34) 1px,transparent 1px) 100% 0 / 10px 9px repeat-y}}
.cr-list li::after{{content:"";position:absolute;left:46px;top:0;width:22px;height:1px;background:#fff}}.cr-yr{{position:absolute;left:0;top:-10px;font-style:normal;font-size:15px;line-height:20px;font-weight:500;color:{SOFT}}}
.cr-list a{{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:12px;align-items:center;padding:14px 0;border-top:1px solid {L.RULE};color:inherit;text-decoration:none}}
.cr-list li:last-child a{{border-bottom:1px solid {L.RULE}}}
.cr-list a > span{{display:flex;flex-direction:column;gap:2px}}.cr-list strong{{font-stretch:125%;font-size:18px;line-height:1.3;font-weight:600}}.cr-list a > span span{{font-size:15px;line-height:1.35;color:{SOFT}}}
.cr-list time{{margin-top:2px;font-size:14px;line-height:1.3;color:{SOFT};opacity:.8}}
.cr-list .ic{{color:{SOFT}}}
@container (max-width: 980px){{.cr-wide{{display:none}}.cr-list{{display:block}}}}
@container (max-width: 600px){{
.rl-lane{{grid-template-columns:minmax(0,1fr);row-gap:10px}}.rl-lane.scale p{{display:none}}.rl-lane.scale span:nth-child(2),.rl-lane.scale span:nth-last-child(2){{display:none}}
.lg li{{grid-template-columns:52px 24px minmax(0,1fr);column-gap:10px}}.lg li::before{{left:73.5px}}.lg .lg-gap{{left:96px}}.lg time,.lg strong{{font-size:17px}}
}}

/* a link to a place in the page glides there; with reduced motion it jumps as before */
{MOVE}{{html{{scroll-behavior:smooth}}}}
{MOVE}{{
html.js .see:not(.in) .ln-plot svg{{clip-path:inset(-10% 100% -10% 0)}}
html.js .see:not(.in) :is(.ln-tag.end,.ln-dot.lit){{opacity:0}}
html.js .see .ln-plot svg{{transition:clip-path 1.6s {EASE} .15s}}
html.js .see :is(.ln-tag.end,.ln-dot.lit){{transition:opacity .5s ease 1.5s}}
html.js .see:not(.in) :is(.fl > li,.sp-col li,.tl li,.sf li,.yr li .yr-text,.mg-in li,.mg-mid,.mg-out){{opacity:0;transform:translateY(14px)}}
html.js .see :is(.fl > li,.sp-col li,.tl li,.sf li,.yr li .yr-text,.mg-in li){{transition:opacity .55s ease calc(var(--d) * 90ms + 100ms),transform .7s {EASE} calc(var(--d) * 90ms + 100ms)}}
html.js .see:not(.in) .fl-step::before{{transform:scale(0)}}html.js .see .fl-step::before{{transition:transform .6s {EASE} calc(var(--d) * 90ms + 350ms)}}
html.js .see:not(.in) :is(.mn-src li,.mn-mid li,.mn-end){{opacity:0;transform:translateY(12px)}}html.js .see:not(.in) :is(.mn-mid::before,.mn-stem){{opacity:0}}
html.js .see:not(.in) .mn-fan{{clip-path:inset(0 0 100% 0)}}html.js .see.in .mn-fan{{clip-path:inset(-2px 0 -2px 0)}}
html.js .see .mn-src li{{transition:opacity .5s ease calc(var(--d) * 90ms + 100ms),transform .6s {EASE} calc(var(--d) * 90ms + 100ms)}}
html.js .see .mn-fan{{transition:clip-path .8s {EASE} .5s}}
html.js .see .mn-mid li{{transition:opacity .5s ease calc(var(--d) * 140ms + 1s),transform .6s {EASE} calc(var(--d) * 140ms + 1s)}}
html.js .see :is(.mn-mid::before,.mn-stem){{transition:opacity .5s ease 1.2s}}
html.js .see .mn-end{{transition:opacity .6s ease 1.6s,transform .7s {EASE} 1.6s}}
html.js .see .mg-mid{{transition:opacity .55s ease .5s,transform .7s {EASE} .5s}}html.js .see .mg-out{{transition:opacity .55s ease .85s,transform .7s {EASE} .85s}}
html.js .see:not(.in) :is(.br-track i,.sh-part,.yr-track i){{transform:scaleX(0)}}
img.ld-wait{{background:linear-gradient(100deg,rgba(255,255,255,.05) 30%,rgba(255,255,255,.13) 50%,rgba(255,255,255,.05) 70%) 0 0 / 300% 100% #1B1B1C;animation:ld-sweep 1.5s linear infinite}}
img.ld-hold{{opacity:0}}img.ld-in{{animation:ld-in .55s ease both}}
@keyframes ld-sweep{{from{{background-position:100% 0}}to{{background-position:-50% 0}}}}@keyframes ld-in{{from{{opacity:0}}}}
@media (prefers-reduced-motion: reduce){{img.ld-wait,img.ld-in{{animation:none}}}}
html.js .see:not(.in) .lg li{{opacity:0;transform:translateY(10px)}}html.js .see .lg li{{transition:opacity .5s ease calc(var(--d) * 160ms + 100ms),transform .6s {EASE} calc(var(--d) * 160ms + 100ms)}}
html.js .see:not(.in) .rl-lane.ticks i.on{{transform:scaleY(.2);opacity:.3}}html.js .see .rl-lane.ticks i.on{{transform-origin:50% 100%;transition:transform .5s {EASE} calc(var(--d) * 22ms + 150ms),opacity .4s ease calc(var(--d) * 22ms + 150ms)}}
/* the years start up once: a reading head runs down the ruler, the marks swell as it passes, and each job switches on when the head reaches its year (script) */
{MOVE}{{
html.js .home-years.see{{opacity:1;transform:none}}
html.js .cr:not(.up) :is(.cr-row,.cr-list a){{border-color:transparent;position:relative}}
html.js .cr:not(.up) :is(.cr-row,.cr-list a)::before{{content:"";position:absolute;left:0;right:0;top:-1px;height:1px;background:{L.RULE};transform:scaleX(0);transform-origin:0 50%}}
html.js .cr.go :is(.cr-row,.cr-list a)::before{{transition:transform .8s {EASE} calc(var(--d) * 60ms)}}html.js .cr.go :is(.cr-row,.cr-list a)::before{{transform:none}}
html.js .cr:not(.up) :is(.cr-name > *,.cr-row time,.cr-row > .ic,.cr-list a > span > *,.cr-list .ic,.cr-yr){{opacity:0;transition:opacity .4s ease,translate .6s {EASE}}}
html.js .cr:not(.up) :is(.cr-name > *,.cr-row time,.cr-list a > span > *){{translate:-10px 0}}
html.js .cr:not(.up) .on :is(.cr-name > *,.cr-row time,.cr-row > .ic,.cr-list a > span > *,.cr-list .ic){{opacity:1;translate:0 0}}html.js .cr:not(.up) .cr-list li.on a > span > time{{opacity:.8}}
html.js .cr:not(.up) .on .cr-yr{{opacity:1;transition:none}}
html.js .cr:not(.up) .on :is(.cr-name > :nth-child(2),.cr-list a > span > :nth-child(2)){{transition-delay:.08s}}html.js .cr:not(.up) .on time{{transition-delay:.16s}}html.js .cr:not(.up) .on .ic{{transition-delay:.24s}}
html.js .cr:not(.up) .cr-bar{{clip-path:inset(0 calc(100% - var(--g,0) * 100%) 0 0);transition:none}}html.js .cr:not(.up,.go) .cr-track{{opacity:0}}html.js .cr.go .cr-track{{transition:opacity .6s ease}}
html.js .cr:not(.up) .cr-ruler i{{opacity:0}}html.js .cr:not(.up) .cr-ruler i.lit{{opacity:1}}html.js .cr:not(.up) .cr-ruler i.near{{width:15px;background:#fff}}html.js .cr:not(.up) .cr-ruler i.y.near{{width:22px}}
html.js .cr:not(.up) .cr-ruler b{{opacity:0;transition:opacity .3s ease,color .4s ease}}html.js .cr:not(.up) .cr-ruler b.lit:not(.q){{opacity:1}}html.js .cr:not(.up) .cr-ruler b.near{{opacity:1;color:#fff}}
html.js .cr:not(.up) .cr-list li::after{{transform:scaleX(0);transform-origin:100% 50%;transition:transform .45s {EASE}}}html.js .cr:not(.up) .cr-list li.on::after{{transform:none}}
html.js .cr:not(.up) .cr-list li::before{{background:repeating-linear-gradient(#fff 0 1px,transparent 1px 9px);
-webkit-mask:linear-gradient(rgba(0,0,0,.34) calc(var(--y,-99px) - 110px),#000 var(--y,-99px),transparent var(--y,-99px)) 100% 0 / 10px 100% no-repeat,radial-gradient(22px 46px at 100% var(--y,-99px),#000 45%,transparent) no-repeat;
mask:linear-gradient(rgba(0,0,0,.34) calc(var(--y,-99px) - 110px),#000 var(--y,-99px),transparent var(--y,-99px)) 100% 0 / 10px 100% no-repeat,radial-gradient(22px 46px at 100% var(--y,-99px),#000 45%,transparent) no-repeat}}
}}
.cr{{position:relative}}.cr-now,.cr-line{{position:absolute;pointer-events:none;opacity:0;transition:opacity .35s ease}}
.cr-now{{left:0;top:-10px;font-size:15px;line-height:20px;font-weight:500;color:#fff}}.cr-now::after{{content:"";position:absolute;left:46px;top:10px;width:22px;height:1px;background:#fff}}
.cr-line{{top:0;bottom:0;left:0;width:1px;background:linear-gradient(rgba(255,255,255,0),rgba(255,255,255,.75) 12%,rgba(255,255,255,.75) 88%,rgba(255,255,255,0))}}
html.js .see:not(.in) .cl li svg{{clip-path:inset(0 100% 0 0)}}html.js .see.in .cl li svg{{clip-path:inset(0 0 0 0)}}
html.js .see .cl li svg{{transition:clip-path .3s linear calc(var(--d) * 300ms + 150ms)}}
html.js .see:not(.in) :is(.cl-top,.cl-between li,.ck li){{opacity:0}}
html.js .see :is(.cl-top,.cl-between li,.ck li){{transition:opacity .5s ease calc(var(--d,4) * 110ms + 500ms)}}html.js .see .cl-top{{transition-delay:calc(var(--d) * 300ms + 200ms)}}
html.js .see :is(.br-track i,.sh-part,.yr-track i){{transition:transform .9s {EASE} calc(var(--d) * 110ms + 150ms)}}
html.js .see:not(.in) :is(.br-val,.sf-to,.yr-track span){{opacity:0}}
html.js .see :is(.br-val,.sf-to,.yr-track span){{transition:opacity .5s ease calc(var(--d) * 110ms + 600ms)}}
html.js li.see:not(.in){{opacity:0;transform:translateY(18px)}}
html.js li.see{{transition:opacity .6s ease calc(var(--d) * 80ms),transform .8s {EASE} calc(var(--d) * 80ms)}}
}}

@container (max-width: 1180px){{
.proj .facts{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.prose > div{{margin-left:0}}
}}
@container (max-width: 900px){{
.lead-grid{{display:block}}.lead-col + .lead-col{{margin-top:44px}}
.changed li{{grid-template-columns:minmax(0,1fr);row-gap:6px}}
.side.tallshot.phone-s .ex-col,.side.tallshot .demo-col{{width:min(100%,calc(78vh * var(--r)),340px)}}
.fl{{display:block}}
.fl-step{{padding:0 0 26px 54px}}.fl-step:last-child{{padding-bottom:0}}
.fl-step::before{{left:17.5px;right:auto;top:36px;bottom:0;width:1px;height:auto}}.fl-step:has(+ .lit)::before{{right:auto;bottom:4px}}.fl-step.lit::before{{left:27.5px;right:auto;top:50px;bottom:-27px}}
.fl-step:has(+ .bad)::before{{border-top:0;border-left:1px dashed rgba(255,255,255,.4)}}
.fl-step strong{{padding-top:6px}}
.fl-step.lit{{margin:-4px -10px 0 -11px;padding:16px 16px 18px 64px}}.fl-step.lit:not(:last-child){{margin-bottom:26px}}.fl-step.lit .fl-ic{{left:10px;top:14px}}.fl-step.lit strong{{padding-top:2px}}
.mn-src{{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}}.mn-src li{{padding:10px 12px;font-size:15px}}
.mn-fan{{height:44px}}.mn-fan.w{{display:none}}.mn-fan.s{{display:block}}
.mn-mid{{display:block;max-width:340px;margin:0 auto}}.mn-mid::before{{left:50%;right:auto;top:0;bottom:0;width:1px;height:auto}}.mn-mid li{{margin:0 0 10px}}.mn-mid li:last-child{{margin:0}}
.mn-end{{padding:18px}}.mn-end strong{{font-size:22px}}
.sp{{grid-template-columns:minmax(0,1fr)}}.sp-go{{height:24px}}.sp-go .ic{{transform:rotate(90deg)}}
.mg{{grid-template-columns:minmax(0,1fr)}}.mg-go{{height:24px}}.mg-go .ic{{transform:rotate(90deg)}}
.lp-back{{display:none}}
.tl{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.sf li{{grid-template-columns:minmax(0,1fr) 24px minmax(0,1fr);row-gap:10px}}.sf-area{{grid-column:1 / -1}}
.yr li,.yr-scale{{grid-template-columns:minmax(0,1fr)}}.yr-scale > div{{grid-column:1}}.yr li{{row-gap:9px;padding:13px 0 14px}}.yr li:last-child{{padding-bottom:0}}
.yr-track{{height:14px}}.yr-track i,.yr li.inside .yr-track i{{top:3px;height:8px}}.yr-track span{{width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}
.yr-name{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-size:clamp(16.5px,5.4cqw,19px)}}.yr-short{{display:block;flex:none;font-family:'Mona Sans',sans-serif;font-stretch:100%;font-weight:400;font-size:14px;letter-spacing:0;color:{SOFT}}}.yr-role{{margin-top:2px;font-size:15.5px}}
.strip-row{{display:flex;max-width:none;margin:0 calc(0px - clamp(20px,6.7cqw,96px));padding:28px clamp(20px,6.7cqw,96px) 28px;margin-top:-28px;margin-bottom:-20px;overflow-x:auto;overflow-y:hidden;overscroll-behavior-x:contain;touch-action:pan-x pan-y;scroll-snap-type:x mandatory;scrollbar-width:none;gap:16px}}
.strip-row::-webkit-scrollbar{{display:none}}
.strip-row li{{flex:none;width:min(64cqw,280px);scroll-snap-align:center}}
.strip.wide .strip-row li{{width:86cqw}}
.strip figcaption{{text-align:left;font-size:19px}}
.demo .lead figcaption{{text-align:left}}
}}
@container (max-width: 600px){{
.tl{{grid-template-columns:minmax(0,1fr)}}
.br li{{grid-template-columns:minmax(0,1fr) 56px;row-gap:6px}}.br-name{{grid-column:1 / -1}}.br-note{{grid-column:1 / -1}}
.sh-cols{{flex-direction:column;gap:18px}}
.ln-plot,.ln-x,.ln-ticks{{margin-left:36px}}
.ln-tag{{display:none}}.ln-x i{{display:none}}.ln-x b{{display:block;font-size:13.5px}}.ln-x span:last-child{{text-align:right}}
.ck li{{grid-template-columns:minmax(0,1fr) 32px;padding-left:14px}}.ck span{{grid-column:1;grid-row:2;font-size:15px}}.ck .ic{{grid-row:1 / span 2;grid-column:2}}
.cl-top strong{{font-size:17px}}.cl-top span{{font-size:12.5px}}.cl li p{{font-size:13px}}.cl-between li{{font-size:12.5px;padding:3px 7px}}
.fig-in{{padding:20px 16px}}
.demo-plate{{border-radius:0;margin:0 calc(0px - clamp(20px,6.7cqw,96px))}}
}}
"""

JS = r"""
// pictures still on their way: a screen in a shell shows a slow sweep of light where it will be, and every picture fades in when it has arrived
(() => {
  document.querySelectorAll('img').forEach((img) => {
    if (img.complete || img.closest('.wst-face, .hero .stage, .door, .ss-mount, .bdg')) return;
    img.classList.add(img.closest('.shell:not(.plain), .rest-pic') ? 'ld-wait' : 'ld-hold');
    const done = () => { img.classList.remove('ld-wait', 'ld-hold'); img.classList.add('ld-in'); img.addEventListener('animationend', () => img.classList.remove('ld-in'), { once: true }); };
    img.addEventListener('load', done, { once: true }); img.addEventListener('error', () => img.classList.remove('ld-wait', 'ld-hold'), { once: true });
  });
})();

// the mark in the bar opens into the name: under a pointer, with the keyboard, or with a tap. On a touch screen the first tap opens it
// and the next one follows the link; on the landing one tap does both. When the site is opened on the landing it shows the name once.
(() => {
  const m = document.querySelector('.bar-dr'); if (!m) return;
  const home = !!m.closest('.bar-home'); let t = 0, was = false;
  const set = (on, ms) => { clearTimeout(t); m.classList.toggle('open', on); if (ms) t = setTimeout(() => m.classList.remove('open'), ms); };
  const fit = () => m.querySelectorAll('.dr-w').forEach((w) => w.style.setProperty('--w', w.firstElementChild.offsetWidth + 1 + 'px'));
  fit(); if (document.fonts) document.fonts.ready.then(fit);
  m.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') set(true); });
  m.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') set(false); });
  m.addEventListener('focus', () => { if (m.matches(':focus-visible')) set(true); });
  m.addEventListener('blur', () => set(false));
  m.addEventListener('pointerdown', (e) => { was = e.pointerType === 'mouse' || m.classList.contains('open'); });
  m.addEventListener('click', (e) => { if (e.detail === 0 || e.pointerType === 'mouse') return; if (!home && !was) e.preventDefault(); if (home || !was) set(true, 3200); });
  document.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' && !m.contains(e.target)) set(false); });
  if (home && !document.documentElement.classList.contains('came')) t = setTimeout(() => { if (!m.matches(':hover')) set(true, 2800); }, 1300);
})();

// the way back: the landing remembers where it was left, and "All work" returns there instead of to the top of the list
(() => {
  const home = document.querySelector('.bar-home'), back = document.querySelector('.bar-back');
  try {
    if (home) {
      const y = sessionStorage.getItem('home-y');
      if (sessionStorage.getItem('back') && y !== null) { const to = () => scrollTo({ top: +y, behavior: 'instant' }); to(); addEventListener('load', to, { once: true }); }
      sessionStorage.removeItem('back');
      addEventListener('pagehide', () => sessionStorage.setItem('home-y', String(scrollY)));
    }
    if (back) back.addEventListener('click', (e) => { if (sessionStorage.getItem('home-y') === null) return; sessionStorage.setItem('back', '1'); e.preventDefault(); location.href = 'index.html'; });
  } catch (e) {}
})();

// the blur under the bar comes in over the first stretch of the page
(() => {
  const vs = document.querySelectorAll('.bar-veil'); let q = 0;
  const set = () => { q = 0; const v = Math.min(1, Math.max(0, (scrollY - 8) / 90)).toFixed(3); vs.forEach((e) => { if (e.style.getPropertyValue('--v') !== v) e.style.setProperty('--v', v); }); };
  addEventListener('scroll', () => { if (!q) q = requestAnimationFrame(set); }, { passive: true }); set();
})();

// the ruler of years: the years a job covers light up on it while its row is under the pointer or in focus, and its first and last year show
document.querySelectorAll('.cr-wide').forEach((w) => {
  const r = w.querySelector('.cr-ruler'), rows = w.querySelector('.cr-rows'), first = +w.dataset.first, ticks = [...r.querySelectorAll('i')], years = [...r.querySelectorAll('b')], band = r.querySelector('u');
  const on = (j) => { r.classList.toggle('on', !!j); if (!j) { ticks.forEach((t) => t.classList.remove('in')); return; }
    const a = +j.dataset.a, b = +j.dataset.b; band.style.setProperty('--a', j.style.getPropertyValue('--a')); band.style.setProperty('--w', j.style.getPropertyValue('--w'));
    ticks.forEach((t, i) => t.classList.toggle('in', first + i / 2 >= a - .01 && first + i / 2 <= b + .01));
    const ends = [Math.floor(a), Math.max(Math.floor(b), Math.floor(a) + 1)]; years.forEach((y, i) => y.classList.toggle('in', ends.includes(first + i))); };
  rows.addEventListener('pointerover', (e) => { if (e.pointerType !== 'touch') on(e.target.closest('.cr-row')); }); rows.addEventListener('pointerleave', () => on(null));
  rows.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible')) on(e.target.closest('.cr-row')); }); rows.addEventListener('focusout', () => on(null));
});

// the years start up once, when a good part of them is on the screen: the head runs from the first year to now and switches on what it passes
document.querySelectorAll('.cr').forEach((c) => {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { c.classList.add('up'); return; }
  const wide = c.querySelector('.cr-wide'), list = c.querySelector('.cr-list'), first = +wide.dataset.first, now = document.createElement('div'); now.setAttribute('aria-hidden', 'true');
  let raf = 0; const up = () => { cancelAnimationFrame(raf); watch.disconnect(); c.classList.add('up'); now.style.opacity = 0; setTimeout(() => now.remove(), 400); };
  const run = (ms, ease, draw) => { let t0; const f = (t) => { t0 ??= t; const p = Math.min(1, (t - t0) / ms); draw(ease(p)); if (p < 1) raf = requestAnimationFrame(f); else { now.style.opacity = 0; setTimeout(up, 900); } }; raf = requestAnimationFrame(f); };
  const start = () => { c.classList.add('go');
    if (list.offsetHeight) { // on a narrow window: down the list, with the year counting beside the head
      const li = [...list.children], y = li.map((l) => l.offsetTop - list.offsetTop), H = list.offsetHeight, yr = li.map((l) => +l.querySelector('.cr-yr').textContent), last = new Date().getFullYear();
      now.className = 'cr-now'; list.after(now); now.style.opacity = 1; yr.push(last); y.push(H);
      run(2300, (p) => p < .5 ? 2 * p * p * .6 + p * .4 : 1 - (2 * (1 - p) ** 2 * .6 + (1 - p) * .4), (p) => { const h = p * H; let k = 0;
        li.forEach((l, i) => { l.style.setProperty('--y', (h - y[i]).toFixed(1) + 'px'); if (h >= y[i]) { l.classList.add('on'); k = i; } });
        now.style.transform = `translateY(${h.toFixed(1)}px)`; const near = Math.min(h - y[k], p < 1 ? 99 : 0);
        now.textContent = near < 20 || h > H - 12 ? '' : Math.floor(yr[k] + (yr[k + 1] - yr[k]) * (h - y[k]) / (y[k + 1] - y[k])); });
      return; }
    const rows = [...c.querySelectorAll('.cr-row')], bars = rows.map((r) => r.querySelector('.cr-bar')), ticks = [...c.querySelectorAll('.cr-ruler i')], years = [...c.querySelectorAll('.cr-ruler b')];
    const box = c.querySelector('.cr-rows').getBoundingClientRect(), tr = rows[0].querySelector('.cr-track').getBoundingClientRect(), N = years.length - 1;
    now.className = 'cr-line'; c.querySelector('.cr-rows').style.position = 'relative'; c.querySelector('.cr-rows').append(now); now.style.opacity = 1;
    run(2600, (p) => p * .55 + (1 - (1 - p) ** 2) * .45, (p) => { const t = first + p * N; now.style.transform = `translateX(${(tr.left - box.left + p * tr.width).toFixed(1)}px)`;
      rows.forEach((r, i) => { const a = +r.dataset.a, b = +r.dataset.b; if (t >= a) r.classList.add('on'); bars[i].style.setProperty('--g', Math.max(0, Math.min(1, (t - a) / (b - a))).toFixed(4)); });
      ticks.forEach((k, i) => { const d = t - first - i / 2; k.classList.toggle('lit', d >= 0); k.classList.toggle('near', d >= 0 && d < 1.2 && p < 1); });
      years.forEach((k, i) => { const d = t - first - i; k.classList.toggle('lit', d >= 0); k.classList.toggle('near', d >= 0 && d < 1 && p < 1); }); }); };
  const watch = new IntersectionObserver(([x]) => { if (x.isIntersecting) { watch.disconnect(); start(); } }, { rootMargin: '0px 0px -12% 0px', threshold: .3 });
  watch.observe(c); c.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible') && !c.classList.contains('up')) up(); });
});

// the dial on the wrist computer: dragged, rolled with the wheel, pressed or moved with the arrow keys, it turns the pages
(() => {
  const dial = document.querySelector('.wst-dial'), ins = [...document.querySelectorAll('.wst input[name="wst-page"]')];
  if (!dial || !ins.length) return;
  const STEP = 30; let turn = 0, from = null, moved = 0, acc = 0, roll = 0;
  const at = () => Math.max(0, ins.findIndex((i) => i.checked));
  // the ridges sit evenly around a drum: each is placed by the sine of its angle and lit by how far it faces the light
  const face = dial.querySelector('i'), H = Math.PI / 2, D = Math.PI / 16, calm = matchMedia('(prefers-reduced-motion: reduce)').matches; let seen = 0, raf = 0;
  const RIDGE = [[0, 226, 226, 231], [.34, 168, 169, 176], [.5, 84, 85, 91], [.56, 13, 14, 16], [.98, 26, 27, 30]];
  const draw = () => { const t = seen / (dial.offsetWidth / 2 || 1), out = [];
    for (let k = Math.ceil((-H - t) / D) - 1; k * D + t < H; k++) for (const [o, r, g, b] of RIDGE) { const a = (k + o) * D + t; if (a < -H || a > H) continue;
      const s = .05 + .95 * Math.pow(Math.max(0, Math.cos(a + .22)), 1.15) * Math.pow(Math.max(0, Math.cos(a)), .35);
      out.push(`rgb(${Math.round(r * s)},${Math.round(g * s)},${Math.round(b * s)}) ${(50 + 50 * Math.sin(a)).toFixed(2)}%`); }
    face.style.background = `linear-gradient(90deg,${out.join(',')})`; };
  const run = () => { const d = turn - seen; seen = from !== null || calm || Math.abs(d) < .3 ? turn : seen + d * .22; draw(); raf = seen === turn ? 0 : requestAnimationFrame(run); };
  const show = () => { if (!raf) raf = requestAnimationFrame(run); };
  const go = (d) => { const n = ins.length, k = ((at() + d) % n + n) % n; ins[k].checked = true; ins[k].dispatchEvent(new Event('change', { bubbles: true })); };
  const step = (d) => { turn += d * STEP; show(); go(d); };
  dial.addEventListener('pointerdown', (e) => { from = e.clientX + e.clientY; moved = 0; acc = 0; dial.classList.add('on'); dial.setPointerCapture(e.pointerId); });
  dial.addEventListener('pointermove', (e) => { if (from === null) return; const p = e.clientX + e.clientY, d = p - from; from = p; moved += Math.abs(d); turn += d; acc += d; show();
    while (Math.abs(acc) >= STEP) { const s = Math.sign(acc); acc -= s * STEP; go(s); } });
  const up = () => { if (from === null) return; from = null; dial.classList.remove('on'); turn = Math.round(turn / STEP) * STEP; show(); };
  dial.addEventListener('pointerup', up); dial.addEventListener('pointercancel', up);
  dial.addEventListener('click', (e) => { if (moved > 6) { moved = 0; return; } step(1); });
  dial.addEventListener('wheel', (e) => { e.preventDefault(); roll += e.deltaY + e.deltaX; while (Math.abs(roll) >= 50) { const s = Math.sign(roll); roll -= s * 50; step(s); } }, { passive: false });
  dial.addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key]; if (d) { e.preventDefault(); step(d); } });
})();

document.documentElement.classList.add('js');
// the address in the closing block: copies it, and shows a tick for a moment
document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', async () => {
  const t = b.dataset.copy; let ok = false;
  try { await navigator.clipboard.writeText(t); ok = true; } catch (_) {
    const a = document.createElement('textarea'); a.value = t; a.style.cssText = 'position:fixed;top:0;opacity:0'; document.body.append(a); a.select();
    try { ok = document.execCommand('copy'); } catch (_) {} a.remove(); b.focus();
  }
  if (!ok) return;
  const was = 'Copy the address'; b.classList.add('done'); b.dataset.tip = 'Copied'; b.setAttribute('aria-label', 'Copied');
  setTimeout(() => { b.classList.remove('done'); b.dataset.tip = was; b.setAttribute('aria-label', was); }, 1800);
}));
const io = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); } }), { rootMargin: '0px 0px -12% 0px', threshold: .12 });
document.querySelectorAll('.see').forEach((el) => io.observe(el));
// a card with its parts. On a phone the words are a row to swipe: the one in the middle lights its part. A press on the card itself finds the part too.
document.querySelectorAll('.an').forEach((an) => {
  const row = an.querySelector('.an-parts'), card = an.querySelector('.an-card'), parts = [...row.querySelectorAll('.an-p input')], states = [...an.querySelectorAll('.an-pick input')];
  const swipes = () => row.scrollWidth > row.clientWidth + 8;
  let hold = 0, was = null, q = 0;
  const light = (r) => {
    r.checked = true;
    if (!swipes()) return;
    const need = r.dataset.opens && states.find((s) => s.value === r.dataset.opens), now = states.find((s) => s.checked);
    if (need && now !== need) { was = now; need.checked = true; } else if (!need && was) { was.checked = true; was = null; }
  };
  const go = (r) => {
    light(r);
    if (!swipes()) return;
    const p = r.parentElement; hold = Date.now() + 700;
    row.scrollTo({ left: p.offsetLeft - row.offsetLeft - (row.clientWidth - p.offsetWidth) / 2, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  };
  const middle = () => {
    q = 0;
    if (!swipes() || Date.now() < hold) return;
    const b = row.getBoundingClientRect(), m = b.left + b.width / 2, off = (r) => { const p = r.parentElement.getBoundingClientRect(); return Math.abs(p.left + p.width / 2 - m); };
    const near = parts.reduce((a, r) => off(r) < off(a) ? r : a);
    if (!near.checked) light(near);
  };
  row.addEventListener('scroll', () => { q = q || requestAnimationFrame(middle); }, { passive: true });
  middle(); addEventListener('resize', middle);
  // choosing a state by hand while the tax is open goes back to the first part
  states.forEach((s) => s.addEventListener('change', () => { const on = parts.find((r) => r.checked); if (swipes() && on && on.dataset.opens) { was = null; go(parts[0]); } }));
  parts.forEach((r) => {
    let lit; r.parentElement.addEventListener('pointerdown', () => { lit = r.checked; });
    r.addEventListener('change', () => go(r));
    r.addEventListener('click', (ev) => { if (lit && ev.detail && !swipes()) r.checked = false; lit = false; });      // a second press lets go of the part
  });
  card.addEventListener('click', (ev) => {
    const b = card.getBoundingClientRect(), v = (n) => parseFloat(getComputedStyle(an).getPropertyValue(n)) || 0, y = (ev.clientY - b.top) / b.width * 358 + v('--up');
    const far = (i) => Math.max(v('--a' + i) - y, y - v('--b' + i), 0);
    go(parts[parts.reduce((a, _, i) => far(i) < far(a) ? i : a, 0)]);
  });
});
// on a narrow window the part links sit at the foot of the window: they wait until the hero's words have passed above them
const top = document.getElementById('top'), hero = document.querySelector('#top > header');
if (top && hero && document.querySelector('.bar-project')) {
  let q = 0;
  const past = () => { q = 0; top.classList.toggle('past', hero.getBoundingClientRect().bottom < window.innerHeight - 96); };
  window.addEventListener('scroll', () => { if (!q) q = requestAnimationFrame(past); }, { passive: true });
  window.addEventListener('resize', past); past();
}
// a screen opens at full size: a round button on each shell, and a sheet over the page that can be moved around in
const dlg = document.querySelector('dialog.zoom');
// the sheet: the screen opens fitted to the window, whole; from there it can be made larger (buttons, a pinch, a double tap or
// click, ctrl and the wheel) up to its own pixels (or twice the fitted size, if that is more), and moved around in
let zw = 0, zfit = 0, zmax = 0;
function setZoom(w, fx, fy) {
  const pan = dlg.querySelector('.zoom-pan'), big = pan.querySelector('img');
  w = Math.max(zfit, Math.min(zmax, w));
  const r = big.getBoundingClientRect(), pr = pan.getBoundingClientRect();
  if (fx === undefined) { fx = pr.left + pr.width / 2; fy = pr.top + pr.height / 2; }
  const u = r.width ? (fx - r.left) / r.width : .5, v = r.height ? (fy - r.top) / r.height : .5;     // the point of the picture under the finger stays there
  zw = w; big.style.setProperty('--zw', Math.round(w) + 'px');
  const n = big.getBoundingClientRect();
  pan.scrollLeft += n.left + u * n.width - fx; pan.scrollTop += n.top + v * n.height - fy;
  big.classList.toggle('at-max', zw >= zmax - 1 && zmax > zfit + 1);
  dlg.querySelector('[data-z="out"]').disabled = zw <= zfit + 1; dlg.querySelector('[data-z="in"]').disabled = zw >= zmax - 1;
}
function openZoom(img) {
  const pan = dlg.querySelector('.zoom-pan'), big = pan.querySelector('img');
  big.src = img.currentSrc || img.src; big.alt = img.alt;
  dlg.showModal();
  const nw = img.naturalWidth || 1, nh = img.naturalHeight || 1, W = pan.clientWidth - 32, H = pan.clientHeight - 100;
  zfit = Math.min(W, H * nw / nh, nw * 2); zmax = Math.max(nw, zfit * 2);
  pan.scrollTo(0, 0); setZoom(zfit);
}
if (dlg) {
  const pan = dlg.querySelector('.zoom-pan'), big = pan.querySelector('img');
  dlg.querySelectorAll('[data-z]').forEach((b) => b.addEventListener('click', () => setZoom(zw * (b.dataset.z === 'in' ? 1.6 : 1 / 1.6))));
  big.addEventListener('dblclick', (ev) => setZoom(zw > zfit * 1.05 ? zfit : Math.min(zmax, zfit * 2.5), ev.clientX, ev.clientY));
  pan.addEventListener('wheel', (ev) => { if (!ev.ctrlKey) return; ev.preventDefault(); setZoom(zw * Math.exp(-ev.deltaY / 200), ev.clientX, ev.clientY); }, { passive: false });
  let d0 = 0, w0 = 0;     // two fingers size the picture, not the page
  const gap = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
  pan.addEventListener('touchstart', (ev) => { if (ev.touches.length === 2) { d0 = gap(ev.touches); w0 = zw; } }, { passive: true });
  pan.addEventListener('touchmove', (ev) => {
    if (ev.touches.length !== 2 || !d0) return; ev.preventDefault();
    setZoom(w0 * gap(ev.touches) / d0, (ev.touches[0].clientX + ev.touches[1].clientX) / 2, (ev.touches[0].clientY + ev.touches[1].clientY) / 2);
  }, { passive: false });
  pan.addEventListener('touchend', () => { d0 = 0; }, { passive: true });
  window.addEventListener('resize', () => { if (dlg.open) dlg.close(); });
}
if (dlg && dlg.showModal) document.querySelectorAll('.shell .shot > img').forEach((img) => {
  if (img.closest('.bdg, .wst')) return;
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'zoom-b'; b.setAttribute('aria-label', 'See this screen larger');
  b.innerHTML = '<svg viewBox="0 0 20 20" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8V4h4M16 8V4h-4M4 12v4h4M16 12v4h-4"/></svg>';
  b.addEventListener('click', () => openZoom(img));
  img.parentElement.appendChild(b);
});
if (dlg) dlg.addEventListener('click', (ev) => { if (ev.target === dlg || ev.target.classList.contains('zoom-pan')) dlg.close(); });
// the looping demos load when the first of them comes near the window
const ss = [...document.querySelectorAll('[data-ss]')];
if (ss.length && window.SS) {
  let mod;
  const so = new IntersectionObserver((es) => es.forEach((x) => {
    if (!x.isIntersecting) return;
    so.unobserve(x.target);
    if (!mod) {
      const link = document.createElement('link'); link.rel = 'stylesheet'; link.href = window.SS.css;
      const styled = new Promise((done) => { link.onload = link.onerror = done; });
      document.head.appendChild(link);
      mod = Promise.all([import(new URL(window.SS.js, document.baseURI).href), styled]).then((r) => r[0]);
    }
    mod.then((m) => m.mount(x.target)).catch((err) => console.error('The demos did not load', err));
  }), { rootMargin: '500px 0px' });
  ss.forEach((el) => so.observe(el));
}
"""
