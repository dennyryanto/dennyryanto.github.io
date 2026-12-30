"""The Genki Sushi kiosk screen and queue ticket, redrawn: the picture on the old site was 924 pixels wide and soft.
Same layout, words and colours; the QR code is copied module by module. The caption that was in the picture is left out.
The logo is the site's own copy. Type is Montserrat, the nearest open face to the one in the picture.

    python3 tools/genki.py FONT_DIR      # the "files" folder of @fontsource/montserrat; writes shots/genki.jpg, then: python3 pics.py"""
import base64, io, pathlib, subprocess, sys, tempfile
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent.parent
QR = """#######...#.#.#######
#.....#.#.#.#.#.....#
#.###.#.#.##..#.###.#
#.###.#.....#.#.###.#
#.###.#.#####.#.###.#
#.....#.###...#.....#
#######.#.#.#.#######
........#............
##.#..##..###.###.##.
##..##.##.##.####..##
......#.####..#..##.#
###....#.#..######.##
#.#...#.#..#..#......
........###..##...#..
#######.#.###.#.####.
#.....#..##...##...#.
#.###.#.....###....#.
#.###.#.#.#..########
#.###.#..#.#.##.#.#.#
#.....#.#.###........
#######.#.#..#.#.#.#.""".split("\n")
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(pathlib.Path(sys.argv[1]) / f'montserrat-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800))
mark = Image.open(HERE / "site/img/lg-genki.webp").convert("RGBA")          # lines only: the half-clear fill of the face goes
mark.putalpha(mark.getchannel("A").point(lambda a: max(0, min(255, (a - 120) * 255 // 110)))); buf = io.BytesIO(); mark.save(buf, "PNG")
logo = f'<img class="lg" src="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}">'
qr = '<svg class="qr" viewBox="0 0 21 21" shape-rendering="crispEdges">' + "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(QR) for x, c in enumerate(r) if c == "#") + "</svg>"
people = """<svg class="pp" viewBox="0 0 58 50"><g stroke="#FEBD10" stroke-width="2"><circle cx="15" cy="9" r="9"/><circle cx="43" cy="9" r="9"/><path d="M0 40V29c0-6 5-10 11-10h8c6 0 10 4 10 10v11z"/><path d="M58 40V29c0-6-5-10-11-10h-8c-6 0-10 4-10 10v11z"/><circle cx="29" cy="18" r="9.6"/><path d="M14 47V39c0-7 5-11 11-11h8c6 0 11 4 11 11v8c-9 4-21 4-30 0z"/></g></svg>"""
keys = "".join(f'<i class="{"on" if n == 1 else ""}" style="left:{563 + 133 * ((n - 1) % 4)}px;top:{356 + 133 * ((n - 1) // 4)}px">{n}</i>' for n in range(1, 9))
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#1d1b1c;background:linear-gradient(180deg,#fdfdfd 0,#f0f0f0 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.k{{position:absolute;left:417px;top:120px;width:800px;height:600px;background:#FEBD10;box-shadow:0 26px 44px -8px rgba(0,0,0,.34),0 6px 14px rgba(0,0,0,.12)}}
.t{{position:absolute;left:282px;top:178px;width:250px;height:483px;background:#fff;box-shadow:0 22px 36px -6px rgba(0,0,0,.36),0 4px 12px rgba(0,0,0,.14);text-align:center}}
.lg{{position:absolute;filter:brightness(0) opacity(.86)}}.k .lg{{left:367px;top:27px;width:66px}}.t .lg{{left:101px;top:27px;width:48px}}
.pp{{position:absolute;left:371px;top:120px;width:59px;height:51px}}
h1{{position:absolute;left:0;right:0;top:184px;text-align:center;font-size:13px;line-height:16px;font-weight:700;letter-spacing:.01em;padding-right:4px}}
i{{position:absolute;width:110px;height:110px;border-radius:6px;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:54px;background:#C99508;color:#8D6A0B}}i.on{{background:#fff;color:#1d1b1c}}
.b{{position:absolute;left:617px;top:646px;width:401px;height:50px;border-radius:25px;background:#fff;display:grid;place-items:center;font-weight:700;font-size:13px}}
.t p{{position:absolute;left:0;right:0;font-size:10px;line-height:16px;font-weight:500;color:#4a4849}}.t b{{position:absolute;left:0;right:0;top:133px;font-size:38px;line-height:40px;font-weight:700}}
.t hr{{position:absolute;left:15px;right:16px;top:204px;border:0;border-top:1.5px solid #6b696a}}.qr{{position:absolute;left:75px;top:277px;width:101px;height:101px}}
</style><div class="ci"></div><div class="k">{logo}{people}<h1>PLEASE SELECT THE NUMBER OF CUSTOMER</h1></div>{keys}<div class="b">CONFIRM</div>
<div class="t">{logo}<p style="top:81px">Genki Sushi Lippo Mall Puri</p><p style="top:100px">05 Feb’16, 11:30 PM</p><b>A0027</b><p style="top:174px;font-size:10.5px">3–4 Pax</p><hr>
<p style="top:221px">Please scan QR code or enter URL to receive<br>notifications when your table is ready.</p>{qr}<p style="top:384px;font-weight:700;color:#1d1b1c">http://goo.gl/rxozgv</p>
<p style="top:420px">Do not lose this ticket. Please show up within<br>5 mins after getting a table to avoid your<br>queue being automatically cancelled.</p></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/genki.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
