# ダンガンロンパ「狛枝凪斗の正体」回の画面。公式の画像を下に敷く。しるしは「ならべかえ」と「メビウスの輪」。関数(t, ev, arg) -> BGR画面
import boards_zero as z
from hqlib import *
from boards_os import E, on
import boards_os as o, boards_22 as b22
ZSPR = o.ZSPR; SHORT = 0
class C: RM = None; FR = 0
DIR = {'1': 'img/413410/', '2': 'img/413420/', 'k': 'img/dr2k/'}
CAPT = '『ダンガンロンパ』シリーズ公式の画像より　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
def raw(n): return memo(('r23', n), lambda: cv2.imread(DIR[n[0]] + n[2:] + '.jpg'))
def cap(g, s=None): put(g, txt(s or CAPT, 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0)
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring, words, SIDE, say
MOSS, WINE, PALE, R3 = (70, 200, 150), (190, 24, 62), (226, 244, 236), (255, 96, 100)
gray = lambda g: cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
def big(g, s, x, y, q, px=120, col=WHITE, st=INK, rot=-2, font='gothic'): put(g, txt(s, font, px, col, st, max(14, px // 6), (0, 0, 0)), x, y, q, rot)
def zoomto(n, fx, fy, k, br=1.):  # 絵の (fx, fy) を画面の中心へ、倍率 k
    a = raw(n); h, w = a.shape[:2]; s = max(W / w, H / h) * k; x = cl(fx * w * s - W / 2, 0, w * s - W); y = cl(fy * h * s - H / 2, 0, h * s - H); g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return dark(g, br) if br < 1 else g
# ---------- 0 目ざめ（自作のパロディ） ----------
def sky():
    def mk():
        s, c = surf(W, H); p = cairo.LinearGradient(0, 0, 0, H); [p.add_color_stop_rgb(a, r / 255, g / 255, b / 255) for a, (r, g, b) in ((0, (70, 170, 226)), (.55, (150, 216, 244)), (1, (222, 242, 248)))]; c.set_source(p); c.paint()
        r = np.random.default_rng(4)
        for x, y, k in ((260, 860, 1.3), (900, 980, 1.7), (1500, 900, 1.4), (1720, 300, .8), (980, 210, .6)):
            for i in range(16): c.arc(x + r.uniform(-190, 190) * k, y + r.uniform(-36, 40) * k, r.uniform(36, 84) * k, 0, 7); fill(c, WHITE, .34)
        a = arr(s)[:, :, :3].copy(); return cv2.GaussianBlur(a, (0, 0), 9)
    return memo('sky', mk)
def sunlight(g, x, y, t, k=1.):
    def mk():
        s, c = surf(960, 960); c.translate(480, 480)
        for i in range(12): a = i * math.pi / 6; L = 470 if i % 3 == 0 else 300; poly(c, [(L * math.cos(a), L * math.sin(a)), (60 * math.cos(a + .22), 60 * math.sin(a + .22)), (60 * math.cos(a - .22), 60 * math.sin(a - .22))]); fill(c, WHITE, .42)
        p = cairo.RadialGradient(0, 0, 20, 0, 0, 470); [p.add_color_stop_rgba(q, 1, 1, .97, v) for q, v in ((0, 1), (.18, .98), (.34, .5), (.6, .16), (1, 0))]; c.set_source(p); c.arc(0, 0, 470, 0, 7); c.fill(); return arr(s)
    a = memo('sunl', mk); put(g, a, x, y, k * (1.25 + .03 * math.sin(t * 2)), t * 2)
def lids(g, k):  # まぶた：k=0 とじる 1 ひらく
    if k >= .995: return g
    m = np.zeros((H // 4, W // 4), np.uint8); ry = int(4 + 330 * k); cv2.ellipse(m, (W // 8, H // 8), (360, ry), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 5 + 6 * k); return cv2.multiply(g, cv2.cvtColor(cv2.resize(m, (W, H)), cv2.COLOR_GRAY2BGR), scale=1 / 255.)
def wake(t, ev, arg):
    g = sky().copy(); r = E(ev, 'near'); q = eo(P(r, 0, .5)) if r >= 0 else 0; sunlight(g, 600 - 40 * q, 330, t); f = C.FR; m = C.RM.mouth[f] if C.RM and f < len(C.RM.mouth) else 'c'
    it = C.RM.its[C.RM.idx[min(f, C.RM.NF - 1)]] if C.RM else None; m = m if it and it['who'] == 'Z' else 'c'; e = 'sad' if q < .5 else 'happy'
    sp = C.RM.chara('Z', 'normal' if q < .5 else 'happy', m, int(C.RM.blinkZ[min(f, C.RM.NF - 1)])); sp = memo(('bk', e, m, int(C.RM.blinkZ[min(f, C.RM.NF - 1)])), lambda: np.dstack([cv2.convertScaleAbs(sp[:, :, :3], alpha=.86, beta=4), sp[:, :, 3]]))
    put(g, sp, 700 - 90 * q + 6 * math.sin(t * 1.3), 545 + 8 * math.sin(t * 1.7), 1.62 + .22 * q, -90 + 3 * math.sin(t * .9), 1, 1, 1 + .006 * math.sin(t * 2.3), ay=0.)
    fl = memo('flare', lambda: cv2.GaussianBlur(shape('fl0', 700, 700, lambda c: (c.arc(350, 350, 210, 0, 7), fill(c, (255, 255, 236), .34))), (0, 0), 50)); put(g, fl, 600, 330, 1.1)
    if t < 1.9: k = .34 * math.sin(math.pi * P(t, .2, .55)) if t < .75 else .5 * eio(P(t, .85, .3)) + .5 * eio(P(t, 1.25, .5)); b = int(26 * (1 - k)) ; g = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (480, 270)), (0, 0), max(.4, b / 4)), (W, H)) if b > 2 else g; g = lids(g, k)
    return g
def at_(n, fx, fy, k, X, Y): a = raw(n); h, w = a.shape[:2]; return cv2.warpAffine(a, np.float32([[k, 0, X - fx * w * k], [0, k, Y - fy * h * k]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def face(t, ev, arg):  # 裁判の顔：ドンと寄る
    k = 1.02 + .5 * (1 - eo(P(t, 0, .16))) + .02 * t; sh = 10 * (1 - P(t, .1, .25)); g = zoomto('k/trial', .55 + sh / 1900 * math.sin(t * 90), .5, k + .02)
    if arg != 'plain': g = vig(cv2.addWeighted(g, .82, solidc((150, 0, 30)), .18, 0), .7)
    cap(g); return g
# ---------- ならべかえ（自作の演出） ----------
def tunnel(t, sp=1., c1=(30, 210, 190), c2=(230, 50, 130)):
    g = np.full((H // 2, W // 2, 3), (26, 8, 14), np.uint8); cx, cy = 480 + 40 * math.sin(t * .8), 262 + 22 * math.cos(t * .7)
    for i in range(15, -1, -1):
        d = (i + 1 - (t * 2.1 * sp) % 1) * .42; r = 250 / d; a0 = t * .35 + (i + int(t * 2.1 * sp)) * .16
        if r > 1500: continue
        ps = np.int32([(cx + r * math.cos(a0 + j * math.pi / 3), cy + r * math.sin(a0 + j * math.pi / 3)) for j in range(6)]); q = cl(1.25 - d / 6.6); col = c1 if (i + int(t * 2.1 * sp)) % 2 else c2; cv2.polylines(g, [ps], True, [int(v * q) for v in col[::-1]], max(1, int(7 / d)), cv2.LINE_AA)
    n = memo('tnl', lambda: np.random.default_rng(8).uniform(0, 1, (46, 3)))
    for a, p, s in n: d = 1 - (p + t * (.35 + .3 * s) * sp) % 1; r = 46 / max(d, .05); x, y = cx + r * math.cos(a * 6.283), cy + r * math.sin(a * 6.283); x2, y2 = cx + r * 1.14 * math.cos(a * 6.283), cy + r * 1.14 * math.sin(a * 6.283); cv2.line(g, (int(x), int(y)), (int(x2), int(y2)), [int(255 * (1 - d) * .8)] * 3, 1, cv2.LINE_AA)
    gl = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (240, 135)), (0, 0), 4), (W // 2, H // 2)); g = cv2.add(g, gl); return cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
def tile(s, col=(14, 26, 34), ol=(120, 255, 226), fc=WHITE):
    def mk():
        a = shape(('tl', col, ol), 200, 210, lambda c: (poly(c, [(26, 8), (192, 8), (192, 168), (160, 200), (8, 200), (8, 34)]), fill(c, col, .96, ol, 9))).copy(); l = txt(s, 'gothic', 128, fc, None, 0); im = np.zeros((210, 200, 4), np.uint8); im[:] = a; y0, x0 = (210 - l.shape[0]) // 2 + 2, (200 - l.shape[1]) // 2
        r = im[max(y0, 0):y0 + l.shape[0], max(x0, 0):x0 + l.shape[1]]; l = l[max(-y0, 0):, max(-x0, 0):][:r.shape[0], :r.shape[1]]; al = l[:, :, 3:] / 255.; r[:, :, :3] = (l[:, :, :3] * al + r[:, :, :3] * (1 - al)).astype(np.uint8); return im
    return memo(('tile', s, col, ol, fc), mk)
def anagram(g, t, src, dst, go, sx, y0, y1, gap, sc_=1., X=W / 2, ry=250, cyo=0):
    """src を並べて見せ、go 秒から漂わせ、.36秒ごとに1文字ずつ撃って dst の順にはめる"""
    n = len(src); left = list(range(n)); order = []
    for ch in dst: j = next(i for i in left if src[i] == ch); left.remove(j); order.append(j)
    fl = P(t, go, .5); hitx = None
    for k in range(n): put(g, shape('slot', 200, 210, lambda c: (poly(c, [(26, 8), (192, 8), (192, 168), (160, 200), (8, 200), (8, 34)]), fill(c, (0, 0, 0), .45, (120, 140, 150), 5))), X + (k - (n - 1) / 2) * gap, y1, sc_, 0, fl)
    for i, ch in enumerate(src):
        k = order.index(i); ts = go + .75 + .34 * k; hx, hy = X + (i - (n - 1) / 2) * gap, y0; a = i * 2.4 + 1; r = memo('anr', lambda: np.random.default_rng(12).uniform(-1, 1, (9, 3)))
        fx = X + (i - (n - 1) / 2) * gap * 1.06 + 46 * math.sin(t * 1.5 + a); fy = y0 + cyo + ry * .42 * r[i, 1] + 34 * math.sin(t * 1.9 + a * 2); rot = 22 * math.sin(t * 1.4 + a) * eio(fl)
        x, y = lerp(hx, fx, eio(fl)), lerp(hy, fy, eio(fl)); q = eo(P(t, ts, .2)); X1 = X + (k - (n - 1) / 2) * gap; s = sc_ * back(P(t, .05 * i, .3)) * (1 + .38 * math.sin(math.pi * P(t, ts, .2)))
        ent = P(t, ts - .02, .02); put(g, tile(ch, *(((60, 10, 26), (255, 220, 90), YEL) if ent else ((14, 26, 34), (120, 255, 226), WHITE))), lerp(x, X1, q), lerp(y, y1, q), s, rot * (1 - q))
        if 0 <= t - ts + .16 < .36: hitx = (lerp(x, X1, q), lerp(y, y1, q), t - ts + .16)
    if hitx:
        x, y, d = hitx; r = int(lerp(190, 118, eo(d / .16)) * sc_); a0 = t * 200
        for j in range(4): cv2.ellipse(g, (int(x), int(y)), (r, r), 0, a0 + 90 * j + 12, a0 + 90 * j + 74, (90, 220, 255), 9, cv2.LINE_AA)
        if d > .16: q = (d - .16) / .2; [cv2.line(g, (int(x + 100 * math.cos(b)), int(y + 100 * math.sin(b))), (int(x + (110 + 130 * q) * math.cos(b)), int(y + (110 + 130 * q) * math.sin(b))), (255, 255, 255), max(1, int(9 * (1 - q))), cv2.LINE_AA) for b in np.arange(0, 6.28, .7)]
def ana(t, ev, arg):
    go = E(ev, 'go'); e = E(ev, 'end'); T0 = t - go if go >= 0 else 99; g = tunnel(t, 1.8 if go >= 0 and e < 0 else 1.)
    if e >= 0:
        bgk = eo(P(e, 0, .25)); a = scr('k/na', e, .55, (.78, .35, 1.0, 1.05), blur=0); g = cv2.addWeighted(a, bgk, g, 1 - bgk, 0)
    y0 = 330; anagram(g, t, 'コマエダナギト', 'ナエギマコトダ', T0 if go >= 0 else 99, 0, y0, 800 if e < 0 else lerp(800, 470, eio(P(e, .05, .3))), 214, cyo=70)
    if e < 0: put(g, txt('狛枝 凪斗', 'mincho', 92, WHITE, INK, 16, (0, 0, 0)), W / 2, 130, back(P(t, .1, .3)), 0, 1 - P(t, T0, .3))
    if go >= 0 and e < 0: put(g, txt('文字をならべかえろ', 'gothic', 74, YEL, INK, 14, (0, 0, 0)), W / 2, 92, back(P(go, .1, .3)), -1)
    if e >= 0: big(g, '苗木誠 だ', W / 2, 210, back(P(e, .25, .3)), 170, YEL); put(g, txt('苗木誠 ＝『1』の主人公', 'gothic', 62, WHITE, INK, 12, (0, 0, 0)), W / 2, 660, back(P(e, 1.1, .3)))
    if e >= 0 and e < .1: g = cv2.addWeighted(g, .55, solidc(WHITE), .45, 0)
    cap(g); return g
def zana(t, ev, arg):
    go = E(ev, 'go'); g = tunnel(t, 1., (120, 220, 80), (240, 200, 60)); anagram(g, t, 'ズンダモン', 'モンダズン', t - go if go >= 0 else 99, 0, 250, 600, 210, .95); return g
def title(t, ev, arg):
    g = scr('k/ko', t, .34, (.7, .3, 1.0, 1.06), blur=5); p = eo(P(t, 0, .35)); put(g, panel('k/ko', (.47, .0, 1., .62), 860, 780, MOSS, 14), 1440 + 500 * (1 - p), 520, 1 + .012 * t, 3)
    for s, fn, px, col, y, x, d in (('狛枝凪斗は', 'gothic', 130, WHITE, 240, 520, .15), ('苗木誠', 'gothic', 236, YEL, 480, 540, .5), ('なのか？', 'mincho', 170, R3, 750, 520, .9)): put(g, txt(s, fn, px, col, INK, 24, (0, 0, 0)), x, y, back(P(t, d, .3)), -2)
    cap(g); return g
# ---------- 1 そっくり ----------
KO, NA = (0, 0, 1, .925), (0, 0, 1, .925)
def pair(t, ev, arg):
    g = vig(scr('k/ko', t, .3, blur=8), .4); a, b, l1, l2, cv, ali = [E(ev, k) for k in ('na', 'ko', 'l1', 'l2', 'cv', 'ali')]; al = arg == 'all'
    for on_, im, x, col, l, rx, d in ((a if not al else t, 'k/na', 496, (110, 210, 40), l1, .27, -1), (b if not al else t - .15, 'k/ko', 1424, MOSS, l2, .435, 1)):
        if on_ < 0: put(g, txt('？', 'gothic', 320, WHITE, INK, 24), x, 330, 1 + .04 * math.sin(t * 5), 0, .7); continue
        q = back(P(on_, 0, .32)); dm = ali >= 0 and False; put(g, panel(im, KO, 860, 537, col, 12), x, 340, q, -1.2 * d)
        if l >= 0 or al: ring(g, x - 430 + rx * 860, 340 - 268 + .16 * 580 + (14 if d > 0 else -6), 96, l if not al else t - .5, YEL)
    if a >= 0 and b < 0 and not al: big(g, '苗木誠', 496, 650, back(P(a, .3, .3)), 84); put(g, txt('『1』の主人公', 'gothic', 46, YEL, INK, 10), 496, 730, back(P(a, .45, .3)))
    if cv >= 0:
        for im, x, d in (('k/na', 610, 0), ('k/ko', 1310, .12)): put(g, panel(im, (.015, .835, .285, .905), 640, 112, YEL, 10), x, 690, back(P(cv, d, .3)))
        put(g, txt('＝', 'gothic', 100, YEL, INK, 16), 960, 686, back(P(cv, .4, .3)))
    if ali >= 0: slam(g, o.stamp('別人', WINE, 240), W / 2, 420, P(ali, 0, .22), -10)
    if al and ali < 0: [put(g, txt(s, 'gothic', 66, WHITE, WINE, 14, (0, 0, 0)), 960, 200 + i * 130, back(P(t, .6 + .35 * i, .3)), -3) for i, s in enumerate(('才能', '声', '名前'))]
    cap(g); return g
def fans(t, ev, arg):
    g = vig(scr('k/party', t, .34, blur=6), .4); put(g, panel('k/na', (.55, .0, .98, .62), 400, 440, (110, 210, 40), 12), 560, 330, back(P(t, 0, .3)), -3); put(g, panel('k/ko', (.47, .0, .98, .62), 400, 440, MOSS, 12), 1360, 330, back(P(t, .1, .3)), 3)
    put(g, shape('arw', 260, 150, lambda c: (poly(c, [(10, 48), (150, 48), (150, 10), (250, 75), (150, 140), (150, 102), (10, 102)]), fill(c, YEL, 1, INK, 9))), 960, 320, back(P(t, .5, .3)) * (1 + .05 * math.sin(t * 6)))
    for i, (s, x, y, r) in enumerate((('服を変えただけ', 640, 640, -3), ('中身は苗木くん', 1290, 650, 3))): put(g, txt(s, 'gothic', 74, INK, WHITE, 18), x, y, back(P(t, .9 + .5 * i, .3)), r)
    if on(ev, 'lol'): l = E(ev, 'lol'); put(g, bubble(560, 330, WHITE, INK, 60, .5), 960, 330, back(P(l, 0, .3))); put(g, txt('（笑）', 'pop', 130, WINE), 960, 305, back(P(l, .1, .3)) * (1 + .03 * math.sin(l * 20)), -4)
    cap(g); return g
# ---------- 2 最初の夜 ----------
def black(t, ev, arg):  # 停電
    f, n = E(ev, 'off'), E(ev, 'on'); g = scr('k/party', t, 1, (.45, .5, 1.0, 1.1))
    if n >= 0: g = cv2.addWeighted(gray(g), .62, solidc((60, 6, 20)), .38, 0); slam(g, o.stamp('事件発生', RED, 190), W / 2, 380, P(n, .1, .22), -8)
    elif f >= 0: g = dark(g, .07 + .5 * max(0, 1 - f * 14)); big(g, '停電', W / 2, 380, back(P(f, .2, .3)), 220, (200, 214, 255), (10, 12, 30))
    cap(g); return g
def iron(col=(236, 240, 246)): return shape(('iron', col), 330, 240, lambda c: (c.move_to(20, 200), c.curve_to(30, 120, 120, 84, 300, 84), c.line_to(306, 200), c.close_path(), fill(c, col, 1, INK, 11), c.rectangle(16, 196, 294, 26), fill(c, (120, 130, 150), 1, INK, 9), c.move_to(120, 90), c.curve_to(120, 20, 270, 20, 270, 84), rgb(c, INK), c.set_line_width(40), c.stroke_preserve(), rgb(c, WINE), c.set_line_width(20), c.stroke()))
def irons(t, ev, arg):
    m, f, h = E(ev, 'many'), E(ev, 'off'), E(ev, 'him')
    if h >= 0:
        k = eio(P(h, 0, .5)); g = zoomto('k/store', .352, .60, lerp(1.6, 2.75, k)); gb = memo('strb', lambda: 1); m_ = memo(('sph', int(k * 20)), lambda: cv2.merge([cv2.GaussianBlur(cv2.ellipse(np.full((H // 4, W // 4), 20, np.uint8), (240, 118), (int(80 + 50 * k), int(110 + 40 * k)), 0, 0, 360, 255, -1), (0, 0), 14)] * 3)); g = cv2.multiply(cv2.convertScaleAbs(g, alpha=1.25), cv2.resize(m_, (W, H)), scale=1 / 255.)
        big(g, '狛枝凪斗', 1390, 300, back(P(h, .35, .3)), 130, WHITE, WINE); cap(g); return g
    k = eio(P(t, .1, .8)); g = zoomto('k/store', lerp(.5, .33, k), lerp(.5, .62, k), lerp(1.0, 1.55, k))
    if m < 0: ring(g, 836, 742 - 60, 112, t - .7, YEL); big(g, 'アイロン', 1200, 300, back(P(t, .9, .3)), 150, YEL)
    else:
        g = dark(cv2.GaussianBlur(cv2.resize(g, (480, 270)), (0, 0), 2), .5); g = cv2.resize(g, (W, H)); lv = 0
        for i in range(3):
            q = P(m, .25 * i, .3); lv += eo(q); put(g, iron(), 560 + 400 * i, 560 + 6 * math.sin(t * 30 + i) * q, back(q) * .92, -4 + 4 * i); q >= 1 and put(g, txt('ジュー', 'pop', 50, R3, INK, 9), 600 + 400 * i, 430 - 18 * math.sin(t * 5 + i), 1, -8)
        w = 1000 * cl(lv / 3 * (1 + .02 * math.sin(t * 40))); cv2.rectangle(g, (454, 160), (1466, 262), INK[::-1], -1); cv2.rectangle(g, (460, 166), (int(460 + w), 256), (RED if lv > 2.3 else YEL)[::-1], -1); put(g, txt('使っている電気', 'gothic', 50, WHITE, INK, 10), W / 2, 112); lv > 2.6 and put(g, txt('使いすぎ', 'gothic', 72, WHITE, RED, 14), W / 2, 210, 1 + .05 * math.sin(t * 16), -2)
        if f >= 0: g = dark(g, max(.05, 1 - f * 9)); f > .12 and big(g, 'バチン', W / 2, 400, back(P(f, .12, .2)), 220, YEL, (20, 16, 40), -6)
    cap(g); return g
def hope(t, ev, arg):  # 谷が深いほど、山が高い
    g = vig(scr('k/ko', t, .44, (.7, .3, 1.0, 1.05), blur=4), .5); a, b = E(ev, 'a'), E(ev, 'b'); xs = np.linspace(330, 1590, 300)
    f = lambda x: 440 + 74 * math.exp(-((x - 480) / 66) ** 2) - 84 * math.exp(-((x - 660) / 70) ** 2) + (230 * math.exp(-((x - 930) / 108) ** 2)) - (262 * math.exp(-((x - 1270) / 130) ** 2)); Y = [f(x) for x in xs]
    pr = lerp(0, .28, eio(P(t, .2, .9))); pr = lerp(pr, .62, eio(P(a, 0, .9))) if a >= 0 else pr; pr = lerp(pr, 1., eio(P(b, 0, .9))) if b >= 0 else pr; n = max(2, int(pr * 299)); pts = np.int32(np.stack([xs[:n], Y[:n]], 1)); cv2.line(g, (330, 440), (1590, 440), (150, 150, 160), 3, cv2.LINE_AA)
    for w, c_ in ((26, INK), (13, PALE)): cv2.polylines(g, [pts], False, c_[::-1], w, cv2.LINE_AA)
    cv2.circle(g, tuple(int(v) for v in pts[-1]), 26, INK[::-1], -1, cv2.LINE_AA); cv2.circle(g, tuple(int(v) for v in pts[-1]), 17, YEL[::-1], -1, cv2.LINE_AA)
    t > .8 and (put(g, txt('小さい絶望', 'gothic', 40, R3, INK, 9), 480, 570, back(P(t, .8, .3))), put(g, txt('小さい希望', 'gothic', 40, YEL, INK, 9), 660, 300, back(P(t, 1.1, .3))))
    if a >= 0: big(g, '大きい絶望', 930, 750, back(P(a, .6, .3)), 86, R3)
    if b >= 0: big(g, 'もっと大きい希望', 1230, 78, back(P(b, .6, .3)) * (1 + .02 * math.sin(t * 6)), 90, YEL)
    cap(g); return g
# ---------- 3 運のシーソー ----------
def plate(s, col, px=66): return memo(('plt', s, col, px), lambda: _pl(s, col, px))
def _pl(s, col, px):
    l = txt(s, 'gothic', px, WHITE); w, h = l.shape[1] + 50, l.shape[0] + 14; a = shape(('pls', w, h, col), w, h, lambda c: (rrect(c, 7, 7, w - 14, h - 14, 20), fill(c, col, 1, INK, 9))).copy(); a = a[:, :, :].copy(); r = a[7:7 + l.shape[0], 25:25 + l.shape[1]]; al = l[:, :, 3:] / 255.; r[:, :, :3] = (l[:, :, :3] * al + r[:, :, :3] * (1 - al)).astype(np.uint8); return a
def seesaw(t, ev, arg):
    g = vig(scr('k/ko', t, .52, (.25, .35, 1.0, 1.05), blur=3), .5); d1, d1b, u1, d2, u2, fl = [E(ev, k) for k in ('d1', 'd1b', 'u1', 'd2', 'u2', 'flip')]; k = eio(P(fl, 0, .5)) if fl >= 0 else 0
    if k: ov = memo('sso', lambda: np.dstack([np.tile(np.linspace(0, 1, W)[None, :, None], (H, 1, 1)) * np.array(c, float) for c in (40, 190, 255)]).astype(np.uint8)); g = cv2.add(g, dark(ov, .45 * k)); g = cv2.addWeighted(g, 1, dark(ov[:, ::-1][:, :, [2, 0, 0]], .4 * k), 1, 0)
    ang = 0.
    def hit(e, s): return 0 if e < 0 else s * back(P(e, .22, .35), 2.6)
    ang += hit(d1, -10) + hit(u1, 20) if d2 < 0 else 10 * (1 - eio(P(d2, -.05, .2))) + hit(d2, -10) + hit(u2, 20); ang = -ang
    if fl >= 0: ang = lerp(ang, 0, eio(P(fl, 0, .4))) + 4 * math.sin(fl * 2.2) * P(fl, .4, .6)
    ang = -ang; cx, cy = 960, 560; poly_ = shape('pvt', 260, 220, lambda c: (poly(c, [(130, 12), (246, 208), (14, 208)]), fill(c, (90, 100, 124), 1, INK, 11))); put(g, poly_, cx, cy + 112)
    L_, R_ = ('不運', '幸運') if fl < 0 else ('絶望', '希望'); pl = memo(('plank', L_), lambda: _plank(L_, R_)); put(g, pl, cx, cy, 1, ang); r = math.radians(ang); at = lambda d, up: (cx + d * math.cos(r) + up * math.sin(r), cy + d * math.sin(r) - up * math.cos(r))
    def drop(s, e, side, up, col, px=66, dly=0.):
        if e < dly: return
        q = P(e - dly, 0, .24); x, y = at(side * 330, up); put(g, plate(s, col, px), x, lerp(-120, y, q * q), 1, ang * eio(P(e - dly, .2, .1)))
    def rise(s, e, side, up, px=66):
        if e < 0: return
        x, y = at(side * 330, up); q = back(P(e, .22, .4)); put(g, memo('glow1', lambda: cv2.GaussianBlur(shape('gl1', 500, 300, lambda c: (c.arc(250, 150, 110, 0, 7), fill(c, YEL, .8))), (0, 0), 38)), x, y - 40, q); put(g, plate(s, (216, 150, 20), px), x, y - 40 * math.sin(math.pi * P(e, .22, .6)), q, ang)
    if fl < 0:
        if d2 < 0: drop('ハイジャック', d1, -1, 72, (70, 40, 90)); drop('両親を失う', d1b, -1, 172, WINE); rise('ばくだいな財産', u1, 1, 74, 62)
        else: drop('ゆうかい', d2, -1, 72, (70, 40, 90)); drop('ゴミ袋の中', d2, -1, 172, WINE, 66, 1.15); rise('3億円の当たり', u2, 1, 74, 66)
    else: big(g, 'ひどいことのあとに', 960, 130, back(P(fl, .1, .3)), 76); big(g, 'いいことが来る', 960, 260, back(P(fl, .5, .3)), 110, YEL)
    cap(g); return g
def _plank(l, r):
    a = shape(('pk', l), 1040, 130, lambda c: (rrect(c, 10, 34, 1020, 62, 20), fill(c, (226, 232, 240), 1, INK, 12), rrect(c, 16, 40, 500, 50, 14), fill(c, (150, 40, 70)), rrect(c, 524, 40, 500, 50, 14), fill(c, (220, 160, 30)))).copy()
    for s, x in ((l, 436), (r, 604)): put_a(a, txt(s, 'gothic', 44, WHITE), x, 58)
    return a
def put_a(a, l, x, y):
    y0, x0 = int(y - l.shape[0] / 2), int(x - l.shape[1] / 2); r = a[max(y0, 0):y0 + l.shape[0], x0:x0 + l.shape[1]]; l = l[max(-y0, 0):][:r.shape[0]]; al = l[:, :, 3:] / 255.; r[:, :, :3] = (l[:, :, :3] * al + r[:, :, :3] * (1 - al)).astype(np.uint8)
# ---------- 4 秘密 ----------
def glitch(g, t, k=1.):
    r = np.random.default_rng(int(t * 12)); g = g.copy()
    for _ in range(int(7 * k)): y = int(r.integers(0, H - 60)); h = int(r.integers(8, 54)); g[y:y + h] = np.roll(g[y:y + h], int(r.integers(-70, 70) * k), 1)
    g[::4] = cv2.convertScaleAbs(g[::4], alpha=.7); return g
def neo(t, ev, arg):
    g = scr('k/neo', t, .9, (.5, .4, 1.0, 1.08)); g = glitch(g, t, .5 if t > .4 else 1.5); r = E(ev, 'read')
    if r >= 0: q = back(P(r, 0, .3)); put(g, shape('file', 700, 470, lambda c: (rrect(c, 10, 60, 680, 400, 18), fill(c, (222, 190, 120), 1, INK, 12), rrect(c, 10, 14, 270, 90, 18), fill(c, (222, 190, 120), 1, INK, 12), c.rectangle(22, 66, 656, 60), fill(c, (222, 190, 120)))), W / 2, 380, q, -3); put(g, txt('16人の秘密', 'mincho', 100, INK), W / 2, 350, q, -3); slam(g, o.stamp('極秘', RED, 96), 1200, 500, P(r, .5, .2), -14)
    cap(g); return g
def reveal(t, ev, arg):
    a, s = E(ev, 'a'), E(ev, 'self'); g = scr('k/crowd', t, 1, (.5, .4, 1.0, 1.05)); k = eio(P(a, 0, .3)) if a >= 0 else 0; g = cv2.addWeighted(g, 1 - .42 * k, solidc((120, 0, 24)), .42 * k, 0) if k else dark(g, .8)
    if s >= 0:
        q = eio(P(s, 0, .6)); g = zoomto('k/crowd', lerp(.5, .295, q), lerp(.4, .62, q), lerp(1.02, 2.7, q)); m = memo(('rv', int(q * 24)), lambda: cv2.merge([cv2.GaussianBlur(cv2.ellipse(np.full((H // 4, W // 4), 26, np.uint8), (240, 128), (int(lerp(300, 92, q)), int(lerp(300, 150, q))), 0, 0, 360, 255, -1), (0, 0), 9)] * 3)); g = cv2.multiply(g, cv2.resize(m, (W, H)), scale=1 / 255.); big(g, '狛枝凪斗も', 1410, 330, back(P(s, .55, .3)), 110, R3)
    elif a >= 0: slam(g, txt('絶望の残党', 'mincho', 220, R3, INK, 34, (0, 0, 0)), W / 2, 350, P(a, .05, .22), -4)
    cap(g); return g
# ---------- 5 犯人も知らない事件 ----------
def cback(hot=0):
    return shape(('cb', hot), 170, 236, lambda c: (rrect(c, 7, 7, 156, 222, 18), fill(c, (24, 60, 52) if not hot else (150, 20, 44), 1, WHITE if not hot else YEL, 8), rrect(c, 24, 24, 122, 188, 10), rgb(c, MOSS if not hot else YEL), c.set_line_width(4), c.stroke(), [(c.save(), c.translate(85, 118), c.rotate(j * math.pi / 2), c.arc(-15, -32, 19, 0, 7), c.arc(15, -32, 19, 0, 7), poly(c, [(-32, -26), (32, -26), (0, 6)]), fill(c, MOSS if not hot else YEL), c.restore()) for j in range(4)]))
def spots(): return [(960 + (i % 8 - 3.5) * 158, 230 + (i // 8) * 236) for i in range(16)]
def cards(t, ev, arg):
    g = vig(scr('k/trial', t, .22, blur=10), .6); lk, hit, q0 = E(ev, 'luck'), E(ev, 'hit'), E(ev, 'q'); S = spots(); r = memo('prm', lambda: [np.arange(16)] + [np.random.default_rng(i + 3).permutation(16) for i in range(12)]); stp = .42; end_ = 99 if lk < 0 else t - lk; n = min(int(min(t, end_) / stp), 11); q = eio(P(min(t, end_) - n * stp, .06, .3)) if lk < 0 or t < end_ + .1 else 1
    target = 10; sel = -1
    if lk >= 0:
        L_ = lk if hit < 0 else 99; D_ = 3.0; p = 1 - (1 - cl(L_ / D_)) ** 2.2; k = p * 42; sel = (target - 42 + int(k)) % 16 if k < 42 else target
    order = r[n + 1] if n + 1 < len(r) else r[-1]; prev = r[n]
    for i in range(16):
        a, b = S[prev[i]], S[order[i]]; x, y = lerp(a[0], b[0], q), lerp(a[1], b[1], q); up = 34 * math.sin(math.pi * q) * (1 if i % 2 else -1) if 0 < q < 1 else 0; slot = int(order[i]); hot = slot == sel; al = 1 if hit < 0 or not slot == target else 0
        put(g, cback(int(hot)), x, y + up, back(P(t, .02 * i, .25)) * (1.12 if hot else 1), 5 * math.sin(math.pi * q) * (1 if i % 2 else -1), al * (1 if hit < 0 else .35))
    if q0 >= 0 and lk < 0: put(g, txt('？', 'gothic', 420, YEL, INK, 36, (0, 0, 0)), W / 2, 350, back(P(q0, 0, .3)) * (1 + .03 * math.sin(t * 6)))
    if lk >= 0 and hit < 0: big(g, '運にまかせる', W / 2, 640, back(P(lk, .1, .3)), 96, YEL)
    if hit >= 0:
        p = P(hit, 0, .45); x, y = lerp(S[target][0], 960, eio(p)), lerp(S[target][1], 360, eio(p)); s = lerp(1.1, 2.7, eio(p)); f = math.cos(math.pi * eio(p)); 
        if f > 0: put(g, cback(1), x, y, s, 0, 1, f)
        else: put(g, panel('k/nanami', (.10, .0, .50, .80), 460, 620, YEL, 12), x, y, s / 2.7, 0, 1, -f)
        big(g, '裏切り者', 960, 640, back(P(hit, .6, .3)), 120, R3)
    cap(g); return g
def trick(t, ev, arg):
    f = E(ev, 'flip'); g = vig(scr('k/trialin', t, .3, blur=7), .4); m = 1 + min(2, int(max(0, t - .8) / .55)) if f < 0 else 3; k = eio(P(f, 0, .5)) if f >= 0 else 0; c_ = math.cos(math.pi * k)
    pg = lambda s, col, sub: memo(('pg', s), lambda: _page(s, col, sub)); put(g, pg('前のトリック', INK, '別の案で進行中') if c_ > 0 else pg('今のトリック', WINE, '小高さんの新しい案'), 760, 390, back(P(t, 0, .3)), -3, 1, max(.02, abs(c_)))
    cal = shape('cal', 300, 320, lambda c: (rrect(c, 10, 30, 280, 280, 22), fill(c, WHITE, 1, INK, 11), rrect(c, 10, 30, 280, 74, 22), fill(c, WINE, 1, INK, 11), [(rrect(c, x, 6, 22, 60, 10), fill(c, (180, 190, 200), 1, INK, 7)) for x in (70, 206)])); put(g, cal, 1330, 370, back(P(t, .3, .3)), 3); put(g, txt(f'{m}', 'gothic', 130, INK), 1300, 410, 1, 3); put(g, txt('か月', 'gothic', 46, INK), 1396, 444, 1, 3)
    if f >= 0: big(g, '全部ひっくり返した', W / 2, 700, back(P(f, .5, .3)), 90, YEL)
    cap(g); return g
def _page(s, col, sub):
    a = shape(('pgb', col), 640, 500, lambda c: (rrect(c, 10, 10, 620, 480, 14), fill(c, (250, 247, 236), 1, INK, 11), [(c.rectangle(60, 270 + i * 44, 520 - 110 * (i % 2), 12), fill(c, (196, 200, 210))) for i in range(5)])).copy(); put_a(a, txt(s, 'mincho', 84, col), 320, 130); put_a(a, txt(sub, 'round', 34, (90, 94, 110)), 320, 216); return a
# ---------- 6 正体 ----------
def docs(t, ev, arg):
    g = vig(scr('k/gal', t, .3, blur=6), .4); a, b = E(ev, 'a'), E(ev, 'b')
    bk = shape('bkA', 420, 470, lambda c: (rrect(c, 10, 10, 400, 450, 16), fill(c, (26, 30, 44), 1, WHITE, 9), c.rectangle(16, 16, 46, 438), fill(c, MOSS))).copy()
    if t: pass
    q = back(P(t, .05, .3)); al = 1 if b < 0 or arg else .55; put(g, memo('bkA2', lambda: (put_a(bk, txt('設定^資料集', 'mincho', 84, WHITE), 235, 200), bk)[1]), 560, 330, q, -3, 1); mic = memo('micA', lambda: _mic()); put(g, mic, 1360, 330, back(P(t, .2, .3)), 3)
    if a >= 0: slam(g, txt('たまたま', 'gothic', 130, YEL, INK, 24, (0, 0, 0)), 580, 640, P(a, 0, .22), -5)
    if b >= 0: slam(g, txt('わざと', 'gothic', 150, R3, INK, 26, (0, 0, 0)), 1340, 640, P(b, 0, .22), 5)
    cap(g); return g
def _mic():
    a = shape('mic', 420, 470, lambda c: (rrect(c, 10, 10, 400, 450, 16), fill(c, (248, 244, 232), 1, INK, 10), rrect(c, 165, 60, 90, 160, 45), fill(c, (70, 76, 100), 1, INK, 9), c.arc(210, 170, 78, 0, math.pi), rgb(c, INK), c.set_line_width(12), c.stroke(), c.move_to(210, 248), c.line_to(210, 290), c.move_to(160, 292), c.line_to(260, 292), c.set_line_width(12), c.stroke())).copy(); put_a(a, txt('2015年^インタビュー', 'mincho', 50, INK), 210, 378); return a
def imp():  # 文章からのイメージ図：角のフード・メガネ・しっぽ（自作の影絵）
    def f(c):
        K = (24, 20, 36)
        c.move_to(300, 420); c.curve_to(400, 460, 420, 330, 372, 300); rgb(c, K); c.set_line_width(16); c.stroke(); poly(c, [(352, 306), (400, 300), (372, 258)]); fill(c, K)
        rrect(c, 140, 400, 44, 190, 16); fill(c, K); rrect(c, 212, 400, 44, 190, 16); fill(c, K); c.move_to(110, 250); c.curve_to(90, 330, 96, 400, 92, 470); [c.line_to(x, y) for x, y in ((126, 436), (150, 482), (182, 440), (212, 484), (244, 438), (272, 478), (300, 440))]; c.curve_to(300, 380, 300, 320, 286, 250); c.close_path(); fill(c, K)
        c.arc(198, 160, 104, 0, 7); fill(c, K); [(c.move_to(198 + d * 92, 120), c.curve_to(198 + d * 120, 80, 198 + d * 128, 40, 198 + d * 96, 0), c.curve_to(198 + d * 92, 40, 198 + d * 70, 60, 198 + d * 30, 70), c.close_path(), fill(c, K)) for d in (-1, 1)]
    return shape('imp', 440, 600, f)
def glasses(): return shape('gls', 220, 90, lambda c: ([(c.arc(x, 45, 32, 0, 7), rgb(c, YEL), c.set_line_width(11), c.stroke()) for x in (60, 158)], c.move_to(92, 42), c.line_to(126, 42), rgb(c, YEL), c.set_line_width(9), c.stroke()))
def draft(t, ev, arg):
    g = note = o.note_bg(t, (30, 58, 52), (14, 20, 24)); a, h1, h2, h3, gr = [E(ev, k) for k in ('a', 'h1', 'h2', 'h3', 'grow')]; k = eio(P(gr, 0, .8)) if gr >= 0 else 0; base = 800; X = 800
    for i in range(6): y = int(base - (150 + 10 * i) * 3.95 + 0); 
    put(g, memo('dsp', lambda: cv2.GaussianBlur(shape('dsp0', 700, 900, lambda c: (c.save(), c.translate(350, 450), c.scale(1, 1.35), c.arc(0, 0, 220, 0, 7), c.restore(), fill(c, (214, 240, 226), .9))), (0, 0), 40)), X, base - 330, 1.05, 0, 1 - k)
    cv2.line(g, (520, base), (520, 60), PALE[::-1], 6, cv2.LINE_AA)
    for cm in range(0, 190, 20): y = int(base - cm * 3.95); cv2.line(g, (520, y), (520 + (44 if cm % 100 else 70), y), PALE[::-1], 5, cv2.LINE_AA)
    if k < 1: ht = lerp(1.0, 1.18, k); put(g, imp(), X, base, ht * back(P(t, .1, .3)), 0, 1 - k, 1, 1, ay=1.); (h2 >= 0) and put(g, glasses(), X - 22 * ht, base - 440 * ht, ht * back(P(h2, 0, .3)), 0, 1 - k)
    if k > 0: put(g, panel('k/ko', (.0, .03, .49, .925), 520, 640, MOSS, 12), X + 40, base - 350, .8 + .2 * back(P(gr, .3, .45)), 0, P(gr, .3, .3))
    if gr >= 0: y = int(base - 180 * 3.95); put(g, txt('180cm', 'gothic', 64, YEL, INK, 12), 640 - 190, y + 6, back(P(gr, .4, .3)))
    if a >= 0 and h1 < 0: big(g, '闇に落ちた^苗木誠', 1350, 380, back(P(a, 0, .3)), 130, R3, INK, -3, 'mincho')
    for v, s, y in ((h1, '背が低い', 230), (h2, 'メガネ', 390), (h3, '悪魔のパーカー', 550)):
        if v >= 0 and gr < 0: big(g, s, 1330, y, back(P(v, 0, .3)), 96, YEL if s[0] != '悪' else R3)
    if gr >= 0: big(g, '今の姿', 1400, 330, back(P(gr, .6, .3)), 150, WHITE, (20, 90, 70)); put(g, panel('k/ko', (.47, .0, 1., .62), 400, 300, MOSS, 10), 1400, 560, back(P(gr, .8, .3)), 2)
    put(g, txt('※左の影は、文章をもとにしたイメージ図です' if gr < 0 else CAPT, 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0); return g
def hem(t, ev, arg):
    k = eio(P(t, .1, .8)); g = zoomto('k/party', lerp(.40, .376, k), lerp(.5, .648, k), lerp(1.7, 4.3, k)); m = memo('hemm', lambda: cv2.merge([cv2.GaussianBlur(cv2.ellipse(np.full((H // 4, W // 4), 90, np.uint8), (240, 170), (150, 80), 0, 0, 360, 255, -1), (0, 0), 14)] * 3)); g = cv2.addWeighted(g, 1 - k, cv2.multiply(g, cv2.resize(m, (W, H)), scale=1 / 255.), k, 0)
    e = P(t, .9, .35); [cv2.ellipse(g, (950, 640), (430, 150), 0, -90, -90 + 360 * eo(e), c[::-1], w, cv2.LINE_AA) for c, w in ((INK, 24), (YEL, 13)) if e > 0]; big(g, 'ギザギザのすそ', 960, 200, back(P(t, .9, .3)), 110, YEL); big(g, '悪魔のしっぽの名残', 960, 370, back(P(t, 1.8, .3)), 96, R3); cap(g); return g
# ---------- 7 メビウスの輪 ----------
def mob(g, t, cx, cy, R, wk=None, spin_=.45, a=1., tl_=.46, ph0=0.):
    """1つしかない面を s=0..4π で塗る。0=希望（白金）、2π=絶望（赤黒）。wk=歩く人の s"""
    N = 132; tl = tl_; ca, sa = math.cos(tl), math.sin(tl); ph = ph0 + t * spin_; hw = .36
    def pt(u, v): r = 1 + v * math.cos(u / 2); x, y, zz = r * math.cos(u), v * math.sin(u / 2), r * math.sin(u); x, zz = x * math.cos(ph) - zz * math.sin(ph), x * math.sin(ph) + zz * math.cos(ph); y, zz = y * ca - zz * sa, y * sa + zz * ca; return np.array([x, y, zz])
    def pj(p): f = 3.6 / (3.6 + p[2]); return cx + p[0] * R * f, cy + p[1] * R * f
    def nrm(u, v=0.): e = 1e-3; return np.cross(pt(u + e, v) - pt(u - e, v), pt(u, v + e) - pt(u, v - e)) / (4 * e * e)
    def col(s):
        k = cl((abs(((s + math.pi) % (4 * math.pi)) - 2 * math.pi)) / math.pi - .5); k = 1 - eio(k); return np.array([lerp(a_, b_, k) for a_, b_ in zip((250, 236, 170), (112, 8, 40))])
    qs = []
    for i in range(N):
        u0, u1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N; um = (u0 + u1) / 2; n = nrm(um); c = pt(um, 0); n = n / np.linalg.norm(n); view = c - np.array([0, 0, -3.6]); fr = n @ view < 0; s = um if fr else um + 2 * math.pi; lit = .58 + .42 * abs(n @ np.array([.35, -.6, -.72])); qs.append((c[2], [pj(pt(u0, -hw)), pj(pt(u1, -hw)), pj(pt(u1, hw)), pj(pt(u0, hw))], col(s) * lit))
    qs.sort(key=lambda q: -q[0]); lay = np.zeros((H, W, 3), np.uint8) if a < 1 else None; T = g if a >= 1 else g.copy(); T0 = T
    wz = None
    if wk is not None: u = wk % (2 * math.pi); side = 1 if (wk % (4 * math.pi)) < 2 * math.pi else -1; n = nrm(u); n = n / np.linalg.norm(n) * side; c = pt(u, 0); wz = (c[2] - n[2] * .1 - .04, c + n * .13, n @ (c - np.array([0, 0, -3.6])) < 0)
    done = False
    def walker(al=1.):
        T = T0 if al >= 1 else T0.copy()
        x, y = pj(wz[1]); f = 3.6 / (3.6 + wz[0]); r = int(34 * f * R / 380); cv2.circle(T, (int(x), int(y)), r + 8, INK[::-1], -1, cv2.LINE_AA); cv2.circle(T, (int(x), int(y)), r, (90, 230, 160), -1, cv2.LINE_AA); cv2.circle(T, (int(x - r * .3), int(y - r * .3)), max(2, r // 4), (255, 255, 255), -1, cv2.LINE_AA)
        if al < 1: cv2.addWeighted(T, al, T0, 1 - al, 0, T0)
    for zz, q, c in qs:
        if wz and not done and zz < wz[0]: walker(); done = True
        p = np.int32(np.array(q) * 8); cv2.fillConvexPoly(T, p, [float(v) for v in c[::-1]], cv2.LINE_AA, 3); cv2.line(T, tuple(p[0]), tuple(p[1]), INK[::-1], 5, cv2.LINE_AA, 3); cv2.line(T, tuple(p[3]), tuple(p[2]), INK[::-1], 5, cv2.LINE_AA, 3)
    if wz and not done: walker()
    elif wz: walker(.5)
    if wk is not None: tr = np.int32([[v * 8 for v in pj(pt(v_ % (2 * math.pi), 0))] for v_ in np.linspace(.5, wk, max(2, int((wk - .5) * 22)))]); [cv2.circle(T, (int(x / 8), int(y / 8)), 5, (90, 230, 160), -1, cv2.LINE_AA) for x, y in tr[:-2:2]]
    if a < 1: cv2.addWeighted(T, a, g, 1 - a, 0, g)
def mbg(t): g = grad((22, 30, 44), (10, 8, 18)).copy(); put(g, dots((180, 220, 210), .10), W / 2 + (t * 9) % 46, H / 2); return vig(g, .7)
PH = 3.2
def mobius(t, ev, arg):
    g = mbg(t); w = E(ev, 'walk'); s = .5 + 4.35 * eio(P(w, .1, 4.6)) if w >= 0 else None; mob(g, t, W / 2, 380, 345 * back(P(t, 0, .5)), s, 0, 1., .62, PH); k = P(s, 1.5, 3.) if s else 0
    p = back(P(t, .4, .3)); put(g, panel('k/na', (.55, .0, .98, .62), 290, 330, YEL, 10), 300, 300, p * (1 + .06 * (1 - k)), -3); put(g, panel('k/ko', (.47, .0, .98, .62), 290, 330, WINE, 10), 1620, 300, back(P(t, .55, .3)) * (1 + .06 * k), 3)
    big(g, '希望', 300, 530, p, 90, YEL); big(g, '絶望', 1620, 530, back(P(t, .55, .3)), 90, R3)
    if w > 4.4: big(g, '一度も曲がっていないのに', W / 2, 765, back(P(w, 4.4, .3)), 66)
    cap(g); return g
def step(t, ev, arg):  # 公式の紹介文：少しだけ前向き ⇔ 希望の力を信じている
    g = mbg(t); b = E(ev, 'b')
    for im, x, bx, col, d, s in (('k/na', 620, (.40, .625, .99, .885), YEL, 0, '少しだけ前向き'), ('k/ko', 1300, (.40, .645, .99, .80), WINE, 1, '止まれなかった')):
        v = t if not d else b
        if v < 0: continue
        q = back(P(v, 0, .3)); put(g, panel(im, (.47, .0, 1., .62), 580, 440, col, 12), x, 280, q, -2 + 4 * d); put(g, panel(im, (.405, .823, .815, .887) if not d else (.408, .648, .858, .708), 640, 67 if not d else 58, col, 6), x, 545, back(P(v, .3, .3))); big(g, s, x, 670, back(P(v, .5, .3)), 84, YEL if not d else R3)
    cap(g); return g
def matome(t, ev, arg):
    g = mbg(t); mob(g, t, W / 2, 400, 560, None, .3, .30); a = E(ev, 'a'); put(g, panel('k/ko', (.47, .0, 1., .62), 560, 480, MOSS, 12), 1480, 350, back(P(t, 0, .3)), 3)
    if a < 0: big(g, '狛枝凪斗の^正体は…', 700, 340, back(P(t, .1, .3)), 150)
    else: put(g, txt('一歩まちがえた', 'gothic', 110, WHITE, INK, 20, (0, 0, 0)), 680, 210, back(P(a, 0, .3)), -2); slam(g, txt('もう1人の^苗木誠', 'gothic', 176, YEL, INK, 30, (0, 0, 0)), 680, 470, P(a, .7, .22), -3); put(g, txt('※作者の言葉をもとにした、この動画のまとめです', 'round', 26, WHITE, INK, 6), 680, 700)
    cap(g); return g
def comment(t, ev, arg):
    g = scr('k/wake', t, .4, blur=7); q, r = back(P(t, .05, .3)), back(P(t, 1.2, .3)); put(g, panel('k/ko', (.47, .0, 1., .62), 640, 500, MOSS), 600, 360, q, -2 + math.sin(t * 2)); put(g, panel('k/trial', (.42, .05, .98, .85), 640, 500, WINE), 1320, 360, r, 2 + math.sin(t * 2 + 2)); lab(g, '味方', 600, 640, (20, 130, 90), q, 130); lab(g, '敵', 1320, 640, WINE, r, 150, 2)
    put(g, txt('or', 'gothic', 110, YEL, INK, 18, (0, 0, 0)), W / 2, 380, r); put(g, txt('コメントで教えてね', 'gothic', 66, WHITE, INK, 16, (0, 0, 0)), W / 2, 770, back(P(t, 2.0, .3))); cap(g); return g
def nxt(t, ev, arg):
    g = scr('k/nanami', t, 1, (.3, .45, 1.0, 1.08)); big(g, '明日は', 1330, 190, back(P(t, .1, .3)), 100); big(g, '七海千秋', 1330, 360, back(P(t, .5, .3)), 190, (170, 240, 255), (10, 40, 60)); cap(g); return g
def end(t, ev, arg):
    g = scr('2/s0', t, .55, (.5, .5, 1.0, 1.06)); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (30, 90, 80), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 600, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で、次の「正体」も届きます', 'gothic', 38, INK), W / 2, 290, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^画像：©Spike Chunsoft Co., Ltd.^（公式ストア・公式サイト・公式映像より）^VOICEVOX：ずんだもん／四国めたん^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 520, 1, 0, P(t, .6, .3)); return g
# ---------- しゃべらない見出し ----------
def card(t, ev, arg):
    if arg == '1':  # 左右から2人がぶつかる
        p = eo(P(t, .1, .45)); g = np.zeros((H, W, 3), np.uint8); a, b = memo('c1a', lambda: at_('k/na', .765, .335, 1.7, 480, 400)), memo('c1b', lambda: at_('k/ko', .795, .345, 1.7, 1500, 400)); d = int(960 * (1 - p)); ml = memo('c1m', lambda: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.int32([(0, 0), (1080, 0), (840, H), (0, H)])], 255)) > 0
        A = np.roll(a, -d, 1); B_ = np.roll(b, d, 1); g = np.where(ml[:, :, None], A, B_)
        if p < 1: g = dark(g, .3 + .7 * p)
        cv2.line(g, (1080, 0), (840, H), WHITE[::-1], 16, cv2.LINE_AA); blend(g, shape('c1s', W, 560, lambda c: [(c.rectangle(0, y, W, 6), rgb(c, (6, 10, 20), .86 * (y / 560) ** .8), c.fill()) for y in range(0, 560, 6)]), 0, H - 560); words(g, t, (('そっくりすぎる', 'gothic', 150, WHITE, 740), ('2人', 'gothic', 240, YEL, 930)), W / 2, -2, 'slam', .7, .45)
    elif arg == '2':  # 明かりが消える
        fl = 1. if t < .5 else (.25 if int(t * 16) % 2 else .9) if t < .85 else .06; g = dark(zoomto('k/party', .4, .45, 1.1 + .02 * t), fl); 
        if t > 1.4: q = eo(P(t, 1.4, .5)); g = zoomto('k/store', .352, .58, 2.5 + .05 * t, .75 * q)
        blend(g, SIDE(True), 0, 0, P(t, .9, .3)); words(g, t, (('やさしい同級生の', 'gothic', 104, WHITE, 270), ('最初の夜', 'gothic', 184, YEL, 490)), 540, -2, 'fade', 1.0, .5)
    elif arg == '3':  # コイン
        g = vig(scr('k/ko', t, .3, (.25, .4, 1.0, 1.05), blur=6), .5); p = P(t, 0, 1.7); y = 560 - 420 * math.sin(math.pi * min(p * 1.02, 1)) + 0; a = math.pi * 9 * eo(p); f = math.cos(a); s, c_ = ('幸', (226, 164, 30)) if f > 0 else ('不', (90, 40, 110)); cn = memo(('coin', s), lambda: _coin(s, c_)); put(g, shape('cne', 520, 520, lambda c: (c.arc(260, 260, 246, 0, 7), fill(c, (90, 60, 20)))), 1430, y + 10, 1, 0, 1, 1, max(.05, abs(f))); put(g, cn, 1430, y, 1, 0, 1, 1, max(.03, abs(f)))
        words(g, t, (('運はいい', 'gothic', 150, WHITE, 260), ('それなのに', 'gothic', 130, YEL, 480), ('幸せじゃない', 'mincho', 150, R3, 740)), 540, -2, 'slide', .3, .55)
    elif arg == '4':  # 画面がみだれる
        g = scr('k/neo2' if t < .9 else 'k/neo', t, .8, (.5, .4, 1.0, 1.06)); g = glitch(g, t, 2.6 if .7 < t < 1.2 else .8); blend(g, SIDE(True), 0, 0, .8); words(g, t, (('知っては', 'gothic', 140, WHITE, 260), ('いけない', 'gothic', 170, YEL, 480), ('秘密', 'mincho', 260, R3, 760)), 500, -2, 'pop', .3, .5)
    elif arg == '5':  # 扇のように広がる札
        g = vig(scr('k/trial', t, .3, (.5, .5, 1.0, 1.05), blur=6), .5); k = eio(P(t, .1, .8)); 
        for i in range(16): a = math.radians(lerp(0, -62 + i * 8.3, k)); put(g, cback(int(i == 10 and t > 1.5)), 1400 + 520 * math.sin(a), 1080 - 560 * math.cos(a) - (60 if i == 10 and t > 1.5 else 0), 1.35, math.degrees(a))
        words(g, t, (('犯人も', 'gothic', 160, WHITE, 230), ('知らない', 'gothic', 180, YEL, 460), ('事件', 'mincho', 250, R3, 740)), 460, -2, 'slam', .5, .45)
    elif arg == '6':  # 下書きから色がつく
        a = memo('c6a', lambda: zoomto('k/ko', .70, .30, 1.12)); sk = memo('c6s', lambda: cv2.cvtColor(cv2.divide(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.max(cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), (0, 0), 12), 1), scale=250), cv2.COLOR_GRAY2BGR)); x = int(W - W * eio(P(t, .1, .9))); g = np.full((H, W, 3), 246, np.uint8); g[:, x:] = sk[:, x:]; y = int(H - H * eio(P(t, 1.3, .8))); g[y:] = a[y:]
        if 0 < y < H: cv2.line(g, (0, y), (W, y), YEL[::-1], 8)
        blend(g, SIDE(True), 0, 0, .95); words(g, t, (('狛枝凪斗の', 'gothic', 124, WHITE, 270), ('本当の', 'gothic', 180, YEL, 490), ('正体', 'mincho', 270, R3, 770)), 500, -2, 'pop', .5, .5)
    elif arg == '7':  # 白と黒がまわる
        g = np.full((H, W, 3), (232, 246, 250), np.uint8); a = t * .5 + .6; d = np.array([math.cos(a), math.sin(a)]) * 2400; n = np.array([-d[1], d[0]]); c0 = np.array([960, 540]); cv2.fillPoly(g, [np.int32([c0 - d, c0 + d, c0 + d + n, c0 - d + n])], (34, 8, 60), cv2.LINE_AA); mob(g, t, W / 2, 500, 560 * back(P(t, .1, .5)), None, .7)
        words(g, t, (('希望と絶望の', 'gothic', 150, WHITE, 420), ('あいだ', 'mincho', 260, YEL, 660)), W / 2, -2, 'slam', .7, .5)
    cap(g); return g
def _coin(s, col):
    a = shape(('cn', s), 520, 520, lambda c: (c.arc(260, 260, 246, 0, 7), fill(c, col, 1, INK, 12), c.arc(260, 260, 206, 0, 7), rgb(c, WHITE, .7), c.set_line_width(9), c.stroke())).copy(); put_a(a, txt(s, 'mincho', 260, WHITE, INK, 10), 260, 246); return a
B = {k: globals()[k] for k in 'wake face ana zana title pair fans black irons hope seesaw neo reveal cards trick docs draft hem mobius step matome comment nxt end card say'.split()}
