"""Options for the step diagram (kit.d_flow), drawn with one figure's real content, each at a phone's width and wide.
python3 options/flow.py OUT_DIR [REFS_JSON UI_CATALOGUE_DIR]  ->  OUT_DIR/index.html (+ ref-*.jpg when the references are given;
the reference pictures are other people's work and stay out of this repo)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for p in ("..", "../../mockups/worlds/moodboard"): sys.path.insert(0, os.path.join(HERE, p))
import kit as K
from html import escape as e

OUT = sys.argv[1]
STEPS = [("db", "Four sources", "Legacy ERP orders, CRM accounts, warehouse sheets and POS exports.", "0.2 s", .2),
         ("layers", "Clean and validate", "Duplicates are removed and stock units are reconciled before anything is decided.", "0.6 s", .6),
         ("chart", "Demand signals", "Cover is compared against lead time and the sales trend for each unit.", "1.1 s", 1.1),
         ("split", "Confidence check", "A call at 0.80 or above goes to the operator. A lower one goes to a planner.", "0.1 s", .1),
         ("check", "One call to approve", "The operator reads one recommendation and approves it or sends it to review.", "0.4 s", .4)]
SOURCES = ["Legacy ERP orders", "CRM accounts", "Warehouse sheets", "POS exports"]
I = K.icon


def now():
    return K.d_flow([(a, b, c, i == 4) for i, (a, b, c, _, _) in enumerate(STEPS)])


def rail():
    li = "".join(f'<li class="{"lit" if i == 4 else ""}"><span class="o-ic">{I(ic)}</span><strong>{e(n)}</strong><span>{e(t)}</span></li>' for i, (ic, n, t, _, _) in enumerate(STEPS))
    return f'<ol class="oa" style="--n: 5">{li}</ol>'


def wired():
    out = []
    for i, (ic, n, t, _, _) in enumerate(STEPS):
        side = '<span class="ob-side"><i></i><em>Below 0.80, to a planner</em></span>' if i == 3 else ""
        out.append(f'<li class="{"lit" if i == 4 else ""}"><div class="ob-card"><p>{I(ic)}<strong>{e(n)}</strong></p><span>{e(t)}</span></div>{side}</li>')
    return f'<ol class="ob" style="--n: 5">{"".join(out)}</ol>'


def trace():
    tot = sum(s[4] for s in STEPS); at = 0; rows = []
    for i, (ic, n, t, lab, d) in enumerate(STEPS):
        rows.append(f'<li class="{"lit" if i == 4 else ""}" style="--a: {at / tot * 100:.2f}%; --w: {d / tot * 100:.2f}%"><span class="oc-name">{I(ic)}<strong>{e(n)}</strong></span>'
                    f'<span class="oc-track"><i></i></span><span class="oc-t">{lab}</span><span class="oc-what">{e(t)}</span></li>')
        at += d
    return f'<div class="oc"><ol>{"".join(rows)}</ol><p class="oc-foot"><span>0 s</span><span>The whole run: 2.4 s</span></p></div>'


def narrow():
    chips = "".join(f"<li>{I('db')}{e(s)}</li>" for s in SOURCES)
    def fan(xs): return "".join(f'<path d="M{x} 0 C{x} 26 50 14 50 40" />' for x in xs)
    mid = "".join(f'<li>{I(ic)}<span><strong>{e(n)}</strong>{e(t)}</span></li>' for ic, n, t, _, _ in STEPS[1:4])
    ic, n, t = STEPS[4][:3]
    return (f'<div class="od"><ul class="od-src">{chips}</ul>'
            f'<svg class="od-fan w4" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">{fan((12.5, 37.5, 62.5, 87.5))}</svg>'
            f'<svg class="od-fan w2" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">{fan((25, 75))}</svg>'
            f'<ol class="od-mid">{mid}</ol><div class="od-stem" aria-hidden="true"></div>'
            f'<div class="od-end"><span class="o-ic">{I(ic)}</span><p><strong>{e(n)}</strong>{e(t)}</p></div></div>')


OPTS = [("Now", "What the site has", "Five boxes of equal weight with an arrow between them. Clear, but tall on a phone, and the boxes say more than the order does.", now, []),
        ("A", "Rail", "One line with a mark for each step and no boxes. The order carries it, the last step is the only plate. Shortest on a phone, and it works for every step diagram on the site.", rail, [8, 0, 11]),
        ("B", "Wired cards", "Compact cards joined by a wire with ports, as in the product's own canvas. It can show a branch, here the low-confidence call that goes to a planner. Works for every step diagram.", wired, [7, 3, 4]),
        ("C", "Run trace", "Each step as a bar on one line of time, with the times the demo shows. It says how long the run takes and where the time goes. Only for diagrams that have times.", trace, [10, 11]),
        ("D", "Many to one", "The four sources run together into one line and end in one large plate. It draws the point of the product. Only for this figure.", narrow, [9, 5, 6])]

SOFT = "#CFC7BB"
MINE = f"""
body{{margin:0;background:#0D0D0E;color:#F4EEE4;font-family:'Mona Sans',sans-serif}}
main{{max-width:1340px;margin:0 auto;padding:72px clamp(20px,4vw,64px) 120px}}
h1{{margin:0;font-stretch:125%;font-weight:400;font-size:clamp(34px,4.4vw,60px);line-height:1.05;letter-spacing:-.01em}}
.lede{{max-width:820px;margin:20px 0 0;font-size:20px;line-height:1.45;color:{SOFT}}}
section{{margin-top:88px;padding-top:28px;border-top:1px solid rgba(255,255,255,.16)}}
h2{{margin:0;display:flex;gap:14px;align-items:baseline;font-stretch:125%;font-weight:500;font-size:30px;line-height:1.15}}
h2 b{{flex:none;display:inline-grid;place-items:center;min-width:44px;height:44px;padding:0 14px;box-sizing:border-box;border-radius:22px;border:1px solid rgba(255,255,255,.3);font-size:18px;font-weight:600}}
.why{{max-width:820px;margin:14px 0 0;font-size:18px;line-height:1.45;color:{SOFT}}}
.pair{{display:grid;grid-template-columns:minmax(0,1fr);gap:28px;margin-top:32px}}.pair > div:last-child{{max-width:390px}}
.pair > div > p{{margin:0 0 10px;font-size:14px;color:{SOFT}}}
.view{{container-type:inline-size;box-sizing:border-box;border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:22px 20px;background:radial-gradient(rgba(255,255,255,.07) 1px,transparent 1.4px) 0 0 / 22px 22px,#131211}}
.view.wide{{padding:36px 40px}}
.view > h3{{margin:0 0 22px;font-size:17px;font-weight:600;color:#E8E0D4}}
.refs{{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0 0;padding:0;list-style:none}}
.refs li{{width:190px;font-size:13px;line-height:1.35;color:{SOFT}}}.refs img{{display:block;width:190px;height:120px;object-fit:cover;border-radius:8px;margin-bottom:6px;background:#222}}
.refs a{{color:#F4EEE4}}

.o-ic{{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;box-sizing:border-box;border:1px solid rgba(255,255,255,.24);background:#1C1B19;color:#F4EEE4}}
.o-ic svg,.ob-card p svg,.oc-name svg,.od svg:not(.od-fan){{width:20px;height:20px;flex:none;display:block}}
/* A rail */
.oa{{list-style:none;margin:0;padding:0}}
.oa li{{position:relative;padding:0 0 26px 54px}}
.oa li::before{{content:"";position:absolute;left:17.5px;top:36px;bottom:0;width:1px;background:rgba(255,255,255,.24)}}
.oa li:last-child::before{{display:none}}
.oa .o-ic{{position:absolute;left:0;top:0}}
.oa strong{{display:block;padding-top:6px;font-stretch:125%;font-weight:500;font-size:19px;line-height:1.25}}
.oa li > span:last-child{{display:block;margin-top:4px;font-size:16px;line-height:1.4;color:{SOFT}}}
.oa li.lit{{padding:16px 18px 18px 70px;margin:-4px -4px 0 -16px;border-radius:12px;background:#F1E9DD;color:#161511}}
.oa li.lit .o-ic{{left:16px;top:14px;background:#161511;border-color:#161511;color:#F1E9DD}}.oa li.lit > span:last-child{{color:#3A3631}}.oa li.lit strong{{padding-top:2px}}
@container (min-width:760px){{
.oa{{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:0 20px}}
.oa li{{padding:54px 0 0}}.oa li::before{{left:36px;right:-20px;top:17.5px;bottom:auto;width:auto;height:1px}}
.oa li.lit{{margin:-14px 0 0 -16px;padding:68px 16px 18px}}.oa li.lit .o-ic{{left:16px;top:14px}}
.oa li:nth-last-child(2)::before{{right:-4px}}
}}
/* B wired cards */
.ob{{list-style:none;margin:0;padding:0;display:grid;gap:26px}}
.ob li{{position:relative}}
.ob-card{{position:relative;border:1px solid rgba(255,255,255,.16);border-radius:12px;background:linear-gradient(rgba(255,255,255,.07),rgba(255,255,255,.025));box-shadow:inset 0 1px 0 rgba(255,255,255,.1)}}
.ob-card p{{display:flex;align-items:center;gap:10px;margin:0;padding:11px 14px;border-bottom:1px solid rgba(255,255,255,.1);font-size:16px}}
.ob-card strong{{font-stretch:125%;font-weight:500;font-size:16.5px}}
.ob-card > span{{display:block;padding:10px 14px 13px;font-size:15px;line-height:1.4;color:{SOFT}}}
.ob li + li .ob-card::before{{content:"";position:absolute;left:31px;top:-27px;height:26px;width:1px;background:rgba(255,255,255,.4)}}
.ob li + li .ob-card::after,.ob li:not(:last-child) .ob-card p::after{{content:"";position:absolute;left:27.5px;width:8px;height:8px;box-sizing:border-box;border-radius:50%;background:#131211;border:1.5px solid #F4EEE4}}
.ob li + li .ob-card::after{{top:-5px}}.ob li:not(:last-child) .ob-card p::after{{bottom:-5px}}
.ob li.lit .ob-card{{background:#F1E9DD;color:#161511;border-color:#F1E9DD}}.ob li.lit .ob-card p{{border-color:rgba(0,0,0,.14)}}.ob li.lit .ob-card > span{{color:#3A3631}}
.ob-side{{position:absolute;left:92px;bottom:-25px;height:22px;display:flex;align-items:center;gap:8px;font-size:13.5px;color:{SOFT}}}
.ob-side i{{width:34px;height:11px;border-left:1px dashed rgba(255,255,255,.5);border-bottom:1px dashed rgba(255,255,255,.5);border-radius:0 0 0 8px;align-self:flex-start}}
.ob-side em{{font-style:normal;padding:0 0 0 2px}}
@container (min-width:760px){{
.ob{{grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:26px;align-items:start}}
.ob li + li .ob-card::before{{left:-27px;top:22px;width:26px;height:1px}}
.ob li + li .ob-card::after{{left:-5px;top:18px}}.ob li:not(:last-child) .ob-card p::after{{left:auto;right:-5px;bottom:auto;top:18px}}
.ob-side{{left:22px;bottom:auto;top:calc(100% + 0px);height:auto;flex-direction:column;align-items:flex-start;gap:4px}}
.ob-side i{{width:1px;height:20px;border-bottom:0;border-radius:0}}
.ob-side em{{padding:5px 10px;border:1px dashed rgba(255,255,255,.4);border-radius:8px;margin-left:-12px}}
}}
/* C run trace */
.oc ol{{list-style:none;margin:0;padding:0}}
.oc li{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 12px;align-items:center;padding:13px 0;border-top:1px solid rgba(255,255,255,.1)}}
.oc-name{{display:flex;align-items:center;gap:10px}}.oc-name strong{{font-stretch:125%;font-weight:500;font-size:17px}}
.oc-t{{font-size:15px;color:{SOFT};text-align:right}}
.oc-track{{grid-column:1 / -1;position:relative;height:10px;border-radius:5px;background:rgba(255,255,255,.07)}}
.oc-track i{{position:absolute;left:var(--a);width:max(var(--w),6px);top:0;bottom:0;border-radius:5px;background:#8E877C}}
.oc li.lit .oc-track i{{background:#F1E9DD}}.oc li.lit strong{{font-weight:600}}
.oc-what{{grid-column:1 / -1;font-size:15px;line-height:1.4;color:{SOFT}}}
.oc-foot{{display:flex;justify-content:space-between;margin:0;padding-top:10px;border-top:1px solid rgba(255,255,255,.24);font-size:14px;color:{SOFT}}}
@container (min-width:760px){{
.oc li{{grid-template-columns:230px minmax(0,1fr) 56px;gap:4px 20px}}
.oc-track{{grid-column:2;grid-row:1}}.oc-t{{grid-column:3;grid-row:1}}.oc-what{{grid-column:2 / -1}}
.oc-foot{{padding-left:250px;padding-right:76px}}
}}
/* D many to one */
.od-src{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}}
.od-src li{{display:flex;align-items:center;gap:8px;padding:10px 12px;border:1px solid rgba(255,255,255,.16);border-radius:22px;font-size:15px;line-height:1.2;background:rgba(255,255,255,.04)}}
.od-fan{{display:block;width:100%;height:44px;overflow:visible}}.od-fan path{{fill:none;stroke:rgba(255,255,255,.4);stroke-width:1;vector-effect:non-scaling-stroke}}
.od-fan.w4{{display:none}}
.od-mid{{list-style:none;margin:0 auto;padding:0;max-width:330px;position:relative}}
.od-mid::before{{content:"";position:absolute;left:50%;top:0;bottom:0;width:1px;background:rgba(255,255,255,.4)}}
.od-mid li{{position:relative;display:flex;gap:10px;align-items:flex-start;margin:0 0 10px;padding:10px 12px;border-radius:12px;background:#1C1B19;border:1px solid rgba(255,255,255,.12);font-size:15px;line-height:1.4;color:{SOFT}}}
.od-mid li:last-child{{margin:0}}.od-mid svg{{margin-top:2px;color:#F4EEE4}}
.od-mid strong{{display:block;font-stretch:125%;font-weight:500;font-size:16.5px;color:#F4EEE4}}
.od-stem{{width:1px;height:22px;margin:0 auto;background:rgba(255,255,255,.4)}}
.od-end{{display:flex;gap:14px;align-items:flex-start;padding:18px;border-radius:16px;background:#F1E9DD;color:#161511}}
.od-end .o-ic{{background:#161511;border-color:#161511;color:#F1E9DD}}
.od-end p{{margin:0;font-size:16px;line-height:1.4;color:#3A3631}}.od-end strong{{display:block;margin-bottom:4px;font-stretch:125%;font-weight:600;font-size:22px;line-height:1.15;color:#161511}}
@container (min-width:760px){{
.od-src{{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}}.od-fan.w4{{display:block}}.od-fan.w2{{display:none}}.od-fan{{height:56px}}
.od-mid{{max-width:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}}.od-mid::before{{left:0;right:0;top:50%;bottom:auto;width:auto;height:1px}}
.od-mid li{{margin:0}}
.od-end{{max-width:560px;margin:0 auto;padding:22px 24px}}.od-end strong{{font-size:26px}}
}}
"""

refs = json.load(open(sys.argv[2])) if len(sys.argv) > 3 else []
if refs:
    from PIL import Image
    for i, r in enumerate(refs):
        im = Image.open(os.path.join(sys.argv[3], r["file"])).convert("RGB"); im.thumbnail((420, 420)); im.save(os.path.join(OUT, f"ref-{i}.jpg"), quality=82)


def ref_list(ix):
    if not refs or not ix: return ""
    li = "".join(f'<li><img src="ref-{i}.jpg" alt="">{e(refs[i]["title"])}, by ' + (f'<a href="{e(refs[i]["url"])}">{e(refs[i]["creator"])}</a>' if refs[i]["url"] else e(refs[i]["creator"])) + "</li>" for i in ix)
    return f'<ul class="refs">{li}</ul>'


secs = "".join(f'''<section><h2><b>{k}</b>{e(name)}</h2><p class="why">{e(why)}</p>
<div class="pair"><div><p>Wide</p><div class="view wide"><h3>From data to a decision</h3>{fn()}</div></div>
<div><p>On a phone, 390 wide</p><div class="view"><h3>From data to a decision</h3>{fn()}</div></div></div>{ref_list(ix)}</section>''' for k, name, why, fn, ix in OPTS)
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Step diagram, four options</title>
<meta name="claude:search" content="Four design options for the step diagram of a portfolio site, each drawn with the same content at a phone's width and wide, next to the current diagram and the references they draw on. Dark page in Mona Sans. Compare the options and pick one.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&amp;display=swap">
<style>{K.CSS}</style><style>{MINE}</style></head>
<body><main><h1>Step diagram, four options</h1>
<p class="lede">The same figure from the Decision desk page, drawn five ways. A and B can replace every step diagram on the site. C and D fit only where the content allows it. Nothing here moves yet; the chosen one gets its build-in.</p>
{secs}</main></body></html>'''
open(os.path.join(OUT, "index.html"), "w").write(page)
print(len(page) // 1024, "KB")
