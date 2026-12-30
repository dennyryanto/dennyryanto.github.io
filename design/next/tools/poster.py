"""The poster of "Night Train", the made-up film in the MATA2 picture: painted here in code, so nothing in it belongs to anyone else.
The sky, the moon, the mountains, the mist and the forest are drawn with numpy; the train and the viaduct are an SVG on top.

    python3 tools/poster.py            # writes shots/night-train.jpg (1280 x 1920), used by tools/mata2.py"""
import math, pathlib, random, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates
HERE = pathlib.Path(__file__).resolve().parent.parent
W, H = 1280, 1920          # the poster is 320 x 480 units, 4 pixels to a unit
U = 4
rng = np.random.default_rng(7); random.seed(7)
C = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255
Y, X = np.mgrid[0:H, 0:W].astype(float)


def field(n, beta, seed):
    """smooth random hills that tile: noise with a falling spectrum, from -1 to 1"""
    r = np.random.default_rng(seed); f = np.hypot(*np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n))); f[0, 0] = 1
    z = np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n))) * f ** (-beta / 2)).real; z -= z.mean(); return z / (2.6 * z.std())


def stops(t, *s):
    t = np.clip(t, 0, 1); p = [a for a, _ in s]
    return np.stack([np.interp(t, p, [C(c)[k] for _, c in s]) for k in range(3)], -1)


def over(img, col, a): return img * (1 - a[..., None]) + col * a[..., None]


# ---- sky, stars, moon
img = stops(Y / (H * .74), (0, "#070D1C"), (.26, "#10233F"), (.5, "#25476A"), (.68, "#6E6A83"), (.8, "#C07A62"), (.9, "#EDA868"), (1, "#F7CB8E"))
cl = field(2048, 3.0, 3)
band = np.exp(-(((X - 250) * .8 + (Y - 300) * .62) / 190) ** 2) * np.clip(1 - Y / 1000, 0, 1)          # a band of the milky way
img += band[..., None] * (.5 + .7 * cl[:H, :W, None]) * C("#6F86B8") * .34
st = np.zeros((H, W))
for _ in range(1500):
    x, y = rng.integers(0, W), int(rng.beta(1, 1.7) * 1050); st[y, x] += rng.random() ** 5 * 3.4 + .16
for _ in range(1300):
    x, y = int(rng.normal(250, 330)), int(rng.normal(300, 260))
    if 0 <= x < W and 0 <= y < H and band[y, x] > .2: st[y, x] += rng.random() * .5
img += (gaussian_filter(st, .75) * 3.2 + gaussian_filter(np.where(st > 1.6, st, 0), 5) * 14)[..., None] * C("#E8F0FF") * np.clip(1 - Y / 1120, 0, 1)[..., None]
mx, my, mr = 832, 640, 236
d = np.hypot(X - mx, Y - my)
for r, a in ((900, .20), (430, .30), (285, .34)): img = 1 - (1 - np.clip(img, 0, 1)) * (1 - np.exp(-(np.maximum(d - mr * .8, 0) / r) ** 2 * 3)[..., None] * a * C("#FFE2B0"))
tex = field(1024, 2.6, 21)[:560, :560]; fine = field(1024, 1.5, 22)[:560, :560]
yy, xx = np.mgrid[-280:280, -280:280] / mr; rr = np.hypot(xx, yy); zz = np.sqrt(np.clip(1 - rr ** 2, 0, 1))
moon = .93 - .20 * np.clip(tex * 2.1, -.2, 1) + .035 * fine
for _ in range(150):                                     # craters: a dark bowl, a light rim toward the light
    a, q, s = rng.random() * 6.28, math.sqrt(rng.random()) * .94, .012 + .075 * rng.random() ** 3.2
    cx, cy = q * math.cos(a), q * math.sin(a); k = np.hypot((xx - cx) / max(.35, math.sqrt(1 - q * q * .85)) if abs(cx) > abs(cy) else xx - cx, yy - cy) / s
    moon += (-.13 * np.exp(-(k * 1.25) ** 4) + .12 * np.exp(-((k - 1) / .22) ** 2) * (1 + .8 * ((xx - cx) - (yy - cy)) / s / 1.5)) * min(1, .45 + s * 9)
for q, s in (((-.18, .58), .07), ((.42, -.2), .045)):    # two young craters with rays
    k = np.hypot(xx - q[0], yy - q[1]); t = np.arctan2(yy - q[1], xx - q[0]); moon += .10 * np.exp(-k / (s * 5)) * (np.sin(t * 11 + q[0] * 9) * .5 + .5) ** 2
moon *= .70 + .30 * zz ** .55
mc = stops(np.clip(moon, 0, 1), (0, "#6B5A4C"), (.45, "#B79A78"), (.75, "#F0D3A2"), (1, "#FFF6E0"))
ma = np.clip((1 - rr) * mr / 1.6, 0, 1); s = np.s_[my - 280:my + 280, mx - 280:mx + 280]; img[s] = over(img[s], mc, ma)


def clouds(y0, h, dens, col, seed, amp):
    n = field(2048, 3.1, seed); v = map_coordinates(n, [(Y * 3.4) % 2048, (X * .72 + seed * 90) % 2048], order=1, mode="wrap")
    a = np.clip((v + dens) * 1.7, 0, 1) * np.exp(-((Y - y0) / h) ** 2); return over(img, col, a * amp)


img = clouds(770, 90, .12, C("#4B4E6C"), 31, .72); img = clouds(735, 40, .0, C("#F6D3A4"), 32, .42)
img = clouds(985, 130, .22, C("#9A6A72"), 33, .6); img = clouds(1090, 80, .2, C("#F4B27C"), 34, .55); img = clouds(300, 120, -.05, C("#2B4668"), 35, .5)
img = np.clip(img, 0, 1)

# ---- mountains: a height map seen from the valley, near rows first, lit from the moon's side
N = 2048; big, mid, det = field(N, 3.3, 41), field(N, 2.7, 42), field(N, 2.0, 43)
hm = gaussian_filter((1 - np.abs(big) * 1.7) * .52 + (1 - np.abs(mid) * 1.9) * .36 + det * .12, 1.1, mode="wrap")
SC = 230          # how much of the noise one unit of ground covers


def range_(img, z0, z1, peaks, lift, fog, foga, seed, snow):
    """one range between two distances; peaks: (where across, how wide, how high)"""
    top = np.full(W, float(H)); rows = np.arange(H)[:, None]; steps = 900; prev = None; dz = (z1 - z0) / steps; hi = max(p[2] for p in peaks)
    for i in range(steps):
        z = z0 + dz * i; u = np.arange(W) / W; k = i / steps
        env = sum(h * np.exp(-np.abs((u - c) / w) ** 1.25) for c, w, h in peaks) * np.sin(math.pi * min(1, k * 1.02)) ** .9
        mi = [(z * SC * 1.5 + seed * 311) % N * np.ones(W), ((u - .5) * z * SC + seed * 173) % N]
        g = lambda m: map_coordinates(m, mi, order=1, mode="grid-wrap")
        hh = env * (.42 + .66 * g(hm)); dx = np.gradient(hh) * W / z; dd = np.zeros(W) if prev is None else (hh - prev) / dz; prev = hh
        y = lift - hh / z * 1500
        if not (y < top).any(): continue
        nx, nz = dx * .42, dd * .30; ln = np.sqrt(nx ** 2 + nz ** 2 + 1); l = np.clip((-nx * .74 + nz * .38 + .46) / ln, 0, 1) ** .9; n = g(det)
        sn = np.clip((hh / hi - snow + n * .22) * 6, 0, 1) * np.clip((1 / ln - .24 + n * .12) * 7, 0, 1)
        rock = stops(l + n * .10, (0, "#0B1222"), (.35, "#232D46"), (.7, "#5C5F77"), (1, "#B59A8A")); ice = stops(l + n * .04, (0, "#2B4166"), (.35, "#6A84AC"), (.65, "#CFD8E4"), (1, "#FFF3DC"))
        col = rock * (1 - sn[:, None]) + ice * sn[:, None]
        m = (rows >= y) & (rows < top); yy_, xx_ = np.nonzero(m)
        if len(yy_): img[yy_, xx_] = col[xx_]
        top = np.minimum(top, y)
    sky = np.clip(Y - top[None], 0, 1); a = np.clip((Y - top[None]) / (lift - top.min()) * foga[1] + foga[0], 0, 1) * sky
    return over(img, C(fog), a ** 1.25)


img = range_(img, 2.6, 3.6, [(.04, .2, .82), (.55, .16, .62), (.98, .24, .92)], 1330, "#D58F72", (.34, .75), 3, .50)
img = range_(img, 1.5, 2.3, [(.33, .25, .92), (.80, .17, .50), (1.05, .15, .56), (-.05, .16, .52)], 1400, "#8F6A78", (.10, .92), 8, .42)
img = range_(img, .8, 1.25, [(-.02, .26, .26), (.46, .24, .13), (1.0, .3, .30)], 1470, "#47506C", (.12, .8), 12, 1.2)


def pines(img, base, h0, h1, count, col, rim, fog, seed, edge=None, sharp=0):
    """a row of conifers: a trunk and whorls of drooping branches, with moonlight on the side toward the moon"""
    r = random.Random(seed); S = 2; a = Image.new("L", (W * S, H * S), 0); b = Image.new("L", (W * S, H * S), 0); da, db = ImageDraw.Draw(a), ImageDraw.Draw(b)
    for _ in range(count):
        x = r.random() * W if edge is None else (r.random() ** 1.7 * edge if r.random() < .5 else W - r.random() ** 1.7 * edge)
        near = 1 if edge is None else 1.25 - .75 * min(x, W - x) / edge
        h = (h0 + (h1 - h0) * r.random()) * near; y = base(x) + r.random() * 14; w = h * r.uniform(.17, .23); n = max(6, int(h / 11)) if h < 200 else int(h / 9); lean = r.uniform(-.012, .012) * h
        da.polygon([((x + lean) * S, (y - h) * S), ((x - h * .012) * S, (y + 30) * S), ((x + h * .012) * S, (y + 30) * S)], fill=255)
        for k in range(n):
            t = (k + .6) / n; cy = y - h + h * t * .95; bw = w * t ** .85 * r.uniform(.72, 1.12); cx = x + lean * (1 - t); th = h / n * 1.5
            for sd in (-1, 1):
                q = bw * r.uniform(.8, 1.12); pts = [(cx, cy - th * .75)]
                for j in range(1, 5): pts += [(cx + sd * q * j / 4, cy + th * .34 * (j / 4) ** 1.5 + r.uniform(-1, 1)), (cx + sd * q * (j / 4 - .1), cy + th * (.55 * j / 4 + .2) + r.uniform(0, 3))]
                pts.append((cx, cy + th * .45)); da.polygon([(px * S, py * S) for px, py in pts], fill=255)
                if (sd > 0) == (x < mx): db.line([(px * S, py * S) for px, py in pts[1:-1:2]], fill=r.randint(90, 220), width=S + 1) if h < 200 or r.random() < .45 else None
    g = lambda m: np.asarray(m.resize((W, H), Image.LANCZOS), float) / 255
    A, B = g(a), g(b) * g(a); img = over(img, C(col), A); img = over(img, C(rim), B * .6)
    if fog: img = over(img, C(fog[0]), A * np.clip((Y - fog[1]) / fog[2], 0, 1) * fog[3])
    return img


def mist(img, y0, h, col, amp, seed):
    n = field(2048, 3.0, seed); v = map_coordinates(n, [(Y * 2.2) % 2048, (X * .8 + seed * 55) % 2048], order=1, mode="wrap")
    return over(img, C(col), np.clip(np.exp(-((Y - y0) / h) ** 2) * (.66 + v * .75), 0, 1) * amp)


hill = lambda a, b, c, d: (lambda x: a + b * math.sin(x / W * c + d) + 7 * math.sin(x / 47 + d))
img = mist(img, 1390, 70, "#D9A184", .62, 51)
img = pines(img, hill(1435, 22, 5, 0), 44, 74, 210, "#2C3550", "#A58F92", ("#8F7480", 1395, 90, .55), 1)
img = mist(img, 1455, 52, "#A98288", .6, 52)
img = pines(img, hill(1500, 24, 4, 2), 74, 120, 150, "#171F34", "#9F8C8E", ("#5D5870", 1450, 130, .5), 2)
img = mist(img, 1560, 60, "#6C647C", .55, 53)

# ---- smoke: puffs that grow and drift back from the chimney, warm below, moonlit on top
sx, sy = 259 * U, 334 * U; sm = np.zeros((H, W)); lit = np.zeros((H, W)); tn = field(1024, 2.4, 61)
r = random.Random(5)
for i in range(330):
    t = (i / 330) ** .8; x = sx - t * 1060 + r.gauss(0, 2.5 + 30 * t); y = sy - 4 - 230 * t ** .62 + 60 * math.sin(t * 5.2) * t + r.gauss(0, 2 + 33 * t); q = 10 + 78 * t ** .8 * r.uniform(.6, 1.15)
    x0, x1, y0, y1 = [int(v) for v in (max(0, x - q * 2), min(W, x + q * 2), max(0, y - q * 2), min(H, y + q * 2))]
    if x1 <= x0: continue
    s = np.s_[y0:y1, x0:x1]; k = np.hypot(X[s] - x, Y[s] - y) / q + tn[(Y[s] * 2.1 + i * 7).astype(int) % 1024, (X[s] * 2.1 + i * 13).astype(int) % 1024] * .55
    a = np.clip(1.25 - k, 0, 1) ** .9 * (.62 - .42 * t); sh = np.clip(.5 + ((X[s] - x) * .45 - (Y[s] - y) * .8) / q * .55, 0, 1)
    lit[s] = lit[s] * (1 - a) + sh * a; sm[s] = 1 - (1 - sm[s]) * (1 - a)
img = over(img, stops(lit / np.maximum(sm, 1e-3), (0, "#3B3C55"), (.4, "#7F7588"), (.75, "#DDBFA4"), (1, "#FFF0D6")), np.clip(sm, 0, 1) * .93)

# ---- in front of the viaduct: mist in the valley and the near trees
fg = np.zeros((H, W, 3)); solid = lambda im: im
def layer(f):
    k = f(np.zeros((H, W, 3))), f(np.ones((H, W, 3))); a = np.clip(1 - (k[1] - k[0]).mean(-1), 0, 1); return np.dstack([np.where(a[..., None] > 1e-3, k[0] / np.maximum(a[..., None], 1e-3), 0), a])
front = layer(lambda im: pines(mist(mist(im, 1840, 130, "#55506A", .8, 71), 1700, 60, "#86707F", .34, 72), lambda x: 1935, 330, 560, 34, "#080C17", "#4F516A", None, 9, 330))
save = lambda a, p: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype("uint8")).save(p)

# ---- the train and the viaduct
RAIL = 372
def stone():
    r = random.Random(3); o = []; pw, sp = 15, 62; tops = RAIL + 12
    clip = "".join(f'M{x} {tops + 4}h{sp}V480h-{pw / 2}V{tops + 44}a{(sp - pw) / 2} {(sp - pw) / 2} 0 0 0 -{sp - pw} 0V480h-{pw / 2}z' for x in range(-40, 340, sp))
    o.append(f'<clipPath id="vc"><path d="{clip}"/></clipPath>'); o.append(f'<g clip-path="url(#vc)"><rect x="-10" y="{tops}" width="340" height="110" fill="#2A2F45"/>')
    y = tops
    while y < 480:
        x = -14 - r.random() * 6; hh = 3.4
        while x < 325:
            w = r.uniform(5, 9.5); c = r.choice(["#343A53", "#2D334A", "#3C4159", "#272C41", "#454660", "#31364E"]); o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w - .5:.1f}" height="{hh - .5}" rx=".5" fill="{c}"/><path d="M{x:.1f} {y + .2:.1f}h{w - .8:.1f}" stroke="#8C829A" stroke-opacity="{r.uniform(.08, .4):.2f}" stroke-width=".35"/>'); x += w
        y += hh
    o.append('</g>')
    for x in range(-40, 340, sp):                          # the ring of each arch, its inner side, and a pilaster with moonlight on its right edge
        cx, R, cy = x + sp / 2, (sp - pw) / 2, tops + 44
        o.append(f'<path d="M{cx - R} 480V{cy}a{R} {R} 0 0 1 {2 * R} 0V480h-3.600V{cy}a{R - 3.6} {R - 3.6} 0 0 0 -{2 * R - 7.2} 0V480z" fill="#151A2B"/><path d="M{cx - R} 480V{cy}a{R} {R} 0 0 1 {R * .5} -{R * .866}" stroke="#A8958F" stroke-width=".7" fill="none" opacity=".65"/>')
        for k in range(13):
            a = math.pi * (k + .5) / 13; c, s_ = math.cos(a), math.sin(a); t = a - math.pi / 26 * .86, a + math.pi / 26 * .86; q = [(R + .2, t[0]), (R + 4.6, t[0]), (R + 4.6, t[1]), (R + .2, t[1])]
            o.append('<path d="M' + "L".join(f"{cx + m * math.cos(z):.2f} {cy - m * math.sin(z):.2f}" for m, z in q) + f'z" fill="{r.choice(["#4A4C66", "#424660", "#54536B"])}"/>')
        px = x - pw / 2 + 2.5; o.append(f'<rect x="{px}" y="{tops}" width="{pw - 5}" height="100" fill="#3A3F58" opacity=".55"/><rect x="{px + pw - 5.700}" y="{tops}" width=".8" height="100" fill="#C9AD96" opacity=".5"/><rect x="{px}" y="{tops}" width="1.500" height="100" fill="#0D111E" opacity=".5"/>')
    o.append(f'<rect x="-5" y="{RAIL + 1.6}" width="330" height="4.400" fill="#4B4E68"/><rect x="-5" y="{RAIL + 1.6}" width="330" height=".7" fill="#D7BBA0" opacity=".85"/><rect x="-5" y="{RAIL + 6}" width="330" height="6.500" fill="#2F344B"/>')
    o += [f'<rect x="{x}" y="{RAIL + 6.4}" width="2.400" height="3.600" fill="#5A5B74"/><rect x="{x}" y="{RAIL + 9.4}" width="2.400" height=".7" fill="#0F1322"/>' for x in range(-4, 325, 5)]
    o += [f'<rect x="{x}" y="{RAIL - 7}" width=".8" height="9" fill="#121728"/>' for x in range(2, 325, 12) if x > 268]; o.append(f'<path d="M268 {RAIL - 6.6}h60M268 {RAIL - 3.6}h60" stroke="#121728" stroke-width=".7"/>')
    return "".join(o)


def wheel(cx, rad, spokes, rod=False):
    cy = RAIL - rad; s = "".join(f'<path d="M{cx} {cy}L{cx + (rad - 1) * math.cos(a):.2f} {cy + (rad - 1) * math.sin(a):.2f}"/>' for a in (2 * math.pi * k / spokes + .2 for k in range(spokes)))
    return f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="#080A12"/><g stroke="#6A2A26" stroke-width=".55">{s}</g><circle cx="{cx}" cy="{cy}" r="{rad - .7}" fill="none" stroke="#7E332C" stroke-width=".9"/><circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#B9B0B4" stroke-width=".4"/><path d="M{cx} {cy - rad}a{rad} {rad} 0 0 1 {rad} {rad}" fill="none" stroke="#FFE3B8" stroke-width=".5"/><circle cx="{cx}" cy="{cy}" r="1.300" fill="#A88A60"/>'


def coach(x, n=7):
    w, t = 88, RAIL - 33; o = [f'<path d="M{x} {t + 5}q1-5 8-5h{w - 16}q7 0 8 5z" fill="url(#roof)"/><path d="M{x + 5} {t + .8}q2-.6 5-.6h{w - 20}q3 0 5 .6" stroke="#FFE6C0" stroke-width=".6" fill="none"/>']
    o += [f'<rect x="{x + 12 + k * 16}" y="{t - 1.800}" width="5" height="2.200" rx=".6" fill="#2C3046"/>' for k in range(5)]
    o.append(f'<rect x="{x}" y="{t + 5}" width="{w}" height="21" fill="url(#body)"/><rect x="{x}" y="{t + 5}" width="{w}" height="1" fill="#0A0D18"/><rect x="{x}" y="{t + 18}" width="{w}" height=".55" fill="#D9B07C"/><rect x="{x}" y="{t + 24.600}" width="{w}" height=".55" fill="#D9B07C"/>')
    for k in range(n):
        q = x + 9.500 + k * 10.3; o.append(f'<rect x="{q - .7}" y="{t + 7.300}" width="8.700" height="9.700" rx="1.200" fill="#C99F69"/><rect x="{q}" y="{t + 8}" width="7.300" height="8.300" rx=".8" fill="url(#win)"/><path d="M{q} {t + 8}h2.200q.2 4-1.600 7.200h-.6zM{q + 7.3} {t + 8}h-2.200q-.2 4 1.600 7.200h.6z" fill="#A2452F" opacity=".9"/><path d="M{q + 2.4} {t + 13.500}h2.500l-.6-1.900h-1.300z" fill="#FFF7DC"/><rect x="{q + 3.4}" y="{t + 13.500}" width=".5" height="2.800" fill="#6B4327"/><path d="M{q} {t + 10.200}h7.300" stroke="#7E5631" stroke-width=".35"/>')
        o.append(f'<path d="M{q} {RAIL + 3.4}l-1.600 6h10.500l-1.600-6z" fill="#FFC776" opacity=".13"/>')
    o.append(f'<rect x="{x + 1.500}" y="{t + 7}" width="5.300" height="17.200" rx=".6" fill="#241A24" stroke="#D9B07C" stroke-width=".3"/><rect x="{x + 2.700}" y="{t + 8.300}" width="2.900" height="6" rx=".5" fill="url(#win)"/><rect x="{x + w - 6.8}" y="{t + 7}" width="5.300" height="17.200" rx=".6" fill="#241A24" stroke="#D9B07C" stroke-width=".3"/><rect x="{x + w - 5.6}" y="{t + 8.300}" width="2.900" height="6" rx=".5" fill="url(#win)"/>')
    o.append(f'<rect x="{x + 1}" y="{t + 26}" width="{w - 2}" height="2.200" fill="#0B0E18"/><path d="M{x + 28} {t + 28.200}l5 2.600h{w - 66}l5-2.600" stroke="#23283C" stroke-width=".8" fill="none"/>')
    for b in (x + 13, x + w - 13): o.append(f'<rect x="{b - 9}" y="{RAIL - 5.4}" width="18" height="2.600" rx=".8" fill="#1A1F30"/>' + "".join(wheel(b + k, 3.200, 8) for k in (-5.500, 5.500)))
    return "".join(o) + f'<rect x="{x + w}" y="{RAIL - 26}" width="3" height="20" fill="#0A0D17"/>'


def loco(x):
    """a steam engine of no real class, 104 units long, nose to the right"""
    b = RAIL; o = [coach.__name__ and ""]
    o.append(f'<path d="M{x} {b - 24}h30v18h-30z" fill="url(#body)"/><path d="M{x + 1} {b - 24}q3-5 8-4.200 4-2.600 8-.6 5-2 8 .6 4 0 4.500 4.200z" fill="#0B0D15"/><path d="M{x + 3} {b - 26.500}q4-2.500 8-1.500 5-2 9 0 4-.6 6 1.500" stroke="#8D8390" stroke-width=".5" fill="none"/><rect x="{x + 2}" y="{b - 21.500}" width="26" height="13" fill="none" stroke="#D9B07C" stroke-width=".45"/>' + "".join(wheel(x + q, 3.500, 8) for q in (5.500, 15, 24.500)))
    c = x + 32; o.append(f'<path d="M{c - 1.500} {b - 37}q11-3.400 24 0v1.700h-24z" fill="url(#roof)"/><path d="M{c} {b - 37.300}q10-2.500 21 0" stroke="#FFE6C0" stroke-width=".5" fill="none"/><path d="M{c} {b - 35.500}h20v27h-20z" fill="url(#body)"/><rect x="{c + 2.500}" y="{b - 33}" width="6.500" height="8.500" rx="1" fill="url(#fire)"/><rect x="{c + 11}" y="{b - 33}" width="6.500" height="8.500" rx="1" fill="url(#fire)"/><rect x="{c + 2}" y="{b - 22}" width="16" height="10.500" fill="none" stroke="#D9B07C" stroke-width=".45"/><path d="M{c + 5} {b - 15.800}h10M{c + 6} {b - 18}h8" stroke="#D9B07C" stroke-width=".8"/>')
    d = c + 20; o.append(f'<rect x="{d}" y="{b - 30}" width="46" height="16.500" fill="url(#boil)"/><rect x="{d + 38}" y="{b - 30.800}" width="12" height="18" rx="1.500" fill="url(#boil2)"/>')
    o += [f'<rect x="{d + q}" y="{b - 30.200}" width="1" height="16.800" fill="#C79A5F"/><rect x="{d + q}" y="{b - 29}" width="1" height="2" fill="#FFF0CF"/>' for q in (6, 16, 27, 37)]
    o.append(f'<path d="M{d + 9} {b - 30}q.3-5 4-5t4 5z" fill="#C79A5F"/><path d="M{d + 13} {b - 34.500}q2.500.2 3 3.500" stroke="#FFF3D6" stroke-width=".6" fill="none"/><path d="M{d + 21} {b - 30}q.2-3.800 3-3.800t3 3.800z" fill="#1C2134"/><path d="M{d + 24} {b - 33.500}q1.800.3 2.200 2.600" stroke="#DCC7B4" stroke-width=".45" fill="none"/><rect x="{d + 31.600}" y="{b - 33.500}" width="1.200" height="3.500" fill="#C79A5F"/><rect x="{d + 33.600}" y="{b - 32.500}" width="1" height="2.500" fill="#C79A5F"/>')
    o.append(f'<path d="M{d + 41} {b - 30.500}l-.8-8.500h7.600l-.8 8.500z" fill="#10131F"/><rect x="{d + 39.300}" y="{b - 40.300}" width="9.400" height="1.800" rx=".7" fill="#C79A5F"/><path d="M{d + 46.500} {b - 38.500}l-.7 7.600" stroke="#E7CDB0" stroke-width=".55"/>')
    o.append(f'<path d="M{d} {b - 27.500}h38" stroke="#D8C6BC" stroke-width=".45"/><path d="M{d + 50} {b - 30}q3.200 0 3.200 8.500t-3.200 8.500z" fill="#181C2B"/><path d="M{d + 50.500} {b - 29}q2.100 1 2.100 7.500" stroke="#FFEBCB" stroke-width=".5" fill="none"/>')
    o.append(f'<rect x="{d - 2}" y="{b - 14}" width="58" height="1.600" fill="#5C2622"/><rect x="{d - 2}" y="{b - 14}" width="58" height=".45" fill="#E8B98A"/>')
    o.append("".join(wheel(d + q, 6.300, 12) for q in (3, 16.500, 30)) + wheel(d + 45, 3.400, 8) + wheel(c + 6, 3.400, 8))
    o.append(f'<rect x="{d + 38}" y="{b - 12}" width="13" height="6" rx="1" fill="url(#boil2)" stroke="#C79A5F" stroke-width=".35"/><path d="M{d + 3} {b - 4.300}h27M{d + 30} {b - 4.300}L{d + 40} {b - 9}" stroke="#D8D2D2" stroke-width="1.100"/><path d="M{d + 3} {b - 4.600}h27" stroke="#FFF" stroke-width=".3"/>')
    o.append(f'<path d="M{d + 52} {b - 12.600}h5v7h-3zM{d + 53} {b - 6}l7 4.700h-9z" fill="#5C2622"/><path d="M{d + 54} {b - 5}l4.500 3.200M{d + 53} {b - 3.800}l2.500 2" stroke="#E8B98A" stroke-width=".4"/><rect x="{d + 57}" y="{b - 11.400}" width="1.600" height="3.200" rx=".6" fill="#8E8792"/>')
    o.append(f'<circle cx="{d + 53}" cy="{b - 32.300}" r="2.700" fill="#C79A5F"/><circle cx="{d + 54}" cy="{b - 32.300}" r="2" fill="#FFFBEA"/>')
    return "".join(o), d + 54


L, lx = loco(163)
beam = f'<path d="M{lx} {RAIL - 33.500}L330 {RAIL - 62}V{RAIL - 4}L{lx} {RAIL - 31}z" fill="url(#beam)"/><circle cx="{lx}" cy="{RAIL - 32.300}" r="24" fill="url(#hal)"/><circle cx="{lx}" cy="{RAIL - 32.300}" r="7" fill="url(#hal)"/>'
lg = lambda i, *s, v=1: f'<linearGradient id="{i}" x1="0" y1="0" x2="{1 - v}" y2="{v}">' + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in s) + "</linearGradient>"
defs = lg("roof", (0, "#C9AE9A"), (.35, "#5A5A72"), (1, "#1B2033")) + lg("body", (0, "#4A2230"), (.5, "#35192A"), (1, "#1C1020")) + lg("win", (0, "#FFD88F"), (.6, "#FFC064"), (1, "#E8923F")) + lg("fire", (0, "#FFB75A"), (1, "#F0672A")) + lg("boil", (0, "#0E1120"), (.12, "#C7B2A4"), (.26, "#4A4E66"), (.6, "#171B2B"), (1, "#0A0C15")) + lg("boil2", (0, "#141827"), (.14, "#DCC2AC"), (.3, "#3A3E55"), (.7, "#10131F"), (1, "#080A12"))
defs += '<linearGradient id="beam"><stop stop-color="#FFEFC4" stop-opacity=".72"/><stop offset="1" stop-color="#FFEFC4" stop-opacity=".06"/></linearGradient><radialGradient id="hal"><stop stop-color="#FFF6DC" stop-opacity=".95"/><stop offset=".3" stop-color="#FFE3A6" stop-opacity=".35"/><stop offset="1" stop-color="#FFE3A6" stop-opacity="0"/></radialGradient>'
svg = f'<svg viewBox="0 0 320 480" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>{stone()}<path d="M-5 {RAIL + .8}h330" stroke="#0B0E18" stroke-width="1.800"/><path d="M-5 {RAIL + .3}h330" stroke="#EAD2B4" stroke-width=".5"/>{coach(-19)}{coach(72)}{L}{beam}</svg>'

with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t); save(img, t / "a.png"); save(front, t / "b.png")
    (t / "p.html").write_text(f'<style>*{{margin:0}}body{{width:640px;height:960px;overflow:hidden;position:relative;background:#000}}img,svg{{position:absolute;inset:0;width:640px;height:960px;display:block}}</style><img src="a.png">{svg}<img src="b.png">')
    subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:640,height:960},deviceScaleFactor:2});await p.goto('file://" + str(t / "p.html") + "');await p.waitForTimeout(300);await p.screenshot({path:'" + str(t / "c.png") + "'});await b.close()})()"], check=True)
    f = np.asarray(Image.open(t / "c.png").convert("RGB"), float) / 255
glow = np.stack([gaussian_filter(np.clip(f[..., k] - .62, 0, 1), 16) for k in range(3)], -1); f = 1 - (1 - f) * (1 - glow * .55)          # light spills a little
f += rng.normal(0, .013, (H, W, 1)); f = np.clip(f, 0, 1); save(f, HERE / "shots/night-train.jpg")
