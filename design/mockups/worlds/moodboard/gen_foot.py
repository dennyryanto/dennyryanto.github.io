#!/usr/bin/env python3
"""Writes the board of four footers for the new site, each one live, in a full window and on a phone. The owner asked for options before
   anything is built, so none of this is in the site yet. References from the ui-catalogue: foot_refs.json (names and links only).
   usage: gen_foot.py OUT.html [THUMBS]     THUMBS: a folder with <id>.jpg stills for the private board; they are other people's work and
   never go in this repo."""
import base64, json, os, sys
import gen_landing as L
from gen_landing import H, HEAD, INK, LINKEDIN, MAIL, MUTED, RESUME, e, quiet
L.IC.update({"up": "M10 16V4M5 9l5-5 5 5", "check": "M4.5 10.5l3.6 3.6L15.5 6.2",
             "copy": "M8.5 7h6A1.5 1.5 0 0 1 16 8.5v6a1.5 1.5 0 0 1-1.500 1.500h-6A1.5 1.5 0 0 1 7 14.500v-6A1.5 1.5 0 0 1 8.500 7ZM4 12.500v-7A1.5 1.5 0 0 1 5.500 4h7"})
icon = L.icon
SAY = "Open to a Head or AVP of Product Design role in Jakarta."
WHY = "A role where design owns outcomes, across fintech, platform or consumer products."
PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
COPY = f'''<button type="button" class="rb ft-copy" data-copy="{MAIL}" aria-label="Copy the address" data-tip="Copy the address">{icon("copy")}{icon("check")}</button>'''
END = f'''<div class="ft-end"><span>Jakarta, Indonesia</span>{quiet("Back to top", "#top", "up")}</div>'''


FOOT = [("Work", [("LinkAja", "linkaja.html"), ("Komunal", "komunal.html"), ("Dash and Lumio", "dash-lumio.html"), ("Decision desk and Chrona", "ai.html")]),
        ("Lab", [("Restaurant OS", "restaurant-os.html"), ("Space station", "space-station.html"), ("All builds", "lab.html")]),
        ("About", [("Timeline", "about.html#timeline"), ("Earlier work", "about.html#earlier-work"), ("Capabilities", "about.html#capabilities"), ("Clients", "about.html#clients")])]


def name_glass(cls=""):
    """The foot of every page: what he is open to and how to reach him, every page of the site, and his name from edge to edge in
       the same glass as the headline of the door. The light crosses the name once, when it comes into view, and then rests."""
    PAD = "box-sizing: border-box; max-width: 1440px; margin: 0 auto; padding-left: clamp(24px, 6.7%, 96px); padding-right: clamp(24px, 6.7%, 96px)"
    cols = "\n".join(f'<li><p>{h}</p><ul>' + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in ls) + "</ul></li>" for h, ls in FOOT)
    return f'''<footer class="fo fa g-night">
<div class="ft" style="{PAD}">
<div class="ft-top">
<div class="ft-say">
<p style="margin: 0; {H["big"]}; text-wrap: balance">Open to a Head or AVP of Product Design role in Jakarta.</p>
<p style="margin: 20px 0 0; max-width: 32em; font-size: clamp(17px, 1.35cqw, 20px); line-height: 1.45; color: {MUTED}">A role where design owns outcomes, across fintech, platform or consumer products.</p>
<div class="reach">
<span class="ft-mail"><a class="wb" href="mailto:{MAIL}" aria-label="Email {MAIL}">{icon("mail")}<span>{MAIL}</span></a><button type="button" class="rb ft-copy" data-copy="{MAIL}" aria-label="Copy the address" data-tip="Copy the address">{icon("copy")}{icon("check")}</button></span>
<span class="ft-more">{quiet("LinkedIn", LINKEDIN, "out")}{quiet("Resume", RESUME, "save")}</span>
</div>
</div>
<nav aria-label="All pages"><ul class="ft-cols">
{cols}
</ul></nav>
</div>
<div class="ft-name see"><p data-glass class="ft-glass"><span>Denny</span> <span>Ryanto</span></p></div>
<div class="ft-end"><span>Jakarta, Indonesia</span>{quiet("Back to top", "#top", "up")}</div>
</div>
</footer>'''


def cols(flat=False):
    return "".join(f'<li><p>{h}</p><ul>' + "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in ls) + "</ul></li>" for h, ls in FOOT)


def address():
    who, at = MAIL.split("@")
    return f'''<footer class="fo fb g-night"><div class="ft" style="{PAD}">
<p class="fb-say">{SAY}</p>
<div class="fb-line see"><a href="mailto:{MAIL}" aria-label="Email {MAIL}"><span>{who}</span><wbr><span>@{at}</span></a></div>
<div class="fb-row"><span class="ft-mail">{L.word("Write an email", "mailto:" + MAIL)}{COPY}</span><span class="ft-more">{quiet("LinkedIn", LINKEDIN, "out")}{quiet("Resume", RESUME, "save")}</span></div>
{END}
</div></footer>'''


def plate():
    way = lambda ic, n, note, u: f'<a class="fc-way" href="{u}"><span class="fc-n">{n}</span><span class="fc-note">{note}</span>{icon(ic)}</a>'
    return f'''<footer class="fo fc g-night"><div class="ft" style="{PAD}">
<div class="fc-plate see">
<div class="fc-say"><p style="margin: 0; {H["big"]}; text-wrap: balance">{SAY}</p><p class="fc-why">{WHY}</p></div>
<nav aria-label="All pages" class="fc-nav"><ul class="ft-cols">{cols()}</ul></nav>
<div class="fc-ways">{way("mail", "Email", MAIL, "mailto:" + MAIL)}{way("out", "LinkedIn", "denny-ryanto", LINKEDIN)}{way("save", "Resume", "PDF", RESUME)}</div>
</div>
{END}
</div></footer>'''


def doorway():
    return f'''<footer class="fo fd g-night"><div class="fd-in see">
<span class="fd-floor"></span><span class="fd-door"></span>
<div class="ft" style="{PAD}">
<div class="fd-say"><p style="margin: 0; {H["big"]}; text-wrap: balance">{SAY}</p><p class="fc-why">{WHY}</p>
<div class="reach"><span class="ft-mail">{L.word(MAIL, "mailto:" + MAIL)}{COPY}</span><span class="ft-more">{quiet("LinkedIn", LINKEDIN, "out")}{quiet("Resume", RESUME, "save")}</span></div></div>
{END}
</div></div></footer>'''


CSS = f"""
.fo{{box-sizing:border-box}}
.fa{{position:relative;overflow:clip;border-top:1px solid rgba(255,255,255,.1);padding-top:clamp(56px,6cqw,96px);padding-bottom:clamp(20px,2cqw,32px)}}
/* warm light low behind the name, as it falls through the doorway at the top of the site: it is what the glass has to show */
.fa::before{{content:"";position:absolute;left:-10%;right:-10%;bottom:-34cqw;height:62cqw;pointer-events:none;background:radial-gradient(50% 50% at 68% 50%,rgba(255,214,160,.26),rgba(214,150,92,.10) 45%,rgba(214,150,92,0) 72%)}}
.ft{{position:relative}}
.ft-top{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,6fr);gap:56px clamp(40px,6cqw,96px)}}
.reach{{max-width:none;display:flex;flex-wrap:wrap;gap:10px;margin-top:clamp(28px,2.6cqw,40px)}}.ft-mail,.ft-more{{display:flex;gap:10px}}
.ft-copy{{padding:0;cursor:pointer;font:inherit}}.ft-copy .ic-check,.ft-copy.done .ic-copy{{display:none}}.ft-copy.done .ic-check{{display:block}}
.ft-cols{{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:32px 24px;margin:0;padding:0;list-style:none}}.ft-cols ul{{margin:0;padding:0;list-style:none}}
.ft-cols p{{margin:0 0 8px;padding:6px 0;font-size:16px;line-height:24px;color:{MUTED}}}
.ft-cols a{{display:block;padding:6px 0;font-size:17px;line-height:24px;color:{INK};text-decoration:none;transition:opacity .2s ease}}.ft-cols a:hover{{text-decoration:underline;text-underline-offset:4px}}
.ft-name{{container-type:inline-size;margin-top:clamp(56px,7cqw,112px)}}
.ft-glass{{margin:0 -.065em;font:700 13.36cqi/1.16 'Mona Sans',sans-serif;font-stretch:125%;letter-spacing:-.01em;white-space:nowrap;color:#CFC8BD;padding:.02em .065em .1em}}
@supports ((-webkit-background-clip:text) or (background-clip:text)){{
.ft-glass{{--e:clamp(.7px,.12cqi,1.6px);--ds:drop-shadow(0 calc(var(--e)*-.6) 0 rgba(255,255,255,.3)) drop-shadow(0 var(--e) 0 #5F5A54) drop-shadow(0 var(--e) 0 #47433F) drop-shadow(0 var(--e) 0 #312E2B) drop-shadow(0 clamp(6px,1cqi,14px) clamp(6px,1cqi,13px) rgba(0,0,0,.55));
background-color:#4A4744;background-repeat:no-repeat;
background-image:linear-gradient(104deg,rgba(255,236,204,0) 14%,rgba(255,236,204,.34) 41%,rgba(255,251,242,.95) 50%,rgba(255,236,204,.34) 59%,rgba(255,236,204,0) 86%),linear-gradient(180deg,rgba(255,255,255,.34),rgba(255,255,255,.04) 46%,rgba(255,226,184,.30) 88%),radial-gradient(60% 130% at 70% 100%,rgba(255,222,176,.62),rgba(255,222,176,0) 75%);
background-size:44cqi 100%,auto,auto;background-position:52cqi 0,0 0,0 0;
-webkit-background-clip:text;background-clip:text;color:transparent;filter:var(--ds)}}
}}
@media (prefers-reduced-motion: no-preference){{
html.js .ft-name:not(.in) .ft-glass{{opacity:0}}
html.js .ft-name.in .ft-glass{{animation:ft-in 1.1s cubic-bezier(.2,.7,.2,1) backwards,ft-light 2.6s cubic-bezier(.3,.1,.2,1) .2s backwards}}
}}
@keyframes ft-in{{from{{opacity:0;translate:0 .22em;filter:blur(18px) var(--ds)}}to{{opacity:1;translate:0 0;filter:blur(0) var(--ds)}}}}
@keyframes ft-light{{from{{background-position:-46cqi 0,0 0,0 0}}}}
.ft-end{{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:clamp(20px,2cqw,32px);font-size:16px;line-height:24px;color:{MUTED}}}
@container (max-width: 1000px){{.ft-top{{grid-template-columns:minmax(0,1fr)}}}}
@container (max-width: 560px){{
.ft-cols{{grid-template-columns:1fr 1fr}}.ft-cols > li:last-child{{grid-column:1 / -1}}.ft-cols > li:last-child ul{{display:grid;grid-template-columns:1fr 1fr;column-gap:24px}}.ft-cols a{{padding:10px 0}}
.ft-glass{{font-size:25cqi;line-height:1.02}}.ft-glass span{{display:block}}
.ft-mail,.ft-more{{width:100%}}.ft-mail .wb,.ft-more .qb{{flex:1;justify-content:center}}
}}

.fb,.fc,.fd{{position:relative;overflow:clip;border-top:1px solid rgba(255,255,255,.1)}}
.fb{{padding-top:clamp(56px,6cqw,96px);padding-bottom:clamp(20px,2cqw,32px)}}
.fb-say{{margin:0;max-width:26em;font-size:clamp(20px,1.8cqw,26px);line-height:1.35;color:{INK}}}
.fb-line{{container-type:inline-size;margin:clamp(40px,5cqw,80px) 0 clamp(28px,3cqw,44px)}}
.fb-line a{{display:block;{HEAD};font-weight:500;font-size:7.86cqi;line-height:1.2;letter-spacing:-.02em;white-space:nowrap;color:{INK};text-decoration:none;background:linear-gradient(currentColor,currentColor) 0 100% / 100% 1px no-repeat;padding-bottom:.16em}}
.fb-row{{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:clamp(48px,6cqw,88px)}}
@media (prefers-reduced-motion: no-preference){{html.js .fb-line a span{{transition:opacity .8s ease,filter .8s ease}}html.js .fb-line a{{transition:background-size 1.2s cubic-bezier(.2,.7,.2,1) .2s}}html.js .fb-line:not(.in) a{{background-size:0 1px}}html.js .fb-line:not(.in) a span{{opacity:0;filter:blur(14px)}}}}
.fc{{border-top:0;padding:24px 0 clamp(20px,2cqw,32px)}}
.fc::before{{content:"";position:absolute;inset:auto -10% -30cqw;height:60cqw;background:radial-gradient(50% 50% at 60% 50%,rgba(255,214,160,.17),rgba(214,150,92,0) 72%);pointer-events:none}}
.fc-plate{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,6fr);border:1px solid rgba(255,255,255,.16);border-radius:{L.R["l"]};overflow:clip;background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03) 45%,rgba(255,226,184,.07));box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}}
.fc-say,.fc-nav{{padding:clamp(24px,3cqw,44px)}}.fc-nav{{border-left:1px solid rgba(255,255,255,.12)}}
.fc-why{{margin:18px 0 0;max-width:32em;font-size:clamp(17px,1.35cqw,20px);line-height:1.45;color:#B5ADA1}}
.fc-ways{{grid-column:1 / -1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.12)}}
.fc-way{{position:relative;display:grid;gap:4px;padding:24px 60px 26px clamp(24px,3cqw,44px);color:{INK};text-decoration:none;transition:background .2s ease}}.fc-way + .fc-way{{border-left:1px solid rgba(255,255,255,.12)}}
.fc-way:hover{{background:rgba(255,255,255,.07);color:{INK};text-decoration:none}}.fc-way .ic{{position:absolute;right:24px;top:26px}}.fc-n{{font-size:19px;line-height:26px;font-weight:600}}.fc-note{{font-size:16px;line-height:22px;color:#B5ADA1}}
@media (prefers-reduced-motion: no-preference){{html.js .fc-plate{{transition:opacity .8s ease,transform .9s cubic-bezier(.2,.7,.2,1)}}html.js .fc-plate:not(.in){{opacity:0;transform:translateY(36px)}}}}
.fd-in{{--dw:clamp(150px,17cqw,300px);--dr:clamp(72px,12cqw,230px);--dh:clamp(360px,37cqw,600px);position:relative;padding-top:clamp(72px,8cqw,130px);padding-bottom:clamp(20px,2cqw,32px);background:linear-gradient(#151413,#1C1A18 var(--dh),#0F0E0D var(--dh),#0B0B0B)}}
.fd-door{{position:absolute;top:clamp(40px,4.4cqw,72px);right:var(--dr);width:var(--dw);height:calc(var(--dh) - clamp(40px,4.4cqw,72px));background:linear-gradient(90deg,#E9B878,#FFE3B4 16%,#FFF3DC 60%,#FFE9C6);box-shadow:0 0 60px rgba(255,214,160,.5),0 0 220px rgba(255,190,120,.34)}}
.fd-floor{{position:absolute;top:var(--dh);right:0;width:100%;bottom:0;background:linear-gradient(rgba(255,226,180,.85),rgba(255,206,150,.12) 60%,rgba(255,206,150,0));clip-path:polygon(calc(100% - var(--dr) - var(--dw)) 0,calc(100% - var(--dr)) 0,calc(100% - var(--dr) - var(--dw)*1.1) 100%,calc(100% - var(--dr) - var(--dw)*3.4) 100%);filter:blur(2px)}}
.fd-say{{max-width:min(56cqw,760px)}}.fd .ft-end{{margin-top:clamp(120px,14cqw,230px)}}.fd .ft-end span{{color:#C9C0B3}}
@media (prefers-reduced-motion: no-preference){{html.js .fd-door,html.js .fd-floor{{transition:clip-path 1.5s cubic-bezier(.3,.1,.1,1) .1s,opacity 1.2s ease}}html.js .fd-in:not(.in) .fd-door{{clip-path:inset(0 0 0 100%);opacity:.3}}html.js .fd-in:not(.in) .fd-floor{{opacity:0}}html.js .fd-door{{clip-path:inset(-300px)}}}}
@container (max-width: 1000px){{.fc-plate{{grid-template-columns:minmax(0,1fr)}}.fc-nav{{border-left:0;border-top:1px solid rgba(255,255,255,.12)}}}}
@container (max-width: 640px){{
.fb-line a{{font-size:15.4cqi;line-height:1.1}}.fb-line a span{{display:block}}.fb-line wbr{{display:none}}
.fc-ways{{grid-template-columns:minmax(0,1fr)}}.fc-way + .fc-way{{border-left:0;border-top:1px solid rgba(255,255,255,.12)}}.fc-way{{padding-top:16px;padding-bottom:16px}}.fc-way .ic{{top:18px}}
.fd-in{{--dh:300px;--dr:24px;--dw:104px;padding-top:332px;background:linear-gradient(#151413,#1C1A18 300px,#0F0E0D 300px,#0B0B0B)}}.fd-floor{{bottom:auto;height:230px;opacity:.55}}.fd-say{{max-width:none;position:relative}}.fd .ft-end{{margin-top:56px}}
}}
@container (max-width: 560px){{.fb-row .ft-mail .wb{{flex:1;justify-content:center}}}}
"""
OPTS = [("A", "Your name in glass", "The site opens on a glass headline and would close on a glass name. The light crosses it once and stops. It is the most memorable, and still lists every page. It is also the tallest.", name_glass, "My pick",
         ["01M4WX66XMHSH70GG1S8ZZBZCW", "01M4WSY732FCN26V671TRA4CCV", "01M4X0AM5Y6PS676XRT795MQNY"]),
        ("B", "One large address", "Only one thing to do: write to you. The shortest and calmest. It leaves out the page links, because the bar already has them.", address, "",
         ["01M4WM9FYGGVK0YYB51RYQRTNE", "01M4XA86GF44PP6QFT9M7SKWBG"]),
        ("C", "A glass panel", "Everything on one plate with thin lines: the role, all pages, then three large cells to reach you. The most useful and the most familiar. It looks like the cards already on the site.", plate, "",
         ["01M4Y7928646J520E8Y6HH6V5R", "01M4X6ZD8JC1KAPMBEA2D4A235", "01M4ZC74DBEKKW8ZG559XSXXHJ"]),
        ("D", "The lit doorway", "The doorway from your landing page comes back at the end, drawn flat. It opens once as you arrive. It ties the ending to the start, but it repeats a picture people have already seen.", doorway, "",
         ["01M4Z9F2QGAHBM0C8KRKZH82KS", "01M4ARXTEQ46P7SDNTCD38AX6T"])]


def board(thumbs):
    refs = {r["id"]: r for r in json.load(open(os.path.join(L.HERE, "foot_refs.json")))}
    pic = lambda i: "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(thumbs, i + ".jpg"), "rb").read()).decode() if thumbs else ""
    out = []
    for k, n, why, fn, tag, rs in OPTS:
        r = "".join(f'<li><a href="{e(refs[i]["source"])}">' + (f'<img src="{pic(i)}" alt="">' if thumbs else "") + f'<span>{e(refs[i]["title"])}<br><small>{e(refs[i]["creator"])}</small></span></a></li>' for i in rs)
        f = fn()
        out.append(f'''<section id="{k.lower()}"><div class="bd"><h2>{k}. {n}{f"<i>{tag}</i>" if tag else ""}</h2><p>{why}</p></div>
<div class="big">{f}</div>
<div class="bd two"><div class="ph">{f}</div><div><h3>What it takes from the ui-catalogue</h3><ul class="rf">{r}</ul></div></div></section>''')
    return "\n".join(out)


BOARD = f"""
body{{margin:0;background:{L.PAGE};color:{INK};{L.SANS}}}#top{{overflow:clip}}
.bd{{box-sizing:border-box;max-width:1440px;margin:0 auto;padding:0 clamp(20px,6.7%,96px)}}
.hd{{padding-top:56px;padding-bottom:8px}}h1{{margin:0;{H["big"]};font-size:clamp(30px,4vw,52px)}}.hd p,section .bd > p{{margin:14px 0 0;max-width:44em;font-size:18px;line-height:1.5;color:#C9C1B5}}
.jump{{display:flex;flex-wrap:wrap;gap:10px;margin:26px 0 0}}
section{{padding-top:88px;scroll-margin-top:0}}h2{{margin:0;{HEAD};font-weight:500;font-size:clamp(24px,2.6vw,34px);line-height:1.2}}h2 i{{display:inline-block;margin-left:14px;padding:3px 12px 4px;border-radius:12px;background:#F1E9DD;color:#141312;font:600 16px/22px 'Mona Sans',sans-serif;vertical-align:4px}}
.big{{container-type:inline-size;margin-top:28px;border-bottom:1px solid rgba(255,255,255,.1)}}.two{{display:grid;grid-template-columns:390px minmax(0,1fr);gap:56px;align-items:start;padding-top:40px}}
.ph{{container-type:inline-size;width:390px;border-radius:32px;overflow:clip;background:{L.PAGE};box-shadow:0 0 0 1px rgba(255,255,255,.2)}}.ph .fo{{border-top:0}}
h3{{margin:0 0 16px;font-size:18px;line-height:26px;font-weight:600}}.rf{{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px;margin:0;padding:0;list-style:none}}.rf a{{display:block;color:{INK};text-decoration:none;font-size:16px;line-height:22px}}.rf a:hover span{{text-decoration:underline}}
.rf img{{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:12px;margin-bottom:10px;background:#1b1b1b}}.rf small{{font-size:15px;color:{MUTED}}}
@media (max-width:900px){{.ph{{display:none}}.two{{display:block}}}}
"""
JS = """
const io = new IntersectionObserver((es) => es.forEach((x) => x.target.classList.toggle('in', x.isIntersecting)), { threshold: .2 });
document.querySelectorAll('.see').forEach((n) => io.observe(n));
document.querySelectorAll('[data-copy]').forEach((b) => b.addEventListener('click', async () => { try { await navigator.clipboard.writeText(b.dataset.copy); } catch (_) { return; } b.classList.add('done'); setTimeout(() => b.classList.remove('done'), 1800); }));
// on the board the links of the footers do not leave the page
document.querySelectorAll('.fo a').forEach((a) => a.addEventListener('click', (ev) => ev.preventDefault()));
"""
if __name__ == "__main__":
    FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&display=swap">'
    jump = "".join(f'<a class="qb" href="#{k.lower()}"><span>{k}. {n}</span></a>' for k, n, *_ in OPTS)
    html = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Footer options</title>
<meta name="claude:search" content="A design board with four footer options for a dark portfolio site, each one live at full width and on a phone: a name in large glass letters, one large email address, a glass panel of links, and a lit doorway. Credits the references each one draws on. Used to compare footers and choose one.">
{FONT}{L.STYLE.replace("</style>", CSS + BOARD + "</style>")}</head><body>
<div id="top" class="g-night"><header class="bd hd"><h1>Four ways to end the site</h1><p>Each one is live, at full width and on a phone. The entrances replay when you scroll away and back, so you can compare them. On the site they would run once.</p><nav class="jump" aria-label="Options">{jump}</nav></header>
{board(sys.argv[2] if len(sys.argv) > 2 else "")}
<div style="height:80px"></div></div>
<script>document.documentElement.classList.add('js');{JS}</script></body></html>'''
    open(sys.argv[1], "w").write(html)
