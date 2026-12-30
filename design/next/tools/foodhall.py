"""The Foodhall self-checkout, redesigned for the About page: the shop on a phone, an upright kiosk that takes the payment, the order on a phone.
It replaces a soft 924 pixel picture of five phone screens. Kept from those screens: the green, the wordmark, Plaza Indonesia, order P0023 and its three
steps. The kiosk layout is new. The screens are drawn at their true size (390 wide for a phone, 600 for the kiosk) and scaled into the shells.

The food is real photos (owner), cut out of their backgrounds so every product sits on the same ground, in shots/foodhall-photos. They are from Unsplash
under its free licence and show no brand: images.unsplash.com/photo- 1523049673857-eb18f1d7b578 avocado, 1459411621453-7b03977f4bfc broccoli,
1563565375-f3fdfdbefa83 peppers, 1571771894821-ce9b6c11b08e bananas, 1601004890684-d8cbf643f5f2 strawberry,
1546094096-0df4bcaaa337 tomatoes, 1542838132-92c53300491e shelf.

    python3 tools/foodhall.py NODE_MODULES     # needs @fontsource/mulish and @phosphor-icons/core; writes shots/foodhall.jpg, then: python3 pics.py"""
import base64, pathlib, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent.parent; NM = pathlib.Path(sys.argv[1])
b64 = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:M;font-weight:{w};src:url(data:font/woff2;base64,{b64(NM / f'@fontsource/mulish/files/mulish-latin-{w}-normal.woff2')})}}" for w in (400, 500, 600, 700, 800, 900))
FOOD = ("avocado", "broccoli", "peppers", "bananas", "strawberry", "tomatoes")
photos = "".join(f".f-{n}{{background-image:url(data:image/webp;base64,{b64(HERE / f'shots/foodhall-photos/{n}.webp')})}}" for n in FOOD) + f".shelf{{background-image:url(data:image/jpeg;base64,{b64(HERE / 'shots/foodhall-photos/shelf.jpg')})}}"
WORD = '<span class="wm"><small>THE</small><b>FOOD</b>HALL</span>'


def ic(name, size=22, kind="regular"):
    f = name if kind == "regular" else f"{name}-{kind}"
    return (NM / f"@phosphor-icons/core/assets/{kind}/{f}.svg").read_text().replace("<svg ", f'<svg class="ic" width="{size}" height="{size}" ', 1)


food = lambda n, w, h: f'<i class="f f-{n}" style="width:{w}px;height:{h}px"></i>'
BATT = '<svg viewBox="0 0 66 14" width="66" height="14" fill="currentColor"><rect y="8" width="3" height="4.500" rx="1"/><rect x="4.700" y="6" width="3" height="6.500" rx="1"/><rect x="9.400" y="3.500" width="3" height="9" rx="1"/><rect x="14.100" y="1" width="3" height="11.500" rx="1"/><path d="M29 3.200c2.600 0 4.900 1 6.600 2.600l1.300-1.400A11.400 11.400 0 0 0 29 1.300c-3 0-5.800 1.200-7.900 3.100l1.300 1.400A9.500 9.500 0 0 1 29 3.200zm0 4c1.400 0 2.700.5 3.700 1.400L34 7.200a7.500 7.500 0 0 0-10 0l1.300 1.400c1-.9 2.300-1.400 3.700-1.400zm0 5.500 2-2.200a3 3 0 0 0-4 0z"/><rect x="41.500" y="1.200" width="21" height="11.300" rx="3.400" fill="none" stroke="currentColor" stroke-opacity=".4"/><rect x="43.200" y="2.900" width="17.600" height="7.900" rx="2"/><path d="M64 5v3.800c.8-.3 1.300-1 1.300-1.900S64.800 5.300 64 5z" opacity=".5"/></svg>'
bar = lambda t: f'<div class="sb"><span>{t}</span>{BATT}</div>'
W = "3 1 2 2 4 1 1 3 2 1 3 2 1 1 4 2 1 3 2 2 1 4 1 2 3 1 2 1 1 3 4 1 2 2 1 3 1 1 2 4 1 2 3 2 1 1 3 1 2 1 2 1 1 3 1 4 2 1 1 2 1 1 3 2 1 2 1 3 1 1 2 1 4 1 1 2 1 1 3 2 1 3 1 1 2".split()


def barcode(h):
    x, out = 0, ""
    for n, w in enumerate(map(int, W)):
        if n % 2 == 0: out += f'<rect x="{x}" width="{w}" height="{h}"/>'
        x += w
    return f'<svg class="bc" viewBox="0 0 {x} {h}" preserveAspectRatio="none">{out}</svg>'


card = lambda n, w, h, name, unit, price: f'<div class="pc"><div class="ti">{food(n, w, h)}<b>{ic("plus", 18, "bold")}</b></div><strong>IDR {price}</strong><p>{name}</p><small>{unit}</small></div>'
row = lambda n, w, h, name, unit: f'<li><div class="ti">{food(n, w, h)}</div><p><b>{name}</b>{unit}</p><em>{ic("minus", 18, "bold")}<q>2</q>{ic("plus", 18, "bold")}</em><strong>46.000</strong></li>'
step = lambda state, t, name, more="": f'<li class="{state}"><time>{t}</time><i>{ic("check", 13, "bold") if state == "done" else ""}</i><p><b>{name}</b>{more}</p></li>'

page = f"""<!doctype html><meta charset="utf-8"><style>{fonts}{photos}
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}body{{width:1500px;height:840px;overflow:hidden;position:relative;font-family:M;font-weight:500;color:#17251C;background:linear-gradient(180deg,#ebebeb 0,#e3e3e3 35%,#c6c6c6 88%,#cdcdcd)}}i,em{{font-style:normal}}q{{quotes:none}}ul,ol{{list-style:none}}
.ci{{position:absolute;left:-157px;top:167px;width:826px;height:826px;border-radius:50%;background:linear-gradient(170deg,#c4c4c4,#dcdcdc 45%,#f6f6f6 85%);box-shadow:0 10px 40px rgba(0,0,0,.12)}}
.ic{{display:block;fill:currentColor;flex:none}}.f{{display:block;background-position:center;background-size:contain;background-repeat:no-repeat;filter:drop-shadow(0 5px 6px rgba(50,45,20,.2))}}.ti{{position:relative;display:grid;place-items:center;border-radius:4px;background:#F1EFE8}}
.wm{{position:relative;font-size:27px;line-height:32px;font-weight:400;letter-spacing:-.01em;padding-left:15px;color:#2F7F22}}.wm b{{font-weight:900}}.wm small{{position:absolute;left:0;top:7px;font-size:8px;line-height:10px;font-weight:800;writing-mode:vertical-rl;transform:rotate(180deg);letter-spacing:.05em}}

/* the phones, 390 by 844 scaled to 290 */
.p{{position:absolute;top:120px;width:312px;height:650px;border-radius:51px;background:#0d0f0d;padding:11px;box-shadow:0 34px 56px -14px rgba(0,0,0,.5),0 6px 16px rgba(0,0,0,.18),inset 0 0 0 1.500px #54585a}}.p1{{left:132px}}.p3{{left:1056px}}
.v{{position:relative;width:290px;height:628px;border-radius:40px;overflow:hidden;background:#fff}}.v>div{{position:absolute;left:0;top:0;width:390px;height:845px;transform:scale(.74359);transform-origin:0 0;background:#fff}}
.sb{{position:absolute;z-index:3;left:0;right:0;top:0;height:50px;display:flex;justify-content:space-between;align-items:center;padding:12px 28px 0 36px;font-size:16.500px;font-weight:800}}
.hm{{position:absolute;z-index:5;left:50%;bottom:8px;width:138px;height:5px;margin-left:-69px;border-radius:3px;background:#fff}}
.hd{{position:absolute;left:20px;right:20px;top:60px;display:flex;justify-content:space-between;align-items:center}}.hd p{{display:flex;align-items:center;gap:5px;font-size:15px;font-weight:700}}
.se{{position:absolute;left:20px;right:20px;top:106px;height:46px;border-radius:4px;background:#F1EFE8;display:flex;align-items:center;gap:10px;padding:0 14px;font-size:16px;color:#6A736C}}
.tb{{position:absolute;left:0;right:0;top:160px;height:44px;display:flex;gap:22px;padding:0 20px;white-space:nowrap;font-size:15.500px;line-height:42px;font-weight:600;color:#6A736C;border-bottom:1px solid #E8E5DC;overflow:hidden}}.tb b{{position:relative;font-weight:800;color:#17251C}}.tb b::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:#3E9B2F}}
.shelf{{position:absolute;left:0;right:0;top:204px;height:170px;background-size:560px auto;background-position:50% 62%;color:#fff}}.shelf::before{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,24,13,.86) 0,rgba(6,24,13,.55) 48%,rgba(6,24,13,.05) 88%)}}.shelf h3{{position:absolute;left:20px;top:44px;font-size:29px;line-height:33px;font-weight:800;letter-spacing:-.015em}}.shelf a{{position:absolute;left:20px;top:120px;display:flex;align-items:center;gap:6px;font-size:15px;line-height:20px;font-weight:700}}
h2{{position:absolute;left:20px;right:20px;top:393px;display:flex;justify-content:space-between;align-items:baseline;font-size:20px;line-height:26px;font-weight:800;letter-spacing:-.01em}}h2 a{{font-size:15px;font-weight:700;color:#2F7F22;letter-spacing:0}}
.gd{{position:absolute;left:20px;right:20px;top:431px;display:grid;grid-template-columns:1fr 1fr;gap:18px 12px}}.pc .ti{{height:150px;padding:0 26px 14px 0}}.pc .ti b{{position:absolute;right:8px;bottom:8px;display:grid;place-items:center;width:38px;height:38px;border-radius:4px;background:#2F7F22;color:#fff}}.pc strong{{display:block;margin-top:9px;font-size:17px;line-height:22px;font-weight:800}}.pc p{{font-size:15.500px;line-height:20px;font-weight:600}}.pc small{{display:block;font-size:14px;line-height:19px;color:#6A736C}}
.go{{position:absolute;z-index:4;left:0;right:0;bottom:0;height:92px;padding:0 20px 24px;background:#103B24;color:#fff;display:flex;align-items:center;gap:12px;font-size:18px;font-weight:800}}.go span{{flex:1}}

/* the order */
.nv{{position:absolute;left:14px;right:20px;top:56px;height:44px;display:flex;align-items:center;justify-content:space-between;font-size:17px;font-weight:800}}
h1{{position:absolute;left:20px;top:114px;font-size:32px;line-height:38px;font-weight:800;letter-spacing:-.02em}}.wh{{position:absolute;left:20px;top:153px;font-size:16px;line-height:22px;color:#6A736C}}
.tl{{position:absolute;left:20px;right:20px;top:196px}}.tl li{{position:relative;display:flex;height:52px;font-size:15.500px;line-height:22px}}.tl time{{width:54px;color:#6A736C;font-weight:600}}.tl i{{position:relative;z-index:1;display:grid;place-items:center;width:22px;height:22px;margin-right:14px;border-radius:50%;background:#fff;box-shadow:inset 0 0 0 2px #CFCDC2;color:#fff}}.tl b{{font-weight:700;font-size:16.500px}}.tl .done i{{background:#2F7F22;box-shadow:none}}.tl .now i{{box-shadow:inset 0 0 0 6px #2F7F22,0 0 0 5px rgba(62,155,47,.18)}}.tl .now b{{font-weight:800}}.tl .next b{{color:#6A736C}}.tl li:not(:last-child)::after{{content:"";position:absolute;left:64px;top:22px;height:30px;width:2px;background:#CFCDC2}}.tl .done::after{{background:#2F7F22!important}}
.tk{{position:absolute;left:20px;right:20px;top:360px;height:186px;border-radius:4px;background:#E9F2E2;padding:16px 18px;font-size:15px;line-height:20px;font-weight:600;color:#3B5A3B}}.tk b{{display:block;font-size:46px;line-height:52px;font-weight:900;letter-spacing:-.02em;color:#103B24}}.tk .bc{{position:absolute;left:18px;right:18px;bottom:18px;width:314px;height:62px;fill:#103B24}}
.it{{position:absolute;left:20px;right:20px;top:566px}}.it p{{display:flex;justify-content:space-between;font-size:17px;line-height:24px;font-weight:800}}.it div.r{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px}}.it .ti{{height:112px;padding:8px 0 0 10px}}.it .ti b{{position:absolute;left:0;top:0;min-width:28px;height:28px;display:grid;place-items:center;border-radius:4px 0;background:#103B24;color:#fff;font-size:14.500px;font-weight:800}}

/* the kiosk, 600 by 904 scaled to 456 */
.k{{position:absolute;left:500px;top:32px;width:500px;height:900px;border-radius:26px;background:linear-gradient(90deg,#d9dcda,#f8f9f8 6%,#f6f7f6 60%,#eceeec 94%,#cdd1ce);box-shadow:0 24px 64px -8px rgba(0,0,0,.42),0 8px 20px rgba(0,0,0,.12),inset 0 0 0 1px rgba(0,0,0,.06),inset 0 2px 0 #fff}}
.s{{position:absolute;left:22px;top:22px;width:456px;height:687px;border-radius:12px;overflow:hidden;box-shadow:0 0 0 7px #101311,0 0 0 8px #3a3f3c}}.s>div{{position:absolute;left:0;top:0;width:600px;height:904px;transform:scale(.76);transform-origin:0 0;background:#fff}}
.kh{{height:76px;padding:0 28px;display:flex;align-items:center;justify-content:space-between;font-size:18px;font-weight:700}}.kh .wm{{font-size:33px;line-height:40px;padding-left:18px}}.kh .wm small{{font-size:9.500px;top:9px}}.kh p{{display:flex;align-items:center;gap:7px}}
.he{{position:relative;height:252px;background:radial-gradient(circle at 76% 46%,#2F7F3E 0,#17512F 34%,#103B24 66%);color:#fff;overflow:hidden}}.he p{{position:absolute;left:28px;top:44px;display:flex;align-items:center;gap:8px;font-size:18px;line-height:24px;font-weight:700;color:#BFE3AE}}.he h3{{position:absolute;left:28px;top:78px;font-size:54px;line-height:60px;font-weight:800;letter-spacing:-.025em}}.he strong{{position:absolute;left:28px;top:154px;font-size:25px;line-height:32px;font-weight:700}}.he .f{{position:absolute;right:34px;top:14px;filter:drop-shadow(0 22px 22px rgba(0,16,6,.55))}}
.kb{{display:flex;justify-content:space-between;align-items:baseline;padding:20px 28px 8px;font-size:25px;line-height:32px;font-weight:800;letter-spacing:-.01em}}.kb span{{font-size:18px;font-weight:600;color:#6A736C;letter-spacing:0}}
.kl{{padding:0 28px}}.kl li{{display:flex;align-items:center;height:92px;border-top:1px solid #E8E5DC}}.kl .ti{{width:72px;height:72px;margin-right:18px}}.kl .f{{filter:drop-shadow(0 3px 3px rgba(50,45,20,.2))}}.kl p{{flex:1;font-size:17px;line-height:23px;color:#6A736C}}.kl p b{{display:block;font-size:21px;line-height:27px;font-weight:800;color:#17251C}}.kl em{{display:flex;align-items:center;justify-content:space-between;width:132px;height:46px;padding:0 13px;border-radius:4px;box-shadow:inset 0 0 0 1.500px #D5D2C7;font-size:20px;font-weight:800}}.kl strong{{width:108px;text-align:right;font-size:21px;font-weight:800}}
.ks{{display:flex;align-items:center;gap:16px;height:76px;margin:10px 28px 0;padding:0 20px;border-radius:4px;background:#F1EFE8;font-size:19px;font-weight:700}}.ks .ic{{color:#2F7F22}}.ks .ic:last-child{{margin-left:auto}}
.py{{position:absolute;left:0;right:0;bottom:0;height:118px;display:flex;background:#103B24;color:#fff}}.py p{{flex:1;padding:20px 0 0 28px;font-size:17px;line-height:22px;font-weight:600;color:#BFE3AE}}.py p b{{display:block;font-size:40px;line-height:50px;font-weight:800;letter-spacing:-.02em;color:#fff}}.py em{{width:222px;display:flex;align-items:center;justify-content:center;gap:14px;background:#58AD3F;color:#07210F;font-size:34px;font-weight:900}}
.eye{{position:absolute;left:36px;top:738px;width:246px;height:52px;border-radius:10px;background:linear-gradient(180deg,#0a0c0b,#20120f 48%,#0d0f0e);box-shadow:inset 0 0 0 1.500px #343a36,inset 0 6px 10px #000,0 1px 0 #fff}}.eye::after{{content:"";position:absolute;left:22px;right:22px;top:25px;height:2px;border-radius:2px;background:#ff5a48;box-shadow:0 0 10px 2px rgba(255,60,40,.6),0 0 26px 7px rgba(255,50,30,.25)}}
.cr{{position:absolute;left:300px;top:738px;width:164px;height:52px;border-radius:10px;background:linear-gradient(180deg,#2a2f2c,#191d1b);box-shadow:0 1px 0 #fff,inset 0 1px 0 #4b524d;color:#E6ECE7;display:flex;align-items:center;justify-content:center;gap:10px;font-size:16px;font-weight:700}}.cr .ic{{transform:rotate(90deg)}}
</style><div class="ci"></div>
<div class="p p1"><div class="v"><div>{bar("9:41")}<div class="hd">{WORD}<p>{ic("map-pin", 18, "fill")}Plaza Indonesia</p></div>
<div class="se">{ic("magnifying-glass", 20)}Search the shop</div><div class="tb"><b>For you</b><span>Fruit</span><span>Vegetables</span><span>Bakery</span><span>Dairy</span></div>
<div class="shelf"><h3>Fresh this<br>morning</h3><a>See all{ic("arrow-right", 16, "bold")}</a></div>
<h2>Frequently bought<a>See all</a></h2><div class="gd">{card("avocado", 84, 104, "Avocado", "Each", "23.000")}{card("tomatoes", 124, 62, "Tomatoes on the vine", "Bunch of three", "19.000")}{card("strawberry", 100, 124, "Strawberries", "Box", "42.000")}{card("bananas", 118, 95, "Bananas", "Bunch", "21.000")}</div>
<div class="go">{ic("barcode", 28)}<span>Shop on the go</span>{ic("arrow-right", 22, "bold")}</div><i class="hm"></i></div></div></div>
<div class="k"><div class="s"><div><div class="kh">{WORD}<p>{ic("map-pin", 21, "fill")}Plaza Indonesia</p></div>
<div class="he"><p>{ic("check-circle", 22, "fill")}Just added</p><h3>Broccoli</h3><strong>IDR 23.000</strong>{food("broccoli", 236, 262)}</div>
<div class="kb">Your basket<span>6 items</span></div><ul class="kl">{row("broccoli", 52, 58, "Broccoli", "23.000 each")}{row("avocado", 46, 56, "Avocado", "23.000 each")}{row("peppers", 58, 58, "Peppers, four", "23.000 a pack")}</ul>
<div class="ks">{ic("barcode", 32)}Scan the next item below{ic("arrow-down", 24, "bold")}</div>
<div class="py"><p>Total<b>IDR 138.000</b></p><em>Pay{ic("arrow-right", 30, "bold")}</em></div></div></div><div class="eye"></div><div class="cr">{ic("wifi-high", 22, "bold")}Tap card</div></div>
<div class="p p3"><div class="v"><div>{bar("9:58")}<div class="nv">{ic("caret-left", 26)}<span>Your order</span>{ic("question", 24)}</div>
<h1>Being prepared</h1><p class="wh">Pick up at Plaza Indonesia</p>
<ol class="tl">{step("done", "9:52", "Paid at the kiosk")}{step("now", "Now", "Being prepared")}{step("next", "Next", "Ready for pick up")}</ol>
<div class="tk">Pick up number<b>P0023</b>{barcode(60)}</div>
<div class="it"><p><span>6 items</span><span>IDR 138.000</span></p><div class="r"><div class="ti">{food("broccoli", 72, 82)}<b>2</b></div><div class="ti">{food("avocado", 64, 78)}<b>2</b></div><div class="ti">{food("peppers", 74, 74)}<b>2</b></div></div></div>
<div class="go">{ic("map-pin", 26, "fill")}<span>Find the counter</span>{ic("arrow-right", 22, "bold")}</div><i class="hm"></i></div></div></div>"""
with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "g.html"; f.write_text(page)
    js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1500,height:840},deviceScaleFactor:2});await p.goto('file://" + str(f) + "');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:'" + str(HERE / "shots/foodhall.jpg") + "',quality:90,type:'jpeg'});await b.close()})()"
    subprocess.run(["node", "-e", js], check=True)
