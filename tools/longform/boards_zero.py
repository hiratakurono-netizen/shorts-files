# ロックマンX「ゼロ」回の画面。全部、公式の画面を下に敷く（文字だけの画面は作らない）。関数(t, ev, arg) -> BGR画面
from hqlib import *
import boards_os as o
from boards_os import E, on
SHORT = 0; ZSPR = o.ZSPR; I = 'zero/img/'
BLUE, REDZ = (70, 150, 255), (240, 48, 56)
def raw(n): return memo(('zr', n), lambda: cv2.imread(f'{I}{n}.jpg'))
def cap(g, s=None): put(g, txt(s or '『ロックマンX アニバーサリー コレクション』ほか公式ストア画像より　©CAPCOM　※個人の非公式チャンネルです', 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0)
def scr(n, t, k=1., cam=(.5, .5, 1.04, 1.14), blur=0):  # 画面いっぱいに敷いてゆっくり寄る
    a = raw(n) if not blur else memo(('zb', n, blur), lambda: cv2.GaussianBlur(cv2.resize(raw(n), (960, int(960 * raw(n).shape[0] / raw(n).shape[1]))), (0, 0), blur)); h, w = a.shape[:2]
    s = max(W / w, H / h) * lerp(cam[2], cam[3], eo(P(t, 0, 9))); x = cl(cam[0] * w * s - W / 2, 0, w * s - W); y = cl(cam[1] * h * s - H / 2, 0, h * s - H)
    g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return dark(g, k) if k < 1 else g
def panel(n, box, w, h, col=WHITE, lw=10):  # 画面の一部を切り出した、枠つきの札
    def mk():
        a = raw(n); H_, W_ = a.shape[:2]; x0, y0, x1, y1 = int(box[0] * W_), int(box[1] * H_), int(box[2] * W_), int(box[3] * H_); a = a[y0:y1, x0:x1]; s = max(w / a.shape[1], h / a.shape[0]); a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        yy, xx = (a.shape[0] - h) // 2, (a.shape[1] - w) // 2; a = a[yy:yy + h, xx:xx + w]; m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (0, 0), (w, h), 255, -1); b = np.dstack([a, m]).copy(); cv2.rectangle(b, (0, 0), (w - 1, h - 1), (*INK[::-1], 255), lw * 2 + 8); cv2.rectangle(b, (4, 4), (w - 5, h - 5), (*col[::-1], 255), lw); return b
    return memo(('pn', n, box, w, h, col, lw), mk)
ZF, XF = ('ban1', (.70, 0, .985, 1)), ('ban1', (.40, 0, .68, 1))   # ゼロとエックスの顔（タイトル画面の絵）
def lab(g, s, x, y, col, q=1, px=64, rot=-2): put(g, txt(s, 'gothic', px, WHITE, col, 16, (0, 0, 0)), x, y, q, rot)
def ring(g, x, y, r, t, col=YEL, w=14):
    if t > 0: a = int(360 * eo(P(t, 0, .35))); cv2.ellipse(g, (int(x), int(y)), (r, r), 0, -90, -90 + a, INK[::-1], w + 10, cv2.LINE_AA); cv2.ellipse(g, (int(x), int(y)), (r, r), 0, -90, -90 + a, col[::-1], w, cv2.LINE_AA)
def cover(t, ev, arg):  # パッケージの絵：全体 → ゼロに寄る
    g = scr('cov1', t, .55, blur=14); x_, z_ = E(ev, 'x'), E(ev, 'z'); a = raw('cov1'); n = a.shape[0]; p = eio(P(z_, 0, .7)) if z_ >= 0 else 0
    k = lerp(1000 / n, 2.35, p) * (1 + .010 * t); fx, fy = lerp(.5, .27, p), lerp(.5, .40, p); X, Y = W / 2 - (fx - .5) * n * k, 520 - (fy - .5) * n * k; put(g, a, X, Y, k)
    at = lambda u, v: (X + (u - .5) * n * k, Y + (v - .5) * n * k)
    if x_ >= 0 and p < .3: ring(g, *at(.535, .60), 118, x_, BLUE)
    if arg == 'small': ring(g, *at(.255, .415), 128, t - .25, REDZ); lab(g, 'ゼロ', 380, 250, REDZ, back(P(t, .5, .3)), 100, -5)
    if z_ >= 0 and p > .9: lab(g, 'ゼロ', 1400, 300, REDZ, back(P(z_, .75, .3)), 170, -6)
    cap(g, '『ロックマンX』海外版の絵（『アニバーサリー コレクション』の画面より）　©CAPCOM　※個人の非公式チャンネルです'); return g
def title(t, ev, arg):
    g = scr('ban1', t, .34, (.85, .5, 1.0, 1.06), blur=5); p = eo(P(t, 0, .35)); f = panel(*ZF, 860, 760, REDZ, 14); put(g, f, 1440 + 500 * (1 - p), 520, 1 + .012 * t, 3)
    for s, fn, px, col, y, x, d in (('ゼロは、なぜ', 'gothic', 140, WHITE, 250, 560, .15), ('主人公に', 'gothic', 210, YEL, 480, 540, .5), ('なれなかったのか', 'mincho', 128, (255, 96, 100), 730, 545, .9)): put(g, txt(s, fn, px, col, INK, 24, (0, 0, 0)), x, y, back(P(t, d, .3)), -2)
    cap(g); return g
def say(t, ev, arg):  # 発言の要旨：ゲーム画面の上に字を置く
    im, q, src = arg.split('|')[:3]; g = vig(scr(im, t, .56), .45); ls = q.split('^'); n = len(ls); px = 128 if n < 3 else 108; y0 = 440 - (n - 1) * px * .68
    for i, l in enumerate(ls): p = P(t, .1 + i * .3, .3); put(g, txt(l, 'mincho', px, WHITE, INK, 16, (0, 0, 0)), W / 2, y0 + i * px * 1.36 + 22 * (1 - eo(p)), 1 + .008 * t, 0, p)
    put(g, txt(src, 'round', 34, (230, 236, 250), INK, 7), W / 2, 740, 1, 0, P(t, .4, .3)); cap(g); return g
def duo(t, ev, arg):  # いままでのロックマン と ゼロ
    g = scr('hk', t, .6, blur=6); q = back(P(t, 0, .3)); r = back(P(t, .3, .3)); put(g, panel('kf', (.60, .0, .98, .85), 600, 600, BLUE), 610, 410, q, -2); put(g, panel(*ZF, 600, 600, REDZ), 1310, 410, r, 2)
    lab(g, 'これまでのロックマン', 640, 735, BLUE, q, 56); lab(g, '新しい案・ゼロ', 1290, 735, REDZ, r, 56, 2); n = E(ev, 'ng')
    if n >= 0: slam(g, txt('？', 'gothic', 330, YEL, INK, 28), W / 2, 400, P(n, 0, .22), 0)
    cap(g); return g
def quiz(t, ev, arg):
    g = vig(scr('a3', t, .5), .35); SHORT or put(g, txt('ゼロをどうやって会社に通した？', 'gothic', 88, WHITE, INK, 20, (0, 0, 0)), W / 2, 110, back(P(t, .1, .3))); ok = E(ev, 'ok')
    for i, (n, s) in enumerate((('a', 'OKが出るまで頼みつづけた'), ('b', '発売までだまっていた'), ('c', '「脇役です」と言って出した'))):
        v = E(ev, n); y = 290 + i * 170
        if v < 0: continue
        hit = ok >= 0 and n == 'c'; al = .35 if ok >= 0 and n != 'c' else 1; q = back(P(v, 0, .3)) * (1 + (.04 * math.sin(t * 8) if hit else 0))
        put(g, shape(('zq', hit), 1180, 146, lambda c: (rrect(c, 8, 8, 1164, 130, 26), fill(c, (18, 24, 48), .92, YEL if hit else (120, 170, 255), 10))), W / 2, y, q, 0, al); put(g, txt('ABC'[i], 'gothic', 90, YEL, INK, 12), 470, y - 4, q, 0, al); put(g, txt(s, 'gothic', 58, WHITE, INK, 8), 1010, y - 2, q, 0, al)
    c_ = E(ev, 'count')
    if 0 <= c_ < 3: put(g, txt(str(3 - int(c_)), 'gothic', 260, WHITE, RED, 24, (0, 0, 0)), W / 2, 880, 1.25 - .25 * eo((c_ % 1) / .25))
    if ok >= 0: confetti(g, ok + 2, 34)
    cap(g); return g
def plan(t, ev, arg):  # 作戦：だれが、だれを描いたか
    g = scr('ha' if arg != 'red' else 'ban1', t, .6, (.5, .5, 1.0, 1.05), blur=5); k, z = E(ev, 'k'), E(ev, 'z'); ok = E(ev, 'ok')
    if k >= 0: q = back(P(k, 0, .32)); put(g, panel(*XF, 560, 520, BLUE), 610, 420, q, -2); lab(g, '主人公', 610, 160, BLUE, q, 80); lab(g, '絵：加治勇人さん', 640, 710, INK, q, 50)
    if z >= 0: q = back(P(z, 0, .32)); put(g, panel(*ZF, 560, 520, REDZ), 1310, 420, q, 2); lab(g, '脇役', 1310, 160, REDZ, q, 80, 2); lab(g, '絵：稲船敬二さん', 1290, 710, INK, q, 50, 2)
    if ok >= 0: slam(g, o.stamp('OK', (40, 200, 90), 230), 1310, 420, P(ok, 0, .22), -12)
    cap(g); return g
ST = (('X', '助ける', 'cov1', (.05, .22, .60, .62)), ('X2', '復活', 'cov5', (.42, .0, 1., .5)), ('X3', '動かせる', 'ban5', (.77, 0, .98, .97)), ('X4', 'もう一人の主人公', 'b2', (.38, .13, .60, .47)), ('ゼロ', '主人公', 'z0', (.10, .0, .95, .85)))
def steps(t, ev, arg):  # 少しずつ、主役へ
    g = scr('b2', t, .6, blur=6); n = int(arg or 4); w = 340
    put(g, txt('ゼロは少しずつ主役へ', 'gothic', 78, WHITE, INK, 18, (0, 0, 0)), W / 2, 110, back(P(t, .05, .3)))
    for i, (a, b, im, bx) in enumerate(ST[:n]):
        s = E(ev, str(i + 1)); x = W / 2 + (i - (n - 1) / 2) * (w + 26); y = 505 - i * 48
        if s < 0: continue
        q = back(P(s, 0, .32)); put(g, panel(im, bx, w, 290, REDZ if i >= 3 else BLUE), x, y, q); lab(g, a, x - w / 2 + 70, y - 150, INK, q, 64, -4); lab(g, b, x, y + 150, REDZ if i >= 3 else (30, 60, 130), q, 58 if len(b) < 6 else 44, 0)
    cap(g); return g
def cmp5(t, ev, arg):  # 1作目とX5の絵
    g = scr('cov5', t, .55, blur=14); b = E(ev, 'b'); p = eo(P(t, 0, .35)); z = E(ev, 'ring'); a1, a5 = raw('cov1'), raw('cov5'); k = 740 / a1.shape[0]; X1, X5 = 580, 1350
    put(g, a1, X1, 460, k * p, -1); lab(g, '1作目', X1, 110, BLUE, p, 70)
    if z >= 0: ring(g, X1 + (.25 - .5) * 740, 460 + (.40 - .5) * 740, 110, z, REDZ)
    if b >= 0: q = back(P(b, 0, .35)); put(g, a5, X5, 460, k * q, 1); lab(g, 'X5', X5 - 230, 120, REDZ, q, 80, 2); ring(g, X5 + (.72 - .5) * 740, 460 + (.28 - .5) * 740, 232, b - .7, REDZ)
    cap(g, 'どちらも海外版の絵（『アニバーサリー コレクション』の画面より）　©CAPCOM　※個人の非公式チャンネルです'); return g
def last(t, ev, arg):  # 最後の相手
    g = scr('z3', t, .6, blur=5); q = back(P(t, 0, .3)); s, x_, c_ = E(ev, 'show'), E(ev, 'x'), E(ev, 'copy'); put(g, panel('z0', (.12, .0, .92, .80), 580, 560, REDZ), 600, 430, q, -2); lab(g, 'ゼロ', 600, 740, REDZ, q, 76)
    if s < 0: sil = memo('silx', lambda: panel('af', (.55, .0, .98, .85), 580, 560, (120, 124, 150)) // np.uint8([9, 9, 9, 1])); put(g, sil, 1320, 430, back(P(t, .5, .3)), 2); put(g, txt('？', 'gothic', 330, (255, 96, 100), INK, 26), 1320, 420, back(P(t, .8, .3)) * (1 + .03 * math.sin(t * 6)))
    else: put(g, panel('af', (.55, .0, .98, .85), 580, 560, BLUE), 1320, 430, back(P(s, 0, .3)), 2)
    put(g, txt('VS', 'gothic', 140, YEL, INK, 22, (0, 0, 0)), W / 2, 440, back(P(t, .3, .3)), -6)
    if x_ >= 0 and c_ < 0: lab(g, 'エックス本人', 1310, 740, BLUE, back(P(x_, 0, .3)), 76, 2)
    if c_ >= 0: lab(g, 'エックスのコピー', 1290, 740, (96, 60, 150), back(P(c_, 0, .3)), 72, 2)
    if on(ev, 'month'): slam(g, txt('発売のおよそ1か月前', 'gothic', 88, WHITE, RED, 22, (0, 0, 0)), W / 2, 110, P(E(ev, 'month'), 0, .22), -3)
    cap(g); return g
# ---- 章の見出し：しゃべらない3秒。題の画面と同じ組み方で、動きだけ毎回変える ----
def words(g, t, ls, x, side=-2, mode='pop', t0=.15, step=.32):  # ls = [(字, 書体, 大きさ, 色, y)]
    for i, (s, fn, px, col, y) in enumerate(ls):
        p = P(t, t0 + step * i, .3); a = txt(s, fn, px, col, INK, 24, (0, 0, 0))
        if mode == 'pop': put(g, a, x, y, back(p), side)
        elif mode == 'slide': put(g, a, x - 900 * (1 - eo(p)), y, 1, side, cl(p * 4))
        elif mode == 'slam': slam(g, a, x, y, p, side)
        elif mode == 'fade': put(g, a, x, y + 40 * (1 - eo(p)), 1, side, p)
def mosaic(g, n):
    if n < 2: return g
    return cv2.resize(cv2.resize(g, (max(2, W // n), max(2, H // n)), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST)
SIDE = lambda left: memo(('side', left), lambda: shape(('sd', left), W, H, lambda c: [(c.rectangle(x if left else W - x - 8, 0, 8, H), rgb(c, (6, 8, 24), .86 * (1 - x / 1150) ** .7), c.fill()) for x in range(0, 1150, 8)]))
R3 = (255, 96, 100)
def card(t, ev, arg):
    if arg == '1':  # ドット絵のモザイクで、昔のロックマン → ロックマンX
        k = P(t, .5, .7); g = mosaic(scr('k0', t, 1, (.5, .32, 1.0, 1.05)), int(1 + 70 * eio(k))) if t < 1.2 else mosaic(scr('a2', t, 1, (.62, .4, 1.0, 1.1)), int(1 + 70 * (1 - eio(P(t, 1.2, .7)))))
        blend(g, SIDE(True), 0, 0); words(g, t, (('1993年', 'gothic', 150, WHITE, 260), ('ロックマンを', 'gothic', 138, YEL, 490), ('作り直せ', 'mincho', 190, R3, 740)), 560)
    elif arg == '2':  # ハンコ
        g = scr('a3', t, .4, blur=5); put(g, panel(*ZF, 780, 740, REDZ, 14), 480 - 500 * (1 - eo(P(t, 0, .35))), 540, 1 + .012 * t, -3); slam(g, txt('NG？', 'gothic', 270, YEL, INK, 40, (0, 0, 0)), 490, 620, P(t, 1.35, .22), -12)
        words(g, t, (('このままだと', 'gothic', 110, WHITE, 270), ('会社に', 'gothic', 190, YEL, 480), ('止められる', 'mincho', 170, R3, 740)), 1370, 2)
    elif arg == '3':  # スポットライト
        n = 1040; a = memo('cv3', lambda: cv2.resize(raw('cov1'), (n, n), interpolation=cv2.INTER_AREA)); g = np.full((H, W, 3), (30, 14, 10), np.uint8); X0, Y0 = 60, 20; g[Y0:Y0 + n, X0:X0 + n] = a
        p = eio(P(t, .9, .6)); q = eio(P(t, 1.9, .5)); cx = lerp(X0 + .535 * n, X0 + .27 * n, p); cy = lerp(Y0 + .62 * n, Y0 + .40 * n, p); r = lerp(150, 190, p) + 40 * q; m = memo(('spot', int(cx), int(cy), int(r)), lambda: cv2.merge([cv2.GaussianBlur(cv2.circle(np.full((H // 4, W // 4), 46, np.uint8), (int(cx / 4), int(cy / 4)), int(r / 4), 255, -1), (0, 0), 3)] * 3)); g = cv2.multiply(g, cv2.resize(m, (W, H)), scale=1 / 255.)
        words(g, t, (('脇役なのに', 'gothic', 136, WHITE, 270), ('いちばん', 'gothic', 176, YEL, 490), ('おいしい', 'mincho', 206, R3, 750)), 1480, 2, 'fade', 1.0)
    elif arg == '4':  # バラバラのかけらが集まる
        g = scr('ban5', t, .45, blur=6); w, h = 840, 760; a = panel(*ZF, w, h, REDZ, 14); rg = memo('rg4', lambda: np.random.default_rng(4).uniform(-1, 1, (12, 3)))
        for i in range(12):
            c_, r_ = i % 4, i // 4; d = a[r_ * h // 3:(r_ + 1) * h // 3, c_ * w // 4:(c_ + 1) * w // 4]; p = eio(P(t, .45 + .05 * i, .6)); x = 1420 + (c_ - 1.5) * w / 4; y = 530 + (r_ - 1) * h / 3; put(g, d, x + rg[i, 0] * 620 * (1 - p), y + rg[i, 1] * 460 * (1 - p), 1, rg[i, 2] * 150 * (1 - p))
        words(g, t, (('でも', 'gothic', 130, WHITE, 270), ('ゼロは', 'gothic', 210, YEL, 490), ('終わらない', 'mincho', 176, R3, 750)), 520, -2, 'slide')
    elif arg == '5':  # 年が進む → セイバーで切りひらく
        y_ = int(1993 + 9 * eio(P(t, .2, 1.3))); g = scr('a2', t, .42, (.55, .4, 1.0, 1.05)); k = eio(P(t, 1.6, .35))
        if k: n_ = np.full((H, W, 3), memo('z0w', lambda: int(raw('z0')[40, 200].mean())), np.uint8); put(n_, raw('z0'), 1430, 540 + 60, .90 + .01 * (t - 1.6)); m = np.zeros((H, W), np.uint8); xs = 2600 * k; cv2.fillPoly(m, [np.int32([(W, 0), (W - xs + 700, 0), (W - xs, H), (W, H)])], 255); m = memo(('sl', int(xs)), lambda: m) if k < 1 else memo('sl1', lambda: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32([(W, 0), (1150, 0), (760, H), (W, H)])], 255)); g = np.where(m[:, :, None] > 0, n_, g); 
        if k: xa, xb = (W - xs + 700, W - xs) if k < 1 else (1150, 760); cv2.line(g, (int(xa), 0), (int(xb), H), (150, 255, 170), 26, cv2.LINE_AA); cv2.line(g, (int(xa), 0), (int(xb), H), (245, 255, 245), 9, cv2.LINE_AA)
        put(g, txt(str(y_), 'gothic', 250, WHITE, INK, 30, (0, 0, 0)), 500, 330, 1 + .05 * math.sin(math.pi * P(t, 1.45, .25)), -2); words(g, t, (('その日が', 'gothic', 120, YEL, 590), ('来た', 'mincho', 230, R3, 810)), 440, -2, 'pop', 1.7)
    elif arg == '6':  # ブラインドが開く
        a = scr('b2', t, .25, blur=8); n_ = scr('z3', t, .8, (.5, .62, 1.0, 1.08)); g = a; N = 12; q = H / N
        for i in range(N): p = eo(P(t, .15 + .05 * i, .45)); y0 = int(i * q); g[y0:y0 + int(q * p + .5)] = n_[y0:y0 + int(q * p + .5)]
        blend(g, SIDE(True), 0, 0, .9); words(g, t, (('じつは', 'gothic', 130, WHITE, 270), ('もう1つ', 'gothic', 200, YEL, 490), ('裏話がある', 'mincho', 166, R3, 750)), 520, -2, 'fade', .7)
    elif arg == '7':  # 冒頭の題にもどって、答え合わせ
        g = title(t + 1.6, {}, ''); slam(g, txt('答え合わせ', 'gothic', 170, YEL, INK, 36, (0, 0, 0)), 1420, 800, P(t, .9, .22), -7); return g
    elif arg == '8':  # 赤い側が、画面の半分まで押しかえす
        g = scr('af', t, .8, (.66, .4, 1.15, 1.2)); k = eio(P(t, 1.0, .45)); x = lerp(1840, 940, k) + 14 * math.sin(t * 9) * (1 - k); n_ = scr('ban1', t, .95, (.86, .5, 1.0, 1.04)); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(x + 150, 0), (W, 0), (W, H), (x - 150, H)])], 255); g = np.where(m[:, :, None] > 0, n_, g); cv2.line(g, (int(x + 150), 0), (int(x - 150), H), YEL[::-1], 20, cv2.LINE_AA)
        words(g, t, (('ところが', 'gothic', 130, WHITE, 250), ('1997年', 'gothic', 210, YEL, 480)), 480, -3, 'pop', .1, .35); put(g, txt('大逆転', 'mincho', 250, R3, INK, 26, (0, 0, 0)), W / 2, 800, back(P(t, 1.4, .3)), -3)
    elif arg == 'ok':  # 作戦成功
        g = scr('ban1', t, .5, (.45, .5, 1.0, 1.05), blur=4); confetti(g, t + 1, 50); put(g, panel(*XF, 520, 480, BLUE), 420, 600, back(P(t, .1, .3)), -4); put(g, panel(*ZF, 520, 480, REDZ), 1500, 600, back(P(t, .25, .3)), 4); words(g, t, (('作戦', 'gothic', 220, WHITE, 330), ('成功', 'gothic', 300, YEL, 640)), W / 2, -3, 'slam', .4, .35)
    cap(g); return g
def matome(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = scr('zb', t, .7, (.5, .5, 1.0, 1.08)); put(g, panel(*ZF, 620, 560, REDZ), 1450, 440, back(P(t, 0, .3)) * (1 + .01 * t), 3)
    if a < 0: put(g, txt('ゼロはなぜ^主人公に^なれなかった？', 'gothic', 120, YEL, INK, 22, (0, 0, 0)), 620, 430, back(P(t, .2, .3)), -2)
    elif b < 0: put(g, txt('主人公だと言えば^【会社に止められる】から', 'gothic', 78, WHITE, INK, 20, (0, 0, 0)), 610, 430, back(P(a, 0, .3)), -2)
    else: put(g, txt('脇役は^【出番を待っている人】', 'gothic', 92, WHITE, INK, 22, (0, 0, 0)), 610, 420, back(P(b, 0, .3)), -2); put(g, txt('※この動画の考えです', 'round', 30, WHITE, INK, 6), 610, 680)
    cap(g); return g
def comment(t, ev, arg):
    g = scr('ban5', t, .6, blur=5); q = back(P(t, .05, .3)); r = back(P(t, .7, .3)); put(g, panel(*XF, 580, 540, BLUE), 610, 430, q, -2 + math.sin(t * 2)); put(g, panel(*ZF, 580, 540, REDZ), 1310, 430, r, 2 + math.sin(t * 2 + 2)); lab(g, 'エックス派', 640, 735, BLUE, q, 92); lab(g, 'ゼロ派', 1290, 735, REDZ, r, 92, 2)
    put(g, txt('or', 'gothic', 110, YEL, INK, 18, (0, 0, 0)), W / 2, 440, r); put(g, txt('コメントで教えてね', 'gothic', 74, WHITE, INK, 18, (0, 0, 0)), W / 2, 80, back(P(t, 1.2, .3))); cap(g); return g
def end(t, ev, arg):
    g = scr('hd', t, .55, (.5, .5, 1.0, 1.06)); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (30, 60, 130), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 600, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で、次の「なぜ？」も届きます', 'gothic', 38, INK), W / 2, 290, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^ゲーム画像：©CAPCOM（公式ストアの画像より）^VOICEVOX：ずんだもん／四国めたん^青山龍星^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 32, (84, 80, 92), None, 0, None, 1.4), W / 2, 520, 1, 0, P(t, .6, .3)); return g
B = {k: v for k, v in globals().items() if callable(v) and k in 'cover title say duo quiz plan steps cmp5 last matome comment end card'.split()}
