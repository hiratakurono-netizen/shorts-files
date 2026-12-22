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

# ---- ペルソナ回の部品（すべて自作の汎用デザイン） ----
def spirit():  # 枝豆の精（マントをつけた大きな枝豆）
    s, c = surf(620, 720); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(200, 190); c.curve_to(40, 330, 60, 560, 20, 690); c.curve_to(110, 650, 150, 700, 220, 660); c.curve_to(300, 710, 340, 650, 420, 690)
    c.curve_to(480, 640, 540, 690, 600, 660); c.curve_to(560, 520, 560, 320, 420, 180); c.close_path(); fs(c, (70, 60, 150), 8)
    c.move_to(290, 40); c.curve_to(420, 90, 470, 250, 430, 400); c.curve_to(410, 520, 350, 620, 260, 650); c.curve_to(250, 560, 170, 500, 180, 350); c.curve_to(180, 220, 210, 110, 290, 40); c.close_path(); fs(c, (128, 190, 70), 9)
    for x, y, r in ((312, 180, 66), (308, 340, 78), (296, 492, 62)): c.arc(x, y, r, 0, 7); fs(c, (176, 222, 98), 6); rgb(c, 226, 246, 170, .8); c.arc(x - r * .35, y - r * .4, r * .22, 0, 7); c.fill()
    c.move_to(292, 46); c.curve_to(300, 10, 340, 6, 356, 22); rgb(c, 60, 96, 40); c.set_line_width(14); c.stroke()
    for sx, ex in ((-1, 286), (1, 342)):  # きりっとした目
        c.save(); c.translate(ex, 176); c.scale(1, 1.25); c.arc(0, 0, 15, 0, 7); c.restore(); fs(c, (255, 255, 255), 4); rgb(c, 30, 30, 30); c.arc(ex, 180, 8, 0, 7); c.fill()
        c.set_line_width(9); c.move_to(ex - 22, 150 + 11 * sx); c.line_to(ex + 22, 150 - 11 * sx); c.stroke()
    c.set_line_width(6); c.move_to(300, 216); c.curve_to(308, 224, 322, 224, 332, 214); c.stroke()
    limb(c, [(196, 330), (240, 410), (350, 392)], 30, (128, 190, 70)); limb(c, [(436, 330), (400, 420), (276, 400)], 30, (142, 204, 80))
    return arr(s)
def onebean():
    s, c = surf(200, 200)
    c.save(); c.translate(100, 110); c.scale(1.2, 1); c.arc(0, 0, 60, 0, 7); c.restore(); fs(c, (176, 222, 98), 7)
    for ex in (78, 122): rgb(c, 30, 34, 30); c.arc(ex, 104, 8, 0, 7); c.fill()
    c.set_line_width(5); c.arc(100, 118, 10, .3, 2.8); c.stroke(); rgb(c, 255, 170, 160, .8); c.arc(58, 124, 9, 0, 7); c.fill(); c.arc(142, 124, 9, 0, 7); c.fill(); return arr(s)
def mochi():
    s, c = surf(150, 120)
    c.save(); c.translate(75, 68); c.scale(1.35, 1); c.arc(0, 0, 42, 0, 7); c.restore(); fs(c, (250, 248, 240), 6)
    c.move_to(20, 62); c.curve_to(22, 8, 128, 8, 130, 62); c.curve_to(118, 80, 104, 58, 92, 76); c.curve_to(78, 90, 66, 60, 52, 78); c.curve_to(40, 84, 30, 66, 20, 62); c.close_path(); fs(c, (150, 200, 80), 6); return arr(s)
def pudding(b):  # b=食べた回数
    s, c = surf(260, 230)
    c.save(); c.translate(130, 196); c.scale(1, .22); c.arc(0, 0, 118, 0, 7); c.restore(); fs(c, (240, 244, 250), 6)
    if b < 3:
        c.push_group()
        poly(c, [(82, 60), (178, 60), (206, 182), (54, 182)]); fs(c, (250, 214, 110), 7)
        c.move_to(82, 60); c.line_to(178, 60); c.line_to(188, 104); c.curve_to(174, 124, 164, 92, 148, 108); c.curve_to(132, 126, 116, 94, 104, 110); c.curve_to(92, 122, 84, 108, 72, 104); c.close_path(); fs(c, (130, 70, 30), 6)
        c.set_operator(cairo.OPERATOR_CLEAR)
        for k in range(b):
            for x, y in (((206, 70), (178, 44), (214, 118)), ((168, 130), (130, 66), (200, 170)))[k]: c.arc(x, y, 42, 0, 7); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.paint()
    else:
        rgb(c, 130, 70, 30, .8)
        for x, y, r in ((110, 192, 9), (140, 198, 6), (160, 188, 7)): c.arc(x, y, r, 0, 7); c.fill()
    return arr(s)
def clockface():
    s, c = surf(300, 300); c.arc(150, 150, 132, 0, 7); fs(c, (246, 240, 220), 12, (90, 74, 120))
    for k in range(12): a = k * math.pi / 6; rgb(c, 60, 50, 80); c.arc(150 + 108 * math.sin(a), 150 - 108 * math.cos(a), 9 if k % 3 == 0 else 4, 0, 7); c.fill()
    return arr(s)
def tvset():
    s, c = surf(980, 700)
    c.set_line_width(14); rgb(c, 60, 60, 70); c.move_to(490, 60); c.line_to(380, 0); c.move_to(490, 60); c.line_to(620, 0); c.stroke()
    def rrect(x, y, w, h, r): c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
    rrect(10, 52, 960, 640, 46); fs(c, (116, 80, 56), 9); rrect(50, 92, 720, 560, 60); fs(c, (30, 30, 36), 8)
    for y in (170, 300): c.arc(868, y, 44, 0, 7); fs(c, (210, 200, 180), 6); c.set_line_width(8); c.move_to(868, y); c.line_to(868 + 24, y - 24); c.stroke()
    rgb(c, 50, 36, 28); c.set_line_width(8)
    for k in range(6): c.move_to(824, 420 + k * 34); c.line_to(912, 420 + k * 34)
    c.stroke(); return arr(s)
def slashes(w, h, rnd):  # カットインの帯
    s, c = surf(w, h); poly(c, [(0, h * .30), (w, h * .02), (w, h * .74), (0, h * .98)]); rgb(c, 52, 120, 60); c.fill_preserve(); rgb(c, 240, 250, 210); c.set_line_width(12); c.stroke()
    poly(c, [(0, h * .32), (w, h * .04), (w, h * .72), (0, h * .96)]); c.clip()
    for k in range(46):
        y = rnd.uniform(-.1, 1.1) * h; x = rnd.uniform(-.2, 1) * w; l = rnd.uniform(.2, .6) * w; rgb(c, 190, 240, 130, rnd.uniform(.15, .5)); c.set_line_width(rnd.uniform(3, 14)); c.move_to(x, y + l * .14); c.line_to(x + l, y - l * .14); c.stroke()
    return arr(s)
def cloud(k):
    s, c = surf(1100, 700); rnd = random.Random(k)
    P = [(550 + 330 * math.cos(a) * rnd.uniform(.85, 1.1), 350 + 190 * math.sin(a) * rnd.uniform(.85, 1.1), rnd.uniform(95, 140)) for a in [i * math.pi / 7 for i in range(14)]]
    for w, col in ((12, (70, 76, 70)), (0, (232, 236, 226))):
        for x, y, r in P: c.arc(x, y, r + w, 0, 7); rgb(c, *col); c.fill()
    c.save(); c.translate(550, 350); c.scale(1.7, 1); c.arc(0, 0, 220, 0, 7); c.restore(); rgb(c, 232, 236, 226); c.fill()
    rgb(c, 176, 184, 172); c.set_line_width(9)
    for i in range(7): x, y = rnd.uniform(260, 840), rnd.uniform(200, 500); c.new_sub_path(); c.arc(x, y, rnd.uniform(30, 70), rnd.uniform(0, 3), rnd.uniform(3.5, 6)); c.stroke()
    for i in range(6): x, y = rnd.uniform(180, 900), rnd.uniform(120, 560); poly(c, [(x + (44 if j % 2 == 0 else 18) * math.sin(j * math.pi / 5), y - (44 if j % 2 == 0 else 18) * math.cos(j * math.pi / 5)) for j in range(10)]); fs(c, (255, 214, 60), 5)
    return arr(s)

# ---- 逆転裁判回の部品（自作の汎用デザイン） ----
def rrp(c, x, y, w, h, r): c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def lectern():
    s, c = surf(360, 300)
    poly(c, [(26, 60), (334, 60), (320, 296), (40, 296)]); fs(c, (126, 78, 44), 7); poly(c, [(60, 92), (300, 92), (290, 280), (70, 280)]); rgb(c, 158, 102, 58); c.fill_preserve(); rgb(c, 84, 50, 28); c.set_line_width(5); c.stroke()
    rrp(c, 6, 26, 348, 42, 10); fs(c, (184, 124, 72), 7); return arr(s)
def gavel():
    s, c = surf(420, 300); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, col in ((34, (40, 26, 16)), (22, (190, 130, 76))): c.move_to(130, 110); c.line_to(400, 150); rgb(c, *col); c.set_line_width(w); c.stroke()
    c.save(); c.translate(110, 108); c.rotate(.15); rrp(c, -46, -92, 92, 184, 14); fs(c, (140, 84, 46), 8)
    for y in (-66, 48): c.rectangle(-50, y, 100, 18); fs(c, (232, 190, 90), 5)
    c.restore(); return arr(s)
def bubble(zside):  # もこもこの吹き出し
    s, c = surf(1120, 520); col = (120, 190, 70) if zside else (232, 110, 150)
    P = [(560 + 430 * math.cos(a), 250 + 150 * math.sin(a), 92 + 16 * (i % 2)) for i, a in enumerate(k * math.pi / 8 for k in range(16))]
    tail = [(820, 360), (1080, 510), (930, 300)] if zside else [(300, 360), (40, 510), (190, 300)]
    for w, cl in ((22, (30, 34, 30)), (12, col), (-6, (255, 255, 250))):
        for x, y, r in P: c.arc(x, y, r + w, 0, 7); rgb(c, *cl); c.fill()
        c.save(); c.translate(560, 250); c.scale(1.75, .62); c.arc(0, 0, 250, 0, 7); c.restore(); c.fill()
        poly(c, tail); c.set_line_join(cairo.LINE_JOIN_ROUND); c.fill_preserve(); c.set_line_width(max(1, w * 2)); 
        if w > 0: c.stroke()
        else: c.new_path()
    return arr(s)
def evicon(k):
    s, c = surf(300, 300); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if k == 'fork':
        c.save(); c.translate(150, 150); c.rotate(.5)
        rrp(c, -10, -10, 20, 140, 10); fs(c, (200, 206, 216), 5); rrp(c, -34, -60, 68, 56, 20); fs(c, (200, 206, 216), 5)
        for x in (-34, -11, 12): rrp(c, x, -128, 20, 84, 8); fs(c, (214, 220, 230), 5)
        for x, y, r in ((-22, -112, 22), (4, -96, 26), (20, -122, 18)): c.arc(x, y, r, 0, 7); fs(c, (255, 252, 244), 4)
        c.restore()
    else:
        c.move_to(150, 270); c.curve_to(40, 210, 30, 90, 92, 72); c.curve_to(120, 60, 180, 60, 208, 72); c.curve_to(270, 90, 260, 210, 150, 270); c.close_path(); fs(c, (232, 56, 60), 8)
        for x, y in ((100, 120), (150, 110), (200, 120), (120, 165), (178, 168), (150, 215)): c.save(); c.translate(x, y); c.scale(.6, 1); c.arc(0, 0, 9, 0, 7); c.restore(); rgb(c, 255, 226, 130); c.fill()
        poly(c, [(150, 96), (84, 92), (112, 60), (100, 26), (146, 48), (170, 18), (184, 54), (226, 50), (204, 88)]); fs(c, (96, 176, 70), 6)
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
                s.zs.append(dict(t=t + i * .55, x0=G['PX'] - 330 - i * 60, i=i, end=end, kill=None, sp=135 - i * 8))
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
    def span(s, name, t, dflt=30):  # name〜name_end の間なら (開始, 終了)
        for t0, _ in s.by(name):
            e = min([x for x, _ in s.by(name + '_end') if x > t0] or [t0 + dflt])
            if t0 <= t < e: return t0, e
        return None
    def court(s, out, t):
        G = s.G; W, H = G['W'], G['H']; cx = G['PX'] + G['PW'] // 2
        v = s.span('court', t, 60)
        if v:  # 検察側・弁護側の証言台
            k = ease((t - v[0]) / .45) * min(1, (v[1] - t) / .3)
            for side, x, lab in (('m', -12, '検察側'), ('z', W - 348, '弁護側')):
                sq = 0
                for t0, a in s.by('slam'):
                    if a == side and 0 <= t - t0 < .5: sq = math.exp(-(t - t0) * 9) * .12 * math.cos((t - t0) * 30)
                a = resize(s.g('lec', lectern), 1, 1 - sq); y = int(H - a.shape[0] * k + 4); s.b(out, a, x, y); s.text(out, lab, x + 180, y + 180, 54, (255, 240, 210), k)
                for t0, a_ in s.by('slam'):
                    u = t - t0
                    if a_ == side and 0 <= u < .35:
                        for j in range(9): an = math.pi * (1.08 + .84 * j / 8); r0, r1 = 90 + 260 * u, 150 + 420 * u; ox, oy = x + 180, H - 250; cv2.line(out, (int(ox + 1.3 * r0 * math.cos(an)), int(oy + r0 * math.sin(an))), (int(ox + 1.3 * r1 * math.cos(an)), int(oy + r1 * math.sin(an))), (190, 245, 255), 9, cv2.LINE_AA)
        for t0, a in s.by('gavel'):  # 木槌（2回打つ）
            u = t - t0; D = 1.9
            if 0 <= u < D:
                al = min(1, u / .15, (D - u) / .25); hit = min(abs(u - .35), abs(u - .8)) if u < .95 else 1; an = -34 * min(1, hit / .22) if u < 1.0 else 0
                g0 = s.g('gavel', gavel); M = cv2.getRotationMatrix2D((400, 150), an, 1.25); M[0, 2] += 120; M[1, 2] += 400; r = cv2.warpAffine(g0, M, (760, 860)); s.b(out, r, cx - 380, 40, al)
                b = s.g('gblk', lambda: (lambda q: (rrp(q[1], 8, 12, 304, 46, 12), fs(q[1], (120, 72, 40), 7), arr(q[0]))[2])(surf(320, 70))); s.b(out, b, cx - 370, 648, al)
                for h in (.35, .8):
                    w = u - h
                    if 0 <= w < .25:
                        for j in range(8): q = math.pi * (1 + j / 7); cv2.line(out, (int(cx - 210 + (150 + 300 * w) * math.cos(q)), int(640 + (40 + 200 * w) * math.sin(q))), (int(cx - 210 + (200 + 520 * w) * math.cos(q)), int(640 + (70 + 380 * w) * math.sin(q))), (170, 235, 255), 8, cv2.LINE_AA)
        for t0, a in s.by('evid'):  # 証拠品カード
            u = t - t0; D = 4.4
            if 0 <= u < D:
                def mk():
                    from PIL import Image, ImageDraw
                    ic, ti, *ls = a.split('/'); im = Image.new('RGBA', (1000, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((5, 5, 994, 374), 20, fill=(250, 244, 226), outline=(110, 72, 40), width=10); d.rounded_rectangle((32, 36, 340, 344), 14, fill=(214, 226, 238), outline=(110, 72, 40), width=6)
                    d.text((372, 34), '証拠品', font=G['F'](34), fill=(180, 60, 50)); d.text((372, 82), ti, font=G['F'](60), fill=(40, 30, 24)); d.line((372, 168, 960, 168), fill=(110, 72, 40), width=4)
                    for i, l in enumerate(ls): d.text((372, 188 + 60 * i), l, font=G['F'](42), fill=(50, 40, 34))
                    im = G['to_bgra'](im); s.b2(im, evicon(ic), 36, 40); return im
                r = s.g(('ev', a), mk); p = ease(u / .3); s.b(out, r, int(cx - 500 + 900 * (1 - p)), 210, min(1, (D - u) / .25))
        for t0, a in s.by('shout'):  # 大きな吹き出し  z:せりふ / m:せりふ
            u = t - t0; D = 1.5
            if 0 <= u < D:
                sd, tx = a.split(':'); z = sd == 'z'; k = 1.25 - .25 * ease(u / .14); jx = int(9 * math.sin(u * 60) * max(0, 1 - u / .5)); al = min(1, u / .06, (D - u) / .2)
                SC = G.get('SC', 1); r = resize(s.g(('bb', z), lambda: bubble(z)), k * SC); s.b(out, r, cx - r.shape[1] // 2 + jx, 330 - r.shape[0] // 2, al); px = min(150, int(900 / len(tx) * SC))
                s.stext(out, tx, cx + jx, 318, px, (60, 130, 40) if z else (205, 50, 100), al)
        for t0, a in s.by('verdict'):  # 判決の巻紙と紙吹雪
            u = t - t0; D = 5.0
            if 0 <= u < D:
                def mk():
                    from PIL import Image, ImageDraw
                    im = Image.new('RGBA', (330, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((20, 20, 310, 680), fill=(252, 250, 242), outline=(60, 50, 40), width=6); f = G['F'](240)
                    for i, ch in enumerate(a): d.text((165 - f.getlength(ch) / 2, 30 + 300 * i), ch, font=f, fill=(24, 20, 20))
                    return G['to_bgra'](im)
                r = s.g(('vd', a), mk); h = int(700 * ease(u / .6)); al = min(1, (D - u) / .4)
                if h > 40: s.b(out, r[:h], cx - 165, 110, al); cv2.rectangle(out, (cx - 178, 110 + h - 22), (cx + 178, 110 + h + 8), (50, 80, 130), -1) if al == 1 else None
                if al == 1: cv2.rectangle(out, (cx - 178, 104), (cx + 178, 132), (50, 80, 130), -1)
                C = [(80, 200, 255), (110, 220, 120), (190, 130, 255), (255, 190, 90), (120, 240, 250)]
                for j in range(130):
                    q = random.Random(j); w = u - .4 - q.random() * 1.2
                    if w < 0: continue
                    x = q.random() * W + 60 * math.sin(w * 2 + j); y = -30 + (240 + 170 * q.random()) * w; ph = w * (4 + 5 * q.random()); hw, hh = 13, 2 + 9 * abs(math.cos(ph)); an = q.random() * 6 + w
                    if y < H: ca, sa = math.cos(an), math.sin(an); cv2.fillConvexPoly(out, np.array([(x + ca * dx - sa * dy, y + sa * dx + ca * dy) for dx, dy in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))], np.int32), C[j % 5], cv2.LINE_AA)
    def b2(s, dst, a, x, y): p = dst[y:y + a.shape[0], x:x + a.shape[1]]; k = a[..., 3:4].astype(np.float32) / 255; p[..., :3] = (a[..., :3] * k + p[..., :3] * (1 - k)).astype(np.uint8)
    def stext(s, out, txt, cx, cy, px, col, alpha=1):
        def mk():
            from PIL import Image, ImageDraw
            f = s.G['F'](px); im = Image.new('RGBA', (int(f.getlength(txt)) + 40, int(px * 1.7)), (0, 0, 0, 0)); ImageDraw.Draw(im).text((20, px * .12), txt, font=f, fill=col, stroke_width=3, stroke_fill=col); return s.G['to_bgra'](im)
        a = s.g(('st', txt, px, col), mk); s.b(out, a, int(cx - a.shape[1] / 2), int(cy - a.shape[0] / 2), alpha)
    def hide(s, t): return any(t0 + .1 <= t < t0 + 2.5 for t0, _ in s.by('scuffle'))
    def frozen(s, t): return s.span('hidden', t) is not None
    def mid(s, out, t):
        G = s.G; mx = G['PX'] + G['PW'] // 2
        h = s.span('hidden', t)
        if h:  # 夜のすきまの時間：画面全体が青紫に沈む
            k = min(1, (t - h[0]) / .8, (h[1] - t) / .5) * .62
            out[:] = cv2.addWeighted(out, 1 - k, np.full_like(out, (92, 40, 52)), k, 0)
            a = s.g('clk', clockface).copy(); m = (t - h[0]) * .0
            for ln, w, an in ((62, 13, -.0), (98, 8, -.10 * max(0, 1 - (t - h[0]) / .9))): cv2.line(a, (150, 150), (int(150 + ln * math.sin(an)), int(150 - ln * math.cos(an))), (80, 50, 60, 255), w, cv2.LINE_AA)
            s.b(out, a, mx - 150, G['PY'] + 90, min(1, (t - h[0]) / .5, (h[1] - t) / .4))
        v = s.span('tv', t)
        if v:
            al = min(1, (t - v[0]) / .5, (v[1] - t) / .4); q = int(t * 8) % 6; X, Y = mx - 490 - 60, G['PY'] + 70
            def noise():
                n = np.random.default_rng(q).integers(48, 116, (140, 180), np.uint8); n = cv2.resize(n, (720, 560), interpolation=cv2.INTER_NEAREST); im = np.dstack([n, (n * .86).astype(np.uint8), (n * .9).astype(np.uint8)]); return im
            scr = s.g(('nz', q), noise).copy(); who = G['zimg'][('smug', 'o' if G['mouth'](t) else 'c')]
            if t - v[0] > .7:
                k = min(1, (t - v[0] - .7) / .6); w2 = resize(who, .92)[:, ::-1].copy(); dk = w2[..., :3].astype(np.float32); g0 = dk.mean(2, keepdims=True); w2[..., :3] = np.clip(g0 * np.array([1.1, .78, .92]), 0, 255)
                for y in range(0, w2.shape[0], 6): w2[y:y + 2, :, 3] = (w2[y:y + 2, :, 3] * .55).astype(np.uint8)
                x0 = 360 - w2.shape[1] // 2 + int(4 * math.sin(t * 5)); y0 = 40; hh = min(560 - y0, w2.shape[0]); p = w2[:hh]; aa = p[..., 3:4].astype(np.float32) / 255 * k; r = scr[y0:y0 + hh, x0:x0 + p.shape[1]]; r[:] = (p[..., :3] * aa + r * (1 - aa)).astype(np.uint8)
            tv = s.g('tvset', tvset); s.b(out, tv, X, Y, al)
            msk = s.g('tvm', lambda: cv2.GaussianBlur(cv2.rectangle(np.zeros((560, 720), np.uint8), (34, 34), (686, 526), 255, -1), (0, 0), 14)); s.b(out, np.dstack([scr, msk]), X + 50, Y + 92, al)
        for t0, a0 in s.by('summon'):
            u = t - t0; big = a0 != 'small'; D = 5.0 if big else 3.4
            if not 0 <= u < D: continue
            q = int(u * 15) % 60; fd = min(1, u / .3, (D - u) / .5); cx = G['ZX'] - (170 if big else 120)
            c0 = s.g(('sc', q), lambda: circle(230, (150, 220, 255), q * .05)); c1 = cv2.resize(c0, (560, 150)); s.b(out, c1, cx - 280, 830, fd * .9)
            if u > .7:
                p = ease((u - .7) / .7); a = s.g('spirit', spirit) if big else s.g('onebean', onebean); y1 = G['PY'] + 60 if big else 660; yy = int(900 + (y1 - 900) * p + 8 * math.sin(u * 3))
                gl = s.g('sgl', lambda: glow(200, (230, 255, 220), (90, 190, 120))); r = 380 if big else 130; s.b(out, resize(gl, r / 200), cx - r, yy + a.shape[0] // 2 - r, .55 * fd)
                a = a if p > .98 else resize(a, .5 + .5 * p); s.b(out, a, cx - a.shape[1] // 2, yy, fd)
            for k in range(16):  # 立ちのぼる光の粒
                rr_ = random.Random(k); z = (u * rr_.uniform(.5, 1.1) + rr_.random()) % 1; x = int(cx - 260 + 520 * rr_.random()); y = int(880 - 640 * z); L = int(26 + 40 * rr_.random())
                if y > G['PY'] + 50: ov = out[y:y + L, x:x + 5]; ov[:] = cv2.addWeighted(ov, 1 - .7 * fd * (1 - z), np.full_like(ov, (255, 240, 190)), .7 * fd * (1 - z), 0)
        for t0, ve in s.by('scorch'):  # 画像が切り替わったら消える
            if t0 <= t < min(t0 + 6, float(ve)):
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
        for t0, _ in s.by('mochi'):
            if 1.0 <= t - t0 < 3.2: return 'shock'
        if s.span('tv', t) and t - s.span('tv', t)[0] > .7: return 'shock'
        return None
    def shake(s, t):
        for n, d, am in (('scorch', .4, 12), ('bonk', .3, 9), ('scuffle', 2.4, 7), ('slam', .3, 12), ('shout', .35, 9)):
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
        s.court(out, t)
        for t0, _ in s.by('mochi'):  # ずんだ餅の雨
            if 0 <= t - t0 < 4.5:
                for k in range(26):
                    rn = random.Random(k * 7 + 1); st = t0 + rn.uniform(0, 1.9); u = t - st; x = 40 + (1840 * ((k * .618) % 1)); fl = 900 + rn.uniform(-30, 60)
                    if k == 0: st = t0 + .55; u = t - st; x, fl = 90, 470   # めたんの頭に当たる
                    if k == 1: st = t0 + .85; u = t - st; x, fl = G['ZX'] + 80, 480
                    if u < 0: continue
                    T = .62 * math.sqrt((fl + 140) / 1040); y = -140 + (fl + 140) * (u / T) ** 2; sx = sy = 1
                    if u > T:
                        w = u - T
                        if k < 2: y = fl - 260 * w + 900 * w * w; x += (260 if k == 0 else -260) * w
                        else: e = math.exp(-w * 9) * math.cos(w * 22); sx, sy = 1 + .3 * e, 1 - .35 * e; y = fl + 60 * (1 - sy)
                    if y < G['H']: a = s.g('mochi', mochi); s.b(out, a if sx == 1 else resize(a, sx, sy), int(x), int(y), min(1, (4.5 - (t - t0)) / .5))
        pe = [x for x, _ in s.by('pudding_end')]; ps = [(t0, a) for t0, a in s.by('pudding') if t0 <= t]
        if ps and not any(ps[-1][0] < x <= t for x in pe):
            t0, n = ps[-1]; b = 1 + .12 * math.exp(-(t - t0) * 9) * math.cos((t - t0) * 24); a = resize(s.g(('pd', n), lambda: pudding(int(n))), 1.25 / b, 1.25 * b); s.b(out, a, G.get('PDX', G['ZX'] - 190) - a.shape[1] // 2, G.get('PDY', 905) - a.shape[0], 1)
        for t0, txt in s.by('card'):  # 予告状が回りながら飛んでくる
            u = t - t0; D = 4.2
            if 0 <= u < D:
                def mk():
                    from PIL import Image, ImageDraw
                    im = Image.new('RGBA', (900, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((6, 6, 893, 513), 22, fill=(250, 246, 230), outline=(60, 110, 50), width=12); d.rounded_rectangle((30, 30, 869, 489), 12, outline=(140, 190, 90), width=4)
                    L = txt.split('/'); f = s.G['F'](72); d.text((450 - f.getlength(L[0]) / 2, 50), L[0], font=f, fill=(50, 100, 44))
                    for i, l in enumerate(L[1:]): f = s.G['F'](50); d.text((450 - f.getlength(l) / 2, 178 + 78 * i), l, font=f, fill=(40, 40, 40))
                    return s.G['to_bgra'](im)
                a = s.g(('cd', txt), mk); p = ease(u / .55); ang = -9 + 540 * (1 - p); sc = .3 + .7 * p; M = cv2.getRotationMatrix2D((450, 260), ang, sc); M[0, 2] += 100; M[1, 2] += 260 - 60; r = cv2.warpAffine(a, M, (1100, 920))
                s.b(out, r, int(G['PX'] + G['PW'] / 2 - 550 - 900 * (1 - p)), 40, min(1, (D - u) / .3))
        for t0, _ in s.by('scuffle'):
            u = t - t0
            if 0 <= u < 2.9:
                q = int(u * 7) % 5; a = s.g(('cl', q), lambda: cloud(q)); k = ease(u / .25) * (1 + .04 * math.sin(u * 23)); al = min(1, (2.9 - u) / .4)
                r = resize(a, max(.05, k * 1.15)); s.b(out, r, int(G['W'] / 2 - r.shape[1] / 2 + 14 * math.sin(u * 19)), int(520 - r.shape[0] / 2 + 10 * math.cos(u * 16)), al)
        for t0, tx in s.by('cutin'):
            u = t - t0; D = 1.5
            if 0 <= u < D:
                def mk():
                    b = slashes(G['W'], 520, random.Random(2)); z = G['zimg'][('angry', 'o')]; f = resize(z[:int(z.shape[0] * .46)], 1.72); return b, f
                b, f = s.g('cutin', mk); p = ease(u / .22); out_ = max(0, (u - D + .25) / .25); dx = int(G['W'] * (1 - p) - G['W'] * out_)
                s.b(out, b, dx, 250); s.b(out, f, dx + 200 + int(60 * u), 712 - f.shape[0])
                if tx: s.text(out, tx, dx + 1230, 500, 100, (255, 250, 200), 1)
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
