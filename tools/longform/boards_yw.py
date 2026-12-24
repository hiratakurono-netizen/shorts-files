# 図解・小芝居の画面（妖怪ウォッチ回）。公式素材（動画投稿用に配布の画像）＋自作の図。関数(t, ev, arg) -> BGR画面
from hqlib import *
import boards_os as o
from boards_os import E, on, note_bg, head, desk, paper, scary_bg, soft_bg
ZSPR = o.ZSPR
ORG, TEAL, DEEP, HARA = (240, 104, 20), (72, 226, 206), (14, 40, 58), (240, 214, 92)
CR = '©2019 LEVEL-5 Inc.　公式の動画投稿用素材より'
def im(n): return memo(('yw', n), lambda: cv2.imread(f'yw/img/{n}.png', cv2.IMREAD_UNCHANGED))
def cap(g, s=CR): put(g, txt(s, 'round', 25, WHITE, INK, 4), W - 26, 34, ax=1)
def warm(t): # かわいい側：オレンジ
    g = spin(burst((255, 176, 72), (255, 196, 104)), t * 5); put(g, dots((255, 255, 255), .28, 9, 70), W / 2, H / 2 - (t * 14) % 70); return g
def night(t):  # 印の側：青い夜と火の玉
    g = grad((16, 34, 60), (8, 12, 26)).copy()
    for i in range(9):
        x = 100 + i * 220 + 30 * math.sin(t * .8 + i); y = 760 - ((t * 38 + i * 131) % 900); put(g, wisp(), x, y, .3 + .12 * (i % 3), 8 * math.sin(t * 2 + i), .28)
    return vig(g, .6)
def wisp(big=False):  # 自作の火の玉
    def f(c):
        def body(k):
            c.move_to(100, 235 - 6 * k); c.curve_to(20 + 9 * k, 235 - 6 * k, 6 + 10 * k, 150, 62 + 4 * k, 96 + 10 * k); c.curve_to(84, 74 + 8 * k, 78, 40 + 14 * k, 104, 8 + 30 * k); c.curve_to(112, 62 + 8 * k, 176 - 8 * k, 90 + 6 * k, 190 - 10 * k, 150); c.curve_to(202 - 12 * k, 206, 160 - 6 * k, 235 - 6 * k, 100, 235 - 6 * k); c.close_path()
        body(0); fill(c, TEAL, 1, (18, 92, 96), 7); body(4.2); fill(c, (206, 255, 244), .9)
    return shape('wisp', 200, 244, f)
def mark(g, t, x, y, n, lab, dx, dy, r=92):  # しるし：青い丸＋番号＋名前
    if t < 0: return
    p = eo(P(t, 0, .28)); a = int(360 * p); cv2.ellipse(g, (int(x), int(y)), (r, r), 0, -90, -90 + a, INK[::-1], 20, cv2.LINE_AA); cv2.ellipse(g, (int(x), int(y)), (r, r), 0, -90, -90 + a, TEAL[::-1], 11, cv2.LINE_AA)
    q = back(P(t, .12, .3)); s = txt(lab, 'gothic', 50, WHITE, INK, 10); L = s.shape[1]; bx, by = x + dx, y + dy
    if q > .05: 
        b = shape(('mk', L), L + 96, 88, lambda c: (rrect(c, 5, 5, L + 86, 78, 36), fill(c, DEEP, 1, TEAL, 7))); put(g, b, bx, by, q); put(g, txt(n, 'gothic', 50, TEAL, INK, 6), bx - L / 2 - 6, by - 2, q); put(g, s, bx + 24, by - 2, q)
# ジバニャンの絵の中の場所（画像の割合）と、横に出す札
PT = {'1': (.755, .07, '欠けた耳', 330, -6), '2': (.935, .775, '2本のしっぽ', 140, 128), '3': (.43, .245, '火の玉のもよう', -470, -30), '4': (.52, .795, '腹巻き', -430, 44)}
def jiba(t, ev, arg):
    a = im('jiba'); h, w = a.shape[:2]; arg = arg or 'look'
    zoom = {'ear': (.72, .075, 2.9), 'ear2': (.62, .22, 1.9), 'tail': (.52, .80, 1.55), 'face': (.44, .27, 2.7), 'hara': (.52, .74, 2.3)}
    dk = arg in ('ear2', 'tail', 'face', 'three', 'four'); g = night(t) if dk else warm(t); k0 = 790 / h
    if arg in zoom:
        fx, fy, z = zoom[arg]; p = eio(P(t, 0, .55)); k = k0 * lerp(1.0 if arg != 'ear2' else 1.45, z, p) * (1 + .012 * t); cx, cy = W / 2, 440; px, py = lerp(.5, fx, p), lerp(.5, fy, p); x, y = cx - (px - .5) * w * k, cy - (py - .5) * h * k
        put(g, a, x, y, k, 0)
        at = lambda u, v: (x + (u - .5) * w * k, y + (v - .5) * h * k)
        if arg == 'ear':
            X, Y = at(.75, .065); cv2.ellipse(g, (int(X), int(Y)), (210, 210), 0, -90, -90 + int(360 * eo(P(t, .5, .3))), RED[::-1], 16, cv2.LINE_AA)
            hb = E(ev, 'heart')
            if hb >= 0:
                H_ = shape('heart', 200, 190, lambda c: (c.move_to(100, 178), c.curve_to(-20, 90, 20, 0, 100, 52), c.curve_to(180, 0, 220, 90, 100, 178), fill(c, (255, 110, 150), 1, WHITE, 10))); put(g, H_, X + 250, Y - 60, back(P(hb, 0, .35)) * (1 + .06 * math.sin(hb * 7)), 8)
        if arg == 'tail':
            for u, v, d in ((.94, .75, 0), (.19, .875, .25)): X, Y = at(u, v); cv2.ellipse(g, (int(X), int(Y)), (135, 135), 0, -90, -90 + int(360 * eo(P(t, .5 + d, .3))), TEAL[::-1], 12, cv2.LINE_AA); put(g, txt('1' if d else '2', 'gothic', 100, WHITE, INK, 14), X + (170 if not d else -170), Y - 60, back(P(t, .7 + d, .3)))
        if arg == 'face':
            s = E(ev, 'fire')
            if s < 0: put(g, txt('？', 'gothic', 190, YEL, INK, 20), 1380, 250 + 12 * math.sin(t * 5), back(P(t, .8, .3)), 8)
            else: X, Y = at(.43, .235); put(g, wisp(), X - 4, Y + 10, 2.0 * back(P(s, 0, .3)) * (1 + .03 * math.sin(s * 14)), -4, .82); put(g, txt('火の玉', 'mincho', 190, TEAL, INK, 22, (0, 0, 0)), 1330, 250, back(P(s, .15, .3)), -5)
        if arg == 'hara': put(g, txt('昭和の^おじさん？', 'pop', 120, WHITE, INK, 18), 1340, 230, back(P(t, .7, .3)), 6)
        cap(g); return g
    b = 1 + .012 * math.sin(t * 2.4); k = k0 * b; x, y = W / 2, 455; put(g, a, x, y + 6 * math.sin(t * 2.4), k, 1.2 * math.sin(t * 1.7))
    c_ = E(ev, 'count'); q = E(ev, 'q')
    if arg == 'look':
        if q >= 0: g = dark(g, 1 - .55 * eo(P(q, 0, .3))); put(g, txt('おかしな所が、【4つ】', 'gothic', 120, WHITE, INK, 20, (0, 0, 0)), W / 2, 420, back(P(q, .05, .3)), -3)
        elif c_ >= 0 and c_ < 3: n = 3 - int(c_); f = c_ % 1; put(g, txt(str(n), 'gothic', 330, WHITE, RED, 26, (0, 0, 0)), 1560, 330, 1.25 - .25 * eo(f / .25), 0)
        else: put(g, txt('3秒だけ^よく見て！', 'gothic', 92, WHITE, RED, 18, (0, 0, 0)), 400, 400, back(P(t, .2, .3)))
    at = lambda u, v: (x + (u - .5) * w * k0, y + (v - .5) * h * k0)
    for n in '1234':
        if on(ev, n): u, v, lab, dx, dy = PT[n]; X, Y = at(u, v); mark(g, E(ev, n), X, Y, n, lab, dx, dy)
    if arg == 'three' and on(ev, '3'): slam(g, txt('怖い話', 'mincho', 150, (255, 80, 90), INK, 20, (0, 0, 0)), 1430, 400, P(E(ev, '3'), .5, .25), -6)
    if arg == 'four' and on(ev, '4'): put(g, txt('怖い ×3^おかしい ×1', 'gothic', 76, YEL, INK, 16), 1450, 380, back(P(E(ev, '4'), .3, .3)))
    cap(g); return g
def beast(mode=0):  # 自作の想像図：大きくて黒い、汎用のネコの影
    def f(c):
        c.translate(20, 20); c.move_to(120, 900); c.curve_to(20, 620, 120, 420, 210, 360); c.curve_to(150, 280, 140, 160, 150, 40); c.curve_to(200, 90, 240, 120, 270, 150); c.curve_to(330, 130, 400, 130, 450, 150); c.curve_to(490, 120, 530, 80, 580, 40); c.curve_to(590, 170, 580, 290, 520, 360); c.curve_to(640, 430, 720, 640, 610, 900); c.close_path(); fill(c, (20, 18, 28), 1, (74, 66, 104), 9)
        for x, d in ((282, 1), (444, -1)): c.move_to(x - 46 * d, 236); c.curve_to(x - 10 * d, 218, x + 30 * d, 236, x + 44 * d, 262); c.curve_to(x + 8 * d, 276, x - 30 * d, 270, x - 46 * d, 236); fill(c, (255, 222, 70))
        for x in (286, 440): c.arc(x, 250, 9, 0, 7); fill(c, INK)
        c.move_to(290, 316); [c.line_to(290 + i * 18, 316 + (22 if i % 2 else 0)) for i in range(1, 9)]; rgb(c, (236, 232, 240)); c.set_line_width(7); c.stroke()
        for y, s in ((560, 0), (620, 1), (680, 0)): c.move_to(170, y); c.curve_to(260, y + 26, 330, y - 16, 420, y + 14); rgb(c, (54, 48, 78)); c.set_line_width(10); c.stroke()
    return shape('beast', 760, 930, f)
def proto(t, ev, arg):
    s, c_, m = E(ev, 'show'), E(ev, 'cute'), E(ev, 'marks'); k = eio(P(c_, 0, .5)) if c_ >= 0 else 0
    g = scary_bg(t) if k < 1 else None
    if k: w_ = warm(t); R = int(k * 1300); M = np.zeros((H, W), np.uint8); cv2.circle(M, (W // 2, 460), R, 255, -1); g = w_ if g is None else np.where(M[:, :, None] > 0, w_, g)
    if s < 0:
        put(g, desk()[:10, :10], -50, -50); put(g, paper(620, 780, 0, PAPER), W / 2, 450, back(P(t, .1, .4)), -2); put(g, txt('さいしょの絵', 'gothic', 74, INK), W / 2, 190, back(P(t, .2, .3)), -2); put(g, txt('？', 'gothic', 330, (170, 160, 150)), W / 2, 500, back(P(t, .4, .3)) * (1 + .04 * math.sin(t * 6)), -2); return g
    if k < 1:
        p = eo(P(s, 0, .35)); put(g, beast(), W / 2, 470, (1.35 - .3 * p) * (1 - .55 * k), 0, p * (1 - k), sy=1 + .012 * math.sin(t * 2.2)); 
        if k < .1: put(g, txt('※想像図です。実際の絵ではありません', 'round', 32, WHITE, INK, 6), W / 2, 42)
    if k > .3:
        a = im('jiba'); q = back(P(c_, .22, .4)); kk = 760 / a.shape[0]; put(g, a, W / 2, 455, kk * q, 2 * math.sin(t * 3)); cap(g)
        if m >= 0:
            for i, n in enumerate('1234'): u, v, lab, dx, dy = PT[n]; mark(g, m - .18 * i, W / 2 + (u - .5) * a.shape[1] * kk, 455 + (v - .5) * a.shape[0] * kk, n, lab, dx, dy)
    return g
def title(t, ev, arg):
    g = night(t); k = eio(P(t, .55, .5)); a = im('jiba'); kk = 1500 / a.shape[0]
    if k: M = np.zeros((H, W), np.uint8); cv2.circle(M, (1500, 520), int(k * 1000), 255, -1); g = np.where(M[:, :, None] > 0, warm(t), g)
    put(g, a, 1390, 800, kk * back(P(t, .5, .4)), 0); X, Y = 1390 + .235 * a.shape[1] * kk, 800 - .40 * a.shape[0] * kk; cv2.ellipse(g, (int(X + 20), int(Y)), (190, 190), 0, -90, -90 + int(360 * eo(P(t, 1.2, .35))), RED[::-1], 18, cv2.LINE_AA)
    for i, (s, f, px, col, y, x) in enumerate((('ジバニャンの', 'gothic', 112, WHITE, 190, 520), ('左耳は、', 'gothic', 190, YEL, 370, 520), ('なぜ', 'gothic', 120, WHITE, 575, 250), ('欠けている？', 'mincho', 168, (255, 84, 92), 770, 575))): put(g, txt(s, f, px, col, INK, 22, (0, 0, 0)), x, y, back(P(t, .1 + .3 * i, .3)), -2)
    cap(g); return g
def tree(t):
    s = shape('tree', 520, 760, lambda c: (c.rectangle(225, 640, 70, 110), fill(c, (130, 84, 52), 1, INK, 8), [(poly(c, [(260, y), (260 + w_, y + 250), (260 - w_, y + 250)]), fill(c, (54, 140, 88), 1, INK, 8)) for y, w_ in ((410, 240), (240, 200), (90, 150))]))
    return s
def cake(cut=0, mame=False):  # 自作のケーキ
    def f(c):
        c.save(); c.translate(260, 210); c.scale(1, .3); c.arc(0, 0, 245, 0, 7); c.restore(); fill(c, (236, 240, 246), 1, INK, 8)
        L_ = 60; Rr = 460 if not cut else (395 if cut == 1 else 262)
        c.move_to(L_, 110); c.line_to(L_, 200); c.curve_to(120, 240, 400, 240, Rr, 205 if cut < 2 else 232)
        if cut == 1: c.line_to(418, 180); c.line_to(384, 160); c.line_to(410, 132); c.line_to(372, 112)
        elif cut == 2: c.line_to(276, 200); c.line_to(250, 176); c.line_to(272, 146); c.line_to(256, 112)
        else: c.line_to(460, 110)
        c.curve_to(400, 66 if cut < 2 else 90, 120, 66, L_, 110); c.close_path(); fill(c, (255, 248, 238), 1, INK, 8)
        c.move_to(L_ + 6, 156); c.curve_to(130, 192, 330, 196, (440 if not cut else 384 if cut == 1 else 254), 166); rgb(c, (255, 140, 160)); c.set_line_width(14); c.stroke()
        for i, x in enumerate((120, 200, 290, 370)):
            if (cut == 2 and x > 240) or (cut == 1 and x > 340): continue
            c.arc(x, 84 - 8 * math.sin(i), 26, 0, 7); fill(c, (232, 52, 70), 1, INK, 6); c.arc(x - 8, 74, 5, 0, 7); fill(c, WHITE)
        if mame:
            for x, y in ((392, 128), (416, 158), (392, 184), (430, 190), (372, 106)): c.arc(x, y, 22, 0, 7); fill(c, (138, 200, 88), 1, INK, 5)
    return shape(('cake', cut, mame), 520, 300, f)
def xroom(t):
    def f(c):
        rgb(c, (88, 60, 74)); c.paint()
        for i in range(0, W, 160): c.rectangle(i, 0, 80, 760); fill(c, (98, 68, 84))
        c.rectangle(0, 750, W, 330); fill(c, (126, 84, 60)); c.rectangle(0, 738, W, 22); fill(c, (90, 58, 42)); rrect(c, 620, 120, 420, 320, 14); fill(c, (24, 30, 62), 1, (214, 190, 160), 18); c.rectangle(822, 120, 14, 320); fill(c, (214, 190, 160))
        rrect(c, 560, 700, 800, 48, 20); fill(c, (188, 120, 76), 1, (96, 58, 36), 8); [(c.rectangle(x, 746, 42, 150), fill(c, (158, 98, 60), 1, (96, 58, 36), 7)) for x in (640, 1240)]
    g = memo('xroom', lambda: vig(shape('xr0', W, H, f)[:, :, :3].copy(), .4)).copy()
    for i in range(22): x = 636 + (i * 97) % 390; y = 134 + (t * 34 + i * 71) % 290; cv2.circle(g, (x, int(y)), 4 + i % 3, (255, 250, 246), -1, cv2.LINE_AA)
    blend(g, tree(t), 1130, 0); st = shape('star', 120, 120, lambda c: (poly(c, [(60 + (56 if i % 2 == 0 else 24) * math.sin(i * math.pi / 5), 60 - (56 if i % 2 == 0 else 24) * math.cos(i * math.pi / 5)) for i in range(10)]), fill(c, YEL, 1, INK, 6))); put(g, st, 1390, 78, 1, 4 * math.sin(t * 2))
    for i, (x, y) in enumerate(((1330, 230), (1430, 280), (1290, 380), (1390, 420), (1480, 400), (1250, 570), (1350, 600), (1450, 590), (1540, 560))): cv2.circle(g, (x, y), 15, ((90, 90, 250), (90, 220, 250), (250, 190, 90))[i % 3], -1, cv2.LINE_AA); put(g, memo(('gl', i % 3), lambda i=i: shape(('glow', i % 3), 80, 80, lambda c: (c.arc(40, 40, 36, 0, 7), rgb(c, WHITE, .25), c.fill()))), x, y, .7 + .3 * math.sin(t * 2 + i))
    return g
def xmas(t, ev, arg):
    g = xroom(t); op, half = E(ev, 'open'), E(ev, 'half'); ls, nw, fd, mm = E(ev, 'last'), E(ev, 'now'), E(ev, 'fade'), E(ev, 'mame')
    if arg == 'box' and op < .05 :
        bx = shape('xbox', 420, 300, lambda c: (rrect(c, 10, 60, 400, 230, 12), fill(c, (236, 70, 84), 1, INK, 9), c.rectangle(184, 60, 52, 230), fill(c, YEL, 1, INK, 5), rrect(c, 0, 36, 420, 60, 12), fill(c, (250, 96, 108), 1, INK, 8), [(c.save(), c.translate(210, 34), c.rotate(r), c.scale(1, .5), c.arc(0, -44, 40, 0, 7), c.restore(), fill(c, YEL, 1, INK, 6)) for r in (-1, 1)])); put(g, bx, 860, 560, back(P(t, 0, .3)), 1.2 * math.sin(t * 9) * (t < 2.4)); return g
    if arg == 'box':
        put(g, cake(1, True), 870, 575, 1.25 * back(P(op, 0, .35)))
        if op > .5: cv2.ellipse(g, (1075, 585), (92, 100), 0, -90, -90 + int(360 * eo(P(op, .5, .3))), RED[::-1], 12, cv2.LINE_AA); put(g, txt('枝豆で かくした', 'pop', 54, GREEN, INK, 10), 1090, 435, back(P(op, .8, .3)), 5)
        return g
    if ls >= 0:  # 去年と今年
        g = dark(g, .42)
        for i, (lab, x, show) in enumerate((('去年', 660, ls), ('今年', 1260, nw))):
            if show < 0: continue
            q = back(P(show, 0, .35)); put(g, bubble(560, 520, PAPER, INK, 30), x, 440, q, -1.5 if i == 0 else 1.5); put(g, txt(lab, 'gothic', 70, INK), x, 250, q)
            if i == 0: a_ = 1 if fd < 0 else 1 - .93 * eo(P(fd, 0, 1.0)); put(g, cake(0), x, 440, .9 * q, 0, a_); fd >= .8 and put(g, txt('？', 'gothic', 200, (150, 140, 134)), x, 440, back(P(fd, .8, .3)))
            else: put(g, cake(1, mm >= 0), x, 440, .9 * q); [put(g, txt(s, 'pop', 46, c, INK, 9), x + dx, y, back(P(nw, d, .3)), r) for s, c, dx, y, d, r in (('ころんだ', (255, 170, 90), -170, 330, 2.0, -7), ('欠けた', (255, 110, 120), 175, 330, 2.9, 6), ('枝豆', (150, 220, 100), -170, 570, 3.8, -4), ('バレた', YEL, 170, 575, 4.9, 5))]
        return g
    put(g, cake(2 if half >= 0 else 1, half < 0), 870, 575, 1.25 * (back(P(half, 0, .3)) if half >= 0 else 1)); 
    if half >= 0: put(g, txt('来年のケーキ（予定）', 'gothic', 56, WHITE, RED, 14), 880, 385, back(P(half, .3, .3)), -4)
    return g
def say(t, ev, arg):  # 発言の要旨（この回の色）
    q, src = arg.split('|')[:2]; sad = 'ダサっ' in q; g = night(t) if not sad else vig(dark(night(t), .55), .8); ls = q.split('^'); n = len(ls); px = 132 if n < 3 else 122
    put(g, txt('“', 'mincho', 420, (40, 92, 112)), 330, 300, 1, 0, .9); y0 = 440 - (n - 1) * px * .68
    for i, l in enumerate(ls): p = P(t, .12 + i * (.3 if not sad else 1.25), .3); put(g, txt(l, 'mincho', px if not (sad and i == 2) else 210, WHITE, INK, 12, (0, 0, 0)), W / 2, y0 + i * px * 1.38 + (30 if sad and i == 2 else 0) + 22 * (1 - eo(p)), 1 + .01 * t, 0, p)
    put(g, txt(src, 'round', 34, (190, 226, 230), INK, 5), W / 2, 806, 1, 0, P(t, .5, .3)); return g
def designer(t, ev, arg):
    g = note_bg(t); head(g, t, 'ジバニャンをデザインした人'); p = back(P(t, .1, .35)); put(g, bubble(500, 560, PAPER, INK), 690, 450, p, -2); put(g, person((92, 116, 170)), 690, 350, 1.5 * p, -2); put(g, txt('長野拓造さん', 'gothic', 60, INK), 690, 565, p, -2); put(g, txt('レベルファイブ', 'round', 38, (110, 104, 110)), 690, 635, p, -2)
    a = im('jiba'); put(g, a, 1240, 450, 560 / a.shape[0] * back(P(t, .6, .35)), 3 * math.sin(t * 2)); pen = shape('pen', 60, 320, lambda c: (rrect(c, 8, 8, 44, 240, 10), fill(c, (255, 190, 70), 1, INK, 7), poly(c, [(8, 246), (52, 246), (30, 310)]), fill(c, (250, 226, 190), 1, INK, 7))); put(g, pen, 960 + 18 * math.sin(t * 7), 560, 1, 24 + 5 * math.sin(t * 7)); cap(g); return g
def mata(t, ev, arg):
    g = night(t); a = im('mata'); k = 760 / a.shape[0]; put(g, a, W / 2, 450, k * back(P(t, .05, .35)), 1.5 * math.sin(t * 2)); s = E(ev, 'hi'); put(g, txt('猫又^（ねこまた）', 'mincho', 92, WHITE, INK, 16, (0, 0, 0)), 520, 230, back(P(t, .3, .3)))
    if s >= 0:
        for u, v, d in ((.94, .40, 0), (.055, .60, .2)): X, Y = W / 2 + (u - .5) * a.shape[1] * k, 450 + (v - .5) * a.shape[0] * k; cv2.ellipse(g, (int(X), int(Y)), (100, 100), 0, -90, -90 + int(360 * eo(P(s, d, .3))), TEAL[::-1], 12, cv2.LINE_AA)
        put(g, txt('しっぽが2本', 'gothic', 70, TEAL, INK, 14), 560, 660, back(P(s, .3, .3)), -4)
    put(g, txt('©2019 LEVEL-5 Inc.　『妖怪ウォッチ4』の猫又（公式素材）', 'round', 25, WHITE, INK, 4), W - 26, 34, ax=1); return g
def fuda():  # 自作の汎用お札
    return shape('fuda', 150, 330, lambda c: (poly(c, [(8, 8), (142, 8), (142, 322), (8, 322)]), fill(c, (250, 236, 170), 1, INK, 7), [(c.move_to(75 + dx, 50), c.curve_to(20 + dx, 130, 130 + dx, 200, 75 + dx, 290), rgb(c, (200, 40, 50)), c.set_line_width(12), c.stroke()) for dx in (-14, 16)], c.arc(75, 90, 26, 0, 7), rgb(c, (200, 40, 50)), c.set_line_width(9), c.stroke()))
def tire(): return shape('tire', 150, 330, lambda c: (rrect(c, 14, 8, 122, 314, 20), fill(c, (54, 54, 62), 1, INK, 7), [(poly(c, [(30, y), (70, y + 24), (70, y + 44), (30, y + 20)]), fill(c, (150, 150, 160)), poly(c, [(120, y), (80, y + 24), (80, y + 44), (120, y + 20)]), fill(c, (150, 150, 160))) for y in range(24, 290, 46)]))
def haram(): return shape('haram', 300, 230, lambda c: (rrect(c, 12, 20, 276, 190, 34), fill(c, HARA, 1, INK, 8), [(c.move_to(x, 24), c.line_to(x, 206), rgb(c, (190, 160, 50)), c.set_line_width(6), c.stroke()) for x in range(52, 280, 40)]))
def lens():  # 腹巻きを虫めがねでアップ
    a = im('jiba'); b = np.zeros((640, 640, 3), np.uint8); b[:] = (150, 214, 255); put(b, a, 320 - (.50 - .5) * 687 * 1.75, 320 - (.795 - .5) * 954 * 1.75, 1.75); m = np.zeros((640, 640), np.uint8); cv2.circle(m, (320, 320), 300, 255, -1, cv2.LINE_AA); cv2.circle(b, (320, 320), 300, INK[::-1], 26, cv2.LINE_AA); cv2.circle(b, (320, 320), 296, YEL[::-1], 12, cv2.LINE_AA); return np.dstack([b, m])
def quiz(t, ev, arg):
    g = spin(burst((44, 60, 130), (56, 76, 156)), t * 5); g = vig(g, .5); put(g, txt('腹巻きの正体は、どれ？', 'gothic', 96, WHITE, INK, 18, (0, 0, 0)), W / 2, 90, back(P(t, .1, .3)))
    if not on(ev, 'a'): s = memo('haralens', lens); put(g, s, W / 2, 480, back(P(t, .3, .35)) * (1 + .015 * math.sin(t * 3))); cap(g, CR); return g
    okc = E(ev, 'ok')
    for i, (n, lab, col, sp, k) in enumerate((('a', 'タイヤのあと', (255, 120, 120), tire(), 1.), ('b', 'お札', (200, 150, 255), fuda(), 1.), ('c', 'ただの腹巻き', YEL, haram(), 1.05))):
        s = E(ev, n); x = 560 + i * 400; pk = E(ev, 'p' + n); xx = E(ev, 'x' + n)
        if s < 0: continue
        q = back(P(s, 0, .3)); hi = pk >= 0 and xx < 0; ok = n == 'c' and okc >= 0; q *= 1 + (.05 * math.sin(t * 9) if hi else .07 if ok else 0); al = .38 if (xx >= .2 or (okc >= 0 and n != 'c')) else 1
        put(g, shape(('qc', i, hi or ok), 370, 560, lambda c: (rrect(c, 8, 8, 354, 544, 34), fill(c, (250, 248, 252), 1, YEL if hi or ok else INK, 14 if hi or ok else 8))), x, 455, q, 0, 1); put(g, sp, x, 420, .92 * k * q, 3 * math.sin(t * 2 + i), al); put(g, txt('ABC'[i], 'gothic', 90, col, INK, 14), x - 118, 235, q); put(g, txt(lab, 'gothic', 46, INK), x, 660, q, 0, al)
        if xx >= 0: slam(g, txt('×', 'gothic', 420, RED, WHITE, 16), x, 420, P(xx, 0, .22), 0)
        if ok: slam(g, txt('○', 'gothic', 380, (240, 60, 70), WHITE, 16), x, 420, P(okc, 0, .22), 0); confetti(g, okc + 2, 40)
    c_ = E(ev, 'count')
    if 0 <= c_ < 3: n = 3 - int(c_); put(g, txt(str(n), 'gothic', 260, WHITE, RED, 24, (0, 0, 0)), W / 2, 880, 1.25 - .25 * eo((c_ % 1) / .25))
    return g
def ofuda(t, ev, arg):
    i, n = E(ev, 'idea'), E(ev, 'ng'); g = note_bg(t); head(g, t, '社長のアイデア'); p = back(P(t, .1, .35)); put(g, bubble(440, 540, PAPER, INK), 640, 460, p, -2); put(g, person((150, 96, 96)), 640, 370, 1.4 * p, -2); put(g, txt('日野晃博さん', 'gothic', 54, INK), 640, 570, p, -2); put(g, txt('レベルファイブ社長', 'round', 34, (110, 104, 110)), 640, 634, p, -2)
    if i >= 0:
        q = back(P(i, .1, .35)); put(g, bubble(700, 590, WHITE, INK, 60, .12), 1240, 420, q); f = P(i, 1.4, .8)
        for k in range(4): put(g, haram() if f < .2 + .2 * k else fuda(), 1010 + 152 * k, 380, (.5 if f < .2 + .2 * k else .85) * q, 3 * math.sin(t * 4 + k), 1 if n < 0 else .22) 
        put(g, txt('腹巻きに見せかけて…【お札】！？', 'gothic', 42, INK, None, 0, None, 1.25, 'c', RED), 1240, 610, q)
    if n >= 0: slam(g, o.stamp('不採用', RED, 170), 1240, 400, P(n, 0, .22), -12)
    return g
def showa(t, ev, arg):  # 自作：昭和の茶の間
    def f(c):
        rgb(c, (222, 186, 132)); c.paint(); [(c.rectangle(x, 0, 14, 700), fill(c, (170, 124, 76))) for x in range(0, W + 200, 320)]; c.rectangle(0, 690, W, 390); fill(c, (176, 176, 104)); [(c.rectangle(x, 690, 10, 390), fill(c, (86, 96, 54))) for x in range(200, W, 480)]
        rrect(c, 700, 300, 520, 400, 40); fill(c, (128, 78, 46), 1, INK, 10); rrect(c, 740, 340, 340, 290, 60); fill(c, (40, 46, 54), 1, INK, 8); [(c.arc(1150, y, 26, 0, 7), fill(c, (216, 200, 170), 1, INK, 6)) for y in (400, 480)]; [(c.move_to(960, 300), c.line_to(x, 150), rgb(c, INK), c.set_line_width(8), c.stroke()) for x in (840, 1080)]
        for x in (760, 1120): c.rectangle(x, 700, 36, 60); fill(c, (100, 60, 36), 1, INK, 7)
    g = memo('showa', lambda: vig(shape('showa0', W, H, f)[:, :, :3].copy(), .55)).copy(); s = E(ev, 'tv')
    if s >= 0: put(g, shape('scr', 330, 280, lambda c: (rrect(c, 5, 5, 320, 270, 54), fill(c, (206, 226, 214)))), 910, 485, 1, 0, .92 * P(s, 0, .2)); put(g, haram(), 910, 485, .8 * back(P(s, .2, .3)), 3 * math.sin(t * 5))
    put(g, txt('昭和の感じ', 'pop', 120, WHITE, (150, 70, 30), 20), W / 2, 110, back(P(t, .2, .35)), -3); return g
def catsil(col=(26, 24, 34)):  # 自作：座ったネコの影
    return shape(('catsil', col), 200, 220, lambda c: (c.move_to(60, 210), c.curve_to(30, 150, 60, 110, 74, 96), c.curve_to(56, 70, 58, 40, 60, 14), c.line_to(86, 36), c.curve_to(98, 32, 108, 32, 118, 36), c.line_to(144, 14), c.curve_to(148, 44, 146, 72, 130, 96), c.curve_to(152, 120, 168, 170, 150, 210), c.close_path(), fill(c, col), c.move_to(148, 200), c.curve_to(200, 190, 196, 130, 176, 120), rgb(c, col), c.set_line_width(14), c.set_line_cap(1), c.stroke()))
def girl(col=(26, 24, 34)):  # 自作：女の子の影（汎用）
    return shape(('girl', col), 220, 460, lambda c: (c.arc(110, 74, 54, 0, 7), fill(c, col), rrect(c, 52, 56, 116, 104, 40), fill(c, col), poly(c, [(80, 150), (140, 150), (186, 330), (34, 330)]), fill(c, col), [(rrect(c, x, 320, 24, 130, 10), fill(c, col)) for x in (76, 120)]))
def aka(t, ev, arg):  # 影絵の回想（自作）
    cry = arg == 'cry'; g = (grad((255, 190, 120), (240, 120, 110)) if not cry else grad((90, 110, 170), (50, 56, 100))).copy(); cr, jp = E(ev, 'car'), E(ev, 'jump')
    cv2.circle(g, (960, 520), 250, (150, 214, 255) if not cry else (190, 170, 150), -1, cv2.LINE_AA); cv2.rectangle(g, (0, 740), (W, H), (44, 34, 48), -1)
    for i in range(7): cv2.rectangle(g, (int(-200 + i * 330 + (0)), 830), (int(-60 + i * 330), 850), (150, 140, 150), -1)
    if not cry:
        for i in range(16): x = (i * 173 + t * 60) % 2000 - 40; y = 120 + (i * 97) % 560 + 20 * math.sin(t * 2 + i); put(g, shape('petal', 30, 22, lambda c: (c.save(), c.translate(15, 11), c.scale(1, .6), c.arc(0, 0, 12, 0, 7), c.restore(), fill(c, (255, 226, 232)))), x, y, 1, t * 80 + i * 40, .8)
    gx, cx, cy = 880, 1060, 640
    if jp >= 0: k = eio(P(jp, 0, .55)); cx = lerp(1060, 900, k); cy = 640 - 190 * math.sin(math.pi * cl(jp / .55)); gx = lerp(880, 700, eo(P(jp, .3, .4)))
    put(g, girl(), gx, 540 if not cry else 556, 1, 0 if not cry else 5, ); 
    if not cry: put(g, catsil(), cx, cy, 1, 0 if jp < 0 else -16 * math.sin(math.pi * cl(jp / .55)))
    if on(ev, 'name') and cr < 0: s = E(ev, 'name'); put(g, txt('アカマル', 'maru', 70, WHITE, (150, 60, 60), 14), 1180, 480, back(P(s, 0, .3))); put(g, txt('エミちゃん', 'maru', 70, WHITE, (150, 60, 60), 14), 700, 270, back(P(s, .9, .3)))
    if cr >= 0 and not cry:  # 光だけで見せる（ぶつかる絵は出さない）
        k = P(cr, 0, 1.4); L_ = shape('light', W, H, lambda c: (poly(c, [(W, 600), (W, 760), (200, 980), (200, 380)]), rgb(c, (255, 250, 220), .5), c.fill())); blend(g, L_, 0, 0, eo(k)); [cv2.circle(g, (int(2060 - 330 * eio(k)), y), 54, (230, 252, 255), -1, cv2.LINE_AA) for y in (640, 740)]
    if jp >= .45: g = cv2.addWeighted(g, 1 - eio(P(jp, .45, .7)), solidc((255, 250, 240)), eio(P(jp, .45, .7)), 0)
    te = E(ev, 'tear')
    if cry and te >= 0:
        d = shape('tear', 40, 60, lambda c: (c.move_to(20, 4), c.curve_to(44, 34, 34, 56, 20, 56), c.curve_to(6, 56, -4, 34, 20, 4), fill(c, (170, 224, 255), 1, WHITE, 3)))
        for i in range(4): q = ((te * .75 + i * .25) % 1); put(g, d, gx + (-24 if i % 2 else 34), 480 + 270 * q * q, .9, 0, 1 - q ** 3)
        put(g, txt('大切な友だち', 'maru', 92, WHITE, (60, 66, 120), 16), 1330, 330, back(P(te, 2.0, .35)), -3); put(g, catsil((150, 160, 206)), 1330, 520, 1.1, 0, .55 * P(te, 2.2, .5) * (.85 + .15 * math.sin(t * 3)))
    put(g, txt('※影絵は、この動画の自作イメージです', 'round', 26, WHITE, INK, 5), W - 26, 34, ax=1); return g
def kizami(t, ev, arg):  # 心に引っかかる
    s, h_ = E(ev, 'go'), E(ev, 'hook'); g = warm(t)
    if h_ < 0 and t < 3.6: confetti(g, t + 1, 40); put(g, txt('欠けてるから、', 'gothic', 150, WHITE, INK, 24, (0, 0, 0)), W / 2, 300, back(P(t, .05, .3)), -3); put(g, txt('忘れない！', 'gothic', 230, YEL, INK, 28, (0, 0, 0)), W / 2, 560, back(P(t, .5, .3)) * (1 + .02 * math.sin(t * 8)), -3); return g
    g = cv2.addWeighted(g, .55, solidc((255, 246, 230)), .45, 0); u = t - 3.6 if t > 3.6 else t; hd = shape('head', 420, 480, lambda c: (c.arc(210, 190, 170, 0, 7), fill(c, (92, 96, 130)), rrect(c, 120, 320, 180, 160, 40), fill(c, (92, 96, 130)))); put(g, hd, W / 2, 470); put(g, txt('心', 'mincho', 150, WHITE), W / 2, 410)
    for i in range(2):  # 丸はころがって通りすぎる
        q = ((u * .55 + i * .5) % 1); x = 440 + 1050 * q; y = 220 - 60 * math.sin(math.pi * q); put(g, shape('ballA', 120, 120, lambda c: (c.arc(60, 60, 52, 0, 7), fill(c, (250, 250, 255), 1, INK, 7))), x, y, .9, q * 500)
    put(g, txt('きれいなだけ → 通りすぎる', 'gothic', 54, INK, WHITE, 10), W / 2, 60, back(P(t, .1 if h_ < 0 else 0, .3)))
    if h_ >= 0: p = eo(P(h_, 0, .45)); put(g, shape('ballB', 120, 120, lambda c: (c.move_to(60, 60), c.arc(60, 60, 52, -.2, 5.4), c.close_path(), fill(c, YEL, 1, INK, 7))), lerp(1500, 1105, p), lerp(200, 430, p), 1.1, 40 * (1 - p) + 4 * math.sin(h_ * 8)); put(g, txt('カチッ', 'pop', 84, RED, WHITE, 14), 1270, 330, back(P(h_, .4, .3)), 8); put(g, txt('「あれ？」→ 引っかかる', 'gothic', 60, RED, WHITE, 12), W / 2, 790, back(P(h_, .6, .3)))
    return g
PS_ = {'1': (.345, .035, '耳', -190, 20), '2': (.86, .27, '2本のしっぽ', 260, -20), '3': (.21, .155, '火の玉', -260, 60), '4': (.33, .575, '腹巻き', -300, 60)}
def shadow(t, ev, arg):
    s = E(ev, 'show'); a = im('shadow')
    if arg == 'hide':
        g = scary_bg(t); k = 900 / a.shape[0]
        if s < 0: sil = memo('shsil', lambda: np.dstack([np.full(a.shape[:2] + (3,), (74, 22, 40), np.uint8), a[:, :, 3]])); put(g, sil, W / 2, 470, k * (1 + .02 * t), 0, eo(P(t, .3, .5))); put(g, txt('？', 'gothic', 300, (255, 84, 92), INK, 20), W / 2, 400, back(P(t, .8, .3)) * (1 + .03 * math.sin(t * 6)))
        else: put(g, a, W / 2, 470, k * (1.5 - .5 * eo(P(s, 0, .25))) * (1 + .012 * s)); cap(g, CR.replace('公式', '『妖怪ウォッチ4』公式'))
        return g
    g = night(t); b = im('jiba'); p = eo(P(t, 0, .4)); k = 790 / a.shape[0]; put(g, b, 1400 + 300 * (1 - p), 610, 420 / b.shape[0], 2 * math.sin(t * 2)); X0, Y0 = 860, 465; put(g, a, X0, Y0, k); put(g, txt('いつもの姿', 'gothic', 40, WHITE, INK, 9), 1400, 365, p); cap(g, CR.replace('公式', '『妖怪ウォッチ4』公式'))
    c_ = E(ev, 'count')
    if 0 <= c_ < 5: n = 5 - int(c_); put(g, txt(str(n), 'gothic', 300, WHITE, RED, 26, (0, 0, 0)), 1360, 860, 1.25 - .25 * eo((c_ % 1) / .25))
    elif c_ < 0: put(g, txt('4つの印を、さがせ！', 'gothic', 74, YEL, INK, 18, (0, 0, 0)), 1400, 130, back(P(E(ev, 'sagase'), 0, .3)) if on(ev, 'sagase') else 0)
    for n in '1234':
        if on(ev, n): u, v, lab, dx, dy = PS_[n]; mark(g, E(ev, n), X0 + (u - .5) * a.shape[1] * k, Y0 + (v - .5) * a.shape[0] * k, n, lab, dx, dy, 74)
    if on(ev, '4'): confetti(g, E(ev, '4') + 2, 34)
    return g
def kuraberu(t, ev, arg):
    g = scary_bg(t); a = im('shadow'); l = E(ev, 'link'); put(g, beast(), 640, 500, .78 * back(P(t, .1, .35))); q = back(P(t, 1.6, .35)); put(g, a, 1290, 480, 790 / a.shape[0] * q); put(g, txt('最初の絵（想像図）', 'gothic', 46, WHITE, INK, 10), 640, 60, back(P(t, .2, .3))); put(g, txt('2017年のシャドウサイド', 'gothic', 46, WHITE, INK, 10), 1290, 60, q)
    if l >= 0: slam(g, txt('原点', 'mincho', 210, (255, 84, 92), INK, 24, (0, 0, 0)), 965, 400, P(l, .6, .25), -5); put(g, txt('※最初の絵をもとにした、という発表は確認できていません', 'round', 28, WHITE, INK, 5), W / 2, 822, 1, 0, P(l, 1.2, .3))
    put(g, txt('©2019 LEVEL-5 Inc.　『妖怪ウォッチ4』公式素材より', 'round', 24, WHITE, INK, 4), W - 26, 118, ax=1); return g
def count(t, ev, arg):
    s = E(ev, 'go'); g = note_bg(t) if s < 0 else warm(t); head(g, t, '1作目の、国内の販売本数')
    if s < 0: h1 = 54; put(g, txt('最初の週', 'round', 60, WHITE), 640, 300, back(P(t, .1, .3))); put(g, txt('約5万4,000本', 'gothic', 120, WHITE, INK, 16), 960, 430, back(P(t, .3, .3))); put(g, txt('2014年1月　アニメ放送スタート', 'gothic', 64, YEL, INK, 12), W / 2, 640, back(P(t, 1.8, .3))); return g
    n = int(54000 + (1001890 - 54000) * eo(s / .9)); put(g, txt(f'{n:,}本', 'gothic', 176, YEL, INK, 26, (0, 0, 0)), W / 2, 430, 1 + .06 * eo(P(s, .9, .2)) * (1 + .3 * math.sin(s * 9))); put(g, txt('発売から46週（ファミ通調べ・推計）', 'round', 46, WHITE, INK, 10), W / 2, 640, back(P(s, .5, .3))); confetti(g, s + 1, 60); return g
def award(t, ev, arg):
    g = vig(spin(burst((150, 30, 50), (176, 44, 62)), t * 6), .55); a = im('jiba'); put(g, a, 1230, 470, 720 / a.shape[0] * back(P(t, .1, .35)), 3 * math.sin(t * 3)); m = shape('medal', 380, 380, lambda c: ([(c.save(), c.translate(190, 190), c.rotate(i * math.pi / 8), poly(c, [(-34, 0), (34, 0), (0, -186)]), c.restore(), fill(c, (250, 190, 50))) for i in range(16)], c.arc(190, 190, 140, 0, 7), fill(c, (255, 220, 96), 1, (170, 110, 20), 9)))
    put(g, m, 690, 430, 1.25 * back(P(t, .5, .35)), 4 * math.sin(t * 2)); put(g, txt('最優秀^キャラクター賞', 'gothic', 46, (120, 66, 10), None, 0, None, 1.3), 690, 418, 1.0 * back(P(t, .7, .3))); put(g, txt('ファミ通アワード2014', 'gothic', 70, WHITE, INK, 14), 800, 90, back(P(t, .2, .3))); confetti(g, t + 1, 44, a=.9); cap(g); return g
def matome(t, ev, arg):
    a_, b_ = E(ev, 'a'), E(ev, 'b'); g = warm(t) if b_ >= 0 else note_bg(t); j = im('jiba')
    put(g, txt('きれいなだけ', 'gothic', 84, WHITE, INK, 14), 640, 170, back(P(a_, 0, .3)) if a_ >= 0 else 0); a_ >= 0 and put(g, txt('→ 忘れられる', 'gothic', 84, (190, 196, 214), INK, 14), 1290, 170, back(P(a_, .9, .3)), 0, 1)
    if a_ < 0: put(g, txt('なぜ、耳を欠けさせた？', 'gothic', 120, YEL, INK, 20, (0, 0, 0)), W / 2, 420, back(P(t, .2, .3)))
    if b_ >= 0: put(g, j, 1370, 560, 560 / j.shape[0] * back(P(b_, 0, .35)), 2 * math.sin(t * 3)); put(g, txt('欠けた所があるから^【忘れられない】', 'gothic', 88, WHITE, INK, 18, (0, 0, 0), 1.35), 745, 520, back(P(b_, .15, .35)), -2); put(g, txt('※この動画の考えです', 'round', 30, WHITE, INK, 6), 780, 760); cap(g)
    return g
def comment(t, ev, arg):
    s = E(ev, 'ex'); g = spin(burst((120, 200, 190), (134, 212, 200)), t * 5); put(g, bubble(1240, 310, WHITE, INK, 50, .2), W / 2, 250, back(P(t, .1, .35))); put(g, txt('いちばん忘れられない^【妖怪】は、だれ？', 'gothic', 88, INK, None, 0, None, 1.25, 'c', ROSE), W / 2, 220, back(P(t, .2, .35)))
    for i, n in enumerate(('whis', 'koma', 'komaj')): a = im(n); put(g, a, 660 + i * 300, 600, 330 / a.shape[0] * back(P(t, .5 + .2 * i, .35)), 4 * math.sin(t * 3 + i), 1 if s < 0 else .5)
    if s >= 0: put(g, bubble(900, 170, (240, 246, 250), (130, 150, 160), 40), W / 2, 600, back(P(s, 0, .25))); st = 'めたん'; n = int(cl(s / .7) * 3); n and put(g, txt(st[:n], 'round', 64, INK, al='l'), 560, 580, ax=0)
    cap(g); return g
def end(t, ev, arg):
    g = warm(t); confetti(g, t, 30, a=.7); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (190, 80, 20), 18), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(940, 600, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)))
    put(g, txt('チャンネル登録で、次の「なぜ？」も届きます', 'gothic', 38, INK), W / 2, 290, back(P(t, .45, .3))); put(g, txt('※ケーキの話は創作です^※発言は要旨です。出典は概要欄にのせています^^ゲーム画像：©2019 LEVEL-5 Inc.^VOICEVOX：ずんだもん／四国めたん^青山龍星／春日部つむぎ^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 32, (84, 80, 92), None, 0, None, 1.4), W / 2, 520, 1, 0, P(t, .6, .3)); return g
B = {k: v for k, v in globals().items() if callable(v) and k in 'jiba proto title xmas say designer mata quiz ofuda showa aka kizami shadow kuraberu count award matome comment end'.split()}
