# ダンガンロンパ「七海千秋の正体」回の画面。公式の画像を下に敷く。しるしは「古いゲームの画面」。関数(t, ev, arg) -> BGR画面
import boards_zero as z
from hqlib import *
import hqlib
from boards_os import E, on
import boards_os as o
hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'
ZSPR = o.ZSPR; SHORT = 0
class C: RM = None; FR = 0
DIR = {'n': 'img/dr3/', 'k': 'img/dr2k/', '2': 'img/413420/'}
CAPT = '『ダンガンロンパ』シリーズ公式の画像より　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
def raw(n): return memo(('r25', n), lambda: cv2.imread(DIR[n[0]] + n[2:] + '.jpg'))
def cap(g, s=None): put(g, txt(s or CAPT, 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0)
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring, words, SIDE, say, mosaic
ROSE_, LIME, CYAN, R3 = (255, 150, 170), (150, 230, 60), (110, 240, 255), (255, 96, 100)
gray = lambda g: cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
def big(g, s, x, y, q, px=120, col=WHITE, st=INK, rot=-2, font='gothic'): put(g, txt(s, font, px, col, st, max(14, px // 6), (0, 0, 0)), x, y, q, rot)
def zoomto(n, fx, fy, k, br=1.):
    a = raw(n); h, w = a.shape[:2]; s = max(W / w, H / h) * k; x = cl(fx * w * s - W / 2, 0, w * s - W); y = cl(fy * h * s - H / 2, 0, h * s - H); g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return dark(g, br) if br < 1 else g
def win(w, h, key=''):  # 古いゲームの窓（自作）
    return shape(('win', w, h, key), w, h, lambda c: (rrect(c, 6, 6, w - 12, h - 12, 14), fill(c, (12, 14, 40), .95, WHITE, 8), rrect(c, 20, 20, w - 40, h - 40, 8), rgb(c, WHITE, .5), c.set_line_width(3), c.stroke()))
def dt(s, px=60, col=WHITE, al='l'): return txt(s, 'dot', px, col, None, 0, None, 1.4, al)
def scan(g, k=.16): g[::4] = cv2.convertScaleAbs(g[::4], alpha=1 - k * 2); return g
FACE = dict([(i, (.48, .0, .99, .62)) for i in range(1, 17)])
# ---------- 0 出席（スキャン） ----------
ORD = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 10]
def cell(i): return 960 + (i % 8 - 3.5) * 226, 256 + (i // 8) * 300
def roll(t, ev, arg):
    sc_, er = E(ev, 'scan'), E(ev, 'err'); g = vig(scr('n/beach', t, .42, blur=5), .4)
    if sc_ >= 0: g = scan(g)
    for i in range(16):
        k = ORD.index(i + 1); x, y = cell(i); q = back(P(t, .03 * i, .25)) if arg != 'on' else 1; hot = er >= 0 and i == 9; ts = .2 + k * .17 + (.5 if k == 15 else 0); done = sc_ >= ts and sc_ >= 0; dim = 1.
        put(g, panel(f'n/c2_{i + 1:02d}', FACE[i + 1], 206, 236, (255, 60, 70) if hot else ((90, 230, 120) if done else WHITE), 7), x, y, q * (1.08 if hot else 1), 0, .25 if er >= 0 and not hot else 1)
        if done and k < 15 and er < 0: put(g, dt('人間', 44, (120, 255, 150)), x, y + 142, back(P(sc_, ts, .15)))
    if sc_ >= 0 and er < 0:
        k = min(15, max(0, int((sc_ - .2) / .17))) if sc_ < 2.75 else 15; x, y = cell(ORD[k] - 1); 
        for a in range(4): sx, sy = (-1, 1)[a % 2], (-1, 1)[a // 2]; X, Y = int(x + sx * 112), int(y + sy * 128); cv2.line(g, (X, Y), (X - sx * 46, Y), (90, 220, 255), 9); cv2.line(g, (X, Y), (X, Y - sy * 46), (90, 220, 255), 9)
        put(g, dt('スキャン中…' if int(sc_ * 4) % 2 else 'スキャン中', 56, CYAN), 960, 76)
    if er >= 0:
        x, y = cell(9); w = win(760, 236, 'er'); put(g, w, 960, 330, back(P(er, .15, .2))); 
        if er > .3: put(g, dt('エラー', 84, (255, 90, 100)), 960, 285); put(g, dt('人間の データが ありません', 48), 960, 385)
        if er < .35: g = glitch(g, er, 2.2)
    cap(g); return g
def glitch(g, t, k=1.):
    r = np.random.default_rng(int(t * 14)); g = g.copy()
    for _ in range(int(7 * k)): y = int(r.integers(0, H - 60)); h = int(r.integers(8, 54)); g[y:y + h] = np.roll(g[y:y + h], int(r.integers(-70, 70) * k), 1)
    return g
def title(t, ev, arg):
    g = scr('n/c2_10', t, .30, (.3, .4, 1.0, 1.06), blur=5); p = eo(P(t, 0, .35)); put(g, panel('n/c2_10', (.50, .0, 1., .70), 840, 800, ROSE_, 14), 1440 + 500 * (1 - p), 520, 1 + .01 * t, 3)
    for s, fn, px, col, y, x, d in (('七海千秋は', 'gothic', 140, WHITE, 230, 520, .15), ('人間じゃ', 'gothic', 190, YEL, 460, 520, .5), ('ない？', 'mincho', 230, R3, 730, 520, .9)): put(g, txt(s, fn, px, col, INK, 26, (0, 0, 0)), x, y, back(P(t, d, .3)), -2)
    cap(g); return g
# ---------- 1 見えない子 ----------
def bio(t, ev, arg):  # 紹介文にしるし
    k = eio(P(t, .1, .7)); a = E(ev, 'load'); u = E(ev, 'u'); g = zoomto('n/c2_10', lerp(.5, .68, k), lerp(.5, .86, k), lerp(1.0, 1.62, k))
    if u >= 0:
        for i, y in enumerate((688,)):
            p = eo(P(u, .5 * i, .9)); x0, x1 = 139, 1846
            if p > 0: cv2.line(g, (x0, y), (int(lerp(x0, x1, p)), y), YEL[::-1], 10, cv2.LINE_AA)
    if a >= 0:
        g = dark(g, .5); put(g, win(1000, 260), 960, 340, back(P(a, 0, .2))); n = int(min(a * 2.2, 5)); put(g, dt('読みこみ中' + '・' * (1 + int(a * 3) % 3), 64), 960, 290); [cv2.rectangle(g, (560 + i * 82, 370), (560 + i * 82 + 66, 420), ((120, 255, 150) if i < n + 2 else (70, 70, 100))[::-1], -1) for i in range(10)]
    cap(g); return g
def fade(t, ev, arg):  # 教室の絵の中で、七海だけが透けていく（自作の加工）
    a = memo('cls', lambda: cv2.resize(raw('n/class'), (W, H), interpolation=cv2.INTER_CUBIC)); g = zoomto('n/class', .27, .62, 1.0 + .5 * eio(P(t, .1, .8))); p = P(E(ev, 'go'), 0, 1.4) if on(ev, 'go') else 0; k = 1.0 + .5 * eio(P(t, .1, .8))
    s = 1.5 * k; h, w = 720, 1280; x = cl(.27 * w * s - W / 2, 0, w * s - W); y = cl(.62 * h * s - H / 2, 0, h * s - H); fx, fy = 362 * s - x, 385 * s - y
    g = cv2.addWeighted(g, .55, gray(g), .45 * .5, 0) if False else g
    if p > 0:
        m = memo(('fm', int(k * 40)), lambda: cv2.resize(cv2.GaussianBlur(cv2.ellipse(np.zeros((H // 4, W // 4), np.uint8), (int(fx / 4), int(fy / 4)), (int(92 * s / 4), int(128 * s / 4)), 0, 0, 360, 255, -1), (0, 0), 12), (W, H)))
        bl = memo(('fb', int(k * 40)), lambda: cv2.resize(cv2.GaussianBlur(cv2.resize(g, (240, 135)), (0, 0), 16), (W, H))); al = cv2.convertScaleAbs(m, alpha=.86 * eio(p)); al3 = cv2.merge([al] * 3); g = cv2.add(cv2.multiply(g, 255 - al3, scale=1 / 255.), cv2.multiply(bl, al3, scale=1 / 255.))
        pts = cv2.ellipse2Poly((int(fx), int(fy)), (int(88 * s), int(122 * s)), 0, 0, 360, 6); [cv2.line(g, tuple(int(v) for v in pts[i]), tuple(int(v) for v in pts[(i + 1) % len(pts)]), (255, 255, 255), 5, cv2.LINE_AA) for i in range(0, len(pts), 2)] if p > .5 else None
        big(g, '見えない？', 1330, 220, back(P(E(ev, 'go'), 1.0, .3)), 130, CYAN)
    cap(g); return g
# ---------- 2 千の字 ----------
def sen(t, ev, arg):
    b = E(ev, 'b'); d = E(ev, 'd')
    if b < 0:
        k = eio(P(t, .1, .7)); g = zoomto('n/c2_10', lerp(.5, .175, k), lerp(.5, .80, k), lerp(1.0, 2.1, k)); g = dark(g, 1); P(t, .8, .1) and ring(g, 960 - 60, 660, 150, t - .8, YEL)
        big(g, '千', 1440, 380, back(P(t, 1.0, .3)), 400, YEL, INK, -4, 'mincho')
    else:
        g = vig(scr('n/c1_15', t, .3, blur=6), .4); 
        for im, x, col, dl in (('n/c2_10', 500, ROSE_, 0), ('n/c1_15', 1420, LIME, .15)): put(g, panel(im, (0, 0, 1, 1), 860, 538, col, 12), x, 340, back(P(b, dl, .3)), -1.2 if x < 900 else 1.2); 
        for im, bx, x, col, dl in (('n/c2_10', (.005, .78, .325, .965), 620, ROSE_, .5), ('n/c1_15', (.005, .78, .39, .965), 1300, LIME, .7)): put(g, panel(im, bx, 560, 200, col, 9), x, 700, back(P(b, dl, .3)))
        d < 0 and put(g, txt('千', 'mincho', 260, YEL, INK, 30, (0, 0, 0)), 960, 330, back(P(b, 1.1, .3)) * (1 + .03 * math.sin(t * 5)))
        if d >= 0: g = dark(g, 1 - .5 * P(d, 0, .2)); put(g, txt('誕生日', 'gothic', 80, WHITE, INK, 16, (0, 0, 0)), 960, 230, back(P(d, 0, .3))); put(g, txt('3月14日', 'gothic', 150, YEL, INK, 26, (0, 0, 0)), 960, 380, back(P(d, .3, .3)))
    cap(g); return g
def sis(t, ev, arg):  # 妹 → × → 娘
    a, x, m = E(ev, 'a'), E(ev, 'x'), E(ev, 'm'); g = vig(scr('n/cast1', t, .34, blur=5), .4)
    q = back(P(t, 0, .3)); put(g, panel('n/c1_15', (.50, .0, 1., .70), 520, 500, LIME, 12), 520, 330, q, -2); put(g, panel('n/c2_10', (.50, .0, 1., .70), 520, 500, ROSE_, 12), 1400, 330, back(P(t, .12, .3)), 2); cv2.line(g, (790, 330), (int(lerp(790, 1130, eo(P(t, .4, .4)))), 330), WHITE[::-1], 14, cv2.LINE_AA)
    put(g, txt('不二咲千尋', 'gothic', 60, WHITE, INK, 12), 520, 630, q); put(g, txt('七海千秋', 'gothic', 60, WHITE, INK, 12), 1400, 630, back(P(t, .12, .3)))
    if a >= 0 and m < 0: put(g, txt('妹', 'mincho', 270, YEL if x < 0 else (170, 170, 180), INK, 30, (0, 0, 0)), 960, 330, back(P(a, 0, .3)))
    if x >= 0 and m < 0: k = P(x, 0, .25); [cv2.line(g, (960 - 150, 330 + s * -150), (int(960 - 150 + 300 * k), int(330 + s * (-150 + 300 * k))), R3[::-1], 26, cv2.LINE_AA) for s in (1, -1)]; k >= 1 and big(g, '？', 960, 640, back(P(x, .8, .3)), 170, YEL)
    if m >= 0: slam(g, txt('娘', 'mincho', 360, YEL, INK, 36, (0, 0, 0)), 960, 330, P(m, .15, .22), -4); put(g, txt('お父さん', 'gothic', 66, LIME, INK, 14), 520, 720, back(P(m, .7, .3)))
    cap(g); return g
# ---------- 3 フード ----------
def hood(t, ev, arg):
    a = E(ev, 'go'); g = vig(scr('n/c2_10', t, .34, (.3, .4, 1.0, 1.06), blur=6), .4); q = back(P(t, 0, .3)); put(g, panel('n/c2_02', (.0, .02, .42, .82), 560, 660, (70, 200, 150), 12), 540, 420, q, -2); put(g, txt('悪魔のパーカー', 'gothic', 62, R3, INK, 13), 540, 130, back(P(t, .3, .3)), -2); put(g, txt('※絵は、今の姿です', 'round', 26, WHITE, INK, 6), 640, 770, 1, -2); put(g, txt('ボツ', 'gothic', 120, WHITE, RED, 20, (0, 0, 0)), 330, 640, back(P(t, 1.0, .3)), -8)
    if a >= 0:
        put(g, panel('n/c2_10', (.13, .06, .42, .62), 560, 660, ROSE_, 12), 1380, 420, back(P(a, .6, .3)), 2); k = eio(P(a, 0, .7)); hd = shape('hd', 330, 260, lambda c: (c.move_to(40, 240), c.curve_to(20, 120, 40, 70, 60, 10), c.line_to(120, 62), c.curve_to(150, 50, 180, 50, 210, 62), c.line_to(270, 10), c.curve_to(290, 70, 310, 120, 290, 240), c.close_path(), fill(c, (40, 60, 70), 1, INK, 12), [(rrect(c, x, 96, 16, 40, 6), fill(c, (240, 220, 226))) for x in (120, 146, 172, 198)]))
        put(g, hd, lerp(600, 1330, k), lerp(330, 210, k) - 220 * math.sin(math.pi * k), 1.0, 360 * k, 1 - P(a, .7, .3)); big(g, 'フード', 1380, 700, back(P(a, .9, .3)), 110, YEL)
    cap(g); return g
def dotto(t, ev, arg):  # 小さいドット絵でも目立つ（公式の絵を荒くした自作の加工）
    a = memo('dta', lambda: cv2.resize(raw('n/c2_10')[60:760, 230:830], (900, 1050), interpolation=cv2.INTER_AREA)); n = [1, 12, 22, 34][min(3, int(max(0, t - .6) / .35))]; b = memo(('dtb', n), lambda: a if n == 1 else cv2.resize(cv2.resize(a, (900 // n, 1050 // n), interpolation=cv2.INTER_AREA), (900, 1050), interpolation=cv2.INTER_NEAREST)); g = scr('n/dot', t, .7, (.5, .30, 1.35, 1.4)); m = np.dstack([b, np.full(b.shape[:2], 255, np.uint8)]).copy(); cv2.rectangle(m, (4, 4), (895, 1045), (255, 255, 255, 255), 12); put(g, m, 960, 430, .68); big(g, '小さくても目立つ', 960, 780, back(P(t, 1.6, .3)), 84, YEL)
    cap(g); return g
# ---------- 4 選ぶ（古いゲームの選択画面） ----------
def menu(t, ev, arg):
    p = E(ev, 'pick'); g = zoomto('n/class', .30, .40, 1.9, .6) if arg != 'q' else vig(scr('n/party', t, .4, blur=3), .4); g = scan(g, .1); q = back(P(t, 0, .25)); put(g, win(1240, 180, 'a'), 960, 150, q); s = '七海千秋は どうする？' if arg != 'q' else 'あなたなら どうする？'; n = int(P(t, .15, .7) * len(s)); n and put(g, dt(s[:n], 72), 440, 150, 1, ax=0)
    put(g, win(1000, 380, 'b'), 960, 470, back(P(t, .8, .25)))
    if t > 1.0:
        sel = 0 if p < 0 and (arg != 'q' or int(t * 1.2) % 2 == 0) else 1; [put(g, dt(x, 76, YEL if sel == i and (p < 0 or int(p * 10) % 2 or p > .7) else WHITE), 640, 392 + i * 130, 1, ax=0) for i, x in enumerate(('だまっている', '名乗り出る'))]; y = 392 + 130 * (sel if p < 0 else eo(P(p, .0, .12))); put(g, shape('cur', 60, 70, lambda c: (poly(c, [(8, 8), (52, 35), (8, 62)]), fill(c, WHITE))), 570 + 8 * math.sin(t * 8), y)
    if p > .9: put(g, win(1240, 170, 'c'), 960, 748, back(P(p, .9, .2))); s = 'みんなを 助ける ために。'; n = int(P(p, 1.1, 1.0) * len(s)); n and put(g, dt(s[:n], 66, (255, 200, 212)), 440, 748, 1, ax=0)
    cap(g); return g
# ---------- 5 正体 ----------
def bits(t, ev, arg):  # 顔が点になり、点が文字になって流れる
    b = E(ev, 'b'); a = memo('bta', lambda: zoomto('n/c2_10', .76, .30, 1.45)); n = 1 if t < .3 else int(lerp(8, 56, eio(P(t, .3, 1.5)))); n = max(1, n // 8 * 8); g = memo(('btm', n), lambda: mosaic(a, n)) if n > 1 else a.copy()
    k = eio(P(t, 1.5, 1.0))
    if k > 0:
        cw = 40; cols, rows = W // cw, H // cw + 1; sm = memo('bts', lambda: cv2.resize(a, (cols, rows), interpolation=cv2.INTER_AREA)); r = memo('btr', lambda: np.random.default_rng(3).integers(0, 2, (cols, 64))); gg = np.zeros((H, W, 3), np.uint8); of = int(t * 9)
        for y in range(rows):
            for x in range(cols):
                c = sm[y, x]; v = int(c.max())
                if v > 46: gl = txt(str(r[x, (y - of) % 64]), 'dot', 40, tuple(min(255, int(q_ * 1.5) // 24 * 24 + 15) for q_ in c[::-1])); blend(gg, gl, x * cw - 6, y * cw - 14)
        g = cv2.addWeighted(g, 1 - k, gg, k, 0)
    if b >= 0: g = dark(g, .8); slam(g, txt('プログラム', 'gothic', 230, CYAN, INK, 36, (0, 0, 0)), 960, 420, P(b, 0, .22), -3)
    cap(g); return g
def maker(t, ev, arg):  # 不二咲の紹介文：自作のプログラムには ある秘密が
    u = E(ev, 'u'); g = scr('n/c1_15', t, 1 if u < 0 else .55, (.6, .4, 1.0, 1.12))
    if u >= 0: put(g, panel('n/c1_15', (.408, .900, .872, .957), 1500, 116, YEL, 10), 960, 470, back(P(u, 0, .3))); big(g, 'ここに書いてあった', 960, 270, back(P(u, .7, .3)), 104, YEL)
    cap(g); return g
def usagi(t, ev, arg):
    g = vig(scr('n/c2_18', t, .35, blur=6), .4); a = E(ev, 'a'); put(g, panel('n/c2_18', (.55, .0, .97, .62), 560, 520, (255, 150, 200), 12), 520, 340, back(P(t, 0, .3)), -2); put(g, panel('n/c1_15', (.50, .0, 1., .70), 560, 520, LIME, 12), 1400, 340, back(P(t, .15, .3)), 2)
    if a >= 0: put(g, panel('n/c1_15', (.405, .705, .70, .765), 1100, 140, YEL, 10), 960, 680, back(P(a, 0, .3)))
    cap(g); return g
def two7(t, ev, arg):  # 人間の七海 と プログラムの七海
    g = vig(scr('n/class', t, .35, (.25, .6, 1.0, 1.05), blur=5), .4); a = E(ev, 'a'); put(g, panel('n/class', (.20, .40, .365, .74), 520, 560, ROSE_, 12), 540, 340, back(P(t, .05, .3)), -2); put(g, txt('人間', 'gothic', 110, WHITE, (180, 60, 90), 20, (0, 0, 0)), 540, 660, back(P(t, .3, .3)), -3)
    if a >= 0:
        b = memo('t7', lambda: np.dstack([cv2.addWeighted(cv2.resize(cv2.resize(raw('n/c2_10')[0:840, 960:1880], (46, 50), interpolation=cv2.INTER_AREA), (520, 560), interpolation=cv2.INTER_NEAREST), .8, np.full((560, 520, 3), (200, 160, 40), np.uint8), .2, 0), np.full((560, 520), 255, np.uint8)]).copy()); cv2.rectangle(b, (5, 5), (514, 554), (255, 240, 110, 255), 12); put(g, b, 1380, 340, back(P(a, .5, .3)), 2); put(g, txt('プログラム', 'gothic', 88, WHITE, (10, 100, 130), 18, (0, 0, 0)), 1380, 660, back(P(a, .7, .3)), 3)
        r = memo('t7r', lambda: np.random.default_rng(5).uniform(0, 1, (26, 3)))
        for x, y, v in r: k = (a * (.5 + .5 * v) + x) % 1; cv2.rectangle(g, (int(lerp(800, 1130, k)), int(180 + 330 * y)), (int(lerp(800, 1130, k)) + 16, int(196 + 330 * y)), (230, 210, 255), -1)
        put(g, txt('みんなの^思い出', 'gothic', 64, YEL, INK, 14, (0, 0, 0)), 966, 640, back(P(a, .3, .3)))
    cap(g, '画像は『スーパーダンガンロンパ2』公式のもの（アニメの画面ではありません）　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'); return g
def matome(t, ev, arg):
    g = scr('n/c2_10', t, .8, (.78, .30, 1.15, 1.25)); g = cv2.addWeighted(g, 1, SIDE_(), 0, 0) if False else g; blend(g, SIDE(True), 0, 0, 1); put(g, txt('選んだのは', 'gothic', 120, WHITE, INK, 20, (0, 0, 0)), 520, 260, back(P(t, .1, .3)), -2); a = E(ev, 'a')
    if a >= 0: slam(g, txt('自分', 'mincho', 330, YEL, INK, 36, (0, 0, 0)), 520, 520, P(a, 0, .22), -3)
    cap(g); return g
def meta(t, ev, arg):  # ずんだもんも「読みこみ中」
    g = scan(vig(scr('n/fest', t, .5, blur=3), .4)); put(g, win(900, 230, 'm'), 960, 330, back(P(t, .2, .2))); put(g, dt('読みこみ中' + '・' * (1 + int(t * 3) % 3), 64), 960, 290); [cv2.rectangle(g, (600 + i * 74, 360), (600 + i * 74 + 58, 400), ((120, 255, 150) if i < 3 else (70, 70, 100))[::-1], -1) for i in range(10)]; cap(g); return g
def nxt(t, ev, arg):
    g = vig(scr('n/fest', t, .5, (.5, .4, 1.0, 1.08)), .5); big(g, '明日は', 960, 220, back(P(t, .1, .3)), 110); big(g, '王馬小吉', 960, 430, back(P(t, .5, .3)), 230, (220, 170, 255), (40, 16, 70)); big(g, 'うそつきの正体', 960, 660, back(P(t, .9, .3)), 90, WHITE); cap(g); return g
def end(t, ev, arg):
    g = scr('n/beach', t, .7, (.5, .5, 1.0, 1.06)); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (170, 60, 100), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 600, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で、次の「正体」も届きます', 'gothic', 38, INK), W / 2, 290, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^画像：©Spike Chunsoft Co., Ltd.^（公式ストア・公式サイトより。一部、加工しています）^VOICEVOX：ずんだもん／四国めたん^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 520, 1, 0, P(t, .6, .3)); return g
# ---------- しゃべらない見出し ----------
def card(t, ev, arg):
    if arg == '1':  # ゆっくり透ける
        a = zoomto('n/c2_10', .72, .32, 1.15 + .01 * t); b = memo('c1b', lambda: dark(cv2.GaussianBlur(gray(zoomto('n/beach', .5, .5, 1.1)), (0, 0), 8), .7)); k = .5 - .5 * math.cos(min(t, 2.6) / 2.6 * math.pi * 1.5); g = cv2.addWeighted(a, 1 - .75 * k, b, .75 * k, 0); blend(g, SIDE(True), 0, 0, 1); words(g, t, (('景色に', 'gothic', 150, WHITE, 250), ('とけこむ', 'gothic', 170, CYAN, 470), ('女の子', 'mincho', 210, WHITE, 730)), 500, -2, 'fade', .3, .5)
    elif arg == '2':  # 名前の札が回って1字だけ残る
        g = vig(scr('n/c1_15', t, .25, blur=8), .5); k = eio(P(t, .9, .7))
        for i, ch in enumerate('七海千秋'): hot = ch == '千'; x = lerp(960 + (i - 1.5) * 330, 960 if hot else 960 + (i - 1.5) * 700, k); put(g, txt(ch, 'mincho', 300, YEL if hot and k > .5 else WHITE, INK, 30, (0, 0, 0)), x, lerp(420, 400, k), back(P(t, .1 * i, .3)) * (1 + (.6 * k if hot else 0)), 0, 1 if hot else 1 - k)
        words(g, t, (('この字は だれの字？', 'gothic', 110, WHITE, 830),), 960, -2, 'pop', 1.7)
    elif arg == '3':  # 影の中から耳つきフード
        k = eio(P(t, .2, .9)); g = zoomto('n/c2_10', .245, .20, lerp(3.6, 1.9, k)); g = cv2.addWeighted(g, lerp(.12, 1, eio(P(t, .9, .5))), solidc((30, 0, 20)), lerp(.88, 0, eio(P(t, .9, .5))), 0); blend(g, SIDE(False), 0, 0, 1); words(g, t, (('悪魔の', 'gothic', 160, R3, 270), ('フードは', 'gothic', 170, WHITE, 490), ('どこへ？', 'mincho', 210, YEL, 750)), 1430, -2, 'slam', .4, .45)
    elif arg == '4':  # ドットの幕が閉じて開く
        g = zoomto('n/party', .655, .58, 1.0 + .9 * eio(P(t, .2, 1.4))); n = memo('c4n', lambda: np.random.default_rng(2).permutation(16 * 9).reshape(9, 16)); k = int(144 * (1 - P(t, .0, .8))); m = cv2.resize((n < k).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST); g[m > 0] = (40, 14, 12); blend(g, SIDE(True), 0, 0, 1); words(g, t, (('16人の中の', 'gothic', 130, WHITE, 280), ('裏切り者', 'mincho', 260, R3, 570)), 540, -2, 'slam', .9, .55)
    elif arg == '5':  # 画面が乱れてから正体
        g = zoomto('n/c2_10', .76, .30, 1.3 + .02 * t); n = 1 if t < .6 else [16, 40, 24][int(t * 8) % 3] if t < 1.4 else 30; g = mosaic(g, n); g = glitch(g, t, 2.) if .5 < t < 1.4 else g; blend(g, SIDE(True), 0, 0, 1); words(g, t, (('七海千秋の', 'gothic', 140, WHITE, 300), ('正体', 'mincho', 320, CYAN, 600)), 500, -2, 'pop', 1.0, .5)
    elif arg == '6':  # 1枚の絵が2枚に分かれる
        g = vig(scr('n/class', t, .3, blur=7), .5); k = eio(P(t, .5, .7)); put(g, panel('n/c2_10', (.50, .0, 1., .70), 620, 600, CYAN, 12), 960 + 370 * k, 360, back(P(t, 0, .3)), 3 * k); put(g, panel('n/class', (.195, .40, .365, .74), 620, 600, ROSE_, 12), 960 - 370 * k, 360, 1, -3 * k, P(t, .45, .1)); words(g, t, (('もう1人の', 'gothic', 130, WHITE, 730), ('七海千秋', 'gothic', 200, YEL, 920)), 960, -2, 'fade', 1.1, .5)
    cap(g); return g
B = {k: globals()[k] for k in 'roll title bio fade sen sis hood dotto menu bits maker usagi two7 matome meta nxt end card say'.split()}
