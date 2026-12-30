"""The Summarecon Malls rewards app, redrawn for the About page as three phones that read in order: the member's points, a receipt in front of the camera, the receipts sent so far.
It replaces a soft 924 pixel picture. A new reading of the old screens, built on what the app does, a receipt becomes points: the member card is itself a printed receipt.
Kept from the old screens: the orange, the logo (the site's copy), the mall, 500 points and 27 stamps, a receipt that is approved, waiting or not accepted, Rp 62.400.
The shops are made up, so no other company's name or logo is in the picture. The sums agree: Rp 1.000 is one point.

    python3 tools/summarecon.py NODE_MODULES      # needs @fontsource/rubik and @phosphor-icons/core; writes shots/summarecon.jpg, then: python3 pics.py"""
import base64, pathlib, random, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent; NM = pathlib.Path(sys.argv[1])
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:R;font-weight:{w};src:url(data:font/woff2;base64,{b64(NM / f'@fontsource/rubik/files/rubik-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700))
logo = f'<img class="lg" src="data:image/webp;base64,{b64(HERE / "site/img/lg-summarecon.webp")}">'


def ic(name, size=20, kind="bold"):
    return (NM / f"@phosphor-icons/core/assets/{kind}/{name}-{kind}.svg").read_text().replace("<svg ", f'<svg class="ic" width="{size}" height="{size}" ', 1)


bar = lambda t: f'<div class="sb"><span>{t}</span><svg viewBox="0 0 44 14" fill="currentColor"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="5" width="3" height="8" rx="1"/><rect x="10" y="2" width="3" height="11" rx="1"/><rect x="21" y="2.5" width="19" height="10" rx="3" fill="none" stroke="currentColor" stroke-width="1.3"/><rect x="23" y="4.5" width="15" height="6" rx="1.5"/><rect x="41.5" y="5.5" width="1.8" height="4" rx=".9"/></svg></div>'
random.seed(8); code = "".join(f'<i style="width:{random.choice((1.5, 1.5, 3, 4.5))}px;margin-right:{random.choice((1.5, 3, 3, 4.5))}px"></i>' for _ in range(58))      # a member bar code, not a real one
TEETH = lambda n, d=6: ",".join(f"{x * 100 / n:.2f}% calc(100% - {0 if x % 2 else d}px)" for x in range(n, -1, -1))      # the torn end of the paper
stamps = "".join(f'<i class="{"" if n < 27 else "no"}">{ic("check", 11) if n < 27 else ""}</i>' for n in range(30))


def row(when, state, shop, rp, pts, note=""):
    mark = {"ok": "check", "wait": "hourglass-medium", "no": "x"}[state]
    return f'<li class="{state}"><span class="nd">{ic(mark, 15)}</span><div><small>{when}</small><p><b>{shop}</b><em>{pts}</em></p><p class="l"><span>Rp {rp}</span>{note}</p></div></li>'


page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:R;font-weight:500;color:#2B1B12;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}i,em{{font-style:normal}}b{{font-weight:600}}ul{{list-style:none}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}.ic{{display:block;fill:currentColor;flex:none}}
.p{{position:absolute;top:66px;width:342px;height:708px;border-radius:54px;background:#0b0b0c;padding:11px;box-shadow:0 40px 60px -14px rgba(0,0,0,.52),0 8px 20px rgba(0,0,0,.2),inset 0 0 0 2px #57575b}}.p1{{left:173px}}.p2{{left:579px}}.p3{{left:985px}}
.s{{position:relative;height:100%;border-radius:43px;overflow:hidden;background:#FBF7F2}}.sb{{position:relative;z-index:3;display:flex;justify-content:space-between;align-items:center;padding:15px 26px 0;font-size:15px;font-weight:600}}.sb svg{{width:48px}}.hm{{position:absolute;z-index:4;left:50%;bottom:9px;width:112px;height:4px;margin-left:-56px;border-radius:2px;background:currentColor}}
.bt{{display:flex;align-items:center;justify-content:center;gap:10px;height:58px;border-radius:29px;font-size:18px;font-weight:600}}
.s1{{color:#fff;background:linear-gradient(168deg,#F39A2B 0,#EC7F1E 48%,#D95F16)}}.top{{display:flex;align-items:center;justify-content:space-between;margin-top:14px;padding:0 20px}}.lg{{width:112px;filter:brightness(0) invert(1)}}.top span{{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:rgba(255,255,255,.2)}}
.ml{{display:flex;align-items:center;gap:8px;margin:16px 20px 0;font-size:15.5px;font-weight:500}}.ml .ic:last-child{{margin-left:auto}}
.sl{{position:absolute;left:14px;right:14px;top:153px;height:14px;border-radius:7px;background:#7A2F08;box-shadow:inset 0 3px 5px rgba(0,0,0,.45),0 1px 0 rgba(255,255,255,.3)}}
.sh{{position:absolute;left:24px;right:24px;top:160px;filter:drop-shadow(0 14px 16px rgba(94,34,4,.34))}}.rc{{height:398px;padding:22px 20px 0;color:#2B1B12;background:linear-gradient(180deg,#d9cfc5 0,#fff 14px);clip-path:polygon(0 0,100% 0,{TEETH(38)})}}
.rc small,.rc .r{{font-size:14px;line-height:20px;color:#75655A}}.rc>b{{display:block;margin-top:2px;font-size:86px;line-height:80px;font-weight:600;letter-spacing:-.045em;margin-left:-4px}}.rc hr{{margin:19px 0 14px;border:0;border-top:2px dashed #D8CCC0}}.r{{display:flex;justify-content:space-between}}.r b{{color:#2B1B12}}
.sp{{display:grid;grid-template-columns:repeat(10,1fr);gap:4.5px;margin-top:11px}}.sp i{{aspect-ratio:1;border-radius:50%;background:#EC7F1E;color:#fff;display:grid;place-items:center}}.sp i.no{{background:none;box-shadow:inset 0 0 0 1.500px #D8CCC0}}
.bc{{display:flex;height:50px;overflow:hidden}}.bc i{{flex:none;background:#2B1B12}}.rc .r.n{{margin-top:8px;font-size:13.5px}}.s1>.bt{{position:absolute;left:20px;right:20px;bottom:34px;background:#fff;color:#2B1B12}}
.s2{{color:#fff;background:#201914}}.tb{{position:absolute;inset:0 0 200px;background:radial-gradient(120% 90% at 30% 10%,#6d5341,#3a2a20 62%,#251a14)}}.tb::after{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(93deg,rgba(0,0,0,.09) 0 2px,rgba(0,0,0,0) 2px 11px,rgba(255,255,255,.025) 11px 13px,rgba(0,0,0,0) 13px 29px)}}
.s2 .top{{position:relative;z-index:3}}.s2 .top b{{display:flex;align-items:center;gap:7px;height:38px;padding:0 15px;border-radius:19px;background:rgba(20,13,9,.55);font-size:14.5px}}.s2 .top span{{width:38px;height:38px;background:rgba(20,13,9,.55)}}
.pa{{position:absolute;z-index:1;left:62px;top:128px;width:196px;height:326px;transform:rotate(-3.500deg);filter:drop-shadow(0 12px 14px rgba(0,0,0,.45))}}.pa>div{{height:100%;padding:20px 16px;background:linear-gradient(100deg,#f1ece6,#fffdfa 40%,#ece5dd);clip-path:polygon(0 0,100% 0,{TEETH(30, 5)});color:#2f2824;font-size:11.5px;line-height:17px}}
.pa h4{{text-align:center;font-size:19px;line-height:26px;font-weight:600}}.pa .c{{text-align:center;color:#6d635c}}.pa hr{{margin:10px 0;border:0;border-top:1.500px dashed #b9aea5}}.pa p{{display:flex;justify-content:space-between}}.pa .tt{{font-size:16px;line-height:24px;font-weight:600}}.pa u{{text-decoration:none;display:block;margin:0 -7px;padding:2px 7px;border-radius:7px;background:rgba(236,127,30,.2);box-shadow:0 0 0 2px #EC7F1E}}
.fr{{position:absolute;z-index:2;left:34px;right:34px;top:112px;height:362px}}.fr i{{position:absolute;width:38px;height:38px;border:4px solid #fff}}.fr i:nth-child(1){{left:0;top:0;border-width:4px 0 0 4px;border-radius:16px 0 0}}.fr i:nth-child(2){{right:0;top:0;border-width:4px 4px 0 0;border-radius:0 16px 0 0}}.fr i:nth-child(3){{left:0;bottom:0;border-width:0 0 4px 4px;border-radius:0 0 0 16px}}.fr i:nth-child(4){{right:0;bottom:0;border-width:0 4px 4px 0;border-radius:0 0 16px}}
.bs{{position:absolute;z-index:3;left:0;right:0;bottom:0;height:200px;padding:22px 20px 0;border-radius:30px 30px 0 0;background:#FBF7F2;color:#2B1B12}}.bs p{{display:flex;justify-content:space-between;align-items:center}}.bs p b{{display:block;font-size:20px;line-height:26px}}.bs small{{font-size:14.5px;line-height:20px;color:#75655A}}.bs p>em{{font-size:34px;font-weight:600;letter-spacing:-.03em;color:#C4500E}}.bs .bt{{margin-top:22px;background:#EC7F1E;color:#221208}}
.s3 h1{{margin:20px 20px 0;font-size:31px;line-height:36px;font-weight:600;letter-spacing:-.025em}}.su{{display:grid;grid-template-columns:1fr 1fr;margin:15px 20px 0;border-radius:20px;background:#fff;box-shadow:0 0 0 1px #EFE6DC}}.su p{{padding:12px 16px;font-size:13.5px;line-height:18px;color:#75655A}}.su p+p{{border-left:2px dashed #E6DBCF}}.su b{{display:block;font-size:24px;line-height:29px;letter-spacing:-.02em;color:#2B1B12}}
.s3 ul{{position:relative;margin:20px 20px 0}}.s3 ul::before{{content:"";position:absolute;left:14px;top:12px;bottom:-60px;width:2px;background:#E9DED2}}li{{position:relative;display:flex;gap:14px;padding-bottom:17px}}.nd{{position:relative;flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#DDF0E0;color:#1F7A3C;box-shadow:0 0 0 4px #FBF7F2}}.wait .nd{{background:#FCE6CC;color:#B24A0C}}.no .nd{{background:#F8DBD8;color:#B3261E}}
li>div{{flex:1}}li small{{display:block;font-size:13px;line-height:17px;color:#75655A}}li p{{display:flex;justify-content:space-between;align-items:baseline;font-size:17px;line-height:23px}}li em{{font-weight:600;color:#1F7A3C}}.wait em{{color:#B24A0C}}.no em{{color:#B3261E;font-size:14px}}li .l{{font-size:14.5px;line-height:20px;color:#75655A}}.l a{{font-weight:600;color:#2B1B12}}
.tb2{{position:absolute;z-index:3;left:0;right:0;bottom:0;height:98px;padding:0 44px 26px;display:flex;align-items:center;justify-content:space-between;background:#fff;box-shadow:0 -1px 0 #EFE6DC;color:#8A7A6E;font-size:12px}}.tb2 span{{display:grid;justify-items:center;gap:4px;width:56px}}.tb2 .on{{color:#C4500E;font-weight:600}}.tb2 b{{display:grid;place-items:center;width:64px;height:64px;margin-top:-34px;border-radius:50%;background:#EC7F1E;color:#221208;box-shadow:0 0 0 6px #FBF7F2,0 12px 18px rgba(196,80,14,.3)}}
</style><div class="ci"></div>
<div class="p p1"><div class="s s1">{bar("12:28")}<div class="top">{logo}<span>{ic("bell", 20)}</span></div><p class="ml">{ic("map-pin", 17)}Mal Kelapa Gading{ic("caret-down", 15)}</p>
<div class="sl"></div><div class="sh"><div class="rc"><small>Your points</small><b>500</b><hr><p class="r">Stamps<b>27 of 30</b></p><div class="sp">{stamps}</div><hr><div class="bc">{code}</div><p class="r n">Member card<b>1180 9796 1894</b></p></div></div>
<div class="bt">{ic("camera", 22)}Snap a receipt</div><i class="hm" style="color:#fff"></i></div></div>
<div class="p p2"><div class="s s2"><div class="tb"></div>{bar("12:30")}<div class="top"><span>{ic("x", 18)}</span><b>{ic("check", 16)}Receipt found</b><span>{ic("lightning", 18)}</span></div>
<div class="pa"><div><u><h4>Roti Pagi</h4></u><p class="c" style="display:block;margin-top:5px">Mal Kelapa Gading, floor 1</p><hr><u><p><span>7 Aug 2018</span><span>12:21</span></p></u><hr><p><span>2 Butter croissant</span><span>36.000</span></p><p><span>1 Iced milk coffee</span><span>26.400</span></p><hr><u><p class="tt"><span>Total</span><span>62.400</span></p></u><p style="margin-top:7px"><span>Cash</span><span>70.000</span></p><p><span>Change</span><span>7.600</span></p><p class="c" style="display:block;margin-top:12px">Thank you</p></div></div>
<div class="fr"><i></i><i></i><i></i><i></i></div>
<div class="bs"><p><span><b>Roti Pagi</b><small>Rp 62.400, paid in cash</small></span><em>+62</em></p><div class="bt">Send for 62 points</div></div><i class="hm" style="color:#2B1B12"></i></div></div>
<div class="p p3"><div class="s s3">{bar("12:31")}<h1>My receipts</h1><div class="su"><p><b>500</b>points</p><p><b>62</b>on the way</p></div>
<ul>{row("Today, 12:30", "wait", "Roti Pagi", "62.400", "+62", "Being checked")}{row("Today, 11:05", "no", "Kain and Co", "88.000", "Not accepted", "<a>Take it again</a>")}{row("1 August", "ok", "Dapur Selatan", "120.000", "+120", "Approved")}{row("28 July", "ok", "Toko Buku Senja", "154.000", "+154", "Approved")}{row("21 July", "ok", "Roti Pagi", "48.000", "+48", "Approved")}</ul>
<div class="tb2"><span>{ic("house", 24)}Home</span><b>{ic("camera", 28)}</b><span class="on">{ic("receipt", 24, "fill")}Receipts</span></div><i class="hm" style="color:#2B1B12"></i></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/summarecon.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
