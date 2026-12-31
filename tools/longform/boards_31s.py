# ダンガンロンパ「血を青にしてみた」ショート：同じ部屋・同じ形で、色だけ変える（部屋は scene35、法廷と帯は boards_28s）
from boards_28s import *
import boards_28s as b8, scene35 as S3
from scene35 import COLS, NAMES
CR = '※部屋と血の色は 自作の再現です（ゲームの画面ではありません）'
L35 = (560, 700)
def crs(g, s=CR): put(g, txt(s, 'round', 27, WHITE, INK, 6), 20, 1885, ax=0)
def lab(g, k, q, pre='もし 血が'):  # 上の見出し：いまの色
    band(g, 70, 250, 50, BLK); stripes(g, 250, 278, 50, COLS[k]); put(g, txt(pre, 'gothic', 84, WHITE), 300, 142, 1, -2.6); put(g, txt(NAMES[k], 'gothic', 158 if len(NAMES[k]) < 3 else 132, COLS[k] if k != 'r' else (255, 60, 70), INK, 0), 760, 122, q, -2.6)
def bucket(k): return shape(('bkt', k), 420, 420, lambda c: (c.arc(210, 190, 150, math.pi, 0), rgb(c, INK), c.set_line_width(26), c.stroke(), c.arc(210, 190, 150, math.pi, 0), rgb(c, (200, 200, 214)), c.set_line_width(11), c.stroke(), poly(c, [(50, 170), (370, 170), (330, 400), (90, 400)]), fill(c, (210, 210, 224), 1, INK, 13), poly(c, [(64, 236), (356, 236), (340, 336), (80, 336)]), fill(c, COLS[k], 1, INK, 8), c.save(), c.translate(210, 172), c.scale(1, .2), c.arc(0, 0, 160, 0, 7), c.restore(), fill(c, COLS[k], 1, INK, 12)))
def roller(k): return shape(('rol', k), 330, 460, lambda c: (rrect(c, 20, 20, 250, 110, 26), fill(c, COLS[k], 1, INK, 13), c.move_to(270, 75), c.line_to(306, 75), c.line_to(306, 210), c.line_to(150, 210), c.line_to(150, 260), rgb(c, INK), c.set_line_width(30), c.stroke(), c.move_to(270, 75), c.line_to(306, 75), c.line_to(306, 210), c.line_to(150, 210), c.line_to(150, 260), rgb(c, (190, 190, 206)), c.set_line_width(13), c.stroke(), rrect(c, 122, 250, 56, 190, 20), fill(c, (230, 60, 60), 1, INK, 12)))
def ftalk(it, w, dflt):  # 話していない時の顔
    return it['ex'] if it['who'] == w else dflt
def ctgen(t, ev, arg):  # 実験の部屋。ev: 色=変わった時刻
    ts = TS(); it = cur(); ks = sorted([(k, t - v) for k, v in ev.items() if k in 'rbgyp'], key=lambda q: q[1]); g = S3.scene(VW, VH, ks, t); k, a = ks[-1] if ks else (None, -9); u = t - a
    x, y, z = E(ev, 'x'), E(ev, 'w'), E(ev, 'z'); q_ = E(ev, 'q'); fin_ = arg == '2'
    if fin_ and not k: g = cv2.convertScaleAbs(g, alpha=.52)
    if k == 'p': speed(g, ts, (255, 60, 160), .30 + .3 * math.exp(-u * 3), .5, .36)
    # 人物：右下＝ずんだもん、左下＝めたん
    ez = {'p': 'think', 'r': 'scared', 'b': 'hip', 'g': 'happy', None: 'think'}[k] if not fin_ else ('banzai' if k == 'p' else 'think'); ez = it['ex'] if it['who'] == 'Z' else ('happy' if ez == 'laugh' else ez); em = it['ex'] if it['who'] == 'M' else {'r': 'serious', 'b': 'smile', 'g': 'jito', 'p': 'smile', None: 'point'}[k]; ez = 'happy' if ez == 'laugh' else ez
    zx = 850 + (5 * math.sin(ts * 50) if k == 'r' and it['who'] == 'Z' else 0); zy = 905; big_ = 1
    if k == 'g' and z >= 0: p = eio(P(z, .1, .5)); zx = lerp(850, 760, p); zy = lerp(905, 860, p)
    stand(g, 'M', em, 200, 885, .62); stand(g, 'Z', ez, zx, zy, .64)
    if k == 'b' and y >= 0: qq = back(P(y, 0, .25)); put(g, bucket('b'), 385, 1180 - 700 * (1 - eo(P(y, 0, .22))), .60, -12); put(g, roller('b'), 640, 1030, .62 * qq, 18 + 6 * math.sin(ts * 5)); 
    g = S3.shake(g, u)
    if fin_:
        if k == 'p': lab(g, 'p', back(P(u, 0, .2)), '正解は…'); ptxt(g, word('ピンク！', 272, WHITE, (24, 6, 34)), VW / 2 + 10, 690, inn(u), 10, 0, -6); it['who'] == 'T' and (band(g, 1385, 1660, 36, BLK, .95), stripes(g, 1660, 1688, 36, PK), stripes(g, 1357, 1385, 36, PK), put(g, txt('重すぎない^でも 事件に 見える', 'gothic', 92, YEL), VW / 2, 1508, back(P(q_, .02, .2)), -1.9))
        else: hdr(g, 'ぎりぎり ちょうどいい', 1, YEL, 92); put(g, txt('？', 'gothic', 420, YEL, INK, 40, (0, 0, 0)), VW / 2, 640, 1 + .05 * math.sin(ts * 9), 6 * math.sin(ts * 5))
    elif it['i'] == 0: hdr(g, 'ダンガンロンパの血', 1, WHITE, 106); ptxt(g, word('なぜ', 220, WHITE, (24, 6, 34)), 340, 545, inn(t - .75) if t > .75 else 0, 10, 0, -6); ptxt(g, word('ピンク？', 262, YEL, (24, 6, 34)), VW / 2 + 10, 775, inn(t - .95) if t > .95 else 0, 10, 0, -6)
    else: lab(g, k, back(P(u, 0, .2))) if k != 'p' else hdr(g, '色だけ 変えてみる', 1, YEL, 104)
    if k == 'r' and x >= 0: slam(g, txt('重い…', 'mincho', 270, WHITE, (90, 0, 10), 40, (0, 0, 0)), L35[0] - 10, L35[1] - 10, P(x, 0, .25), -5)
    if k == 'b' and y >= 0: put(g, txt('ペンキ！', 'pop', 230, WHITE, (20, 60, 170), 34, (0, 0, 0)), L35[0], L35[1] - 20, back(P(y, .05, .22)), -5)
    if k == 'g' and z >= 0: put(g, txt('ずんだ！', 'pop', 240, YEL, (40, 100, 20), 36, (0, 0, 0)), L35[0], L35[1] - 40, back(P(z, .05, .22)) * (1 + .03 * math.sin(ts * 14)), -5)
    crs(g); return g
def pic(k):  # 見くらべ用の小さい部屋
    return memo(('pic35', k), lambda: cv2.resize(S3.scene(VW, VH, [(k, 0)], 3., 0)[190:1170], (540, 490), interpolation=cv2.INTER_AREA))
def cttry(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 1.2, .55); quad(g, cut('s0', (0, 0, 1, 1), 960, 540), [(40, 380), (1050, 320), (1040, 880), (60, 930)]); hdr(g, '作った人たちも…', back(P(t + .1, 0, .2)), WHITE, 108)
    b_ = E(ev, 'b')
    if b_ >= 0: hdr(g, '試した 結果…', 1, YEL, 112); put(g, txt('ペンキっぽい', 'pop', 176, WHITE, (20, 60, 170), 28, (0, 0, 0)), VW / 2, 1110, back(P(b_, 0, .22)), -4)
    elif a >= 0: ptxt(g, word('青', 330, (90, 170, 255), (10, 10, 50), (40, 120, 255)), 260, 1090, inn(a), 10, 0, -6); big(g, 'を 試した！', 710, 1120, back(P(a, .12, .2)), 130, YEL)
    return g
def ct2way(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = court(t, 1.8, .5); hdr(g, '試した 結果', back(P(t + .1, 0, .2)), YEL, 116)
    for i, (k, e, s, s2) in enumerate((('r', a, '重すぎる', '赤'), ('b', b, 'ペンキに見える', '青'))):
        if e < 0: continue
        q = eo(P(e, 0, .22)); dx = (1 - q) * (1200 if i else -1200); y = 330 + i * 520; im = pic(k)[:440]; P_ = [(60 + dx, y + 12), (560 + dx, y - 18), (560 + dx, y + 420), (60 + dx, y + 450)]; quad(g, im, P_, COLS[k], 14); put(g, txt(s2, 'gothic', 190, COLS[k] if k == 'b' else (255, 50, 60), WHITE, 16, (0, 0, 0)), 810 + dx, y + 120, 1, -3); im2 = txt(s, 'gothic', 110, WHITE, INK, 18); put(g, im2, 812 + dx, y + 310, back(P(e, .15, .2)) * min(1, 480 / im2.shape[1]), -3)
    return g
def ctkisei(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); g = court(t, 2.4, .5); quad(g, cut('mk3', (.1, 0, .9, 1), 900, 640), [(110, 370), (980, 318), (972, 850), (128, 905)])
    if b < 0: hdr(g, 'よくある うわさ', 1, WHITE, 112); slam(g, txt('規制の せい？', 'gothic', 165, WHITE, (200, 10, 40), 30, (0, 0, 0)), VW / 2, 1120, P(a, 0, .2), -5)
    else:
        hdr(g, '作者 小高和剛さんの 答え', 1, YEL, 80); put(g, txt('審査のため', 'gothic', 140, (210, 206, 220), INK, 24), VW / 2, 1080 if c < 0 else 985, back(P(b, 0, .2)), -3); u = P(b, .35, .18); u > 0 and [cv2.line(g, (130, 1118 if c < 0 else 1023), (int(130 + 820 * u), int((1118 if c < 0 else 1023) - 43 * u)), col, w_, cv2.LINE_AA) for col, w_ in ((INK[::-1], 44), ((60, 40, 250), 24))]
        if c >= 0: ptxt(g, word('見た目！', 226, (255, 90, 180), (24, 6, 34), (255, 30, 130)), VW / 2, 1170, inn(c), -10, 0, -5)
    return g
def ctdotti(t, ev, arg):
    q = eo(P(t, 0, .25)); L_, R_ = (S3.scene(VW, VH, [(k, 0)], 3., 0) for k in 'rp'); g = np.empty((VH, VW, 3), np.uint8); ts = TS()
    for i, im in enumerate((L_, R_)): a = im[:, 290:830]; g[:, i * 540:(i + 1) * 540] = a
    cv2.line(g, (540, 0), (540, VH), INK[::-1], 26); cv2.line(g, (540, 0), (540, VH), WHITE[::-1], 10); hdr(g, 'どっちが 怖い？', back(P(t + .1, 0, .2)), YEL, 124)
    for x, s, k in ((270, '赤', (255, 50, 60)), (810, 'ピンク', (255, 90, 180))): put(g, txt(s, 'gothic', 190 if len(s) < 2 else 130, k, WHITE, 18, (0, 0, 0)), x, 1180, back(P(t, .15 if x < 500 else .45, .2)) * (1 + .03 * math.sin(ts * 7 + x)), -4)
    crs(g); return g
def beans():  # 口のまわりの、緑
    def f(c):
        r = np.random.default_rng(3)
        BL = ((46, 62, 20), (66, 92, 19), (160, 60, 23), (148, 94, 17), (30, 36, 10), (188, 34, 12), (106, 124, 13), (18, 78, 8), (196, 84, 8))
        for d_, col in ((6, (56, 104, 20)), (0, COLS['g'])): [(c.arc(x, y, q + d_, 0, 7), fill(c, col)) for x, y, q in BL]
        for x, y, q in BL[:4]: [(c.arc(x + r.uniform(-.6, .6) * q, y + r.uniform(-.6, .6) * q, 3.6, 0, 7), fill(c, (106, 160, 34))) for _ in range(5)]; c.arc(x - q * .35, y - q * .4, q * .2, 0, 7); fill(c, WHITE, .8)
    return shape('beans', 214, 150, f)
def ctkuchi(t, ev, arg):  # 犯人は…
    a, b = E(ev, 'a'), E(ev, 'b'); ts = TS(); g = S3.scene(VW, VH, [('g', -9)], t); g = cv2.GaussianBlur(cv2.convertScaleAbs(g, alpha=.62), (0, 0), 6); g0 = g[1500:].copy(); it = cur(); e = 'panic' if b >= 0 else 'shock' if a >= 0 else 'happy'; s = 1.42 + .16 * eo(P(a, 0, .3)) * (a >= 0); x = 690 + (7 * math.sin(ts * 55) if b >= 0 else 0); y = 290 - ((4 if CALM else 9) * abs(math.sin(ts * (5 if CALM else 8.2))) if talking('Z') else 0)
    put(g, spr('Z', e), x, y, s, 0, ay=0.); MX, MY = MOUTH; put(g, beans(), x + (MX - 342.5) * s, y + (MY - 8) * s, s * .60); stand(g, 'M', 'jito', 170, 850, .66); g[1500:] = g0
    hdr(g, 'その 緑は…？' if b < 0 else '犯人は ずんだもん', 1, YEL if b < 0 else (255, 70, 90), 116)
    if a >= 0 and b < 0: cv2.ellipse(g, (int(x + (MX - 342.5) * s), int(y + MY * s)), (138, 104), -90, 0, 360 * eo(P(a, 0, .3)), (255, 255, 255), 24, cv2.LINE_AA); cv2.ellipse(g, (int(x + (MX - 342.5) * s), int(y + MY * s)), (138, 104), -90, 0, 360 * eo(P(a, 0, .3)), (40, 30, 235), 13, cv2.LINE_AA); big(g, 'わたしの ずんだもち', VW / 2, 1225, back(P(a, .5, .2)), 96, WHITE)
    if b >= 0: put(g, txt('ごちそうさま なのだ', 'pop', 104, YEL, (40, 100, 20), 22, (0, 0, 0)), VW / 2, 1205, back(P(b, .1, .2)), -4)
    crs(g, '※ずんだもちが 犯人に食べられた事件です'); return g
MOUTH = (312.5, 322)
def ctend(t, ev, arg):
    g = court(t, 5, .6); quad(g, cut('grid', (0, 0, 1, 1), 960, 540), [(40, 400), (1050, 340), (1040, 890), (60, 940)]); hdr(g, 'くわしくは 長い動画で', back(P(t + .1, 0, .2)), YEL, 90); stand(g, 'Z', 'happy', 800, 880, .66); stand(g, 'M', 'smile', 260, 860, .66); return g
def sub35(g):  # 声の前の間も、字幕の帯は出したままにする
    it = cur()
    if it['text'] and TS() < it['vs'] - .1: band(g, 1395, 1657, 36, BLK, .95); stripes(g, 1657, 1685, 36, PK); band(g, 1329, 1395, 36, (110, 180, 60) if it['who'] == 'Z' else (225, 60, 140))
    sub(g)
RAW = ('ctgen', 'ctdotti', 'ctkuchi')
B = {k: ((lambda f: lambda t, ev, arg: (lambda g: (sub35(g), g)[1])(np.ascontiguousarray(f(t, ev, arg))))(v) if k in RAW else b8.fin(v)) for k, v in dict(ctgen=ctgen, cttry=cttry, ct2way=ct2way, ctkisei=ctkisei, ctdotti=ctdotti, ctkuchi=ctkuchi, ctend=ctend).items()}
