"""Writes denny-ryanto-resume.pdf at the root of the repo.

    python3 design/resume/build.py

Text is below. Facts must match the site. Static cuts of Mona Sans are made on the fly, because Chromium draws a variable
font into a PDF as shapes that some hiring systems read badly. Dates and labels are grid cells, not floats or
absolutely placed, so each is read right before its own text. Check with: pdftotext -raw denny-ryanto-resume.pdf -
"""
import base64, html, io, os, subprocess, tempfile
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
FONT = os.path.join(ROOT, "design/mockups/revamp-2/fonts/mona-sans.woff2")
OUT = os.path.join(ROOT, "denny-ryanto-resume.pdf")
e = html.escape

LEAD = "Product design leader and builder"
OPEN = "Open to a Head or AVP of Product Design role in Jakarta"
PROFILE = ["I have led product design for fifteen years across fintech, enterprise and consumer products. I founded a product company and ran it for eight years, then led design at an e-wallet used by 70M+ people and at a regulated fintech.",
           "I also like to build. With AI I now take my own ideas from Figma to a working GitHub repo, so I can test one before I ask a team to build it."]
RESULTS = [("Up to 80% lower", "customer-service cost at LinkAja, with self-service"),
           ("43% to 55%", "deposit completion at Komunal, with a new funding flow"),
           ("30+ chains", "run on Dash, with about 200,000 diners a month")]
JOBS = [
 ("Independent", "Product and AI Design Consultant", "Nov 2025 to now", "", [
   ("Enterprise AI", "designed a workflow for a client that cleans siloed data and puts one clear recommendation in front of the operator, who approves it or sends it to review."),
   ("Building with AI", "take products from an idea to working software with multi-agent Claude Code, from brand and prototype to release."),
   ("Advisory", "advise businesses on AI in UX strategy and design systems, and coach designers on using AI in their daily work."),
   ("Chrona", "co-founded a social calendar that finds when friends are free, and built its design system and working prototype.")]),
 ("Komunal", "Senior Manager, Product Design and PM Oversight", "Jun 2024 to Nov 2025", "A regulated Indonesian fintech, with a marketplace app for bank deposits (DepositoBPR).", [
   ("Team", "managed a product manager and a product owner, and put Product, Engineering and Marketing on one two-week sprint with shared PRD and backlog templates."),
   ("Funding flow", "led UX audits and a redesign that checks transfer limits before the customer pays. Deposit completion rose from about 43% to 55%."),
   ("Design system", "created the company’s first shared system of foundations, components and tokens, used by three departments."),
   ("Web delivery", "introduced Framer in place of Sanity, so design ships web pages directly. Releases went from weeks to days."),
   ("Compliance", "kept personal data, data governance and customer agreements in line with ISO\u00a027001 and the rules of OJK, Indonesia’s financial regulator.")]),
 ("LinkAja", "Product Design Lead", "Sep 2021 to Jun 2023", "An Indonesian e-wallet and payments app used by 70M+ people.", [
   ("Team", "led 6 product designers, and updated the workflow and SOPs to speed up delivery."),
   ("Customer support", "turned identity checks (KYC), phone number changes and moving to a new phone into self-service, which cut customer-service cost by up to 80%."),
   ("Chatbot", "revamped the AI chatbot. It solves about 72% of support cases on its own."),
   ("Home screen", "co-led the redesign for 70M+ users. It is still in the app today."),
   ("Features", "shipped MyPaylater (buy now, pay later) and better loyalty programs."),
   ("Recognition", "won the Customer Champion Award, for keeping new features from distracting people from what the app is for.")]),
 ("Dash and Lumio", "Commissioner (board)", "Jan 2021 to now", "", [
   ("Board", "set long-term strategy, oversee governance, financial health and risk, and represent both companies to investors.")]),
 ("", "Founder and Director, Dash Inovasi Abadi", "Nov 2016 to Oct 2024", "", [
   ("Company", "founded and led a B2B product company for restaurant and retail brands, with cloud ordering, POS terminals and a loyalty platform."),
   ("Product", "set the vision for the Dash ordering platform: apps for the table, the kitchen, the captain and the back office, live across 30+ restaurant chains.")]),
 ("", "VP of Design, Lumio Inovasi Technology", "Nov 2016 to Oct 2024", "", [
   ("Platform", "designed a cloud platform that gives the owners of digital signage their business metrics and sells their screen time, on 150+ locations.")]),
 ("Appsindo", "Lead UI/UX Designer", "Jul 2011 to Sep 2016", "A software house that designs and builds apps for its clients.", [
   ("Projects", "led UI/UX from first concept to delivery, including apps for Genki Sushi, Foodhall, Summarecon Malls and MATA2.")]),
]
SKILLS = [("Leadership", "Product strategy and discovery, product management oversight, delivery operating models (Agile, Scrum, PRD standards), stakeholder management, corporate governance, business development, mentoring"),
          ("Design", "Design systems, UX strategy and audits, information architecture, user research, prototyping, accessibility, UI and UX design"),
          ("AI", "Agentic orchestration, workflow automation, AI-native SDLC, AI feature strategy, AI-assisted prototyping, prompt engineering, Model Context Protocol (MCP)"),
          ("Tools", "Figma, Adobe Creative Suite, Sketch, Framer, Claude Code, GitHub")]
EDU = [("2026", "Anthropic certificates", "The AI-Native SDLC Playbook, Claude Code 101, and AI Fluency: Framework and Foundations"),
       ("2004 to 2008", "Bachelor of Arts, Graphic Design", "Pelita Harapan University")]


PAGE_2 = "LinkAja"      # the second page starts here, so no role is split
P2 = '<div class="p2"><b>Denny Ryanto</b><span>Page 2 of 2</span></div>'


def cut(weight, width, name):
    f = instancer.instantiateVariableFont(TTFont(FONT), {a.axisTag: {"wght": weight, "wdth": width}.get(a.axisTag, a.defaultValue) for a in TTFont(FONT)["fvar"].axes})
    for i in (1, 3, 4, 6, 16): f["name"].setName(name, i, 3, 1, 0x409)
    f.flavor = None; b = io.BytesIO(); f.save(b)
    return base64.b64encode(b.getvalue()).decode()


def wordmark(text="DennyRyanto", track=-30):
    """The name in one piece, as a drawing: set as text without its space, hiring systems would read it as one word.
    The real name is the h1 in the line under it."""
    f = instancer.instantiateVariableFont(TTFont(FONT), {"wght": 700, "wdth": 125}); g, m = f.getGlyphSet(), f.getBestCmap()
    near = {"De": 14, "yR": 12, "Ry": 22, "ya": 6, "to": 10, "en": 4}      # pairs that sit too close, opened by eye
    x, d, box = 0, "", []
    for i, ch in enumerate(text):
        n = m[ord(ch)]; t = (1, 0, 0, -1, x, 0); b, q = BoundsPen(g), SVGPathPen(g, ntos=lambda v: str(round(v)))
        g[n].draw(TransformPen(b, t)); g[n].draw(TransformPen(q, t)); d += q.getCommands(); box.append(b.bounds); x += g[n].width + track + near.get(text[i:i + 2], 0)
    x0, y0, x1, y1 = min(b[0] for b in box), min(b[1] for b in box), max(b[2] for b in box), max(b[3] for b in box)
    return f'<svg class="wm" aria-hidden="true" viewBox="{x0 - 1:.0f} {y0 - 1:.0f} {x1 - x0 + 3:.0f} {y1 - y0 + 2:.0f}"><path d="{d}"/></svg>'


def page():
    faces = "".join(f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/ttf;base64,{cut(w, wd, n)})}}" for fam, w, wd, n in
                    (("M", 400, 100, "MonaSans-Regular"), ("M", 600, 100, "MonaSans-SemiBold"), ("L", 300, 100, "MonaSans-Light"), ("W", 600, 118, "MonaSansWide-SemiBold")))
    job = lambda c, r, d, about, li: (f'<article class="{"" if c else "same"}"><p class="d">{e(d)}</p><div><div class="hd">' + (f"<h3>{e(c)}</h3>" if c else "") + f'<p class="r">{e(r)}</p></div>'
         + (f'<p class="a">{e(about)}</p>' if about else "") + "<ul>" + "".join(f"<li><b>{e(k)}:</b> {e(t)}</li>" for k, t in li) + "</ul></div></article>")
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Denny Ryanto, resume</title><style>{faces}
@page{{size:A4;margin:13mm 15mm 11mm}}*{{margin:0;padding:0;box-sizing:border-box}}
:root{{--c:42mm;--soft:#625C54;--line:.5pt solid #CBC5BC}}
body{{font:400 9pt/1.4 M;color:#141210;font-variant-ligatures:none;-webkit-print-color-adjust:exact}}a{{color:inherit;text-decoration:none}}b{{font-weight:600}}ul{{list-style:none}}
.wm{{display:block;width:calc(100% - .5mm);overflow:visible;fill:#141210}}h1{{display:inline;font:inherit}}
.top{{display:grid;grid-template-columns:1fr auto;margin-top:5mm;padding-top:2.6mm;border-top:1pt solid #141210}}.top .lead{{font-weight:600}}.top .open{{color:var(--soft)}}.top p,.top div,.top address{{font-style:normal;line-height:1.5}}.top address{{display:grid;grid-template-columns:auto auto;column-gap:8mm}}
h2{{font:600 9.6pt/1.35 W}}section{{margin-top:5.6mm}}
.pro,.res,article{{display:grid;grid-template-columns:var(--c) minmax(0,1fr)}}.pro h2{{margin-top:.6mm}}.pro p{{font:300 12pt/1.36 L;letter-spacing:-.005em}}.pro p{{text-wrap:pretty}}.pro p+p{{margin-top:1.6mm}}
.res h2{{margin-top:1.9mm}}.res li{{display:grid;grid-template-columns:42mm 1fr;align-items:baseline;padding:1.2mm 0;border-top:var(--line)}}.res li:last-child{{border-bottom:var(--line)}}.res b{{font:600 12pt/1.3 W;letter-spacing:-.01em}}
.exp>h2,.sk>h2,.edu>h2{{font-size:13pt;margin-bottom:2mm;break-after:avoid}}
article{{padding:2.3mm 0 2.5mm;border-top:var(--line)}}article.same{{border-top:0;padding-top:0}}
.hd{{break-after:avoid;break-inside:avoid}}h3{{font:600 11pt/1.3 W}}.r{{font-weight:600}}.d{{margin-top:.3mm;color:var(--soft)}}.same .d{{margin-top:0}}
.a{{color:var(--soft);break-after:avoid}}article li{{margin-top:.95mm;break-inside:avoid}}article ul{{margin-top:1.3mm}}
.p2{{break-before:page;display:flex;align-items:baseline;justify-content:space-between;color:var(--soft);padding-bottom:3.5mm}}.p2 b{{font:600 9.2pt/1.4 W;color:#141210}}
.row{{display:grid;grid-template-columns:var(--c) 1fr;padding:1.3mm 0;border-top:var(--line);break-inside:avoid}}.row>:first-child{{color:var(--soft)}}.sk .row>:first-child{{color:inherit;font-weight:600}}
</style><header>{wordmark()}<div class="top"><div><div class="lead"><h1>Denny Ryanto</h1>, {e(LEAD[0].lower() + LEAD[1:])}</div><p class="open">{e(OPEN)}</p></div>
<address><a href="mailto:denny.ryanto@gmail.com">denny.ryanto@gmail.com</a><a href="https://dennyryanto.github.io/">dennyryanto.github.io</a><a href="tel:+62818865101">+62 818 865 101</a><a href="https://www.linkedin.com/in/denny-ryanto/">linkedin.com/in/denny-ryanto</a></address></div></header>
<section class="pro"><h2>Profile</h2><div>{"".join(f"<p>{e(p)}</p>" for p in PROFILE)}</div></section>
<section class="res"><h2>Results</h2><ul>{"".join(f"<li><b>{e(a)}</b> <span>{e(b)}</span></li>" for a, b in RESULTS)}</ul></section>
<section class="exp"><h2>Experience</h2>{"".join((P2 if j[0] == PAGE_2 else "") + job(*j) for j in JOBS)}</section>
<section class="sk"><h2>Skills</h2>{"".join(f'<div class="row"><p>{e(a)}</p> <p>{e(b)}</p></div>' for a, b in SKILLS)}</section>
<section class="edu"><h2>Education and certificates</h2>{"".join(f'<div class="row"><p>{e(y)}</p> <p><b>{e(a)}</b><br>{e(b)}</p></div>' for y, a, b in EDU)}</section></html>"""


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "r.html"); open(p, "w").write(page())
        js = f"const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{p}');await p.evaluate(()=>document.fonts.ready);await p.pdf({{path:'{OUT}',preferCSSPageSize:true,printBackground:true,tagged:true}});await b.close()}})()"
        subprocess.run(["node", "-e", js], check=True)
    print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")
