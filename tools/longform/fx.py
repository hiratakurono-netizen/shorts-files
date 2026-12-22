# 遊び心の演出（寸劇）モジュール。render_long.py から呼ぶ。
# 台本の書き方: 'fx:名前@時刻[@引数]' / 'seat:効果音@時刻' / 'hold:秒'（セリフ後に間を足す）
#   時刻は そのセリフの声の開始からの秒。'e+0.2' は声の終わりから0.2秒後。
# 絵はすべて自作（ゾンビ・銃・魔法は特定作品のデザインに似せない）。強い点滅・流血はなし。
import math, random
import numpy as np, cv2, cairo

def surf(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); return s, cairo.Context(s)
def arr(s):  # premultiplied BGRA -> straight BGRA
    a = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data(), strides=(s.get_height() and (s.get_stride(), 4, 1))).copy()
    al = a[:, :, 3:4].astype(np.float32); m = np.maximum(al, 1)
    a[:, :, :3] = np.clip(a[:, :, :3] * 255.0 / m, 0, 255).astype(np.uint8); return a
def rgb(c, r, g, b, a=1.0): c.set_source_rgba(r / 255, g / 255, b / 255, a)
def poly(c, pts):
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path()
def fs(c, col, lw=6, ol=(30, 34, 30)):
    rgb(c, *col); c.fill_preserve(); rgb(c, *ol); c.set_line_width(lw); c.stroke()
def limb(c, pts, w, col, ol=(30, 34, 30)):
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, cc in ((w + 11, ol), (w, col)):
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; rgb(c, *cc); c.set_line_width(ww); c.stroke()

ZW, ZHH = 420, 560
STY = [  # 服・肌・髪
    dict(skin=(142, 168, 128), top=(120, 84, 74), pants=(62, 68, 86), hair=(58, 50, 44), tie=(150, 60, 60)),
    dict(skin=(150, 160, 150), top=(196, 192, 176), pants=(84, 76, 62), hair=(98, 84, 60), tie=(60, 84, 130)),
    dict(skin=(128, 156, 140), top=(88, 104, 90), pants=(48, 50, 58), hair=(40, 40, 46), tie=None)]
def zombie(ph, v, hurt=False):
    st = STY[v % 3]; s, c = surf(ZW, ZHH); sw = math.sin(ph); cx = 190; lean = 8 * math.sin(ph / 2)
    hip = (cx, 372); by = abs(math.cos(ph)) * 7
    for sg, dk in ((-1, .8), (1, 1)):
        a = sw * sg; kx = hip[0] + 42 * a + 14 * sg; fx_ = hip[0] + 78 * a + 16 * sg; lift = max(0, math.cos(ph) * sg) * 24
        col = tuple(int(q * dk) for q in st['pants'])
        limb(c, [(hip[0] + 16 * sg, hip[1]), (kx + 8, 450 - lift * .5), (fx_, 520 - lift)], 40, col)
        c.save(); c.translate(fx_ + 14, 532 - lift); c.scale(1.5, .72); c.arc(0, 0, 23, 0, 7); c.restore(); fs(c, (44, 40, 42))
    c.save(); c.translate(0, by)
    armw = 9 * math.sin(ph + 1)
    limb(c, [(cx + 6, 232), (cx + 88, 236 + armw), (cx + 166, 222 - armw)], 32, tuple(int(q * .82) for q in st['skin']))
    poly(c, [(cx - 66, 212), (cx + 58, 206), (cx + 62, 372), (cx + 40, 392), (cx + 22, 374), (cx - 2, 398), (cx - 26, 376), (cx - 50, 394), (cx - 64, 368)])
    c.set_line_join(cairo.LINE_JOIN_ROUND); fs(c, st['top'])
    rgb(c, *[int(q * .72) for q in st['top']]); poly(c, [(cx - 40, 300), (cx - 12, 292), (cx - 24, 322)]); c.fill()
    if st['tie']: poly(c, [(cx + 14, 212), (cx + 34, 210), (cx + 44, 300), (cx + 24, 322), (cx + 12, 298)]); fs(c, st['tie'], 4)
    a0 = (cx - 32, 238)
    limb(c, [a0, (cx + 54, 262 - armw), (cx + 146, 250 + armw)], 36, st['skin'])
    limb(c, [a0, (cx + 24, 254 - armw * .5)], 46, st['top'])
    for k in (-14, 0, 14): limb(c, [(cx + 150, 250 + armw + k * .5), (cx + 174, 250 + armw + k)], 9, st['skin'])
    # 頭
    c.translate(cx + 14 + lean, 124); c.rotate(.16 + lean * .008)
    c.save(); c.scale(1, 1.1); c.arc(0, 0, 80, 0, 7); c.restore(); fs(c, st['skin'], 7)
    c.move_to(-82, -16); c.curve_to(-88, -100, 60, -124, 80, -30); c.line_to(54, -48); c.line_to(38, -26); c.line_to(14, -52); c.line_to(-12, -28); c.line_to(-34, -52); c.line_to(-54, -16); c.close_path(); fs(c, st['hair'])
    if hurt:
        for ex in (-8, 46):
            rgb(c, 30, 34, 30); c.set_line_width(7)
            c.move_to(ex - 12, -8); c.line_to(ex + 12, 14); c.move_to(ex + 12, -8); c.line_to(ex - 12, 14); c.stroke()
    else:
        for ex, r, p in ((-8, 21, 5), (46, 15, 4)):
            c.arc(ex, 4, r, 0, 7); fs(c, (246, 240, 206), 5); rgb(c, 30, 30, 30); c.arc(ex + 4, 6, p, 0, 7); c.fill()
    c.save(); c.translate(24, 50); c.scale(1.4, .8 + .25 * math.sin(ph * 1.5)); c.arc(0, 0, 20, 0, 7); c.restore(); fs(c, (66, 40, 46), 5)
    rgb(c, 236, 230, 204); c.rectangle(8, 36, 12, 10); c.rectangle(30, 37, 11, 9); c.fill()
    rgb(c, 84, 104, 80); c.set_line_width(4); c.move_to(-58, 24); c.line_to(-34, 40)
    for k in range(3): c.move_to(-56 + k * 9, 34 + k * 5); c.line_to(-48 + k * 9, 22 + k * 5)
    c.stroke(); c.restore(); return arr(s)

def beangun():  # 枝豆を飛ばすおもちゃの銃（左向き）
    s, c = surf(230, 150)
    poly(c, [(150, 62), (192, 58), (206, 134), (166, 140)]); fs(c, (120, 84, 56))
    c.rectangle(30, 30, 166, 40); fs(c, (104, 168, 60)); c.rectangle(10, 38, 26, 24); fs(c, (232, 150, 50))
    c.arc(140, 80, 17, 0, 7); rgb(c, 30, 34, 30); c.set_line_width(7); c.stroke()
    for k in range(3): c.arc(72 + k * 32, 28, 13, 0, 7); fs(c, (176, 220, 96), 5)
    return arr(s)
def bean():
    s, c = surf(56, 44); c.translate(28, 22); c.scale(1.3, 1); c.arc(0, 0, 15, 0, 7); fs(c, (170, 220, 90), 4); return arr(s)
def glow(r, core, edge):
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32); d = np.clip(1 - np.hypot(x, y) / r, 0, 1)
    a = np.zeros((2 * r, 2 * r, 4), np.uint8); k = np.clip(d * 1.7 - .3, 0, 1)[..., None]
    col = np.array(edge[::-1], np.float32) * (1 - k) + np.array(core[::-1], np.float32) * k
    a[..., :3] = col; a[..., 3] = (np.clip(d * 1.6, 0, 1) * 255); return a
def circle(r, col, rot):
    s, c = surf(2 * r, 2 * r); c.translate(r, r); c.rotate(rot); rgb(c, *col); c.set_line_width(5)
    for q in (.95, .8, .42): c.arc(0, 0, r * q, 0, 7); c.stroke()
    for o in (0, math.pi / 5):
        for k in range(5):
            a, b = o + k * 4 * math.pi / 5, o + (k + 1) * 4 * math.pi / 5
            if o == 0: c.move_to(r * .8 * math.cos(a), r * .8 * math.sin(a)); c.line_to(r * .8 * math.cos(b), r * .8 * math.sin(b)); c.stroke()
    for k in range(10): a = k * math.pi / 5; c.arc(r * .875 * math.cos(a), r * .875 * math.sin(a), 6, 0, 7); c.fill()
    return arr(s)
def puff(r):
    s, c = surf(2 * r, 2 * r); rnd = random.Random(3)
    for k in range(9): a = k * .7; c.arc(r + r * .45 * math.cos(a), r + r * .45 * math.sin(a), r * rnd.uniform(.35, .48), 0, 7); rgb(c, 226, 230, 220); c.fill()
    return arr(s)
def star():
    s, c = surf(50, 50); poly(c, [(25 + (22 if k % 2 == 0 else 9) * math.sin(k * math.pi / 5), 25 - (22 if k % 2 == 0 else 9) * math.cos(k * math.pi / 5)) for k in range(10)]); fs(c, (255, 214, 60), 3); return arr(s)
def burn(r):
    s, c = surf(2 * r, 2 * r); rnd = random.Random(8)
    for rr_, al, cc in ((.95, .35, (50, 36, 28)), (.75, .6, (32, 24, 20)), (.5, .8, (18, 14, 12))):
        poly(c, [(r + r * rr_ * rnd.uniform(.78, 1) * math.cos(k * math.pi / 14), r + r * rr_ * rnd.uniform(.78, 1) * math.sin(k * math.pi / 14)) for k in range(28)]); rgb(c, *cc, al); c.fill()
    return arr(s)

ease = lambda p: 1 - (1 - min(max(p, 0), 1)) ** 3
def resize(a, sx, sy=None):
    sy = sx if sy is None else sy
    return cv2.resize(a, (max(1, int(a.shape[1] * sx)), max(1, int(a.shape[0] * sy))), interpolation=cv2.INTER_LINEAR)

class FX:
    """ev: [(絶対秒, 名前, 引数)]。mid=字幕より後ろ、top=キャラより前、zun()=ずんだもんの位置・伸縮"""
    def __init__(s, ev, blend, G):
        s.ev = sorted(ev); s.b = blend; s.G = G; s.c = {}
        s.by = lambda n: [(t, a) for t, k, a in s.ev if k == n]
        s.gx, s.gy = G['ZX'] + 53, G['H'] - G['ZH'] + 24 + 221   # 指差しの手の位置
        s.zs = []
        kills = s.by('shot'); ends = [t for t, _ in s.by('zombies_end')]
        for t, a in s.by('zombies'):
            n = int(a or 4); end = min([e for e in ends if e > t] or [t + 30]); ks = [k for k, _ in kills if t < k < end]
            for i in range(n):
                s.zs.append(dict(t=t + i * .55, x0=G['PX'] - 330 - i * 60, i=i, end=end, kill=ks[n - 1 - i] if n - 1 - i < len(ks) and False else None, sp=135 - i * 8))
            # 一番前にいるもの（先に出たもの）から順に倒れる
            for z, k in zip(s.zs[-n:], ks): z['kill'] = k + .16
    def g(s, k, f):
        if k not in s.c: s.c[k] = f()
        return s.c[k]
    def zx(s, z, t): return z['x0'] + z['sp'] * (t - z['t'])
    def text(s, out, txt, cx, cy, px, col, alpha=1):
        k = ('t', txt, px, col)
        def mk():
            from PIL import Image, ImageDraw
            f = s.G['F'](px); w = int(f.getlength(txt)) + 40; im = Image.new('RGBA', (w, int(px * 1.7)), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((20, px * .12), txt, font=f, fill=col, stroke_width=8, stroke_fill=(20, 16, 20)); return s.G['to_bgra'](im)
        a = s.g(k, mk); s.b(out, a, int(cx - a.shape[1] / 2), int(cy - a.shape[0] / 2), alpha)
    def window(s, out, txt, t0, t, dur=2.4):
        if not t0 <= t < t0 + dur: return
        def mk():
            from PIL import Image, ImageDraw
            f = s.G['F'](44); lines = txt.split('/'); w = int(max(f.getlength(l) for l in lines)) + 90
            im = Image.new('RGBA', (w, 60 + 62 * len(lines)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((3, 3, w - 4, im.height - 4), 16, fill=(28, 44, 30, 240), outline=(200, 236, 150), width=6)
            for i, l in enumerate(lines): d.text((45, 24 + 62 * i), l, font=f, fill=(255, 255, 255))
            return s.G['to_bgra'](im)
        a = s.g(('w', txt), mk); p = ease((t - t0) / .2); al = min(p, (t0 + dur - t) / .25)
        s.b(out, a, (s.G['W'] - a.shape[1]) // 2, int(150 - 30 * (1 - p)), max(0, al))
    def mid(s, out, t):
        G = s.G
        for t0, _ in s.by('scorch'):
            if t0 <= t < t0 + 6:
                a = s.g('burn', lambda: burn(210)); s.b(out, a, G['PX'] + G['PW'] // 2 - 210, G['PY'] + 170, min(1, (t0 + 6 - t) / .6))
        clip = out.copy() if any(z['t'] <= t < z['end'] for z in s.zs) else None
        if clip is None: return
        for z in sorted(s.zs, key=lambda z: -z['i']):
            if not z['t'] <= t < z['end']: continue
            kt = z['kill']; dead = kt is not None and t >= kt; tt = kt if dead else t; x = s.zx(z, tt); q = int((tt - z['t']) * 9) % 14
            a = s.g(('z', z['i'] % 3, q, dead), lambda: zombie(q / 14 * 2 * math.pi, z['i'], dead)); y = G['PY'] + G['PH'] - 38 - ZHH
            if dead:
                p = (t - kt) / .5
                if p < 1:
                    s.b(clip, a, int(x - 90 * ease(p)), int(y - 50 * math.sin(p * math.pi)), 1 - p)
                    r = int(60 + 120 * ease(p)); s.b(clip, resize(s.g('puff', lambda: puff(180)), r / 180), int(x + 190 - r), int(y + 250 - r), .85 * (1 - p))
            else: s.b(clip, a, int(x), y, min(1, (z['end'] - t) / .3))
        y0, y1, x0, x1 = G['PY'] + 46, G['PY'] + G['PH'] - 3, G['PX'], G['PX'] + G['PW']
        out[y0:y1, x0:x1] = clip[y0:y1, x0:x1]
    def zun(s, t):  # -> dx, dy, sx, sy
        for t0, _ in s.by('warp'):
            u = t - t0; top = -(s.G['H'] - s.G['ZH'] + 24) - 0
            if 0 <= u < 2.7:
                if u < .35: k = math.sin(u / .35 * math.pi / 2); return 0, 0, 1 + .12 * k, 1 - .2 * k
                if u < .6: p = (u - .35) / .25; return 0, top * p, .84, 1.18
                if u < 1.35: k = max(0, 1 - (u - .6) / .3); return int(5 * math.sin(u * 40) * k), top, 1.1 + .18 * k, .9 - .3 * k
                if u < 1.75: p = (u - 1.35) / .4; return 0, top * (1 - p * p), .95, 1.06
                k = math.exp(-(u - 1.75) * 7) * math.cos((u - 1.75) * 16); return 0, 0, 1 + .2 * k, 1 - .26 * k
        for t0, _ in s.by('shot'):
            if 0 <= t - t0 < .2: return int(18 * (1 - (t - t0) / .2)), 0, 1, 1
        return 0, 0, 1, 1
    def expr(s, t):
        for t0, _ in s.by('warp'):
            if .6 <= t - t0 < 2.9: return 'shock'
        return None
    def shake(s, t):
        for n, d, am in (('scorch', .4, 12), ('bonk', .3, 9)):
            for t0, _ in s.by(n):
                if 0 <= t - t0 < d: k = 1 - (t - t0) / d; return int(am * k * math.sin(t * 70)), int(am * k * math.cos(t * 58))
        for t0, _ in s.by('warp'):
            if .6 <= t - t0 < .9: k = 1 - (t - t0 - .6) / .3; return 0, int(10 * k * math.sin(t * 70))
        return 0, 0
    def top(s, out, t):
        G = s.G; cx = G['ZX'] + 160
        for t0, _ in s.by('warp'):
            u = t - t0
            if .35 <= u < .75:  # 上昇の光の筋
                for k in range(7):
                    x = cx - 120 + k * 40; y1 = int(G['H'] - 40 - 500 * ease((u - .35) / .4)); L = 260
                    ov = out[max(0, y1):y1 + L, x:x + 10]; ov[:] = cv2.addWeighted(ov, .45, np.full_like(ov, (255, 240, 170)), .55, 0)
            if .6 <= u < 2.6:  # 頭の上の星
                y = 60 if u < 1.35 else 60 + (G['H'] - G['ZH'] - 40) * min(1, ((u - 1.35) / .4)) ** 2
                for k in range(5):
                    a = u * 5 + k * 2 * math.pi / 5; s.b(out, s.g('star', star), int(cx - 25 + 120 * math.cos(a)), int(y + 26 * math.sin(a)), min(1, (2.6 - u) / .3))
        for t0, txt in s.by('window'): s.window(out, txt, t0, t)
        for t0, _ in s.by('fireball'):  # 溜め0.9秒 → 画面中央へ0.4秒
            u = t - t0
            if 0 <= u < 1.0:
                q = int(u * 20); s.b(out, s.g(('c', q), lambda: circle(150, (255, 170, 60), q * .06)), s.gx - 200, s.gy - 150, min(1, u / .25, (1.0 - u) / .2) * .9)
            if 0 <= u < 1.3:
                p = max(0, (u - .9) / .4); r = int(30 + 120 * ease(u / .9)) if p == 0 else int(150 - 20 * p)
                x = s.gx - 60 + (G['PX'] + G['PW'] / 2 - s.gx + 60) * p; y = s.gy - 60 + (G['PY'] + 380 - s.gy + 60) * p - 120 * math.sin(p * math.pi)
                for k in range(3 if p else 0): rr = int(r * (.7 - .16 * k)); g0 = s.g('fire', lambda: glow(160, (255, 246, 190), (255, 96, 20))); s.b(out, resize(g0, rr / 160), int(x + 90 * (k + 1) - rr), int(y + 14 * k - rr), .5 - .12 * k)
                r2 = int(r * (1 + .05 * math.sin(u * 24))); s.b(out, resize(s.g('fire', lambda: glow(160, (255, 246, 190), (255, 96, 20))), r2 / 160), int(x - r2), int(y - r2))
            if 1.3 <= u < 1.8:
                p = (u - 1.3) / .5; r = int(130 + 260 * ease(p)); s.b(out, resize(s.g('fire', lambda: glow(160, (255, 246, 190), (255, 96, 20))), r / 160), G['PX'] + G['PW'] // 2 - r, G['PY'] + 380 - r, .9 * (1 - p))
            if 1.35 <= u < 2.6: p = ease((u - 1.35) / .25); s.text(out, '180', G['PX'] + G['PW'] // 2, G['PY'] + 330 - 70 * p, 130, (255, 236, 90), min(1, (2.6 - u) / .3))
        guns = [t for t, _ in s.by('gun')]; ge = [t for t, _ in s.by('gun_end')]
        for t0 in guns:
            e = min([x for x in ge if x > t0] or [t0 + 30])
            if t0 <= t < e:
                rec = max([1 - (t - k) / .18 for k, _ in s.by('shot') if 0 <= t - k < .18] or [0]); dx = s.zun(t)[0]; pop = ease((t - t0) / .2)
                a = s.g('gun', beangun); m = cv2.getRotationMatrix2D((170, 100), -16 * rec, 1); a = cv2.warpAffine(a, m, (230, 150)); a = resize(a, .6 + .5 * pop)
                s.b(out, a, int(s.gx - 172 + dx), int(s.gy - 96 - 10 * rec), pop)
        for t0, _ in s.by('shot'):
            u = t - t0
            if 0 <= u < .16:
                z = next((z for z in s.zs if z['kill'] and abs(z['kill'] - t0 - .16) < .01), None); tx = s.zx(z, t0 + .16) + 220 if z else G['PX']
                x = s.gx - 170 + (tx - s.gx + 170) * u / .16; s.b(out, s.g('bean', bean), int(x), int(s.gy - 74 + 30 * u / .16))
                for k in range(3): xx = int(x) + 60 + k * 34; cv2.line(out, (xx, s.gy - 52), (xx + 22, s.gy - 52), (120, 230, 190), 5, cv2.LINE_AA)
            if 0 <= u < .3: r = int(20 + 40 * u / .3); s.b(out, resize(s.g('puff', lambda: puff(180)), r / 180), s.gx - 190 - r, s.gy - 56 - r, .8 * (1 - u / .3))
        for t0, txt in s.by('pop'):
            u = t - t0
            if 0 <= u < 1.1: s.text(out, txt, s.gx - 90, s.gy - 150 - 24 * ease(u / .3), 64, (255, 255, 255), min(1, (1.1 - u) / .25))
