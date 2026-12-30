"""The rest of the Genki Sushi queue system beside its kiosk: the queue display on a wall screen, the queue manager on a tablet and three guest screens on phones.
Everything on the screens is drawn from the original design file ("Genki Queueing.sketch"), which is not kept here. Changed: the repeated placeholder number
A0021 is a run of numbers, the guest's name is a sample name, dates and times agree with the ticket in the kiosk picture, and the drawing app's status bar is plain.

    python3 -I tools/genki_queue.py UNZIPPED_SKETCH_FOLDER FONTSOURCE_DIR      # writes shots/genki-queue.jpg, then: python3 pics.py"""
import json, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
import sketch_svg as S
S.load(sys.argv[1]); FD = sys.argv[2]
css = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(file://{FD}/{d}/files/{d}-latin-{w}-normal.woff2)}}"
              for n, d in (("Montserrat", "montserrat"), ("Inter Tight", "inter-tight"), ("Barlow Semi Condensed", "barlow-semi-condensed")) for w in range(300, 900, 100))


def texts(l, ox=0, oy=0):
    for c in l.get("layers", []):
        x, y = ox + c["frame"]["x"], oy + c["frame"]["y"]
        if c["_class"] == "text": yield c, x, y
        yield from texts(c, x, y)


def say(t, new):
    a = t["attributedString"]; a["attributes"] = a["attributes"][:1]; a["string"] = new; a["attributes"][0]["length"] = len(new)


def every(l, kind):
    for c in l.get("layers", []):
        if c["_class"] == kind: yield c
        yield from every(c, kind)


def bar(a, clock):
    """the status bar: the time of the story, no name of the drawing app, and the signal and the wifi sign side by side"""
    for t, x, y in texts(a):
        if t["attributedString"]["string"] == "Sketch": say(t, "")
        if t["attributedString"]["string"] == "9:41 AM": say(t, clock)
    for c in every(a, "shapeGroup"):
        if 74 < c["frame"]["x"] < 82 and c["frame"]["height"] < 9: c["frame"]["x"] = 39


def get(page, name, nth=0): return [l for l in S.P[page]["layers"] if l["name"] == name][nth]


# the manager: every waiting party has a number of its own
m = get("Queue Manager", "01_queue all")
NUM = {(58, 290): "A0021", (58, 376): "A0023", (58, 570): "A0026", (58, 656): "A0029", (378, 399): "A0022", (378, 485): "A0024", (378, 571): "A0027", (378, 657): "A0028",
       (698, 291): "A0020", (698, 377): "A0025", (698, 463): "A0030"}
WHO = iter(["Andi P.", "Sari W."]); AT = {"04:56 PM": "11:40 PM", "11:00 PM": "11:45 PM"}
for t, x, y in texts(m):
    s = t["attributedString"]["string"]
    if s == "A0021" and x < 1000: say(t, next(v for (a, b), v in NUM.items() if abs(x - a - 16) < 2 and abs(y - b) < 3))
    elif s == "Lenny The": say(t, next(WHO))
    elif s in AT: say(t, AT[s])
    elif s in ("5 Queues", "3 Queues"): t["frame"]["height"] = 20          # on one line with "10 Queues"
bar(m, "11:40 PM"); logo = next(every(m, "bitmap"))["image"]
tv = get("TV Queue", "1_TV")
for t, x, y in texts(tv):
    if t["attributedString"]["string"] == "05 Feb 2019": say(t, "05 Feb 2016")
    if t["attributedString"]["string"] == "12:00 PM": say(t, "11:45 PM")
    if x == 1026:                                                              # the next numbers stand in the middle of their plates
        say(t, {"A0020": "A0025", "A0021": "A0026"}.get(t["attributedString"]["string"], "A0023")); t["frame"].update(x=907, width=418)
        t["attributedString"]["attributes"][0]["attributes"].setdefault("paragraphStyle", {})["alignment"] = 2
for b in every(tv, "bitmap"): b["image"] = logo                                 # the mark without the pale box behind it
ph = [("Mobile Reservation", "1_Home Copy"), ("Queue Ticket Landing Page", "1_Queue Detail Copy"), ("Queue Ticket Landing Page", "2_Getting a Table Copy")]
for p, n in ph:
    bar(get(p, n), "11:30 PM" if "Detail" in n else "11:45 PM")
    for t, x, y in texts(get(p, n)):
        s = t["attributedString"]["string"]
        if "Feb" in s: say(t, "05 Feb’16, 11:30 PM")


def scr(page, name, w, h, nth=0):
    """a screen drawn at its own size and scaled into a box w wide and h high"""
    svg, W, H = S.board(page, name, nth); k = w / W
    bg = "#FDBA0C" if "Home" in name else "#fff"
    return f'<div class="scr" style="width:{w}px;height:{h}px;background:{bg}"><div style="zoom:{k:.5f}">{svg}</div></div>'


phones = "".join(f'<div class="ph" style="left:{x}px">{scr(p, n, 172, 305.3)}</div>' for x, (p, n) in zip((58, 283.5, 509), ph))
page = f"""<!doctype html><meta charset="utf-8"><style>{css}
*,*::before,*::after{{box-sizing:border-box}}body{{margin:0;width:1500px;height:840px;overflow:hidden;position:relative;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:900px;top:-250px;width:826px;height:826px;border-radius:50%;background:linear-gradient(200deg,#cfcfcf,#dedede 45%,#f4f4f4 85%);box-shadow:0 10px 40px rgba(0,0,0,.10)}}
.scr{{overflow:hidden;position:relative}}
.tv{{position:absolute;left:58px;top:56px;padding:9px 9px 13px;border-radius:9px;background:#101112;box-shadow:inset 0 0 0 1.5px #3c3f41,0 30px 44px -14px rgba(0,0,0,.42),0 6px 16px rgba(0,0,0,.16)}}
.pad{{position:absolute;left:742px;top:118px;padding:27px;border-radius:42px;background:#0d0e0e;box-shadow:inset 0 0 0 3px #b9bcbd,inset 0 0 0 4.5px #55595a,0 40px 60px -16px rgba(0,0,0,.46),0 8px 20px rgba(0,0,0,.14)}}
.pad .scr{{border-radius:13px}}
.pad::before{{content:"";position:absolute;left:11px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#41526b,#12161c 60%);box-shadow:0 0 0 2px #1b1d1e}}
.pad::after{{content:"";position:absolute;right:64px;top:-4px;width:64px;height:5px;border-radius:3px 3px 0 0;background:#9da1a2}}
.ph{{position:absolute;top:464px;padding:9.5px;border-radius:20px;background:#0d0e0e;box-shadow:inset 0 0 0 1.5px #a5a8a9,inset 0 0 0 2.5px #44484a,0 28px 40px -12px rgba(0,0,0,.45),0 5px 14px rgba(0,0,0,.16)}}
.ph .scr{{border-radius:10px}}
.me{{position:absolute;left:624.6px;top:47.9px;width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:#fff;color:#1d1b1c;font:700 9px/1 Montserrat}}
</style><div class="ci"></div><div class="tv">{scr("TV Queue", "1_TV", 624, 351)}</div>{phones}<div class="pad">{scr("Queue Manager", "01_queue all", 648, 486)}<b class="me">LP</b></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'" + str(HERE / "shots/genki-queue.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
