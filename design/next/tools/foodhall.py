"""The Foodhall self-checkout, redesigned for the About page in a drawn kiosk with an upright screen, between two phones: the shop before it and the order after it. It
replaces a soft 924 pixel picture of five phone screens. Kept from those screens: the green, the wordmark, Plaza Indonesia,
order P0023 and its three steps. The kiosk layout is new. Its shapes are those of a shop: square yellow price labels, photos edge
to edge, buttons that fill the edge of the screen. The food is real photos (owner), in shots/foodhall-photos, from Unsplash under its
free licence, no brands: images.unsplash.com/photo- 1523049673857-eb18f1d7b578 avocado, 1459411621453-7b03977f4bfc broccoli,
1563565375-f3fdfdbefa83 peppers, 1571771894821-ce9b6c11b08e bananas.

    python3 tools/foodhall.py FONT_DIR     # the "files" folder of @fontsource/mulish; writes shots/foodhall.jpg, then: python3 pics.py"""
import base64, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(pathlib.Path(sys.argv[1]) / f'mulish-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800, 900))
WORD = '<span class="wm"><small>THE</small><b>FOOD</b>HALL</span>'
# a photo in a tile of w by h, drawn iw wide with the point (x, y) of the photo in the middle of the tile
from PIL import Image
SIZE = {n: Image.open(HERE / f"shots/foodhall-photos/{n}.jpg").size for n in ("avocado", "broccoli", "peppers", "bananas")}
MID = dict(avocado=(.5, .5), broccoli=(.505, .525), peppers=(.495, .503), bananas=(.48, .56))


def ph(n, w, h, iw, more=""):
    ih = iw * SIZE[n][1] / SIZE[n][0]; x, y = MID[n]; l, t = w / 2 - x * iw, h / 2 - y * ih
    assert l <= 0 and t <= 0 and l + iw >= w and t + ih >= h, (n, l, t, iw, ih)
    return f'<div class="ph_ {n}" style="width:{w}px;height:{h}px;background-size:{iw}px auto;background-position:{l:.1f}px {t:.1f}px">{more}</div>'


BATT = '<svg viewBox="0 0 44 14" fill="#fff"><rect y="8" width="3" height="5" rx="1"/><rect x="5" y="5" width="3" height="8" rx="1"/><rect x="10" y="2" width="3" height="11" rx="1"/><rect x="21" y="2.500" width="19" height="10" rx="3" fill="none" stroke="#fff" stroke-width="1.300"/><rect x="23" y="4.500" width="15" height="6" rx="1.500"/><rect x="41.500" y="5.500" width="1.800" height="4" rx=".9"/></svg>'
row = lambda pic, name, size, price: f'<li>{pic}<div><b>{name}</b><span>{size}</span></div><em class="st"><u>&minus;</u><q>2</q><u>+</u></em><strong>{price}</strong></li>'
bars = "".join(f'<rect x="{x}" width="{w}" height="58"/>' for x, w in ((0, 3), (6, 2), (10, 5), (18, 2), (23, 3), (29, 6), (38, 2), (42, 4), (49, 2), (54, 5), (62, 3), (68, 2), (73, 6), (82, 2), (87, 3), (93, 5), (101, 2), (106, 4)))
page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;color:#1c211b;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.k{{position:absolute;left:500px;top:34px;width:500px;height:900px;border-radius:30px;background:linear-gradient(90deg,#dfe2e0,#fbfcfb 7%,#f4f6f4 60%,#e9ecea 93%,#cfd3d0);box-shadow:0 20px 60px -6px rgba(0,0,0,.4),0 8px 20px rgba(0,0,0,.12),inset 0 0 0 1px rgba(0,0,0,.07),inset 0 2px 0 #fff}}
.s{{position:absolute;left:22px;top:22px;width:456px;height:660px;border-radius:14px;overflow:hidden;background:#F4F6F3;box-shadow:0 0 0 6px #171a17}}
.hd{{height:62px;background:#58AD3F;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 22px;font-size:17px;font-weight:700}}
.wm{{position:relative;font-size:26px;font-weight:400;letter-spacing:-.01em;padding-left:16px}}.wm b{{font-weight:900}}.wm small{{position:absolute;left:0;top:11px;font-size:8.500px;font-weight:800;writing-mode:vertical-rl;transform:rotate(180deg);letter-spacing:.06em}}
.l{{position:absolute;left:0;top:62px;width:456px}}.l h1{{padding:18px 22px 14px;font-size:27px;line-height:34px;font-weight:800;letter-spacing:-.01em}}.l h1 span{{font-weight:500;color:#5d655b}}
ul{{list-style:none;background:#fff;border-block:2px solid #1c211b}}.l li:not(:last-child){{height:90px}}.l li{{display:flex;align-items:center;gap:16px;height:90px;overflow:hidden;padding:0 22px 0 0}}.l li+li{{border-top:2px solid #1c211b}}
.ph_{{flex:none;position:relative;background-repeat:no-repeat}}.avocado{{background-image:url(data:image/jpeg;base64,{b64(HERE / "shots/foodhall-photos/avocado.jpg")})}}.broccoli{{background-image:url(data:image/jpeg;base64,{b64(HERE / "shots/foodhall-photos/broccoli.jpg")})}}.peppers{{background-image:url(data:image/jpeg;base64,{b64(HERE / "shots/foodhall-photos/peppers.jpg")})}}.bananas{{background-image:url(data:image/jpeg;base64,{b64(HERE / "shots/foodhall-photos/bananas.jpg")})}}li div:not(.ph_){{flex:1}}li b{{display:block;font-size:19px;line-height:24px;font-weight:800;white-space:nowrap}}li div span{{font-size:15px;color:#5d655b;font-weight:500}}
.st{{display:flex;font-style:normal;font-size:19px;font-weight:800;border:2px solid #1c211b;border-radius:3px}}.st u,.st q{{quotes:none;text-decoration:none;width:33px;height:36px;display:grid;place-items:center;line-height:1}}.st u{{font-size:21px;font-weight:700;padding-bottom:2px;background:#EEF2EB}}.st q{{border-inline:2px solid #1c211b;background:#fff}}li strong{{width:66px;text-align:right;font-size:19px;font-weight:800}}
.sc{{position:absolute;left:22px;top:430px;width:412px;height:108px;border-radius:3px;background:repeating-linear-gradient(135deg,#DDEFD5 0 14px,#D3E9C9 14px 28px);color:#245716;display:flex;align-items:center;gap:22px;padding:0 24px;font-size:22px;line-height:27px;font-weight:800}}.sc svg{{flex:none;width:126px;height:66px}}
.pay{{position:absolute;left:0;right:0;bottom:0;height:98px;background:#2F7A1C;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 24px 0 22px}}.pay span{{font-size:15px;line-height:20px;font-weight:700}}.pay span b{{display:block;font-size:33px;line-height:38px;font-weight:900;letter-spacing:-.015em}}.pay em{{align-self:stretch;margin:0 -24px 0 0;padding:0 34px;display:flex;align-items:center;gap:14px;background:#FFDF3D;color:#1c211b;font-style:normal;font-size:30px;font-weight:900}}.pay svg{{width:30px}}
.eye{{position:absolute;left:34px;top:710px;width:236px;height:54px;border-radius:13px;background:linear-gradient(180deg,#0f1210,#232823);box-shadow:inset 0 0 0 2px #2f352f,0 1px 0 #fff}}.eye::after{{content:"";position:absolute;left:24px;right:24px;top:25px;height:3px;border-radius:2px;background:#ff4b3a;box-shadow:0 0 12px 3px rgba(255,60,40,.65)}}
.card{{position:absolute;left:296px;top:710px;width:170px;height:54px;border-radius:13px;background:#262b26;box-shadow:0 2px 0 #fff,inset 0 0 0 1px #3c433c;color:#dfe6dc;display:flex;align-items:center;justify-content:center;gap:12px;font-size:17px;font-weight:700}}.card svg{{width:22px}}
.slot{{position:absolute;left:135px;top:786px;width:230px;height:14px;border-radius:7px;background:#1b1e1b;box-shadow:inset 0 3px 5px #000,0 1px 0 #fff}}
.p{{position:absolute;left:1056px;top:170px;width:282px;height:570px;border-radius:44px;background:#141614;padding:10px;box-shadow:0 34px 50px -12px rgba(0,0,0,.5),0 6px 16px rgba(0,0,0,.2),inset 0 0 0 1.5px #4a4e4a}}
.ps{{position:relative;height:100%;border-radius:35px;overflow:hidden;background:#F4F6F3}}.ph{{height:104px;background:#58AD3F;color:#fff;padding:13px 22px 0;font-size:13px;font-weight:700;display:flex;justify-content:space-between;align-items:flex-start}}.ph svg{{width:44px;margin-top:3px}}.ph b{{position:absolute;left:22px;top:54px;font-size:22px;font-weight:800}}
.hm{{position:absolute;left:50%;bottom:8px;width:96px;height:4px;margin-left:-48px;border-radius:2px;background:#1c211b}}
.p.shop{{left:162px}}.ph{{height:98px!important}}.shop .ph .wm b{{position:static;font-size:inherit;font-weight:900}}.shop .ph .wm{{position:absolute;left:18px;top:48px;font-size:26px}}
.se{{height:44px;background:#fff;border-bottom:2px solid #1c211b;display:flex;align-items:center;gap:10px;padding:0 18px;font-size:14.500px;font-weight:600;color:#5d655b}}.se svg{{width:18px}}h2{{margin:12px 18px 8px;font-size:18px;line-height:24px;font-weight:800}}
.gr{{display:grid;grid-template-columns:131px 131px;border-top:2px solid #1c211b;background:#FFDF3D}}.gr>div{{border-bottom:2px solid #1c211b}}.gr>div:nth-child(odd){{border-right:2px solid #1c211b}}.gr>div:nth-child(n+3){{border-bottom:0}}.gr p{{height:40px;padding:4px 0 0 10px;font-size:13px;line-height:15px;font-weight:700;white-space:nowrap}}.gr p b{{display:block;font-size:15.500px;line-height:17px;font-weight:900}}
.go{{position:absolute;left:0;right:0;bottom:0;height:76px;padding:0 20px 14px;background:#2F7A1C;color:#fff;display:flex;align-items:center;justify-content:space-between;font-size:18px;font-weight:800}}.go svg{{width:26px}}.go+.hm{{background:#fff}}
.tg{{margin:14px 16px 0;padding:9px 13px 11px;background:#FFDF3D;border-radius:2px;font-size:13.500px;line-height:18px;font-weight:700;box-shadow:0 2px 4px rgba(20,40,15,.2)}}.tg b{{display:flex;justify-content:space-between;align-items:center;font-size:40px;line-height:42px;font-weight:900;letter-spacing:-.02em}}.tg svg{{width:74px;height:32px}}
.pr{{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;margin:16px 16px 9px}}.pr i{{height:10px;background:#D0D8CB}}.pr i.d{{background:#2F7A1C}}.pr i.n{{background:linear-gradient(90deg,#2F7A1C 55%,#D0D8CB 55%)}}.sn{{margin:0 16px;font-size:14px;line-height:19px;font-weight:600;color:#5d655b}}.sn b{{display:block;font-size:20px;line-height:26px;font-weight:900;color:#1c211b}}.mo{{position:absolute;left:0;bottom:76px;width:262px;height:188px;display:grid;grid-template:92px 92px/130px 130px;gap:2px;background:#1c211b;border-top:2px solid #1c211b}}.mo .ph_:first-child{{grid-row:1/3}}.mo b{{position:absolute;left:0;bottom:0;min-width:30px;padding:0 8px;background:#FFDF3D;font-size:15px;line-height:26px;font-weight:900;text-align:center}}
.or .ps{{background:linear-gradient(180deg,#F4F6F3 60%,#DDE8D6)}}.go small{{display:block;font-size:13px;line-height:17px;font-weight:600}}.go>span{{line-height:25px;font-size:21px;font-weight:900}}
</style><div class="ci"></div>
<div class="k"><div class="s"><div class="hd">{WORD}<span>Plaza Indonesia</span></div>
<div class="l"><h1>Your basket <span>6 items</span></h1><ul>{row(ph("avocado", 90, 90, 170), "Avocado", "Ripe today", "46.000")}{row(ph("peppers", 90, 90, 136), "Peppers", "Pack of four", "46.000")}{row(ph("broccoli", 90, 90, 116), "Broccoli", "One head", "46.000")}</ul></div>
<div class="sc"><svg viewBox="0 0 160 84" fill="none" stroke="#3B8A25" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 22V9a6 6 0 0 1 6-6h13M138 3h13a6 6 0 0 1 6 6v13M157 62v13a6 6 0 0 1-6 6h-13M22 81H9a6 6 0 0 1-6-6V62"/><g transform="translate(25 13)" fill="#2C651C" stroke="none">{bars}</g></svg>Scan the next item below</div>
<div class="pay"><span>Total<b>IDR 138.000</b></span><em>Pay<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.200"><path d="M4 12h15M12.500 5.500L19 12l-6.500 6.500"/></svg></em></div></div>
<div class="slot"></div><div class="eye"></div><div class="card"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 8c2 2.500 2 5.500 0 8M10.500 5.500c3.500 4 3.500 9 0 13M15 3c5 5.500 5 12.500 0 18"/></svg>Tap card</div></div>
<div class="p shop"><div class="ps"><div class="ph"><span>9:41</span>{BATT}{WORD}</div>
<div class="se"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="9" r="6"/><path d="M13.500 13.500 17 17"/></svg>Search items</div><h2>Frequently bought</h2>
<div class="gr">{"".join(f"<div>{ph(n, w, 102, iw)}<p>{t}<b>IDR 23.000</b></p></div>" for n, t, iw, w in (("avocado", "Avocado", 230, 129), ("peppers", "Peppers", 172, 131), ("broccoli", "Broccoli", 144, 129), ("bananas", "Bananas", 160, 131)))}</div>
<div class="go">Shop on the go<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round"><path d="M3 8V5a2 2 0 0 1 2-2h3M16 3h3a2 2 0 0 1 2 2v3M21 16v3a2 2 0 0 1-2 2h-3M8 21H5a2 2 0 0 1-2-2v-3M8 8v8M12 8v8M16 8v8"/></svg></div><i class="hm"></i></div></div>
<div class="p or"><div class="ps"><div class="ph"><span>9:58</span>{BATT}<b>Order detail</b></div>
<div class="tg">Pick up number<b>P0023<svg viewBox="0 0 110 48" preserveAspectRatio="none">{bars}</svg></b></div><div class="pr"><i class="d"></i><i class="n"></i><i></i></div><p class="sn"><b>Being prepared</b>Next, ready for pick up</p><div class="mo">{ph("avocado", 130, 186, 330, "<b>2</b>")}{ph("peppers", 130, 92, 148, "<b>2</b>")}{ph("broccoli", 130, 92, 133, "<b>2</b>")}</div>
<div class="go"><span><small>Total, 6 items</small>IDR 138.000</span></div><i class="hm"></i></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/foodhall.jpg") + "',quality:88,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
