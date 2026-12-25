# ダンガンロンパ ショート2「言いかただけ変えると、どれが怖い？」：もぐらたたき型の装置（自作）と、ゲーム画面の上の字
from boards_os import *
import boards_os as o
import boards_zero as z
D1 = 'img/413410/'; HX, HY = (520, 960, 1400), 800; END = 3.75
def gimg(n): return memo(('g2', n), lambda: cv2.imread(f'{D1}{n}.jpg'))
def scr(n, t, k=1., cam=(.5, .5, 1.0, 1.1)):
    a = gimg(n); h, w = a.shape[:2]; s = max(W / w, H / h) * lerp(cam[2], cam[3], eo(P(t, 0, 7))); x = cl(cam[0] * w * s - W / 2, 0, w * s - W); y = cl(cam[1] * h * s - H / 2, 0, h * s - H)
    g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR); return dark(g, k) if k < 1 else g
def table(front):
    def f(c):
        poly(c, [(150, 690), (1770, 690), (1900, 940), (20, 940)]); fill(c, (128, 34, 62), 1, INK, 12)
        for x in HX:
            c.save(); c.translate(x, HY); c.scale(1, .3); c.arc(0, 0, 196, 0, 7); c.restore(); fill(c, (246, 200, 40), 1, INK, 10); c.save(); c.translate(x, HY); c.scale(1, .3); c.arc(0, 0, 168, 0, 7); c.restore(); fill(c, (14, 8, 16))
        c.rectangle(20, 940, 1880, 150); fill(c, (82, 20, 44), 1, INK, 12)
        for i in range(0, 20): c.arc(70 + i * 96, 985, 15, 0, 7); fill(c, (255, 214, 90) if i % 2 else (255, 120, 150), 1, INK, 5)
    return shape('mgtable', W, H, f)
def holemask(x): return memo(('hm', x), lambda: (lambda m: (cv2.rectangle(m, (0, 0), (W, HY), 255, -1), cv2.ellipse(m, (x, HY), (166, 50), 0, 0, 360, 255, -1), m)[-1])(np.zeros((H, W), np.uint8)))
def inhole(g, im, x, y, s, rot=0):
    x0, x1 = max(0, x - 330), min(W, x + 330); q = g[:, x0:x1].copy(); g2 = g.copy(); put(g2, im, x, y, s, rot, ay=1.); m = holemask(x)[:, x0:x1, None] > 0; g[:, x0:x1] = np.where(m, g2[:, x0:x1], q)
def mato():
    return shape('mato', 260, 420, lambda c: (c.rectangle(112, 200, 36, 220), fill(c, (150, 104, 64), 1, INK, 7), [(c.arc(130, 130, r, 0, 7), fill(c, col, 1, INK, 7 if r == 118 else 0)) for r, col in ((118, (240, 236, 226)), (84, (226, 60, 74)), (50, (240, 236, 226)), (22, (226, 60, 74)))]))
def hammer():  # 打つ部分は左、持ち手は右（右はしが回転の中心）
    def mk():
        a = shape('hmz', 1180, 380, lambda c: (rrect(c, 250, 160, 920, 62, 22), fill(c, (176, 122, 72), 1, INK, 11), rrect(c, 30, 10, 280, 360, 36), fill(c, (92, 98, 118), 1, INK, 13), [(c.rectangle(36, y, 268, 34), fill(c, (246, 200, 40), 1, INK, 7)) for y in (44, 302)], rrect(c, 52, 122, 236, 136, 14), fill(c, (240, 232, 214), 1, INK, 8))).copy(); return a
    return memo('hmz2', mk)
def mogura(t, ev, arg):
    """arg: hold=止め絵（会話） / run=3.75秒の本編（3回とも同じ） / vote=3つの選択肢"""
    t = max(t, 0.)
    if arg == 'run' and t >= END: return solid((0, 0, 0))
    g = factory(0 if arg != 'run' else t * .6); g = vig(g, .35); blend(g, table(0), 0, 0); run = arg == 'run'
    B1, B2 = .62, 1.5  # 左・右の的をたたく時刻
    for x, b in ((HX[0], B1), (HX[2], B2)):
        dn = eo(P(t, b, .07)) if run else 0; inhole(g, mato(), x, HY + 40 + 330 * dn + 5 * math.sin(t * 6 + x), 1, 3 * math.sin(t * 5 + x))
    tk = on(ev, 'talk') and not on(ev, 'quiet'); m = 'cho'[int(t * 9) % 3] if tk else ('h' if run and (t % .5) < .3 else 'c'); fear = 1 if tk else (cl((t - 1.2) / 2) if run else .3); e = 'cry' if tk or run and t > 2.3 else 'scared'
    # ハンマー
    if run:
        ks = [(0, HX[0], 21), (.45, HX[0], 27), (B1, HX[0], 0), (.82, HX[0], 0), (1.2, HX[2], 22), (1.38, HX[2], 27), (B2, HX[2], 0), (1.72, HX[2], 0), (2.25, HX[1], 17), (END, HX[1], 25)]
        for (a, xa, ra), (b, xb, rb) in zip(ks, ks[1:]):
            if a <= t < b: q = (t - a) / (b - a); q = q ** 3 if rb == 0 and ra else eio(q); hx, an = lerp(xa, xb, q), lerp(ra, rb, q)
        an += (1.5 * math.sin(t * 55) if t > 2.6 else 0)
    else: hx, an = HX[1], 20 + 2.5 * math.sin(t * 2)
    def ham(g):
        L_ = 1000; px, py = hx + L_, HY - 190; r = math.radians(an); cx_, cy_ = px - 580 * math.cos(r), py - 580 * math.sin(r); put(g, hammer(), cx_, cy_, 1, an); hx_, hy_ = px - L_ * math.cos(r), py - L_ * math.sin(r); put(g, txt('おしおき', 'gothic', 56, (170, 16, 34)), hx_, hy_, 1, an)
    if run and t < 1.2: ham(g)
    im = memo(('zmg', e, m), lambda: cv2.resize(cv2.imread(f'hq/zun/{e}_{m}0.png', -1), None, fx=.62 * 1.25, fy=.62 * 1.25, interpolation=cv2.INTER_AREA)); h = im.shape[0]; duck = 60 * eo(P(t, 2.3, .5)) if run else 0
    inhole(g, im, HX[1], HY + int(h * .52) + duck + 4 * math.sin(t * 9), 1, (1.2 + 4 * fear) * math.sin(t * 23))
    if not (run and t < 1.2): ham(g)
    for b, x in ((B1, HX[0]), (B2, HX[2])):
        k = t - b
        if run and 0 <= k < .5:
            for j in range(9): q = eo(k / .5); sg = -1 if j % 2 else 1; put(g, shape('dust', 120, 120, lambda c: (c.arc(60, 60, 50, 0, 7), fill(c, (206, 208, 216)))), x + sg * (120 + (30 + 20 * j) * q), HY - 20 - (j * 9 % 40) * q * 1.6, .3 + .6 * q, 0, .55 * (1 - q))
            sh = 20 * math.exp(-k * 10); g = cv2.warpAffine(g, np.float32([[1, 0, sh * math.sin(t * 90)], [0, 1, sh * math.sin(t * 77)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    return vig(g, .35 + (.45 * cl((t - 2.3) / 1.4) if run else 0))
CH = (('①', '処刑を開始する', 'mincho', (255, 96, 100)), ('②', 'おしおきの時間だよ〜！', 'pop', YEL), ('③', '怒ってないよ…', 'maru', (150, 220, 255)))
def vote(t, ev, arg):
    g = dark(mogura(.0, {}, 'hold'), .35)
    for i, (n, s, fn, c) in enumerate(CH):
        q = back(P(t, .08 + .16 * i, .28)); hot = i == 2 and on(ev, 'hot'); put(g, shape(('vt', i), 1240, 200, lambda k, c=c: (rrect(k, 8, 8, 1224, 184, 30), fill(k, (28, 14, 30), .95, c, 12))), W / 2, 230 + i * 250, q * (1 + (.04 * math.sin(t * 8) if hot else 0))); put(g, txt(str(i + 1), 'gothic', 130, c, INK, 14), 470, 226 + i * 250, q); put(g, txt(s, fn, 82, WHITE, INK, 12), 1040, 228 + i * 250, q)
    return g
def sayd(t, ev, arg):
    im, q, src = arg.split('|')[:3]; g = vig(scr(im, t, .5, (.42, .42, 1.15, 1.25)), .4); ls = q.split('^'); px = 150
    for i, l in enumerate(ls): p = P(t, .1 + i * .3, .3); put(g, txt(l, 'mincho', px, WHITE, INK, 18, (0, 0, 0)), W / 2, 420 + i * px * 1.34 + 22 * (1 - eo(p)), 1 + .01 * t, 0, p)
    put(g, txt(src, 'round', 42, (236, 206, 150), INK, 8), W / 2, 770, 1, 0, P(t, .4, .3)); return g
def kaeta(t, ev, arg):  # ゲーム画面の上で「処刑」が「おしおき」に変わる
    f = E(ev, 'f'); g = scr('s6', t, .62 if f < 0 else .8, (.5, .36, 1.12, 1.3))
    if f < .16: put(g, txt('処刑', 'mincho', 380, (230, 20, 40), INK, 26, (0, 0, 0)), W / 2, 470, 1, 0, 1, sx=1 - (cl(f / .16) if f > 0 else 0) * .95) if True else 0
    else: put(g, txt('おしおき', 'pop', 300, ROSE, WHITE, 28, (0, 0, 0)), W / 2, 470, back(P(f, .16, .3)), 3 * math.sin(t * 4))
    return g
B = dict(o.B, mogura=mogura, vote=vote, sayd=sayd, kaeta=kaeta)
