# 高品質版の共通部品（描画・動き・文字）
import os, math, cv2, cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1920, 1080, 30
FD = 'fonts/'
FN = {'gothic': FD + 'DelaGothicOne-Regular.ttf', 'mincho': FD + 'ShipporiMincho-ExtraBold.ttf', 'pop': FD + 'PottaOne-Regular.ttf',
      'maru': FD + 'ZenMaruGothic-Black.ttf', 'round': FD + 'MPLUSRounded1c-Black.ttf', 'hand': FD + 'YuseiMagic-Regular.ttf'}
_f = {}
def F(name, px):
    k = (name, px)
    if k not in _f: _f[k] = ImageFont.truetype(FN[name], px)
    return _f[k]
# 色
INK, PAPER, RED, BLOOD, PINK, ROSE, CREAM, YEL, MINT, GREEN, NAVY = (18, 16, 24), (247, 240, 226), (222, 36, 54), (120, 8, 24), (255, 150, 190), (242, 84, 140), (255, 243, 224), (255, 214, 64), (150, 224, 190), (110, 190, 70), (26, 28, 48)
WHITE = (255, 255, 255)
# 動き
cl = lambda x, a=0., b=1.: max(a, min(b, x))
def eo(x): x = cl(x); return 1 - (1 - x) ** 3
def eio(x): x = cl(x); return x * x * (3 - 2 * x)
CALM = float(os.environ.get('CALM', 0))   # 1=ゆっくりモード（12/31 ユーザー「テンポが早すぎて疲れる」）
def back(x, s=.7 if CALM else 1.9): x = cl(x) - 1; return x * x * ((s + 1) * x + s) + 1
def P(t, t0, d): return cl((t - t0) / (d * (1.8 if CALM else 1)))
def lerp(a, b, k): return a + (b - a) * k
# キャッシュ
_c = {}
def memo(key, fn):
    if key not in _c:
        if len(_c) > 420: 
            for k in list(_c)[:120]: del _c[k]
        _c[key] = fn()
    return _c[key]
def bgra(im): a = np.array(im.convert('RGBA')); return a[:, :, [2, 1, 0, 3]].copy()
def surf(w, h): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)
def arr(s):
    s.flush(); a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).copy()
    al = a[:, :, 3:4].astype(np.float32); a[:, :, :3] = np.clip(a[:, :, :3] * 255. / np.maximum(al, 1), 0, 255).astype(np.uint8); return a
def rgb(c, col, a=1.): c.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, a)
def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def fill(c, col, a=1., ol=None, lw=6):
    rgb(c, col, a)
    if ol is None: c.fill()
    else: c.fill_preserve(); rgb(c, ol); c.set_line_width(lw); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
def poly(c, pts):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
def shape(key, w, h, fn):  # cairo で描いた部品をキャッシュ
    def mk(): s, c = surf(w, h); fn(c); return arr(s)
    return memo(('shape', key), mk)
# 合成
def blend(d, s, x, y, a=1.):
    h, w = s.shape[:2]; x, y = int(round(x)), int(round(y)); x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, d.shape[1]), min(y + h, d.shape[0])
    if x1 <= x0 or y1 <= y0 or a <= .003: return
    s = s[y0 - y:y1 - y, x0 - x:x1 - x]; r = d[y0:y1, x0:x1]
    if s.shape[2] == 3:
        if a >= .997: r[:] = s
        else: cv2.addWeighted(s, a, r, 1 - a, 0, r)
        return
    al = s[:, :, 3]
    if a < .997: al = cv2.convertScaleAbs(al, alpha=a)
    al3 = cv2.merge((al, al, al)); inv = 255 - al3
    r[:] = cv2.add(cv2.multiply(s[:, :, :3], al3, scale=1 / 255.), cv2.multiply(r, inv, scale=1 / 255.))
def put(d, s, cx, cy, sc=1., rot=0., a=1., sx=1., sy=1., ay=.5, ax=.5):  # 中心指定・拡大・回転
    if a <= .003 or sc * abs(sx) < .01 or sc * abs(sy) < .01: return
    h, w = s.shape[:2]
    if abs(sc * sx - 1) < 1e-3 and abs(sc * sy - 1) < 1e-3 and abs(rot) < 1e-3: return blend(d, s, cx - w * ax, cy - h * ay, a)
    r = math.radians(rot); co, si = math.cos(r), math.sin(r); kx, ky = sc * sx, sc * sy
    M = np.array([[co * kx, -si * ky], [si * kx, co * ky]]); o = np.array([w * ax, h * ay])
    cor = np.array([[0, 0], [w, 0], [w, h], [0, h]], float) - o; q = cor @ M.T; mn = np.floor(q.min(0)) - 1; mx = np.ceil(q.max(0)) + 1
    X0, Y0 = int(max(cx + mn[0], 0)), int(max(cy + mn[1], 0)); X1, Y1 = int(min(cx + mx[0], d.shape[1])), int(min(cy + mx[1], d.shape[0]))
    if X1 <= X0 or Y1 <= Y0: return
    tr = np.array([cx - X0, cy - Y0]) - M @ o
    if s.shape[2] == 3: s = np.dstack([s, np.full((h, w), 255, np.uint8)])
    im = cv2.warpAffine(s, np.hstack([M, tr[:, None]]), (X1 - X0, Y1 - Y0), flags=cv2.INTER_AREA if min(kx, ky) < .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(*[int(v) for v in s[h // 2, w // 2, :3]], 0) if False else (0, 0, 0, 0))
    blend(d, im, X0, Y0, a)
# 文字
EC = {'w': WHITE, 'y': YEL, 'r': (255, 96, 100)}
def segs(t):
    o, cur = [], 'w'
    for ch in t:
        if ch in '【《': cur = 'y' if ch == '【' else 'r'
        elif ch in '】》': cur = 'w'
        else: o.append((ch, cur))
    return o
def txt(t, font='gothic', px=60, col=WHITE, st=None, sw=0, sh=None, lh=1.25, al='c', col2=None):
    """^で改行。st=縁の色 sw=縁の太さ sh=影の色 col2=【】の色"""
    def mk():
        f = F(font, px); lines = [segs(l) for l in t.split('^')]; ws = [sum(f.getlength(c) for c, _ in l) for l in lines]
        pad = sw + 14; w = int(max(ws)) + 2 * pad; L = int(px * lh); h = L * len(lines) + 2 * pad + int(px * (.12 + max(0, 1.25 - lh)))
        im = Image.new('RGBA', (w, h), (*(st or col), 0)); d = ImageDraw.Draw(im)
        for ps in ((1, 0) if sh else (0,)):
            for li, l in enumerate(lines):
                x = pad + ((w - 2 * pad - ws[li]) / 2 if al == 'c' else 0); y = pad + li * L
                for pas in ((0, 1) if sw and not ps else (1,)):
                    xx = x
                    for c, k in l:
                        fc = col if k == 'w' else (col2 or EC[k])
                        if ps: d.text((xx + 6, y + 7), c, font=f, fill=(*sh, 200), stroke_width=sw, stroke_fill=(*sh, 200))
                        elif pas == 0: d.text((xx, y), c, font=f, fill=(*st, 255), stroke_width=sw, stroke_fill=(*st, 255))
                        else: d.text((xx, y), c, font=f, fill=(*fc, 255))
                        xx += f.getlength(c)
        return bgra(im)
    return memo(('txt', t, font, px, col, st, sw, sh, lh, al, col2), mk)
def solid(col): return np.full((H, W, 3), col[::-1], np.uint8)
def vig(img, k=.6):  # 周辺を暗く
    m = memo(('vig', k), lambda: cv2.merge([(255 * (1 - k * np.clip((np.hypot(*np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H))) - .45) / .95, 0, 1) ** 1.4)).astype(np.uint8)] * 3))
    return cv2.multiply(img, m, scale=1 / 255.)
def dark(img, k): return cv2.convertScaleAbs(img, alpha=k)
def tint(img, col, a): return cv2.addWeighted(img, 1 - a, solidc(col), a, 0)
def solidc(col): return memo(('solid', col), lambda: solid(col))
def grad(c1, c2):  # 縦グラデ
    def mk():
        k = np.linspace(0, 1, H)[:, None, None]; a = np.array(c1[::-1], np.float32) * (1 - k) + np.array(c2[::-1], np.float32) * k
        a = np.broadcast_to(a, (H, W, 3)) + np.random.default_rng(1).uniform(-1, 1, (H, W, 1)); return np.clip(a, 0, 255).astype(np.uint8)
    return memo(('grad', c1, c2), mk)
def burst(col1, col2, n=18):  # 放射もよう（回転用に大きめ）
    def f(c):
        R = 1300; rgb(c, col1); c.paint(); c.translate(R, R)
        for i in range(n):
            a = 2 * math.pi * i / n; b = a + math.pi / n; c.move_to(0, 0); c.arc(0, 0, R * 1.45, a, b); c.close_path(); fill(c, col2)
    return shape(('burst', col1, col2, n), 2600, 2600, f)
def spin(s, deg):  # 放射もようを画面いっぱいに回す
    h = s.shape[0] / 2; M = cv2.getRotationMatrix2D((h, h), deg, 1.); M[:, 2] += (W / 2 - h, H / 2 - h - 40)
    return cv2.warpAffine(s[:, :, :3], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def dots(col, a=.16, r=9, g=46):
    def f(c):
        for j in range(H // g + 3):
            for i in range(W // g + 3): c.arc(i * g + (j % 2) * g / 2, j * g, r, 0, 7); fill(c, col, a)
    return shape(('dots', col, a, r, g), W + 2 * g, H + 2 * g, f)
def confetti(d, t, n=46, seed=3, cols=((255, 214, 64), (255, 120, 170), (120, 210, 255), (150, 224, 150)), a=1.):
    rng = memo(('conf', n, seed), lambda: np.random.default_rng(seed).uniform(0, 1, (n, 5)))
    for i, (x, y, v, r, s) in enumerate(rng):
        yy = ((y + t * (.12 + .16 * v)) % 1.15 - .08) * H; xx = x * W + 40 * math.sin(t * 2 + r * 9); c = cols[i % len(cols)]
        s0 = shape(('cf', c), 26, 40, lambda k, c=c: (k.rectangle(3, 3, 20, 34), fill(k, c)))
        put(d, s0, xx, yy, .6 + .6 * s, r * 360 + t * 160 * (v - .3), a, sx=abs(math.cos(t * 4 + r * 6)) * .9 + .1)
def bubble(w, h, col=WHITE, ol=INK, r=34, tail=None):
    def f(c):
        rrect(c, 8, 8, w - 16, h - 60, r); fill(c, col, 1, ol, 7)
        if tail is not None: x = w * tail; poly(c, [(x - 24, h - 58), (x + 26, h - 58), (x - 6, h - 10)]); rgb(c, col); c.fill(); rgb(c, ol); c.set_line_width(7); c.move_to(x - 24, h - 55); c.line_to(x - 6, h - 10); c.line_to(x + 26, h - 55); c.stroke()
    return shape(('bub', w, h, col, ol, r, tail), w, h, f)
def stamp(t, col=RED, px=120):
    def mk():
        f = F('gothic', px); w = int(f.getlength(t)) + 90; h = px + 90; im = Image.new('RGBA', (w, h), (*col, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((6, 6, w - 7, h - 7), 24, outline=(*col, 255), width=12); d.text((45, 22), t, font=f, fill=(*col, 255))
        a = np.array(im); n = cv2.GaussianBlur(np.random.default_rng(5).uniform(0, 255, (h, w)).astype(np.float32), (0, 0), 2.2); a[:, :, 3] = np.where(n < 117, a[:, :, 3] * .55, a[:, :, 3]); return bgra(Image.fromarray(a))
    return memo(('stamp', t, col, px), mk)
def slam(d, s, cx, cy, p, rot=-10, sc=1.):  # ハンコがドンと押される
    if p <= 0: return
    k = 1 + (.25 if CALM else 1.6) * (1 - eo(p)); put(d, s, cx, cy, sc * k, rot, cl(p * 3))
def person(col=(70, 74, 96), key=0):  # 汎用の人型
    def f(c): c.arc(60, 46, 34, 0, 7); fill(c, col); rrect(c, 14, 88, 92, 110, 40); fill(c, col)
    return shape(('person', col), 120, 200, f)
