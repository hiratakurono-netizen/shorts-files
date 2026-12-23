# 図解・小芝居の画面（ダンガンロンパ回）。すべて自作。関数(t=表示からの秒, ev={合図名:経過秒 or None}, arg) -> BGR画面
from hqlib import *
def E(ev, k): v = ev.get(k); return -1 if v is None else v
def on(ev, k): return E(ev, k) >= 0
# ---- 世界の色：怖い＝黒×赤×明朝 / やさしい＝桃×クリーム×丸文字 ----
def scary_bg(t, k=1.):
    g = grad((34, 6, 14), (6, 4, 8)).copy()
    put(g, dots((150, 16, 34), .10), W / 2 + (t * 9) % 46, H / 2, 1); return vig(g, .75)
def toscary(g, k):  # 明るい画面を赤黒く沈める
    return g if k <= 0 else cv2.addWeighted(cv2.convertScaleAbs(g, alpha=1 - .9 * k), 1, scary_bg(0), k * .9, 0)
def soft_bg(t):
    g = spin(burst((255, 214, 226), (255, 232, 214)), t * 7); put(g, dots((255, 255, 255), .5, 8, 60), W / 2, H / 2 - (t * 14) % 60); return g
def note_bg(t, c1=(38, 42, 66), c2=(20, 22, 38)):  # ふつうの解説用（濃紺のノート）
    g = grad(c1, c2).copy()
    def f(c):
        for x in range(0, W + 130, 64): c.move_to(x, 0); c.line_to(x, H + 64)
        for y in range(0, H + 130, 64): c.move_to(0, y); c.line_to(W + 64, y)
        rgb(c, (120, 134, 190), .13); c.set_line_width(2); c.stroke()
    blend(g, shape('grid', W + 64, H + 64, f), -((t * 8) % 64), -((t * 5) % 64)); return vig(g, .45)
def head(g, t, s, sub=None):  # 左上の見出し
    p = eo(P(t, 0, .35)); l = txt(s, 'gothic', 46, WHITE); w = l.shape[1] + 40
    b = shape(('hd', w), w, 84, lambda c: (poly(c, [(0, 0), (w, 0), (w - 24, 84), (0, 84)]), fill(c, RED)))
    x = -w * (1 - p); blend(g, b, x, 34); blend(g, l, x + 14, 40)
    if sub: put(g, txt(sub, 'round', 30, (205, 212, 236), al='l'), x + 26, 146, ax=0)
def credit(g, s): put(g, txt(s, 'round', 25, (222, 226, 240), INK, 4), W - 26, 40, ax=1)

# ---- 0 つかみ ----
def exp_a(t, ev, arg):
    g = scary_bg(t); cone = shape('cone', W, H, lambda c: (poly(c, [(760, 0), (1160, 0), (1560, H), (360, H)]), rgb(c, (220, 40, 60), .16), c.fill()))
    blend(g, cone, 0, 0, .8 + .2 * math.sin(t * 3)); p = P(t, 0, .22)
    put(g, txt('処刑', 'mincho', 520, (232, 30, 48), (30, 0, 6), 14, (0, 0, 0)), W / 2, 500, (1.5 - .5 * eo(p)) * (1 + .035 * t), 0, cl(p * 3))
    put(g, txt('A', 'gothic', 130, WHITE, RED, 12), 210, 190, back(P(t, .1, .3))); return g
def exp_b(t, ev, arg):
    g = soft_bg(t); confetti(g, t + 3, 40)
    for i, ch in enumerate('おしおき'):
        p = P(t, .08 * i, .32); y = 490 + 26 * math.sin(t * 5 - i * .8)
        put(g, txt(ch, 'pop', 330, ROSE, WHITE, 22, (214, 120, 160)), 510 + i * 300, y, back(p), 7 * math.sin(t * 3 + i))
    put(g, txt('B', 'gothic', 130, WHITE, ROSE, 12), 210, 190, back(P(t, .1, .3))); return g
def which(t, ev, arg):
    s = E(ev, 'swap'); sh = 190 * eo(P(t, 0, .4))
    if s < 0:  # 左右に分割
        M = memo('diag', lambda: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.array([[0, 0], [1080, 0], [840, H], [0, H]])], 255))
        la, lb = scary_bg(t), soft_bg(t); vb = E(ev, 'b'); kb = eo(P(vb, 0, .35)) if vb >= 0 else 0; g = np.where(M[:, :, None] > 0, la, lb); q = eo(P(t, 0, .3))
        put(g, txt('処刑', 'mincho', 330, (232, 30, 48), (30, 0, 6), 12, (0, 0, 0)), 540 - 300 * (1 - q), 500, 1 + .02 * math.sin(t * 3)); put(g, txt('A', 'gothic', 90, WHITE, RED, 10), 420, 270)
        put(g, txt('おしおき', 'pop', 210, ROSE, WHITE, 18, (214, 120, 160)), 1400 + 300 * (1 - q), 480 + 10 * math.sin(t * 5), 1 + .05 * kb * (1 + math.sin(t * 9)), 2 * math.sin(t * 3))
        if kb: put(g, txt('やさしい言葉なのに…', 'round', 56, WHITE, ROSE, 14), 1260, 690, back(P(vb, .7, .3))); put(g, txt('B', 'gothic', 90, WHITE, ROSE, 10), 1440, 270); cv2.line(g, (1080, 0), (840, H), (255, 255, 255), 14, cv2.LINE_AA)
        put(g, txt('どっちが怖い？', 'gothic', 104, YEL, INK, 16, (0, 0, 0)), W / 2, 150, back(P(t, .1, .35)) * (1 + .02 * math.sin(t * 5))); return g
    g = soft_bg(t); k = eo(P(s, 1.3, .5)); g = toscary(g, k)
    put(g, txt('言葉は', 'round', 74, INK if k < .5 else WHITE), 640, 250, 1, 0, cl(s * 4)); put(g, txt('やさしい', 'pop', 170, ROSE, WHITE, 14), 1080, 250, back(P(s, .05, .35)))
    ar = shape('arrow', 120, 150, lambda c: (poly(c, [(40, 5), (80, 5), (80, 80), (115, 80), (60, 145), (5, 80), (40, 80)]), fill(c, YEL, 1, INK, 6)))
    put(g, ar, W / 2, 415 + 12 * math.sin(t * 7), back(P(s, .6, .3))); 
    if s > 1.2: slam(g, txt('怖い', 'mincho', 290, (240, 36, 54), (20, 0, 4), 14, (0, 0, 0)), W / 2 + 90, 640, P(s, 1.25, .25), -3); put(g, txt('なのに', 'round', 74, WHITE), 610, 640, 1, 0, P(s, 1.2, .2))
    return g
def desk():
    def f(c):
        rgb(c, (74, 48, 34)); c.paint(); r = np.random.default_rng(4)
        for i in range(90):
            y = r.uniform(0, H); c.move_to(0, y); c.curve_to(600, y + r.uniform(-22, 22), 1300, y + r.uniform(-22, 22), W, y + r.uniform(-12, 12)); rgb(c, (50, 31, 22), r.uniform(.1, .45)); c.set_line_width(r.uniform(1, 6)); c.stroke()
        for y in (270, 560, 850): rgb(c, (30, 18, 12), .9); c.rectangle(0, y, W, 5); c.fill()
    return memo('desk', lambda: vig(shape('desk0', W, H, f)[:, :, :3].copy(), .7))
def paper(w, h, lines=0, col=PAPER, ly=330):
    def f(c):
        c.rectangle(16, 18, w - 26, h - 26); fill(c, (0, 0, 0), .35); c.rectangle(6, 6, w - 26, h - 26); fill(c, col)
        for i in range(lines): c.rectangle(70, ly + i * 52, (w - 170) * (.95 if i % 3 != 2 else .6), 12); fill(c, (150, 146, 140), .5)
    return shape(('paper', w, h, lines, col, ly), w, h, f)
def kikaku(t, ev, arg):
    g = desk().copy(); p = eo(P(t, 0, .5)); s = E(ev, 'title'); z = 1 + .05 * eo(P(t, 0, 6)) + (.05 * eo(P(s, 0, .3)) if s >= 0 else 0); y0 = 470 + 700 * (1 - p); r = -3 * p
    put(g, paper(1240, 960, 5, PAPER, 590), W / 2, y0, z, r)
    put(g, txt('新作ゲーム　企画書', 'round', 44, (90, 84, 80)), W / 2, y0 - 330 * z, z, r)
    if s < 0:
        for i in range(5): put(g, txt('？', 'gothic', 120, (176, 168, 158)), W / 2 - 320 + i * 160, y0 - 190 * z + 8 * math.sin(t * 6 + i), z * back(P(t, .3 + i * .1, .3)), r)
    else:
        slam(g, txt('処刑学園', 'mincho', 236, (196, 14, 34), None, 0), W / 2, y0 - 178, P(s, 0, .22), -3); put(g, txt('と　絶望高校生', 'mincho', 92, (40, 34, 36)), W / 2 + 8, y0 - 8, 1, -3, P(s, .45, .3))
        g = np.roll(g, int(14 * math.sin(s * 70) * (1 - cl(s / .35))), 0)
    put(g, txt('※紙のデザインは再現イメージです（題名は、2回目の社内会議のもの）', 'round', 25, WHITE, INK, 4), W - 24, 38, ax=1); return g
def flip(t, ev, arg):
    s, dk = E(ev, 'flip'), E(ev, 'dark'); k = 0 if s < 0 else eo(P(s, .16, .4)); a = scary_bg(t); b = soft_bg(t)
    if 0 < k < 1:  # 丸く塗りかわる
        R = int(k * 1250); m = np.zeros((H, W), np.uint8); cv2.circle(m, (W // 2, 440), R, 255, -1); g = np.where(m[:, :, None] > 0, b, a)
    else: g = b if k >= 1 else a
    d = 0 if dk < 0 else eio(P(dk, .1, .9))
    if d: g = toscary(g, d)
    if s < .16:
        q = 1 if s < 0 else 1 - s / .16; w = txt('処刑', 'mincho', 420, (232, 30, 48), (30, 0, 6), 12, (0, 0, 0)); put(g, w, W / 2, 440, (1.25 - .25 * eo(P(t, 0, .25))) * (1 + .02 * t), 0, 1, sx=max(q, .02))
    else:
        q = back(P(s, .16, .32))
        if d:  # 影だけが大きくなる
            put(g, txt('おしおき', 'pop', 310, (70, 0, 14)), W / 2 + 24, 440 + 150 * d, 1 + .5 * d, 0, .9 * d, sy=1.3)
        put(g, txt('おしおき', 'pop', 310, ROSE, WHITE, 20, None if d else (214, 120, 160)), W / 2, 440 + 8 * math.sin(t * 4), 1, 2 * math.sin(t * 2.4), 1, sx=max(q, .02))
        if not d: confetti(g, s + 2, 34, a=cl(s * 3))
    return g
def gift(r=1., glow=False):
    def f(c):
        c.translate(210, 230); rrect(c, -150, -90, 300, 230, 22); fill(c, (255, 170, 200), 1, INK, 9)
        c.save(); rrect(c, -146, -86, 292, 222, 20); c.clip()
        for i in range(-4, 5):
            for j in range(-3, 4): c.arc(i * 62 + (j % 2) * 31, j * 52 + 20, 9, 0, 7); fill(c, WHITE, .75)
        c.rectangle(-26, -100, 52, 260); fill(c, (255, 224, 90)); c.restore()
        rrect(c, -170, -120, 340, 66, 16); fill(c, (255, 140, 182), 1, INK, 9); c.rectangle(-26, -116, 52, 58); fill(c, (255, 224, 90))
        for sg in (-1, 1): c.move_to(0, -122); c.curve_to(sg * 40, -230, sg * 150, -210, sg * 120, -150); c.curve_to(sg * 100, -112, sg * 40, -116, 0, -122); fill(c, (255, 224, 90), 1, INK, 8)
        c.arc(0, -126, 22, 0, 7); fill(c, (255, 206, 60), 1, INK, 8)
    return shape('gift', 420, 400, f)
def spike(ph=0):
    def f(c):
        c.translate(220, 220); n = 14; pts = []
        for i in range(n * 2): r = 205 if i % 2 == 0 else 128; a = math.pi * i / n; pts.append((r * math.cos(a), r * math.sin(a)))
        poly(c, pts); fill(c, (34, 26, 40), 1, (226, 40, 58), 8); c.arc(0, 0, 118, 0, 7); fill(c, (50, 38, 56))
        for sg in (-1, 1): poly(c, [(sg * 18, -10), (sg * 74, -44), (sg * 66, 6)]); fill(c, (255, 60, 70))
        c.move_to(-60, 44); [c.line_to(-60 + i * 20, 44 + (20 if i % 2 else 0)) for i in range(7)]; rgb(c, (255, 60, 70)); c.set_line_width(9); c.set_line_join(1); c.stroke()
    return shape('spike', 440, 440, f)
def wrap(t, ev, arg):
    w, q, ke, dk = E(ev, 'wrap'), E(ev, 'q'), E(ev, 'key'), E(ev, 'dark'); g = note_bg(t); k = 0 if w < 0 else eio(P(w, .3, .5))
    if w >= 0: g = cv2.addWeighted(g, 1 - k, soft_bg(t), k, 0)
    if dk >= 0: g = toscary(g, eio(P(dk, 0, .8)))
    cx, cy = W / 2, 430; sh = 7 * math.sin(t * 24) * .35
    if dk >= 0: d = eo(P(dk, 0, 1.)); put(g, memo('spk_sh', lambda: np.dstack([np.zeros_like(spike()[:, :, :3]) + np.array([24, 4, 74], np.uint8), spike()[:, :, 3]])), cx, cy - 30 * d, 1.1 + 1.05 * d, 4 * math.sin(t), .85 * d)
    if w < .3:
        put(g, spike(), cx + sh, cy, back(P(t, .1, .4)) * (1 + .03 * math.sin(t * 6)), 3 * math.sin(t * 3))
        put(g, txt('怖いもの', 'mincho', 84, (255, 92, 100), INK, 10), cx, 740, back(P(t, .35, .3)))
    else:
        put(g, gift(), cx, cy + 6 * math.sin(t * 4), back(P(w, .3, .4)) * 1.15, 3 * math.sin(t * 5))
        lab = '怖い中身　＋　【やさしい包み紙】'
        put(g, txt(lab, 'round', 68, WHITE, INK, 12, None, 1.25, 'c', (255, 170, 205)), cx, 745, back(P(w, .6, .35)))
        if .3 < w < 1.3: confetti(g, w + 1, 40, 7, a=1 - P(w, .9, .4))
    if ke >= 0: put(g, txt('きょうのカギ', 'gothic', 74, YEL, INK, 12, (0, 0, 0)), cx, 150, back(P(ke, 0, .3)), -3)
    if q >= 0: put(g, txt('？', 'gothic', 260, YEL, INK, 16), cx + 330, 330 + 14 * math.sin(t * 5), back(P(q, 0, .3)), 12)
    return g
def title(t, ev, arg):
    g = scary_bg(t); k = eio(P(t, .75, .5))
    if k: R = int(k * 1400); m = np.zeros((H, W), np.uint8); cv2.circle(m, (W, H), R + 200, 255, -1); g = np.where(m[:, :, None] > 0, soft_bg(t), g)
    put(g, txt('なぜ', 'gothic', 110, WHITE, INK, 14), 330, 220, back(P(t, .05, .3)), -5); put(g, txt('「処刑」', 'mincho', 250, (232, 30, 48), WHITE, 14, (0, 0, 0)), 800, 300, 1.4 - .4 * eo(P(t, .15, .25)), 0, P(t, .15, .1))
    put(g, txt('は', 'gothic', 110, WHITE, INK, 14), 1310, 350, back(P(t, .4, .3)))
    put(g, txt('「おしおき」', 'pop', 250, ROSE, WHITE, 22, (214, 120, 160)), 1010, 650, back(P(t, .85, .4)), 2 * math.sin(t * 4)); put(g, txt('になったのか', 'gothic', 120, WHITE, INK, 16), 1180, 890, back(P(t, 1.15, .3)))
    put(g, spike(), 230, 700, .62 * back(P(t, .5, .3)), t * 20); put(g, gift(), 1660, 250, .7 * back(P(t, 1.2, .35)), 8 * math.sin(t * 4)); return g

# ---- 1 会議 ----
def kaigi(t, ev, arg):
    g = note_bg(t); head(g, t, '2009年　新しいゲームの案'); p = back(P(t, .4, .4))
    put(g, bubble(430, 520, PAPER, INK), 620, 470, p, -2); put(g, person((86, 110, 160)), 620, 390, 1.35 * p); put(g, txt('小高和剛さん', 'gothic', 52, INK), 620, 590, p); put(g, txt('シナリオ担当', 'round', 34, (110, 104, 110)), 620, 650, p)
    q = back(P(t, 3.0, .4)); put(g, paper(420, 520, 3), 1240 + 10 * math.sin(t * 2), 450, q, 5); put(g, txt('新しい^ゲームの案', 'gothic', 56, INK), 1235, 350, q, 5)
    bulb = shape('bulb', 180, 220, lambda c: (c.arc(90, 86, 66, 0, 7), fill(c, YEL, 1, INK, 8), rrect(c, 62, 150, 56, 50, 10), fill(c, (200, 204, 214), 1, INK, 7)))
    put(g, bulb, 930, 270 - 12 * abs(math.sin(t * 4)), .9 * back(P(t, 2.2, .3))); put(g, txt('（スパイク／いまのスパイク・チュンソフト）', 'round', 30, (205, 212, 236)), W / 2, 790, 1, 0, P(t, .8, .3)); return g
def rule(t, ev, arg):
    h, m = E(ev, 'hit'), E(ev, 'miss'); g = note_bg(t) if m < 0 else scary_bg(t); head(g, t, '学級裁判のルール')
    n = 8
    for i in range(n * 2):
        x = 480 + (i % n) * 137; y = 330 + (i // n) * 235; cul = i == 5
        if m >= 0: bad = (not cul) and m > .1 + .045 * i
        else: bad = cul and h >= 1.0
        c = (226, 40, 58) if bad else ((96, 112, 160) if not cul or m < 0 else (108, 176, 110)); s = back(P(t, .03 * i, .3)); put(g, person(c), x + (5 * math.sin(t * 40 + i) if bad and m >= 0 else 0), y, .98 * s)
        if bad: put(g, txt('罰', 'maru', 54, WHITE, BLOOD, 5), x, y + 22, s)
    if m < 0:
        if h >= .8: put(g, txt('当たり　→　【犯人だけ】が罰', 'gothic', 72, WHITE, INK, 12), W / 2, 740, back(P(h, .8, .3)))
    else: slam(g, txt('はずれ　→　《犯人以外、全員》', 'gothic', 86, WHITE, INK, 14, (0, 0, 0)), W / 2, 740, P(m, .1, .25), -2)
    return g
def graph4(t, ev, arg):
    b, l = E(ev, 'bar'), E(ev, 'line'); g = note_bg(t); head(g, t, '1回目の社内会議', 'PSPの「文章を読んで進めるゲーム」の見込み'); k = eo(P(l, .3, .8)) if l >= 0 else 0; y0, y1 = 780, 780 - 330 * k
    cv2.line(g, (560, 790), (1360, 790), (220, 224, 240), 6, cv2.LINE_AA)
    if k: bar = shape('bar4', 260, 340, lambda c: (rrect(c, 4, 4, 252, 336, 18), fill(c, (110, 190, 240), 1, INK, 8))); blend(g, bar[:int(334 * k) + 1], 830, y1)
    if l >= 1.0: cv2.line(g, (560, 445), (1360, 445), (64, 60, 240), 10, cv2.LINE_AA); put(g, txt('4万本が上限', 'gothic', 84, (255, 96, 100), INK, 12), 960, 375, back(P(l, 1.0, .3)))
    if b >= 0: slam(g, stamp('不合格', RED, 170), 960 if l < 0 else 1370, 480 if l < 0 else 590, P(b, .2, .22), -12, 1.1 if l < 0 else .7)
    return g
def screening(t, ev, arg):
    c_ = E(ev, 'clap'); g = grad((22, 20, 32), (8, 8, 14)).copy(); fl = 1 + .05 * math.sin(t * 11)
    blend(g, shape('beam', W, H, lambda c: (poly(c, [(940, H), (980, H), (1500, 90), (420, 90)]), rgb(c, (255, 236, 210), .12), c.fill())), 0, 0, fl)
    scr = scary_bg(t)[60:660, 420:1500].copy(); cv2.rectangle(g, (408, 78), (1512, 702), (240, 240, 244), -1); g[90:690, 420:1500] = scr
    put(g, txt('罰を受ける場面', 'mincho', 116, (232, 30, 48), (20, 0, 4), 10), 960, 320, 1 + .02 * t); put(g, txt('試作の映像', 'round', 54, WHITE), 960, 470); put(g, txt('※スクリーンの中身は再現イメージです', 'round', 25, (220, 220, 230)), 960, 650)
    for i in range(9): put(g, person((14, 14, 22)), 250 + i * 180, 900 + (14 * abs(math.sin(t * 9 + i)) if c_ >= 0 else 0) * -1, 1.5)
    if c_ >= 0: put(g, txt('合格？', 'pop', 150, YEL, INK, 14), 1390, 190 + 10 * math.sin(t * 8), back(P(c_, 0, .3)), 10); confetti(g, c_ + 2, 30, a=.9)
    return g
def quote(t, ev, arg):
    q, src = arg.split('|')[:2]; soft = 'ドラえもん' in q; g = (soft_bg(t) if soft else scary_bg(t)); n = q.count('^') + 1; px = 200 if max(len(l) for l in q.split('^')) <= 7 and n < 3 else (150 if n < 3 else 140)
    if soft: g = cv2.addWeighted(g, .8, solidc(WHITE), .2, 0)
    put(g, txt('“', 'mincho', 420, (255, 190, 210) if soft else (130, 12, 30)), 330, 330, 1, 0, .8)
    lines = q.split('^'); y0 = 470 - (n - 1) * px * .66
    for i, l in enumerate(lines): p = P(t, .12 + i * .28, .3); put(g, txt(l, 'maru' if soft else 'mincho', px, (90, 40, 66) if soft else WHITE, WHITE if soft else (10, 0, 4), 10), W / 2, y0 + i * px * 1.32 + 24 * (1 - eo(p)), 1 + .012 * t, 0, p)
    put(g, txt(src, 'round', 34, (120, 70, 92) if soft else (236, 206, 150)), W / 2, 800, 1, 0, P(t, .5, .3)); return g
def voices(t, ev, arg):
    g = note_bg(t, (48, 30, 44), (22, 14, 26)); head(g, t, '2回目の会議での声')
    for i, (s, x, y, r) in enumerate((('いじめに見える', 640, 330, -6), ('グロはいらない', 1290, 430, 5), ('売れても、1〜2万本', 860, 620, -2))):
        p = P(t, .1 + i * 1.35, .32); w = 200 + 72 * len(s); k = 1 - eo(p)
        if p > 0: put(g, bubble(w, 210, WHITE, INK, 40, .3 if i % 2 else .7), x, y - 260 * k, 1, r); put(g, txt(s, 'gothic', 66, INK), x, y - 26 - 260 * k, 1, r)
    return g
def door(t, ev, arg):
    o, go = E(ev, 'open'), E(ev, 'go'); g = grad((60, 50, 56), (24, 20, 26)).copy(); k = eio(P(o, 0, .9)) if o >= 0 else 0
    cv2.rectangle(g, (650, 90), (1270, 860), (214, 240, 255) if k else (20, 20, 26), -1)
    if k: put(g, shape('light', 1500, 1000, lambda c: (poly(c, [(440, 0), (1060, 0), (1500, 1000), (0, 1000)]), rgb(c, (255, 238, 190), .55), c.fill())), 960, 590, 1, 0, k)
    for sg in (-1, 1):
        dr = shape(('dr', sg), 310, 770, lambda c: (c.rectangle(4, 4, 302, 762), fill(c, (120, 72, 46), 1, (52, 28, 18), 8), [(rrect(c, 40, yy, 230, 300, 10), fill(c, (142, 90, 58), 1, (84, 48, 30), 6)) for yy in (50, 400)], c.arc(270 if sg < 0 else 40, 390, 16, 0, 7), fill(c, YEL, 1, (90, 60, 10), 5)))
        put(g, dr, 960 + sg * 310, 475, 1, 0, 1, sx=1 - .82 * k, ax=0 if sg < 0 else 1)
    put(g, txt('会社の偉い人たち', 'gothic', 56, WHITE, INK, 9), 960, 52)
    for i, x in enumerate((850, 1070)):
        put(g, person((44, 48, 70) if k < .5 else (30, 32, 48)), x, 730 - 6 * abs(math.sin(t * 3 + i)), 1.55); e = back(P(t, .9 + i * .2, .3))
        if go < 0: put(g, paper(150, 210), x + (-130 if i == 0 else 130), 720, e, -8 + 16 * i); put(g, txt('辞^表', 'mincho', 62, INK, lh=1.1), x + (-134 if i == 0 else 126), 718, e, -8 + 16 * i)
    if go >= 0: slam(g, stamp('制作決定！', (30, 160, 90), 160), 960, 400, P(go, 0, .22), -7, 1.05); confetti(g, go + 2, 40, a=cl(go * 3))
    return g

# ---- 2 見た目 ----
def psycho(t, ev, arg):
    s = E(ev, 'pop'); g = scary_bg(t); 
    if s >= 0: k = eo(P(s, 0, .3)); m = memo('halfR', lambda: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.array([[1000, 0], [W, 0], [W, H], [880, H]])], 255)); M_ = np.roll(m, int((1 - k) * 1000), 1) if k < 1 else m; M_[:, :int((1 - k) * 1000)] = 0; g = np.where(M_[:, :, None] > 0, soft_bg(t), g)
    put(g, txt('サイコ', 'mincho', 236, (232, 30, 48), (20, 0, 4), 12, (0, 0, 0)), 600, 360, 1.3 - .3 * eo(P(t, 0, .25)), -3); put(g, txt('怖い', 'round', 62, (240, 200, 206)), 620, 560, 1, 0, P(t, .5, .3))
    if s >= 0: put(g, txt('ポップ', 'pop', 236, ROSE, WHITE, 20, (214, 120, 160)), 1310, 360 + 12 * math.sin(t * 6), back(P(s, 0, .35)), 4); put(g, txt('かわいい・楽しい', 'round', 62, (150, 50, 96)), 1270, 560, 1, 0, P(s, .3, .3))
    return g
def torso(t_, half=True):  # 汎用の人体模型（右半分は筋肉・骨の図）
    def f(c):
        c.translate(260, 40); sk = (238, 200, 170)
        def body(): 
            c.new_path(); c.move_to(0, 0); c.curve_to(96, 0, 100, 150, 52, 196); c.line_to(52, 236); c.curve_to(190, 250, 214, 300, 216, 380); c.line_to(206, 640); c.line_to(-206, 640); c.line_to(-216, 380); c.curve_to(-214, 300, -190, 250, -52, 236); c.line_to(-52, 196); c.curve_to(-100, 150, -96, 0, 0, 0); c.close_path()
        body(); fill(c, sk, 1, INK, 9); c.save(); body(); c.clip(); c.rectangle(0, -10, 260, 700); fill(c, (196, 72, 66))
        for i in range(9): c.move_to(0, 250 + i * 34); c.curve_to(70, 236 + i * 34, 150, 250 + i * 34, 210, 286 + i * 34); rgb(c, (244, 226, 206)); c.set_line_width(13); c.stroke()
        for i in range(8): c.move_to(6 + i * 11, 20 + i * 3); c.curve_to(30 + i * 8, 70, 30 + i * 6, 130, 8 + i * 6, 190); rgb(c, (150, 40, 42)); c.set_line_width(5); c.stroke()
        c.arc(74, 330, 40, 0, 7); fill(c, (150, 30, 46), 1, (90, 10, 20), 5); c.restore()
        body(); rgb(c, INK); c.set_line_width(9); c.stroke(); c.move_to(0, 0); c.line_to(0, 640); c.set_line_width(5); c.stroke()
        c.arc(-38, 92, 11, 0, 7); fill(c, INK); c.arc(40, 92, 24, 0, 7); fill(c, WHITE, 1, INK, 5); c.arc(40, 92, 10, 0, 7); fill(c, INK); c.move_to(-46, 146); c.curve_to(-30, 156, -14, 156, 0, 152); rgb(c, INK); c.set_line_width(6); c.stroke()
        for i in range(4): c.rectangle(4 + i * 13, 138, 12, 20); fill(c, WHITE, 1, INK, 3)
    return shape('torso', 520, 700, f)
def jintai(t, ev, arg):
    s, m = E(ev, 'show'), E(ev, 'morph'); g = grad((44, 66, 70), (18, 26, 32)).copy()
    def shelf(c):
        for y in (330, 640): c.rectangle(0, y, W, 18); fill(c, (90, 66, 48))
        r = np.random.default_rng(9)
        for y in (330, 640):
            for x in range(60, W, 110):
                if 640 < x < 1290: continue
                hh = r.uniform(70, 150); col = [(120, 190, 180), (200, 160, 90), (150, 130, 190), (120, 160, 210)][int(r.integers(4))]; rrect(c, x, y - hh, 60, hh, 12); fill(c, col, .55, (20, 30, 34), 5); c.rectangle(x + 16, y - hh - 18, 28, 20); fill(c, (60, 50, 44))
    blend(g, shape('shelf', W, H, shelf), 0, 0, .8); g = vig(g, .7)
    rn, zo = E(ev, 'run'), E(ev, 'zoom')
    if m < 0 and zo >= 0:
        k = eio(P(zo, 0, .7)); put(g, torso(0), W / 2 - 170 * k, 480 + 420 * k, 1.05 + 1.25 * k); put(g, txt('もっと、^グロテスクだった', 'mincho', 84, (255, 110, 114), INK, 12, (0, 0, 0)), 1370, 230, back(P(zo, .6, .35)), 4); return vig(g, .6)
    if m < 0 and rn >= 0:
        g = tint(dark(g, .45), (20, 30, 80), .3); x = -300 + 2500 * cl(rn / 2.6)
        for j in range(3): put(g, torso(0), x - 130 * j, 470 - 60 * abs(math.sin(rn * 13)), .8, 12 + 6 * math.sin(rn * 13), [1, .28, .12][j])
        put(g, txt('タッタッタッ…', 'pop', 90, WHITE, INK, 12), x - 330, 200 + 16 * math.sin(rn * 20), 1, -6); return g
    if m < 0:
        a = 1 if s < 0 else 0
        if s < 0: put(g, memo('tsil', lambda: np.dstack([np.zeros_like(torso(0)[:, :, :3]) + 14, torso(0)[:, :, 3]])), W / 2, 480, 1.05); put(g, txt('？', 'gothic', 230, YEL, INK, 14), W / 2, 380 + 10 * math.sin(t * 5), back(P(t, .2, .3)))
        else: put(g, torso(0), W / 2 + 5 * math.sin(t * 30) * (1 - cl(s / .5)), 480, 1.05 + .1 * (1 - eo(P(s, 0, .3)))); put(g, txt('人体模型', 'mincho', 130, (255, 96, 100), INK, 12, (0, 0, 0)), W / 2 + 460, 260, back(P(s, .2, .3)), 6)
    else:
        k = eio(P(m, 0, .6)); put(g, torso(0), W / 2 - 330 * k, 480, 1.05 - .35 * k, 0, 1)
        ball = shape('ball', 420, 420, lambda c: (c.arc(210, 210, 190, math.pi / 2, 1.5 * math.pi), c.close_path(), fill(c, WHITE), c.arc(210, 210, 190, -math.pi / 2, math.pi / 2), c.close_path(), fill(c, (26, 24, 32)), c.arc(210, 210, 190, 0, 7), rgb(c, (226, 40, 58)), c.set_line_width(10), c.stroke()))
        ar = shape('arr', 150, 120, lambda c: (poly(c, [(5, 40), (80, 40), (80, 5), (145, 60), (80, 115), (80, 80), (5, 80)]), fill(c, YEL, 1, INK, 6)))
        put(g, ar, W / 2 + 10, 460, back(P(m, .4, .3))); put(g, ball, W / 2 + 350, 440, back(P(m, .55, .4))); put(g, txt('右と左で、ちがう', 'gothic', 74, YEL, INK, 12), W / 2 + 40, 770, back(P(m, .8, .3)))
    return g

# ---- 3 声 ----
def slot(g, x, y, no, name, sub, p, hot=False, rot=0):
    s = back(p); put(g, bubble(590, 470, (255, 240, 246) if hot else PAPER, ROSE if hot else INK, 34), x, y, s, rot); put(g, txt(no, 'gothic', 44, WHITE, ROSE if hot else NAVY, 12), x, y - 170, s, rot)
    n = len(name); put(g, txt(name, 'gothic', 104 if n <= 3 else 78 if n < 6 else 66, INK), x, y - 40, s, rot); put(g, txt(sub, 'round', 38, (112, 100, 112)), x, y + 74, s, rot)
def cast(t, ev, arg):
    f, q, s = E(ev, 'first'), E(ev, 'q'), E(ev, 'second'); g = note_bg(t); 
    if s >= 0: g = cv2.addWeighted(g, 1 - eo(P(s, 0, .4)), soft_bg(t), eo(P(s, 0, .4)), 0)
    head(g, t, 'モノクマの声は、だれにする？')
    if s < 0: slot(g, 640, 450, '候補 1', '石田彰さん' if f >= 0 else '？', 'クールな役で人気' if f >= 0 else '', 1 if f >= 0 else P(t, .3, .4), False, -2)
    if f >= 0 and q < 0: put(g, txt('最初の候補', 'pop', 60, YEL, INK, 10), 400, 250, back(P(f, 0, .3)), -8)
    if q >= 0 and s < 0: slot(g, 1290, 450, '候補 2', '？', 'もっとインパクトを！', P(q, 0, .4), True, 2)
    if s >= 0: slam(g, txt('大山のぶ代さん', 'gothic', 176, INK, WHITE, 18), W / 2, 400, P(s, 0, .25), -2); put(g, txt('『ドラえもん』の声を26年担当', 'round', 68, (150, 40, 90), WHITE, 12), W / 2, 590, back(P(s, 1.2, .35))); confetti(g, s + 2, 50, a=cl(s * 4))
    return g
def visit(t, ev, arg):
    c_, r_ = E(ev, 'come'), E(ev, 'read'); k = eio(P(c_, 0, .8)) if c_ >= 0 else (1 if r_ >= 0 else 0); g = grad((255, 226, 190), (244, 190, 160)).copy()
    def b(c):
        c.rectangle(560, 60, 800, 860); fill(c, (176, 186, 206), 1, (70, 78, 104), 8)
        for y in range(3):
            for x in range(5):
                if y == 2 and 1 <= x <= 3: continue
                rrect(c, 610 + x * 145, 120 + y * 170, 110, 110, 8); fill(c, (255, 240, 180) if (x + y) % 2 else (126, 150, 184), 1, (70, 78, 104), 6)
        c.rectangle(0, 900, W, 180); fill(c, (150, 120, 110)); c.rectangle(790, 560, 340, 344); fill(c, (255, 248, 220), 1, (70, 78, 104), 8)
    blend(g, shape('bld', W, H, b), 0, 0); put(g, txt('会社', 'gothic', 50, WHITE, (70, 78, 104), 10), 960, 515)
    for sg in (-1, 1): dd = shape(('gl', sg), 170, 340, lambda c: (c.rectangle(3, 3, 164, 334), fill(c, (130, 180, 214), .9, (60, 76, 110), 7))); put(g, dd, 960 + sg * 170, 732, 1, 0, 1, sx=1 - .85 * k, ax=0 if sg < 0 else 1)
    if r_ < 0:
        yn = E(ev, 'yasumi')
        if yn >= 0:
            put(g, person((214, 110, 150)), 960, 770, 1.15); put(g, bubble(1080, 330, WHITE, INK, 44), 960, 270, back(P(yn, 0, .35))); cv2.line(g, (590, 265), (590 + int(740 * eo(P(yn, .3, 1.6))), 265), ROSE[::-1], 14, cv2.LINE_AA)
            for i, (x, a, b_) in enumerate(((590, '2005年', 'ドラえもんを卒業'), (960, '約5年', '声の仕事をお休み'), (1330, '復帰', 'モノクマ役'))): q = back(P(yn, .3 + i * .75, .3)); put(g, txt(a, 'gothic', 56, INK), x, 185, q); put(g, shape('nd2', 60, 60, lambda c: (c.arc(30, 30, 22, 0, 7), fill(c, ROSE, 1, WHITE, 7))), x, 265, q); put(g, txt(b_, 'round', 36, (120, 70, 96)), x, 325, q)
        elif c_ >= 0: put(g, person((214, 110, 150)), 960, 770, 1.15 * back(P(c_, .3, .4))); put(g, txt('ご本人が、来社！', 'pop', 110, ROSE, WHITE, 16), 960, 330, back(P(c_, .5, .35)), -3); confetti(g, c_ + 2, 36, a=cl(c_ * 3))
        elif t < 3.4: put(g, bubble(760, 220, WHITE, INK, 40, .5), 960, 300, back(P(t, .4, .35))); put(g, txt('きっと、断られる…', 'round', 72, INK), 960, 272, back(P(t, .4, .35)))
    else:
        g = cv2.GaussianBlur(cv2.resize(g, (480, 270)), (0, 0), 5); g = cv2.resize(g, (W, H)); put(g, paper(560, 680, 6), 680, 470, 1, -4); put(g, txt('台本', 'gothic', 84, INK), 665, 250, 1, -4)
        for i in range(17): hh = 40 + 210 * abs(math.sin(t * 7 + i * .9) * math.sin(t * 2.3 + i * .37)); cv2.line(g, (1020 + i * 30, int(380 - hh / 2)), (1020 + i * 30, int(380 + hh / 2)), ROSE[::-1], 13, cv2.LINE_AA)
        put(g, txt('その場で、声に！', 'pop', 78, ROSE, WHITE, 14), 1260, 640, back(P(r_, .2, .3)))
    return g
def daihon(t, ev, arg):
    m = E(ev, 'mark'); g = desk().copy(); z = 1.0 + .06 * eo(P(t, 0, 4)); put(g, paper(1300, 1000, 0), W / 2, 500, z, 1.5)
    r = np.random.default_rng(2)
    for i in range(7):
        y = 200 + i * 98
        if i in (2, 4): continue
        w = 600 + int(300 * r.random()); cv2.line(g, (430, y), (430 + w, y + 6), (190, 196, 200), 26, cv2.LINE_AA)
    for y, a, b in ((396, 260, 170), (592, 420, 260)):
        cv2.line(g, (430, y), (430 + a, y + 4), (190, 196, 200), 26, cv2.LINE_AA); put(g, txt('処刑', 'mincho', 118, (190, 16, 34) if m >= 0 else INK), 430 + a + 170, y - 4, 1, 1.5); cv2.line(g, (430 + a + 330, y + 6), (430 + a + 330 + b, y + 8), (190, 196, 200), 26, cv2.LINE_AA)
        if m >= 0: k = eo(P(m, .05 if y < 500 else .45, .4)); cv2.ellipse(g, (430 + a + 170, y), (180, 88), -4, -90, -90 + 360 * k, (54, 36, 226), 12, cv2.LINE_AA) if k > 0 else None
    put(g, txt('モノクマの台本', 'round', 42, (96, 88, 84)), 640, 116, 1, 1.5); put(g, txt('※再現イメージ', 'round', 25, WHITE, INK, 4), W - 24, 38, ax=1); return g
def words(t, ev, arg):
    s = E(ev, 'try'); g = note_bg(t); head(g, t, 'もっと、やわらかい言葉は？'); put(g, txt('処刑', 'mincho', 220, (232, 30, 48), (20, 0, 4), 10), 640, 430, back(P(t, .1, .3)))
    put(g, bubble(520, 200, WHITE, INK, 40, .25), 640, 690 - 20, back(P(t, .6, .3)), 0) ; put(g, txt('そのまますぎる…', 'round', 54, INK), 640, 645, back(P(t, .6, .3)))
    ar = shape('arr2', 150, 120, lambda c: (poly(c, [(5, 40), (80, 40), (80, 5), (145, 60), (80, 115), (80, 80), (5, 80)]), fill(c, YEL, 1, INK, 6))); put(g, ar, 965 + 8 * math.sin(t * 6), 430, back(P(t, 2.6, .3)))
    if s >= 0:
        k = s * 5; put(g, bubble(500, 340, (255, 240, 246), ROSE, 40), 1310, 440, back(P(s, 0, .3)))
        for j in range(-1, 2): yy = (j - (k % 1)) * 150; put(g, txt('？？？', 'pop', 110, ROSE), 1310, 412 + yy, 1, 0, cl(1 - abs(yy) / 120))
    return g
def tvhome(t, ev, arg):
    a, b, n = E(ev, 'tv'), E(ev, 'home'), E(ev, 'near'); g = note_bg(t); z = 0 if n < 0 else eio(P(n, 0, .9))
    lx, rx = 690 - 900 * z, 1265 - 305 * z; rs = 1 + .2 * z
    if z: g = toscary(g, z)
    tv = shape('tv', 620, 560, lambda c: ([(c.move_to(310, 90), c.line_to(x, 10), rgb(c, INK), c.set_line_width(10), c.stroke()) for x in (200, 430)], rrect(c, 20, 84, 580, 420, 40), fill(c, (150, 96, 62), 1, INK, 10), rrect(c, 60, 124, 420, 340, 50), fill(c, (30, 12, 20), 1, INK, 8), [(c.arc(540, y, 24, 0, 7), fill(c, (230, 220, 200), 1, INK, 6)) for y in (190, 270)]))
    p = back(P(t, .1, .35)); put(g, tv, lx, 420, p * .92); put(g, txt('処刑', 'mincho', 150, (232, 30, 48)), lx - 40, 430, p); put(g, txt('テレビや、歴史の中の言葉', 'round', 40, WHITE, INK, 9), lx, 745, back(P(t, .6, .3)))
    if b >= 0 or n >= 0:
        ho = shape('home', 640, 600, lambda c: (poly(c, [(320, 20), (620, 250), (20, 250)]), fill(c, (232, 110, 90), 1, INK, 11), c.rectangle(80, 250, 480, 320), fill(c, (255, 240, 214), 1, INK, 11)))
        q = back(P(b, 0, .35)) if b >= 0 else 1; put(g, ho, rx, 410, q * rs * .92); put(g, txt('おしおき', 'pop', 108, ROSE, WHITE, 12), rx, 410 + 112 * rs, q * rs * .92, 2 * math.sin(t * 5))
        put(g, txt('おうちの言葉', 'round', 46, WHITE, INK, 9) if not z else txt('知っているから、想像できる', 'gothic', 64, YEL, INK, 12), rx, 745 + 55 * z, q)
    return g

def kurabe(t, ev, arg):
    l, r, gr = E(ev, 'l'), E(ev, 'r'), E(ev, 'grow'); g = note_bg(t); head(g, t, 'なぜ、やさしいほうが怖いのか'); k = eo(P(gr, 0, 1.6)) if gr >= 0 else 0
    if k: put(g, memo('kshadow', lambda: np.dstack([np.zeros_like(spike()[:, :, :3]) + np.array([30, 6, 96], np.uint8), spike()[:, :, 3]])), 1255, 400, .7 + 1.5 * k + .04 * math.sin(t * 7), t * 9, .9 * k)
    p = back(P(t, .1, .35)); put(g, bubble(560, 300, (255, 226, 226), RED, 50, .2), 680, 330, p, -3 + 1.2 * math.sin(t * 30) * (t < 1.4)); put(g, txt('処刑よーっ！', 'mincho', 84, RED), 680, 300, p, -3)
    if l >= 0: put(g, txt('何をされるか^わかる', 'round', 52, WHITE, INK, 9), 680, 560, back(P(l, 0, .3))); put(g, txt('→ 怖さは、ここまで', 'gothic', 46, (190, 200, 226), INK, 8), 680, 705, back(P(l, .35, .3)))
    if r >= -1 and (r >= 0 or t > 3.2):
        q = back(P(r, -.0, .35)) if r >= 0 else 0
        put(g, bubble(600, 300, (255, 240, 246), ROSE, 50, .8), 1255, 330, q, 2 + 1.5 * math.sin(t * 2)); put(g, txt('おしおき、^しましょうね？', 'pop', 68, ROSE), 1255, 298, q, 2)
        put(g, txt('何をされるか^【わからない】', 'round', 52, WHITE, INK, 9), 1255, 560, q); put(g, txt('→ 想像が、止まらない', 'gothic', 46, YEL, INK, 8), 1255, 705, back(P(gr, .2, .3)) if gr >= 0 else 0)
    return g
def aite(t, ev, arg):  # 暗い部屋のむこうで、だれかが楽しそうにおどっている影
    g = toscary(soft_bg(t), .97); lt = shape('lt', W, H, lambda c: (poly(c, [(700, 120), (1220, 120), (1220, 800), (700, 800)]), rgb(c, (255, 190, 214), .95), c.fill(), poly(c, [(700, 800), (1220, 800), (1560, H), (360, H)]), rgb(c, (255, 170, 200), .28), c.fill()))
    blend(g, lt, 0, 0); 
    for i, x in enumerate((850, 1070)): put(g, person((46, 8, 26)), x + 16 * math.sin(t * 7 + i * 2), 560 - 34 * abs(math.sin(t * 7 + i)), 1.9, 12 * math.sin(t * 7 + i * 3))
    for i in range(5): put(g, txt('♪', 'gothic', 100, ROSE, WHITE, 8), 780 + i * 95, 250 + 40 * math.sin(t * 4 + i * 1.3), .8, 14 * math.sin(t * 3 + i))
    return vig(g, .5)
# ---- 5 音楽 ----
def disc(col, lab):
    return shape(('disc', col), 420, 420, lambda c: (c.arc(210, 210, 200, 0, 7), fill(c, (22, 20, 28), 1, INK, 6), [(c.arc(210, 210, r, 0, 7), rgb(c, (70, 66, 82)), c.set_line_width(3), c.stroke()) for r in range(100, 195, 16)], c.arc(210, 210, 76, 0, 7), fill(c, col, 1, INK, 6), c.arc(210, 210, 12, 0, 7), fill(c, WHITE), c.rectangle(206, 140, 8, 40), fill(c, WHITE)))
def music(t, ev, arg):
    h, f_ = E(ev, 'heavy'), E(ev, 'fun'); fo = f_ >= 0; g = note_bg(t) 
    if fo: k = eo(P(f_, 0, .35)); g = cv2.addWeighted(g, 1 - k, soft_bg(t), k, 0)
    head(g, t, 'おしおきの場面の曲'); bx = 670 if fo else W / 2
    if h >= 0 or fo: put(g, disc((196, 20, 40), ''), bx, 420, back(P(h, 0, .3)) if h >= 0 and h < 1 else 1, t * 60, .55 if fo else 1); put(g, txt('まじめで、重い', 'mincho', 70, (255, 120, 126), INK, 11), bx, 690, 1, 0, .8 if fo else 1)
    else: put(g, txt('♪', 'gothic', 300, YEL, INK, 14), W / 2, 420 + 20 * math.sin(t * 4), back(P(t, .1, .3)), 8 * math.sin(t * 3))
    if fo: put(g, disc((255, 120, 170), ''), 1255, 420, back(P(f_, 0, .35)) * (1 + .03 * math.sin(t * 9)), t * 150); put(g, txt('ふざけた感じ', 'pop', 78, ROSE, WHITE, 14), 1255, 690, back(P(f_, .1, .3)), 3 * math.sin(t * 5))
    return g
ZSPR = {}
PX, BY_ = 1450, 800
def _slam(t):  # プレスの下がりぐあい 0..1（2秒ごとにドン）
    for k in (2., 4., 6., 8.):
        d = t - k
        if -.13 <= d < 0: return ((d + .13) / .13) ** 2.4
        if 0 <= d < .32: return 1.
        if .32 <= d < 1.2: return 1 - eio((d - .32) / .88)
    return 0.
def _prog(t): n = math.floor(t / 2); return n + eio((t - 2 * n - .42) / 1.3)
def gear(r, col, n=12):
    def f(c):
        c.translate(r + 8, r + 8); pts = []
        for i in range(n):
            for a, q in ((-.30, .84), (-.2, 1.), (.2, 1.), (.30, .84)): th = 2 * math.pi * (i + a) / n; pts.append((r * q * math.cos(th), r * q * math.sin(th)))
        poly(c, pts); fill(c, col, 1, (10, 12, 16), 7); c.arc(0, 0, r * .34, 0, 7); fill(c, (18, 21, 28), 1, (10, 12, 16), 6)
        for i in range(5): c.arc(r * .58 * math.cos(i * 1.2566), r * .58 * math.sin(i * 1.2566), r * .1, 0, 7); fill(c, (18, 21, 28))
    return shape(('gear', r, col, n), 2 * r + 16, 2 * r + 16, f)
def factory(t):
    def f(c):
        rgb(c, (34, 39, 50)); c.paint()
        for y in range(0, 800, 100):
            for x in range(-100, W, 200): c.rectangle(x + (y // 100 % 2) * 100 + 3, y + 3, 194, 94); fill(c, (40, 46, 59) if (x // 200 + y // 100) % 3 else (44, 50, 64))
        c.rectangle(0, 0, W, 46); fill(c, (20, 23, 31)); 
        for x in range(120, W, 360): c.rectangle(x, 0, 34, 800); fill(c, (26, 30, 40)); [(c.arc(x + 17, y, 6, 0, 7), fill(c, (60, 68, 84))) for y in range(80, 800, 90)]
        c.rectangle(0, 800, W, 280); fill(c, (18, 20, 27))
    g = memo('fact', lambda: vig(shape('fact0', W, H, f)[:, :, :3].copy(), .8)).copy()
    a = 50 * _prog(max(t, 0)); put(g, gear(150, (62, 70, 88)), 250, 240, 1, a * 1.5); put(g, gear(92, (78, 86, 104), 9), 472, 335, 1, -a * 2.4 + 14); put(g, gear(120, (56, 63, 80), 10), 905, 205, 1, a * 1.8)
    return g
def obj(k):
    def box(c):
        c.rectangle(6, 6, 218, 188); fill(c, (176, 122, 72), 1, INK, 9)
        for x in (60, 114, 168): c.rectangle(x, 8, 5, 184); fill(c, (96, 62, 34))
        poly(c, [(12, 170), (190, 12), (218, 12), (218, 30), (40, 190), (12, 190)]); fill(c, (204, 150, 94), 1, INK, 6); c.rectangle(6, 6, 218, 26); fill(c, (204, 150, 94), 1, INK, 6); c.rectangle(6, 168, 218, 26); fill(c, (204, 150, 94), 1, INK, 6)
    def drum(c):
        rrect(c, 14, 8, 192, 252, 20); fill(c, (70, 128, 170), 1, INK, 9)
        for y in (84, 172): rrect(c, 6, y, 208, 18, 9); fill(c, (102, 160, 200), 1, INK, 6)
        rrect(c, 40, 24, 24, 220, 12); fill(c, (150, 200, 230), .55)
    def rock(c):
        poly(c, [(12, 236), (30, 120), (84, 44), (160, 12), (232, 62), (262, 150), (254, 236)]); fill(c, (128, 132, 146), 1, INK, 10); poly(c, [(84, 44), (160, 12), (176, 96), (104, 122)]); fill(c, (162, 166, 180)); poly(c, [(176, 96), (232, 62), (262, 150), (196, 176)]); fill(c, (104, 108, 122))
        c.move_to(104, 122); c.line_to(92, 190); c.move_to(196, 176); c.line_to(180, 228); rgb(c, INK); c.set_line_width(6); c.stroke()
    return [shape('ob0', 230, 200, box), shape('ob1', 220, 268, drum), shape('ob2', 274, 246, rock)][k]
def tiedspr(e, m):
    def mk():
        a = cv2.imread(f'hq/zun/{e}_{m}0.png', cv2.IMREAD_UNCHANGED); h, w = a.shape[:2]; out = np.zeros((h + 40, w, 4), np.uint8)
        def post(c): rrect(c, 296, 30, 92, h - 20, 14); fill(c, (150, 100, 62), 1, INK, 9); [(c.move_to(x, 50), c.line_to(x + 4, h - 10), rgb(c, (110, 70, 42)), c.set_line_width(4), c.stroke()) for x in (322, 344, 366)]; rrect(c, 210, h - 16, 266, 50, 12); fill(c, (120, 78, 48), 1, INK, 9)
        def rope(c):
            for y0, x0, x1, n in ((470, 236, 462, 3), (590, 206, 496, 2), (856, 238, 458, 2)):
                for i in range(n):
                    y = y0 + i * 36; q = lambda: (c.move_to(x0, y + 4), c.curve_to(x0 + 60, y + 30, x1 - 60, y + 30, x1, y + 2)); c.set_line_cap(1)
                    q(); rgb(c, INK); c.set_line_width(33); c.stroke(); q(); rgb(c, (224, 184, 116)); c.set_line_width(22); c.stroke(); q(); rgb(c, (166, 122, 66)); c.set_line_width(22); c.set_dash([5, 15]); c.stroke(); c.set_dash([])
        cv = np.zeros((h + 40, w, 4), np.uint8); base = shape(('tpost', h, w), w, h + 40, post).copy(); al = a[:, :, 3:4].astype(np.float32) / 255; r = base[:h].astype(np.float32); r[:, :, :3] = a[:, :, :3] * al + r[:, :, :3] * (1 - al); r[:, :, 3:4] = 255 * al + r[:, :, 3:4] * (1 - al); base[:h] = r.astype(np.uint8)
        ro = shape(('trope', h, w), w, h + 40, rope); al = ro[:, :, 3:4].astype(np.float32) / 255; b = base.astype(np.float32); b[:, :, :3] = ro[:, :, :3] * al + b[:, :, :3] * (1 - al); b[:, :, 3:4] = 255 * al + b[:, :, 3:4] * (1 - al); return cv2.resize(b.astype(np.uint8), None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA)
    return memo(('tied', e, m), mk)
def pressm(g, d, tr=0, part='back'):  # プレス機
    if part == 'back':
        def f(c):
            for x in (10, 470): c.rectangle(x, 0, 70, 760); fill(c, (74, 80, 98), 1, INK, 9); c.rectangle(x + 14, 0, 12, 760); fill(c, (112, 120, 142))
            c.rectangle(60, 0, 430, 760); fill(c, (12, 13, 18), .55)
        blend(g, shape('prb', 550, 768, f), PX - 275, 46); return
    y = 46 + 505 * d + tr
    def h_(c):
        for x in (180, 330): c.rectangle(x, 0, 40, 700); fill(c, (150, 158, 178), 1, INK, 8)
        rrect(c, 26, 690, 498, 200, 18); fill(c, (88, 95, 116), 1, INK, 11); c.save(); c.rectangle(32, 836, 486, 48); c.clip()
        for i in range(-1, 14): poly(c, [(i * 44, 890), (i * 44 + 22, 890), (i * 44 + 66, 830), (i * 44 + 44, 830)]); fill(c, (246, 200, 40))
        c.restore(); c.rectangle(32, 830, 486, 6); fill(c, INK); [(c.arc(x, y, 11, 0, 7), fill(c, (140, 148, 170), 1, INK, 5)) for x in (58, 492) for y in (722, 804)]
        rrect(c, 120, 716, 310, 96, 12); fill(c, (240, 232, 214), 1, INK, 8)
    blend(g, shape('prh', 550, 900, h_), PX - 275, y - 700); put(g, txt('おしおき', 'gothic', 58, (170, 16, 34)), PX, y + 62)
    def top(c): rrect(c, 4, 4, 602, 74, 14); fill(c, (60, 66, 84), 1, INK, 10); [(c.arc(x, 41, 15, 0, 7), fill(c, (226, 44, 54), 1, INK, 5)) for x in (60, 550)]
    blend(g, shape('prt', 610, 82, top), PX - 305, 0)
def belt(g, sh):
    f = lambda c: (c.rectangle(0, 0, W + 200, 28), fill(c, (92, 97, 114), 1, INK, 6), c.rectangle(0, 28, W + 200, 66), fill(c, (44, 47, 58), 1, INK, 6), [(c.arc(x, 61, 24, 0, 7), fill(c, (122, 128, 146), 1, INK, 6), c.arc(x, 61, 7, 0, 7), fill(c, INK), c.rectangle(x + 48, 2, 5, 24), fill(c, INK)) for x in range(50, W + 200, 100)])
    blend(g, shape('belt2', W + 200, 104, f), (sh % 100) - 100, BY_)
def press(t, ev, arg):
    """しばられたずんだもんが、プレス機へ運ばれる（自作）。hold=会話用の止め絵 / run=8秒の本編。曲以外はまったく同じ"""
    mode, song, off = (arg.split('|') + ['', ''])[:3]; t += float(off or 0)
    if mode == 'hold':
        g = factory(0); pressm(g, 0); belt(g, 0); tk = on(ev, 'talk') and not on(ev, 'quiet'); m = 'cho'[int(t * 9) % 3] if tk else 'c'
        put(g, tiedspr('tiedcry' if tk else 'tied', m), 850 + 5 * math.sin(t * 31) * (1 if tk else .3), BY_ + 10, .92 * (1 + .04 * tk * abs(math.sin(t * 9))), 2.5 * math.sin(t * 11) * (1 if tk else .4), ay=1.); pressm(g, 0, 3 * math.sin(t * 3), 'front'); return vig(g, .55)
    if t >= 8.0:
        g = solid((0, 0, 0)); return g
    p = _prog(t); d = _slam(t); g = factory(t); pressm(g, d); 
    n = int((t + 1e-6) // 2)  # つぶれた数
    for k, x0 in enumerate((1150, 850, 550)):
        x = x0 + 300 * p; o = obj(k)
        if x > W + 260: continue
        if n > k:
            put(g, o, x, BY_ + 6, 1, 0, 1, sx=1.45, sy=.13, ay=1.)
            for j in range(6): put(g, shape(('chip', k), 40, 40, lambda c, k=k: (poly(c, [(4, 30), (16, 5), (36, 24)]), fill(c, ((204, 150, 94), (102, 160, 200), (150, 154, 168))[k], 1, INK, 5))), x + (j - 2.5) * 74, BY_ - 4 - 9 * (j % 2), .8, j * 70)
        else: put(g, o, x, BY_ + 4 , 1, 0, 1, ay=1.)
    fear = cl((t - 2) / 5); e = 'tied' if t < 4.05 or (t % 2) > 1.2 and t < 6 else 'tiedcry'; m = 'h' if (t % .5) < .3 else 'o'
    if t < 2: m = 'c' if t < 1.2 else 'h'
    zx = 250 + 300 * p; put(g, tiedspr(e, m), zx + (2 + 5 * fear) * math.sin(t * 47), BY_ + 10, .84, (1.5 + 4.5 * fear) * math.sin(t * 10.5), ay=1.)
    tr = 4 * math.sin(t * 60) if (t % 2) > 1.45 and d == 0 else 0; pressm(g, d, tr, 'front'); belt(g, 300 * p)
    k = t - 2 * n
    if n >= 1 and k < .7:  # 土けむり
        for j in range(10): sg = -1 if j % 2 else 1; q = eo(k / .7); put(g, shape('dust', 120, 120, lambda c: (c.arc(60, 60, 50, 0, 7), fill(c, (206, 208, 216)))), PX + sg * (200 + (60 + 34 * j) * q), BY_ - 14 - (j * 7 % 40) * q * 1.6, .35 + .8 * q, 0, .55 * (1 - q))
    z = 1 + .42 * eio((t - 6.1) / 1.75); cx, cy = lerp(W / 2, 1330, eio((t - 6.1) / 1.75)), lerp(H / 2, 470, eio((t - 6.1) / 1.75)); sh = 26 * math.exp(-k * 9) if n >= 1 else 0
    if z > 1.001 or sh > .4: g = cv2.warpAffine(g, np.float32([[z * 1.0, 0, W / 2 - cx * z + sh * math.sin(t * 90)], [0, z, H / 2 - cy * z + sh * math.sin(t * 77)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    g = vig(g, .5 + .3 * eio((t - 6) / 2)); a = 1 - .75 * cl((t - 6.4) / 1.2)
    if off: return g
    lab = txt('重い曲', 'mincho', 96, WHITE, INK, 14) if song == 'heavy' else txt('楽しい曲', 'pop', 96, YEL, INK, 14); put(g, txt('♪', 'gothic', 92, WHITE if song == 'heavy' else YEL, INK, 12), 80, 88, 1 + .12 * abs(math.sin(t * math.pi)), 0, a); put(g, lab, 128, 88, 1, 0, a, ax=0); put(g, txt('※2回とも、同じ映像・同じ効果音です（曲と映像は自作の再現）', 'round', 27, (222, 226, 238), INK, 4), 40, 172, 1, 0, a, ax=0)
    return g
def four(t, ev, arg):
    w = E(ev, 'wrap'); g = note_bg(t); k = 0 if w < 0 else eio(P(w, 0, .5))
    if E(ev, '1') < .2: put(g, gift(), W / 2, 380 + 6 * math.sin(t * 4), back(P(t, 0, .3)) * (1 - eo(P(t, 1.2, .2))), 4 * math.sin(t * 5))
    if k: g = cv2.addWeighted(g, 1 - k, soft_bg(t), k, 0)
    for i, (a, b, c) in enumerate((('見た目', '人体模型', 'クマ'), ('声', 'クールな悪役', '国民的な声'), ('言葉', '処刑', 'おしおき'), ('音楽', '重い曲', '楽しい曲'))):
        e = E(ev, str(i + 1)); p = back(P(e, 0, .3)) if e >= 0 else 0; x = 438 + i * 348; x = lerp(x, W / 2, k); s = .88 * p * (1 - .95 * k)
        if s > .02:
            put(g, bubble(366, 560, PAPER, INK, 30), x, 330, s); put(g, txt(a, 'gothic', 62, WHITE, NAVY, 14), x, 330 + (230 - 440) * s, s); put(g, txt(b, 'mincho', 50, (190, 20, 40)), x, 330 + (350 - 440) * s, s); put(g, txt('▼', 'gothic', 46, (150, 144, 150)), x, 330 + (430 - 440) * s, s); put(g, txt(c, 'pop', 58 if len(c) < 5 else 50, ROSE), x, 330 + (525 - 440) * s, s)
    if k > .3: put(g, gift(), W / 2, 430 + 6 * math.sin(t * 4), 1.35 * back(P(w, .3, .4)), 3 * math.sin(t * 5)); put(g, txt('ぜんぶ、やさしい包み紙', 'pop', 88, ROSE, WHITE, 16), W / 2, 760, back(P(w, .5, .3)))
    return g

# ---- 6 その後 ----
def count(t, ev, arg):
    s = E(ev, 'go'); g = note_bg(t) if s < 0 else soft_bg(t); head(g, t, 'シリーズ累計（世界）'); k = 0 if s < 0 else eo(P(s, 0, 1.1)); n = 40000 if s < 0 else int(round(40000 + (10000000 - 40000) * k, -4 if k < 1 else 0))
    lab = f'{n:,}本' if n < 1e7 else '1,000万本'; put(g, txt(lab, 'gothic', 190 if s < 0 else 205, WHITE if s < 0 else ROSE, INK if s < 0 else WHITE, 18), W / 2, 380, 1 + (.06 * math.sin(s * 9) * (1 - cl(s / 1.4)) if s >= 0 else 0) + (.25 * (1 - eo(P(s, 1.1, .3))) if 1.1 < s < 1.4 else 0))
    if s < 0: put(g, txt('「4万本までしか売れない」', 'round', 66, (255, 150, 154), INK, 10), W / 2, 230, back(P(t, .2, .3)))
    else: put(g, txt('突破！', 'pop', 150, YEL, INK, 14), 1300, 620, back(P(s, 1.2, .35)), -8); confetti(g, s + 1, 80, a=cl(s * 3))
    put(g, txt('シリーズ5作品の世界累計出荷数（2025年12月10日時点・公式発表）', 'round', 30, WHITE, INK, 6), W / 2, 780); return g
def relay(t, ev, arg):
    g = grad((255, 238, 226), (255, 206, 214)).copy(); put(g, dots((255, 255, 255), .6, 8, 60), W / 2, H / 2 - (t * 10) % 60); head(g, t, 'モノクマの声'); X = (530, 960, 1390)
    k = max(eo(P(E(ev, '2'), 0, .5)) * .5 if on(ev, '2') else 0, .5 + .5 * eo(P(E(ev, '3'), 0, .5)) if on(ev, '3') else 0); cv2.line(g, (530, 250), (1390, 250), (200, 180, 200), 14, cv2.LINE_AA); 
    if k: cv2.line(g, (530, 250), (int(530 + 860 * k), 250), ROSE[::-1], 14, cv2.LINE_AA)
    for i, (n, w) in enumerate((('大山のぶ代さん', '第1作・第2作ほか'), ('TARAKOさん', 'V3 ほか'), ('水田わさびさん', '2×2（新作）'))):
        e = E(ev, str(i + 1)); hot = e >= 0; s = back(P(e, 0, .35)) if hot else .0
        put(g, shape(('nd', hot), 110, 110, lambda c, hot=hot: (c.arc(55, 55, 44, 0, 7), fill(c, ROSE if hot else (214, 200, 214), 1, WHITE, 10))), X[i], 250)
        if hot: put(g, txt(n, 'gothic', 50 if i != 2 else 54, INK, WHITE, 12), X[i], 380, s); put(g, txt(w, 'round', 40, (130, 60, 96)), X[i], 465, s)
    if on(ev, '3'): put(g, txt('2027年1月14日 発売', 'round', 46, WHITE, ROSE, 14), 1360, 600, back(P(E(ev, '3'), .3, .3))); confetti(g, t, 30)
    return g
def comment(t, ev, arg):
    s = E(ev, 'ex'); g = spin(burst((120, 200, 190), (134, 212, 200)), t * 5); put(g, bubble(1180, 300, WHITE, INK, 50, .2), W / 2, 260, back(P(t, .1, .35))); put(g, txt('いちばん怖かった^【「やさしい言葉」】は？', 'gothic', 84, INK, None, 0, None, 1.25, 'c', ROSE), W / 2, 228, back(P(t, .2, .35)))
    put(g, bubble(900, 170, (240, 246, 250), (130, 150, 160), 40), W / 2, 560, back(P(t, 1.6 if s < 0 else 0, .35)))
    if s < 0: put(g, txt('コメントを入力…', 'round', 52, (140, 150, 160), al='l'), 560, 540, 1, 0, P(t, 1.8, .3), ax=0); 
    else:
        st = '怒らないから、言ってごらん'; n = int(cl(s / 1.2) * len(st)); 
        if n: put(g, txt(st[:n], 'round', 56, INK, al='l'), 550, 540, ax=0)
    if (t * 1.6) % 1 < .5: xx = 560 if s < 0 else 560 + int(F('round', 56).getlength('怒らないから、言ってごらん'[:int(cl(s / 1.2) * 13)])) + 8; cv2.line(g, (xx, 508), (xx, 568), (90, 90, 90), 5)
    return g
def end(t, ev, arg):
    g = soft_bg(t); confetti(g, t, 30, a=.7); put(g, txt('ご視聴ありがとうございました', 'pop', 92, ROSE, WHITE, 18), W / 2, 130, back(P(t, .1, .4)))
    put(g, bubble(900, 520, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)))
    put(g, txt('チャンネル登録で、次の「なぜ？」も届きます', 'gothic', 37, INK), W / 2, 330, back(P(t, .45, .3)))
    put(g, txt('※マグカップと枝豆アイスの話は創作です^※発言は要旨です。出典は概要欄にのせています^^VOICEVOX：ずんだもん／四国めたん／青山龍星^春日部つむぎ／九州そら^立ち絵：坂本アヒル　音楽：魔王魂ほか', 'round', 32, (84, 80, 92), None, 0, None, 1.42), W / 2, 530, 1, 0, P(t, .6, .3)); return g
B = {k: v for k, v in globals().items() if callable(v) and k in 'exp_a exp_b which kikaku flip wrap title kaigi rule graph4 screening quote voices door psycho jintai cast visit daihon words tvhome music press four count relay comment end kurabe aite'.split()}
