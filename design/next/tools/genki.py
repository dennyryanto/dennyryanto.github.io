"""The Genki Sushi kiosk screen on a drawn tablet and its queue ticket coming out of a drawn thermal printer: the picture on the old site was 924 pixels wide and soft.
The screen and the ticket keep their layout, words and colours; the QR code is copied module by module. The caption that was in the picture is left out.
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
keys = "".join(f'<i class="{"on" if n == 1 else ""}" style="left:{146 + 133 * ((n - 1) % 4)}px;top:{236 + 133 * ((n - 1) // 4)}px">{n}</i>' for n in range(1, 9))
TEAR = ",".join(f"{x * 100 / 50:.1f}% {0 if x % 2 else 3}px" for x in range(51)) + ",100% 100%,0 100%"      # the torn edge of the paper
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#1d1b1c;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.pad{{position:absolute;left:534px;top:88px;width:856px;height:656px;border-radius:44px;background:#0d0e0e;box-shadow:inset 0 0 0 3px #b9bcbd,inset 0 0 0 4.5px #55595a,0 40px 60px -16px rgba(0,0,0,.46),0 8px 20px rgba(0,0,0,.14)}}
.pad::before{{content:"";position:absolute;left:12px;top:50%;width:8px;height:8px;margin-top:-4px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#41526b,#12161c 60%);box-shadow:0 0 0 2px #1b1d1e}}
.pad::after{{content:"";position:absolute;right:64px;top:-4px;width:64px;height:5px;border-radius:3px 3px 0 0;background:#9da1a2}}
.k{{position:absolute;left:28px;top:28px;width:800px;height:600px;border-radius:14px;overflow:hidden;background:#FEBD10}}
.t{{position:absolute;left:165px;top:64px;width:250px;height:500px;background:linear-gradient(#fff 0,#fff 90%,#dcdcdc 97%,#b5b5b5);text-align:center;clip-path:polygon({TEAR})}}
.pr{{position:absolute;left:110px;top:540px;width:360px;height:204px;border-radius:26px 26px 20px 20px;background:linear-gradient(180deg,#3b3e40 0,#2b2d2f 12%,#232527 70%,#1a1c1d);box-shadow:0 36px 50px -14px rgba(0,0,0,.5),0 8px 18px rgba(0,0,0,.18),inset 0 1.5px 0 rgba(255,255,255,.22)}}
.lip{{position:absolute;left:34px;right:34px;top:14px;height:20px;border-radius:10px;background:#0b0c0c;box-shadow:inset 0 3px 6px #000,0 1px 0 rgba(255,255,255,.16)}}
.pr.front{{clip-path:inset(24px 0 0 0);box-shadow:none}}
.lid{{position:absolute;left:0;right:0;top:56px;height:1.5px;background:#0c0d0d;box-shadow:0 1px 0 rgba(255,255,255,.1)}}
.fd{{position:absolute;right:34px;top:110px;width:66px;height:38px;border-radius:19px;background:linear-gradient(#45494b,#33363a);box-shadow:0 2px 4px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.18)}}.fd::after{{content:"";position:absolute;left:50%;top:50%;width:11px;height:11px;margin:-7px 0 0 -6px;border:solid #d6d9da;border-width:2.500px 0 0 2.500px;transform:translateY(3px) rotate(45deg)}}
.led{{position:absolute;left:38px;top:125px;width:9px;height:9px;border-radius:50%;background:#62e58a;box-shadow:0 0 10px 2px rgba(98,229,138,.6)}}.led.b{{left:60px;background:#565a5c;box-shadow:none}}
.lg{{position:absolute;filter:brightness(0) opacity(.86)}}.k .lg{{left:367px;top:27px;width:66px}}.t .lg{{left:101px;top:27px;width:48px}}
.pp{{position:absolute;left:371px;top:120px;width:59px;height:51px}}
h1{{position:absolute;left:0;right:0;top:184px;text-align:center;font-size:13px;line-height:16px;font-weight:700;letter-spacing:.01em;padding-right:4px}}
.k i{{position:absolute;width:110px;height:110px;border-radius:6px;display:grid;place-items:center;font-style:normal;font-weight:700;font-size:54px;background:#C99508;color:#8D6A0B}}.k i.on{{background:#fff;color:#1d1b1c}}
.k .b{{position:absolute;left:200px;top:526px;width:401px;height:50px;border-radius:25px;background:#fff;display:grid;place-items:center;font-weight:700;font-size:13px}}
.t p{{position:absolute;left:0;right:0;font-size:10px;line-height:16px;font-weight:500;color:#4a4849}}.t b{{position:absolute;left:0;right:0;top:133px;font-size:38px;line-height:40px;font-weight:700}}
.t hr{{position:absolute;left:15px;right:16px;top:204px;border:0;border-top:1.5px solid #6b696a}}.qr{{position:absolute;left:75px;top:277px;width:101px;height:101px}}
</style><div class="ci"></div><div class="pad"><div class="k">{logo}{people}<h1>PLEASE SELECT THE NUMBER OF CUSTOMER</h1>{keys}<div class="b">CONFIRM</div></div></div>
<div class="pr"><div class="lip"></div></div>
<div style="filter:drop-shadow(0 8px 14px rgba(0,0,0,.26))"><div class="t">{logo}<p style="top:81px">Genki Sushi Lippo Mall Puri</p><p style="top:100px">05 Feb’16, 11:30 PM</p><b>A0027</b><p style="top:174px;font-size:10.5px">3–4 Pax</p><hr>
<p style="top:221px">Please scan QR code or enter URL to receive<br>notifications when your table is ready.</p>{qr}<p style="top:384px;font-weight:700;color:#1d1b1c">http://goo.gl/rxozgv</p>
<p style="top:420px">Do not lose this ticket. Please show up within<br>5 mins after getting a table to avoid your<br>queue being automatically cancelled.</p></div></div>
<div class="pr front"><div class="lid"></div><i class="led"></i><i class="led b"></i><div class="fd"></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/genki.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
