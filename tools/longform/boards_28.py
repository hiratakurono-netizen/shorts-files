# ダンガンロンパのテーマ曲「締め切り当日・20分」の画面。黒とピンクのななめの帯＋自作の法廷。画像は公式のもの
from boards_27 import *
import boards_27 as b7, court as C, boards_ct as ct, wave as _w, subprocess as _sp
from court import *
import hqlib; hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'
PK = (255, 30, 130); BLK = (16, 12, 22); LIME = (150, 220, 70)
TS = lambda: C.FR / FPS
def band(g, y0, y1, dy, col, a=1., x0=-10, x1=1930):  # ななめの帯（右上がり）
    def f(c): poly(c, [(x0, y0 - dy * x0 / 1920), (x1, y0 - dy * x1 / 1920), (x1, y1 - dy * x1 / 1920), (x0, y1 - dy * x0 / 1920)]); fill(c, col, a)
    blend(g, shape(('bd', y0, y1, dy, col, a, x0, x1), W, H, f), 0, 0)
def stripes(g, y0, y1, dy, col, sp=64):
    def f(c):
        poly(c, [(-10, y0), (1930, y0 - dy), (1930, y1 - dy), (-10, y1)]); c.clip()
        for x in range(-400, 2300, sp): poly(c, [(x, y1 + 60), (x + sp / 2, y1 + 60), (x + sp / 2 + 260, y0 - dy - 60), (x + 260, y0 - dy - 60)]); fill(c, col)
    blend(g, shape(('st', y0, y1, dy, col, sp), W, H, f), 0, 0)
def quad(g, img, pts, col=WHITE, lw=14):  # 画像をななめの枠に（画像そのものは、色も形も変えない）
    h, w = img.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(pts)); a = cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_AREA); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA); m3 = cv2.merge([m] * 3); g[:] = cv2.add(cv2.multiply(a, m3, scale=1 / 255.), cv2.multiply(g, 255 - m3, scale=1 / 255.)); cv2.polylines(g, [np.int32(pts)], True, INK[::-1], lw + 14, cv2.LINE_AA); cv2.polylines(g, [np.int32(pts)], True, col[::-1], lw, cv2.LINE_AA)
def dkbg(t, im=None, k=.30):  # 背景：ぼかした公式画像を暗く＋ピンクのしま
    g = scr(im, t, k, blur=9).copy() if im else grad((52, 14, 44), (14, 8, 20)).copy(); stripes(g, 40, 100, 60, (90, 14, 54)); stripes(g, 850, 1000, 60, (90, 14, 54)); return vig(g, .35)
def lnote(g, s): put(g, txt(s, 'round', 28, WHITE, INK, 6), 20, 170, ax=0)
def clk(g):  # 右上：ずんだもんの締め切りまで（20:00→0:00）
    its = C.RM.its; a = memo('clk0', lambda: next(i['t0'] for i in its if 'clk:0' in i['cs'])); b = memo('clk1', lambda: next(i['t0'] for i in its if 'clk:1' in i['cs'])); ts = TS()
    if not a <= ts < b: return
    s = int(1200 * (1 - (ts - a) / (b - a))) + 1; r = s < 180
    blend(g, shape('clkb', 400, 116, lambda c: (poly(c, [(40, 6), (396, 6), (396, 108), (8, 108)]), fill(c, BLK, .9, PK, 6))), 1524, 52); put(g, txt('ずんだもんの 締め切りまで', 'round', 24, WHITE), 1738, 78); put(g, txt(f'{s // 60:02d}:{s % 60:02d}', 'dot', 64, R3 if r else LIME), 1738, 122)
def wrap(f): return lambda t, ev, arg: (lambda g: (clk(g), g)[1])(f(t, ev, arg))
def head(g, s, q=1, col=YEL, px=84): band(g, 92, 212, 46, BLK, .93, -10, 1400) if q > .5 else None; put(g, txt(s, 'gothic', px, col), 720, 134, q, -1.4)
def pg(t, ev, arg):  # 公式画像を画面いっぱい
    n, cam = arg.split('|')[:2]; q0, q1 = [list(map(float, x.split(','))) for x in cam.split('>')]; a = raw(n); h, w = a.shape[:2]; k = eo(P(t, 0, 7)); cx, cy, z_ = [lerp(u, v, k) for u, v in zip(q0, q1)]; s = max(W / w, H / h) * max(z_, 1.) * (1 + .05 * (1 - eo(P(t, 0, .35)))); x = cl(cx * w * s - W / 2, 0, w * s - W); y = cl(cy * h * s - H / 2, 0, h * s - H); g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR); cap(g); return g
# ---------- 校内放送（自作のテレビ） ----------
def cttv(t, ev, arg):
    ts = TS(); d = E(ev, 'd'); g = grad((44, 16, 40), (10, 6, 16)).copy(); stripes(g, 900, 1090, 70, (96, 14, 56)); on_ = eo(P(t, .05, .25)); sw, sh = 1180, 700; x0, y0 = 370, 96
    rgbox = shape('tvb', 1420, 960, lambda c: ([(poly(c, [(710 + s * 60, 80), (710 + s * 230, -40)]), rgb(c, (120, 124, 140)), c.set_line_width(12), c.stroke()) for s in (-1, 1)], rrect(c, 40, 50, 1340, 840, 60), fill(c, (62, 40, 58), 1, INK, 16), rrect(c, 100, 100, 1220, 740, 50), fill(c, (16, 12, 20), 1, INK, 8), [(c.rectangle(250 + i * 800, 890, 120, 50), fill(c, (44, 28, 42), 1, INK, 10)) for i in range(2)])); put(g, rgbox, 960, 480)
    s = np.empty((sh, sw, 3), np.uint8); s[:] = (np.linspace(120, 60, sh)[:, None, None] * np.array((.62, 1., .55))).astype(np.uint8); b_ = shape('tvst', sw, sh, lambda c: [(poly(c, [(x, sh), (x + 60, sh), (x + 260, 0), (x + 200, 0)]), fill(c, (40, 96, 52), .5)) for x in range(-300, sw, 120)]); blend(s, b_, 0, 0)
    m = C.RM.mouth[C.FR]; it = C.RM.its[C.RM.idx[C.FR]]; m = m if it['vs'] <= ts < it['vs'] + it['dur'] else 'c'; put(s, C.RM.chara('M', 'normal' if d < 0 else 'smile', m, int(C.RM.blinkM[C.FR])), 300, 70, .98, 0, 1, ay=0.)
    if arg.startswith('0'):
        put(s, txt('校内放送', 'mincho', 120, WHITE, INK, 16), 800, 130, back(P(t, .1, .3))); 
        if d < 0: put(s, txt('宿題の^締め切りは…', 'gothic', 96, YEL, INK, 16), 800, 400, 1, 0, P(t, .7, .3))
        else: put(s, txt('締め切り', 'gothic', 96, YEL, INK, 16), 800, 280); slam(s, txt('今日', 'mincho', 300, R3, INK, 34), 800, 480, P(d, 0, .2), -5)
    else: put(s, txt('校内放送', 'mincho', 120, WHITE, INK, 16), 800, 130); put(s, txt('締め切りの^時間です', 'gothic', 130, R3, INK, 20), 800, 420, back(P(t, .3, .3)))
    s[::4] = cv2.convertScaleAbs(s[::4], alpha=.72); r = np.random.default_rng(C.FR); y = int((ts * 190) % (sh + 120)) - 60; s[max(y, 0):max(y + 46, 0)] = cv2.convertScaleAbs(s[max(y, 0):max(y + 46, 0)], alpha=1.12) if y + 46 > 0 and y < sh else s[max(y, 0):max(y + 46, 0)]
    if on_ < 1: s = cv2.addWeighted(s, on_, r.integers(0, 190, (sh, sw, 1), np.uint8).repeat(3, 2), 1 - on_, 0)
    g[y0 + 34:y0 + 34 + sh, x0:x0 + sw] = s; put(g, txt('LIVE', 'gothic', 40, WHITE, RED, 10), 1470, 172); put(g, txt('※校内放送のパロディです', 'round', 28, WHITE, INK, 6), 1900, 1050, ax=1); return g
# ---------- 冒頭の法廷 ----------
def ctz0(t, ev, arg):  # まずいのだ → テーマ曲が → 0小節
    ts = TS(); a, b, c = (E(ev, k) for k in 'abc'); q = eo(P(c, 0, .25)) if c >= 0 else 0; cam = ct.look('Z', t, lerp(2.7, 1.9, q) - .05 * t, lerp(1.5, .95, q), lerp(1.2, 1.4, q), 0, lerp(-6, 6, q), 1, lerp(18, -20, q) - 3 * t); g = C.court(cam, ts, 'panic', 'normal', 'Z', dict(dy=.12 * abs(math.sin(t * 9)) * (t < 1.2))); speed(g, ts, WHITE, .35 * (c < 0) + .6 * (c >= 0) * (1 - P(c, .4, .5)))
    if a >= 0 and c < 0: ptxt(g, word('まずいのだーっ！', 176, YEL), 860, 250, inn(a), 16, 0, -5, cl(a * 8) * (1 - .5 * (b > 0)))
    if b >= 0 and c < 0: ptxt(g, word('テーマ曲が まだ', 170), 1150, 820, inn(b), -14, 0, 3, cl(b * 8))
    if c >= 0: ptxt(g, word('0小節', 420, (255, 214, 50), (120, 10, 20), (255, 60, 40)), 1060, 800, inn(c) * (1 + .02 * math.sin(ts * 9)), -8, 0, -5, cl(c * 8)); ptxt(g, word('テーマ曲', 170), 620, 230, 1, 14, 0, -4)
    hud(g, ts, '議題：宿題が、まにあわない'); ct.note(g, '※学級裁判のパロディです（絵・法廷は自作）'); return g
def ctm0(t, ev, arg):  # めたん：本物も、そうだった → 0小節 → 20分
    ts = TS(); a, b, c = (E(ev, k) for k in 'abc'); pan = eio(P(t, 0, .45)); cam = around(lerp(1.2, math.pi, pan), 2.15, 1.25, 1.26, .62 * pan, lerp(-9, 3, pan), 1 + .015 * t, 6 * pan); g = mblur(lambda u: C.court(cam, u, 'shock', 'point' if b < 0 else 'secret', 'M'), ts, 0); hud(g, ts, '議題：宿題が、まにあわない')
    if b < 0:
        quad(g, cv2.resize(raw('s0'), (960, 540)), [(x + (1 - eo(P(t, .2, .3))) * 1100, y) for x, y in ((960, 190), (1830, 130), (1800, 640), (990, 670))], PK, 14)
        if a >= 0: ptxt(g, word('本物も、そうだった！', 116, YEL), 1240, 820, inn(a), -10, 0, -3, cl(a * 8))
        ct.note(g, '画像：公式ストアより　©Spike Chunsoft Co., Ltd.')
    else:
        ptxt(g, word('締め切り 当日', 130), 1290, 200, inn(b), -12, 0, -3, cl(b * 8)); ptxt(g, word('0小節', 230, R3), 1290, 410, inn(b - .5) if b > .5 else 0, -12, 0, -3)
        if c >= 0: speed(g, ts, GOLD, .5 * (1 - P(c, .4, .5))); ptxt(g, word('20分で 完成', 178, YEL, (90, 10, 40), (255, 60, 140)), 1230, 760, inn(c), -10, 0, -4, cl(c * 8)); ptxt(g, word('↓', 110), 1290, 580, inn(c), -8)
    return g
def title(t, ev, arg):
    g = scr('s0', t, .34, (.5, .4, 1.0, 1.1), blur=7).copy(); stripes(g, 60, 130, 70, (120, 16, 70)); k = eo(P(t, .0, .35)); quad(g, cv2.resize(raw('mk3')[:, 260:1660], (840, 648)), [(x + 900 * (1 - k), y) for x, y in ((1120, 190), (1880, 120), (1850, 860), (1080, 900))], PK, 16)
    band(g, 150, 290, 40, BLK, .95, -10, 1240)
    for s, fn, px, c, x, y, d in (('ダンガンロンパの テーマ曲', 'gothic', 84, WHITE, 590, 208, .1), ('締め切り当日', 'gothic', 160, YEL, 600, 410, .5), ('20分で作られた', 'mincho', 150, R3, 600, 640, .95)): slam(g, txt(s, fn, px, c, INK if y > 300 else None, 26 if y > 300 else 0, (0, 0, 0) if y > 300 else None), x, y, P(t, d, .2), -2.5)
    cap(g); return g
# ---------- 時間割の札 ----------
def ctp(t, ev, arg):
    n, s, im = arg.split('|')[:3]; g = grad((40, 10, 34), (10, 6, 14)).copy(); q = eo(P(t, 0, .25)); a = cv2.resize(raw(im), (1200, 675)); quad(g, a, [(x + 1300 * (1 - q), y) for x, y in ((900, 90), (2040, 20), (1960, 960), (760, 1010))], PK, 18)
    band(g, 330, 700, 90, BLK, .97, -10, 1320); stripes(g, 700, 736, 90, PK); put(g, txt(f'{n}時間目', 'gothic', 92, WHITE, PK, 18), 330, 330, back(P(t, .12, .25)), -2.7); slam(g, txt(s, 'mincho', 210 if len(s) < 5 else 160 if len(s) < 7 else 144, YEL, INK, 26, (0, 0, 0)), 640, 500, P(t, .32, .2), -2.7); cap(g); return g
# ---------- 1時間目 ----------
def meishi(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's0'); head(g, '雑誌への 説明会', back(P(t, .05, .25)))
    f = shape('msi', 940, 540, lambda c: (c.rectangle(8, 8, 924, 524), fill(c, (252, 250, 246), 1, INK, 12), c.rectangle(8, 8, 40, 524), fill(c, PK)))
    q = back(P(t, .1, .3)); put(g, f, 950, 510, q, -3); put(g, txt('作曲家', 'gothic', 60, (90, 86, 100)), 820, 370, q, -3); put(g, txt('高田 雅史', 'mincho', 140, INK), 970, 490, q, -3)
    if a >= 0: put(g, txt('作った曲（ダンガンロンパ）：', 'round', 40, (90, 86, 100)), 880, 640, back(P(a, 0, .25)), -3); slam(g, txt('0曲', 'gothic', 130, R3, WHITE, 12), 1270, 610, P(a, .1, .2), -8)
    if b >= 0: slam(g, stamp('ちゃんとした人', RED, 120), 960, 730, P(b, 0, .2), -6)
    put(g, txt('※名刺は、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 60, ax=0); cap(g); return g
def sayc(t, ev, arg):  # 発言
    im, q, src = arg.split('|')[:3]; g = scr(im, t, .5, (.5, .45, 1.05, 1.15)).copy(); band(g, 170, 720, 60, BLK, .80); stripes(g, 720, 748, 60, PK); stripes(g, 142, 170, 60, PK); ls = q.split('^'); n = len(ls); px = 122
    for i, l in enumerate(ls): p = P(t, .08 + i * .28, .25); put(g, txt(l, 'mincho', px, WHITE, INK, 16, (0, 0, 0)), 960, 415 + (i - (n - 1) / 2) * px * 1.3 + 22 * (1 - eo(p)), 1, -1.8, p)
    put(g, txt(src, 'round', 34, (240, 236, 250), INK, 7), 960, 800, 1, -1.8, P(t, .4, .3)); cap(g); return g
def hatchu(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's1'); q = back(P(t, .05, .3)); put(g, shape('hcu', 1120, 760, lambda c: (c.rectangle(8, 8, 1104, 744), fill(c, (252, 248, 238), 1, INK, 12), [(c.rectangle(90, 280 + i * 74, 940, 4), fill(c, (200, 190, 200))) for i in range(6)])), 960, 460, q, -2); put(g, txt('曲の 注文書', 'mincho', 100, INK), 950, 190, q, -2)
    if b >= 0: s = 'ノリノリの 感じで'; n = int(len(s) * P(b, 0, .9) + .99); put(g, txt(s[:n], 'pop', 106, R3), 480, 345, 1, -2, ax=0)
    if a >= 0 and b < 0: put(g, txt('（たった一行）', 'round', 60, (120, 110, 130)), 960, 480, back(P(a, 0, .25)), -2)
    if b > 1.2: put(g, txt('以上！', 'gothic', 130, INK), 1240, 700, back(P(b, 1.2, .25)), -6)
    put(g, txt('※注文書は、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 60, ax=0); return g
def prow(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's1', .4); head(g, '高田さんの 考え', back(P(t, .05, .25)))
    if a >= 0: put(g, txt('プロレスっぽい曲は', 'gothic', 136, WHITE, INK, 22, (0, 0, 0)), 960, 360, back(P(a, 0, .25)), -2)
    if b >= 0: slam(g, txt('どんなゲームにも', 'gothic', 160, YEL, INK, 26, (0, 0, 0)), 960, 540, P(b, 0, .2), -2); slam(g, txt('合う！', 'mincho', 210, R3, INK, 30, (0, 0, 0)), 960, 735, P(b, .5, .2), -4)
    cap(g); return g
def ctring(t, ev, arg):  # 法廷に、ずんだもん入場
    ts = TS(); a, b = E(ev, 'a'), E(ev, 'b')
    if arg.startswith('0'):
        k = b if b >= 0 else 0; y = math.pi; cam = around(y, lerp(3.2, 2.2, eio(P(t, 0, 2.2))), 1.5, 1.24, .5, 4 - 2 * t, 1, 14 - 6 * t) if b < 0 else Cam((math.sin(.9 - .5 * k) * 1.0, 1.0 + .3 * k, -1.4 + .5 * k), (0, 1.35, RS + .4), -7 + 5 * k, .92); g = C.court(cam, ts, 'smug', 'wow', 'M' if b < 0 else 'Z')
        if a >= 0 and b < 0: ptxt(g, word('赤コーナー！', 220, WHITE, (110, 0, 20), (255, 40, 60)), 1200, 760, inn(a), -12, 0, -5, cl(a * 8))
        if b >= 0: speed(g, ts, GOLD, .4); ptxt(g, word('ずんだの国から', 170, YEL), 660, 250, inn(b), 16, 0, -5, cl(b * 8)); ptxt(g, word('やってきた！', 190), 1240, 840, inn(b - .5) if b > .5 else 0, -14, 0, 4)
    else:
        bt = 60 / 126; h = abs(math.sin(math.pi * t / bt)); cam = ct.look('Z', t, 2.3 - .12 * t, .85, 1.32, 0, 6 * math.sin(t * 1.3), 1, -30 + 14 * t); g = C.court(cam, ts, 'banzai' if t < 1.9 else 'smug', 'wow', 'Z', dict(dy=.10 * h)); speed(g, ts, (150, 255, 90), .45)
        for i in range(5): x = 200 + i * 380; put(g, shape('fire', 200, 420, lambda c: (c.move_to(100, 410), c.curve_to(-10, 330, 40, 220, 80, 170), c.curve_to(90, 120, 90, 60, 110, 10), c.curve_to(120, 120, 200, 200, 170, 320), c.curve_to(160, 380, 130, 400, 100, 410), fill(c, (170, 230, 60), .95), c.move_to(100, 405), c.curve_to(50, 350, 70, 280, 100, 220), c.curve_to(120, 290, 150, 340, 100, 405), fill(c, (255, 255, 190)))), x, 1090, .8 + .35 * h + .15 * math.sin(ts * 13 + i), 0, .9, ay=1.)
        s = 'ずんだもん'; [ptxt(g, word(c, 270, YEL, (20, 70, 20), (120, 255, 60)), 340 + i * 310, 250 + 26 * math.sin(ts * 7 + i), inn(t - .22 * i, .18) if t > .22 * i else 0, 0, 0, -4) for i, c in enumerate(s)]
        t > 1.9 and ptxt(g, word('枝豆の妖精 ／ ??cm ??kg', 88), 960, 930, inn(t - 1.9), 0, 0, -2)
    hud(g, ts, '試合：裁判に、プロレスの曲は合うのか'); lnote(g, '※パロディです。曲・絵・法廷は、すべて自作'); return g
# ---------- 2時間目 ----------
def tenkin(t, ev, arg):  # まじめな曲：おしおき → 裁判の前へ
    a, b, c, d = (E(ev, k) for k in 'abcd'); g = dkbg(t, 'mk1')
    for x, im, s in ((560, 'mk2', 'おしおき'), (1270, 's8', '学級裁判の前')): 
        if x == 560 or c >= 0: q = back(P(t if x == 560 else c, 0, .3)); put(g, panel(im, (.08, .08, .92, .92), 580, 370, PK if x == 560 else LIME, 12), x, 370, q, -2); put(g, txt(s, 'gothic', 68, WHITE, INK, 15, (0, 0, 0)), x, 142, q, -2)
    disc = lambda s, col: shape(('nt', s), 420, 230, lambda k: (rrect(k, 10, 10, 400, 210, 34), fill(k, col, 1, INK, 12)))
    if a >= 0: m = eio(P(c, .0, .7)) if c >= 0 else eio(P(b, .1, .3)) * .0; x = lerp(560, 1270, m); y = 640 - 90 * math.sin(math.pi * m); put(g, disc('まじめ', (226, 226, 238)), x, y, back(P(a, 0, .3)), -3 + 6 * m); put(g, txt('まじめな^曲', 'mincho', 80, INK), x, y, back(P(a, 0, .3)), -3 + 6 * m)
    if b >= 0 and c < 0: slam(g, txt('悪ふざけに^したい！', 'pop', 118, YEL, INK, 24, (0, 0, 0)), 1250, 480, P(b, 0, .2), -5); slam(g, stamp('変更', RED, 130), 680, 700, P(b, .35, .2), -12)
    if c >= 0: put(g, disc('悪ふざけ', (255, 150, 200)), 560, 640 + 400 * (1 - eo(P(c, .4, .35))), 1, 3); put(g, txt('悪ふざけの^曲', 'pop', 66, INK), 560, 640 + 400 * (1 - eo(P(c, .4, .35))), 1, 3); put(g, txt('→', 'gothic', 150, YEL, INK, 22), 916, 370, back(P(c, .1, .25)))
    if d >= 0: slam(g, stamp('転勤', (30, 150, 70), 130), 1450, 740, P(d, 0, .2), -10)
    cap(g); return g
# ---------- 3時間目 ----------
def gosen(t, ev, arg):  # まっしろの楽譜
    z_, n = E(ev, 'z'), E(ev, 'n'); g = dkbg(t, 's8', .2); q = back(P(t, 0, .3)); put(g, shape('gs', 1240, 800, lambda c: (c.rectangle(8, 8, 1224, 784), fill(c, (253, 251, 244), 1, INK, 12), [(c.rectangle(80, 200 + k * 190 + i * 22, 1080, 3), fill(c, (90, 86, 100))) for k in range(3) for i in range(5)], [(c.rectangle(x, 200 + k * 190, 4, 90), fill(c, (90, 86, 100))) for k in range(3) for x in (80, 350, 620, 890, 1158)])), 960, 450, q, -1.5); put(g, txt('テーマ曲', 'mincho', 90, INK), 950, 150, q, -1.5)
    if z_ >= 0: slam(g, txt('0小節', 'gothic', 330, R3, WHITE, 26, (0, 0, 0)), 960, 470, P(z_, 0, .2), -6)
    if n >= 0: put(g, shape('hs', 480, 260, lambda c: (c.rectangle(6, 6, 468, 248), fill(c, (255, 240, 130), 1, INK, 8))), 1330, 730, back(P(n, 0, .3)), 6); put(g, txt('夏休みの日記^8月31日 はれ', 'pop', 56, INK), 1330, 730, back(P(n, 0, .3)), 6)
    put(g, txt('※楽譜は、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 60, ax=0); return g
def koe(t, ev, arg, im='s0'):  # 決まっていたこと：名前を言う
    a = E(ev, 'a'); g = dkbg(t, im, .4); head(g, '決まっていた事' if arg != '2' else '『ダンガンロンパ』の 切り口', back(P(t, .05, .25)), YEL, 84 if arg != '2' else 72)
    if a < 0: put(g, txt('1つだけ' if arg != '2' else '…？', 'gothic', 260, WHITE, INK, 34, (0, 0, 0)), 960, 480, back(P(t, .3, .3)), -3)
    else:
        put(g, shape('mega', 420, 360, lambda c: (poly(c, [(30, 130), (150, 130), (390, 20), (390, 340), (150, 230), (30, 230)]), fill(c, PK, 1, INK, 14), c.rectangle(90, 230, 60, 110), fill(c, (90, 86, 100), 1, INK, 12))), 540, 480, back(P(a, 0, .25)) * (1 + .03 * math.sin(a * 30) * (a < 1.4)), -8)
        slam(g, txt('「ダンガン^ロンパ！」', 'gothic', 176, YEL, INK, 30, (0, 0, 0)), 1200, 470, P(a, .05, .2), -4); put(g, txt('と、曲の中で言う', 'gothic', 84, WHITE, INK, 18, (0, 0, 0)), 1080, 760, back(P(a, .7, .3)), -2)
    cap(g); return g
def koe2(t, ev, arg): return koe(t, ev, '2', 'cast')
def senkyo(t, ev, arg):  # 選挙カー（自作）
    a = E(ev, 'a'); ts = TS(); g = grad((150, 214, 250), (226, 246, 255)).copy()
    for i in range(9): x = (i * 300 - ts * 330) % 2700 - 300; h = 260 + (i * 97) % 220; cv2.rectangle(g, (int(x), 800 - h), (int(x + 220), 800), ((200, 170, 150), (214, 190, 170), (190, 180, 176))[i % 3], -1); [cv2.rectangle(g, (int(x + 30 + 90 * j), 830 - h + 80 * k), (int(x + 80 + 90 * j), 875 - h + 80 * k), (250, 236, 220), -1) for j in range(2) for k in range(int((h - 60) // 80))]
    cv2.rectangle(g, (0, 800), (W, H), (120, 112, 110), -1); [cv2.rectangle(g, (int((i * 260 - ts * 900) % 2340 - 260), 930), (int((i * 260 - ts * 900) % 2340 - 110), 946), (240, 240, 240), -1) for i in range(9)]
    by = 5 * math.sin(ts * 16); x0 = 960 - 300 * (1 - eo(P(t, 0, .4))); it = C.RM.its[C.RM.idx[C.FR]]; m = C.RM.mouth[C.FR]; m = m if it['vs'] <= ts < it['vs'] + it['dur'] else 'h'; put(g, C.RM.chara('Z', 'banzai' if a < 0 else 'happy', m, 0), x0 - 40, 70 + by - 8 * abs(math.sin(ts * 8)), .62, 0, 1, ay=0.)
    car = shape('skc', 1300, 560, lambda c: (rrect(c, 40, 150, 1220, 300, 50), fill(c, (250, 250, 250), 1, INK, 14), poly(c, [(980, 160), (1160, 160), (1250, 300), (980, 300)]), fill(c, (130, 200, 236), 1, INK, 12), c.rectangle(200, 60, 640, 100), fill(c, (120, 200, 60), 1, INK, 12), [(poly(c, [(150 + i * 640, 40), (210 + i * 640, 80), (210 + i * 640, 130), (150 + i * 640, 170)]), fill(c, (220, 220, 230), 1, INK, 10)) for i in range(2)], [(c.arc(x, 450, 82, 0, 7), fill(c, (40, 40, 48), 1, INK, 10), c.arc(x, 450, 36, 0, 7), fill(c, (210, 210, 220))) for x in (270, 1010)])); put(g, car, x0, 640 + by)
    put(g, txt('ずんだもん', 'gothic', 78, WHITE, INK, 10), x0 - 130, 472 + by); put(g, txt('ずんだもん を よろしく！', 'gothic', 72, R3), x0 - 120, 655 + by)
    if a >= 0:
        for i, (x, y, s, d) in enumerate(((430, 210, 'ずんだもん！', 0), (1480, 230, 'ずんだもん を！', .9), (1500, 420, 'よろしくなのだ〜！', 1.5))): put(g, txt(s, 'pop', 92, YEL, INK, 20, (0, 0, 0)), x, y, back(P(a, d, .25)) * (1 + .03 * math.sin(ts * 12 + i)), (-6, 5, 3)[i]) if a > d else None
    put(g, txt('※政党や候補者とは関係のない、ずんだの宣伝です', 'round', 28, WHITE, INK, 6), 14, 60, ax=0); return g
TR = (('声', '「ダンガンロンパ」', PK), ('伴奏', '', (90, 170, 255)), ('メロディー', '', YEL))
def wavebar(key, n, seed): return memo(('wv', key, n), lambda: (np.random.default_rng(seed).uniform(.25, 1, n) * (np.abs(np.sin(np.arange(n) * .37 + seed)) * .6 + .4)))
def lane(g, i, name, col, q, fillk, s='', act=0, lv=None, y0=250, dy=190):  # 録音の3つの段
    y = y0 + i * dy; put(g, shape(('ln', col, act), 1200, 168, lambda c: (rrect(c, 8, 8, 1184, 152, 22), fill(c, (30, 22, 40), .95, col if act else (110, 100, 124), 9 if act else 6), rrect(c, 22, 22, 230, 124, 14), fill(c, col))), 960, y, q); put(g, txt(name, 'gothic', 72 if len(name) < 3 else 44, INK), 497, y, q)
    if fillk > 0 and q > .95:
        w = wavebar(name, 60, i + 3); n = int(60 * fillk)
        for j in range(n): h = 56 * w[j] * (lv if lv is not None and j > n - 5 else 1); x = 645 + j * 15; cv2.rectangle(g, (x, int(y - h)), (x + 8, int(y + h)), col[::-1], -1)
    if s: put(g, txt(s, 'gothic', 76, WHITE, INK, 16), 1090, y, q)
def trk(t, ev, arg):  # 作った順番
    a, b, n, r, c = (E(ev, k) for k in 'abnrc'); g = dkbg(t, 's2', .35); head(g, 'テーマ曲の 作り方', back(P(t, .0, .25))); lane(g, 0, *TR[0][::2], 1, 1, TR[0][1], 0, None, 300)
    lane(g, 1, *TR[1][::2], back(P(b, 0, .25)), P(b, .2, .8), '伴奏だけ' if b < 1.6 or 1 else '', b >= 0 and n < 0, None, 300) if b >= 0 else None
    if n >= 0 or b > 1.3: lane(g, 2, *TR[2][::2], back(P(b, 1.3, .25)), P(c, 0, .4) if c >= 0 else 0, '' if n < 0 else 'なし！' if r < 0 else '録音中…' if c < 0 else '生まれた！', r >= 0, None, 300)
    if r >= 0 and (r * 2 % 1 < .6): cv2.circle(g, (1500, 210), 26, (60, 60, 240), -1, cv2.LINE_AA); put(g, txt('REC', 'gothic', 58, R3, INK, 12), 1420, 210)
    if c >= 0: speed(g, TS(), GOLD, .45 * (1 - P(c, .4, .5)), .5, .62)
    cap(g); return g
def t20(t, ev, arg):  # 20分タイマー → 完成 → カップめん6個分
    d, u = E(ev, 'd'), E(ev, 'u'); g = dkbg(t, 's0', .3); s = int(1200 * P(t, .1, 1.1)); X = 960 if u < 0 else 500
    if u < 0: put(g, txt('締め切り 当日', 'gothic', 90, WHITE, INK, 18), 960, 130, back(P(t, 0, .25)), -2)
    put(g, shape('tmr', 900, 420, lambda c: (rrect(c, 10, 10, 880, 400, 60), fill(c, BLK, 1, PK, 16))), X, 430, (1 if u < 0 else .74) * back(P(t, 0, .25))); put(g, txt(f'{s // 60:02d}:{s % 60:02d}', 'dot', 300, LIME if d < 0 else YEL), X, 425, 1 if u < 0 else .74)
    if d >= 0: slam(g, stamp('完成', RED, 190), X + (300 if u < 0 else 160), 620, P(d, 0, .2), -10)
    if u >= 0:
        for i in range(6): put(g, shape('cup', 220, 250, lambda c: (poly(c, [(24, 40), (196, 40), (168, 236), (52, 236)]), fill(c, (250, 246, 236), 1, INK, 10), poly(c, [(33, 100), (187, 100), (176, 176), (44, 176)]), fill(c, R3), c.rectangle(14, 20, 192, 28), fill(c, (255, 255, 255), 1, INK, 9))), 1010 + (i % 3) * 220, 300 + (i // 3) * 280, back(P(u, .08 * i, .25))); put(g, txt('3分', 'gothic', 50, WHITE), 1010 + (i % 3) * 220, 313 + (i // 3) * 280, back(P(u, .08 * i, .25)))
        put(g, txt('3分 × 6個 ＝ 18分', 'gothic', 72, YEL, INK, 16), 1230, 770, back(P(u, .6, .3)))
    cap(g); return g
# ---------- 4時間目：実習 ----------
def loud(n):
    def mk(): a = np.frombuffer(_sp.run(['ffmpeg', '-v', 'error', '-i', f'se/own28_{n}.mp3', '-f', 'f32le', '-ac', '1', '-ar', '12000', '-'], capture_output=True).stdout, np.float32); k = 12000 // FPS; a = a[:len(a) // k * k].reshape(-1, k); r = np.sqrt((a ** 2).mean(1)); return r / r.max()
    return memo(('ld', n), mk)
def trz(t, ev, arg):
    k = arg[:1]; done = {'0': 0, '1': 0, '2': 1, '3': 2}[k]; done = {'a': 1, 'b': 2, 'c': 2}.get(arg[1:2], done); g = dkbg(t, None); head(g, 'ずんだもんの テーマ曲', back(P(t, 0, .25)) if arg == '0' else 1, LIME); nm = {1: ('name', 3.6), 2: ('oke', 3.6), 3: ('bad', 2.4)}.get(int(k)); lv = None
    if nm: l = loud(nm[0]); f = int(t * FPS); lv = float(l[f]) if f < len(l) else 0
    for i, (n, _, c) in enumerate(TR):
        fk = 1 if i < done else 0; act = int(k) == i + 1; fk = P(t, 0, nm[1]) if act else fk
        if arg == '0c' and i == 2: fk = 0
        lane(g, i, n, c, 1 if arg != '0' else back(P(t, .1 * i, .25)), fk, 'ボツ' if arg == '0c' and i == 2 else '', act, .4 + lv if act else None, 300)
    if k == '1':
        bt = 60 / 132
        for s, a, x, y in (('ず', 0, 760, 300), ('ず', .5 * bt, 900, 330), ('ず', bt, 1040, 300), ('ずんだもん！', 2 * bt, 1080, 470), ('ずんだ！', 5 * bt, 820, 640), ('なのだ！', 6.5 * bt, 1230, 720)):
            if t > a: put(g, txt(s, 'pop', 190 if len(s) < 2 else 170, YEL, INK, 28, (0, 0, 0)), x, y, back(P(t, a, .16)) * (1 + .12 * lv), (-6, 5, -3, -4, 5, -5)[len(s) % 6], 1 - P(t, a + 1.5, .3))
    if k == '3': 
        for i, a in enumerate((0, .23, .45, .68, 1.0)):
            if t > a: put(g, txt('♪', 'gothic', 150, (R3, YEL, LIME, PK, (90, 170, 255))[i], INK, 20), 700 + i * 170, (560, 470, 740, 420, 680)[i], back(P(t, a, .15)), (20, -30, 45, -20, 60)[i], 1 - P(t, a + 1.0, .4))
    put(g, txt('※曲は、このチャンネルの自作です（ダンガンロンパの曲ではありません）', 'round', 28, WHITE, INK, 6), 14, 60, ax=0); return g
def ctfull(t, ev, arg):  # 完成した曲で、ライブ
    ts = TS(); u = t - .1; bt = 60 / 132; bar = 4 * bt; l = loud('full'); f = int(max(u, 0) * FPS); lv = float(l[f]) if f < len(l) else 0; h = abs(math.sin(math.pi * u / bt)) if u < 4 * bar else 0; fin = u >= 4 * bar; k = int(u // bar)
    cam = [lambda: ct.look('Z', t, 2.6 - .2 * u, 1.2, 1.25, 0, -5 + 3 * u, 1, 24 - 16 * u), lambda: around(math.pi, 2.4, 1.3, 1.2, 0, 4, 1, -20 + 14 * (u - bar)), lambda: ct.look('Z', t, 3.4 - .3 * (u - 2 * bar), 2.3, 1.0, 0, 5, 1, 30 - 26 * (u - 2 * bar)), lambda: ct.look('Z', t, 2.1, .8, 1.35, 0, 7 - 4 * (u - 3 * bar), 1, -24 + 18 * (u - 3 * bar)), lambda: ct.look('Z', t, 2.0 - .1 * (u - 4 * bar), 1.0, 1.3, 0, -3, 1, 6)][min(max(k, 0), 4)]()
    g = C.court(cam, ts, 'banzai' if fin or k == 2 else 'happy' if k != 3 else 'smug', 'wow' if k == 2 else 'smile', 'M' if k == 1 else 'Z', dict(dy=.11 * h, rot=5 * math.sin(math.pi * u / bt)), dict(dy=.08 * h, rot=-4 * math.sin(math.pi * u / bt))); speed(g, ts, (150, 255, 90) if k % 2 == 0 else (255, 120, 190), .16 + .22 * h)
    for s, a, e, x, y, px, c in (('ずんだもん', 0, bar + 2 * bt, 960, 860, 230, YEL), ('ずんだ！', bar + 3 * bt, 2 * bar, 960, 860, 260, LIME), ('ずんだもん', 2 * bar, 3 * bar + 2 * bt, 960, 860, 230, YEL), ('ずんだもーん！', 4 * bar, 99, 960, 850, 250, YEL)):
        if a <= u < e: ptxt(g, word(s, px, c, (20, 50, 20), (120, 255, 60)), x, y, inn(u - a, .16) * (1 + .05 * h), 0, 0, -3, cl((u - a) * 9))
    for i in range(24): hh = int((20 + 150 * lv) * (.35 + .65 * abs(math.sin(i * 1.9 + ts * 9)))); [cv2.rectangle(g, (x, 1080 - hh), (x + 26, 1080), PK[::-1], -1) for x in (i * 82 + 10,)]
    fin and confetti(g, u - 4 * bar, 60); lnote(g, '♪ 『ずんだもんのテーマ』（このチャンネルの自作です）'); return g
# ---------- 5時間目 ----------
def negai(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); g = dkbg(t, 'grid', .28)
    if a >= 0 and c < 0: put(g, bubble(1160, 330, WHITE, INK, 70, .3), 960, 330, back(P(a, 0, .3)) * (1 if b < 0 else .9)); put(g, txt('『ノーモア★ヒーローズ』^みたいな曲が 来るといいな', 'gothic', 80, INK), 960, 300, back(P(a, 0, .3)) * (1 if b < 0 else .9)); put(g, txt('小高さんの 心の中', 'gothic', 56, WHITE, PK, 14), 640, 140, back(P(a, .1, .3)), -3)
    if b >= 0 and c < 0: slam(g, txt('本当に 来た！', 'gothic', 200, YEL, INK, 32, (0, 0, 0)), 960, 680, P(b, 0, .2), -4)
    if c >= 0:
        for i, s in enumerate(('『ノーモア★ヒーローズ』の曲', '『ダンガンロンパ』の曲')): y = 200 + i * 170; put(g, txt(s, 'gothic', 92, WHITE, INK, 20, (0, 0, 0)), 960, y, back(P(c, .1 * i, .25)), -1.5)
        slam(g, txt('どっちも 高田さん', 'gothic', 176, YEL, INK, 30, (0, 0, 0)), 960, 610, P(c, .45, .2), -4)
    cap(g, '画像：『ダンガンロンパ』公式映像より　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'); return g
def ramen(t, ev, arg):
    a = E(ev, 'a'); ts = TS(); g = spin(memo('rmb', lambda: burst_((255, 206, 120), (255, 226, 160))), t * 7).copy()
    def f(c):
        c.move_to(60, 250); c.curve_to(90, 560, 250, 620, 320, 640); c.line_to(680, 640); c.curve_to(750, 620, 910, 560, 940, 250); c.close_path(); fill(c, (214, 40, 50), 1, INK, 16); c.save(); c.translate(500, 250); c.scale(1, .32); c.arc(0, 0, 445, 0, 7); c.restore(); fill(c, (250, 244, 232), 1, INK, 16); c.save(); c.translate(500, 256); c.scale(1, .30); c.arc(0, 0, 400, 0, 7); c.restore(); fill(c, (214, 150, 70))
        for i in range(9): c.move_to(190 + i * 66, 262); c.curve_to(230 + i * 66, 220, 250 + i * 66, 300, 290 + i * 66, 250); rgb(c, (255, 226, 130)); c.set_line_width(20); c.stroke()
        for x, y in ((340, 210), (640, 230)): c.save(); c.translate(x, y); c.scale(1, .5); c.arc(0, 0, 80, 0, 7); c.restore(); fill(c, (255, 250, 240), 1, INK, 8); c.save(); c.translate(x, y); c.scale(1, .5); c.arc(0, 0, 36, 0, 7); c.restore(); fill(c, (255, 176, 60))
        c.rectangle(720, 60, 120, 170); fill(c, (30, 70, 40), 1, INK, 8)
    q = back(P(t, .0, .3)) if a < 0 else 1; put(g, shape('rmn', 1000, 680, f), 960, 520 + (260 * (1 - eo(P(a, 0, .2))) if a >= 0 else 0) * 0, q); [put(g, txt('〜', 'pop', 120, WHITE, None), 800 + i * 160, 170 + 20 * math.sin(ts * 3 + i), 1, 90, .8) for i in range(3)]
    put(g, txt('ラーメン屋さんに 行ったら…' if a < 0 else 'ラーメンが 出てきた', 'gothic', 104, WHITE, INK, 22, (0, 0, 0)), 900, 130, back(P(t if a < 0 else a, 0, .25)), -2); a >= 0 and slam(g, txt('ふつう！', 'gothic', 220, R3, WHITE, 26, (0, 0, 0)), 1130, 640, P(a, .5, .2), -8); return g
def hikaku(t, ev, arg):  # 20分 と 1か月（時間の比は 1:2160）
    a, b, c = (E(ev, k) for k in 'abc'); g = dkbg(t, 's3', .28); L_ = 1180
    for i, (s, n, y) in enumerate((('『ダンガンロンパ』', '20分', 270), ('『レインコード』', '約1か月', 590))):
        v = (a, b)[i]
        if v < 0: continue
        put(g, txt(s, 'gothic', 66, WHITE, INK, 15), 370, y - 86, back(P(v, 0, .25)), ax=0); put(g, txt(n, 'gothic', 124, (LIME, R3)[i], INK, 22, (0, 0, 0)), 1550, y - 96, back(P(v, .1 + .6 * i, .25)), ax=1); cv2.rectangle(g, (370, y), (370 + L_, y + 84), (60, 44, 58), -1); cv2.rectangle(g, (370, y), (370 + L_, y + 84), (140, 120, 140), 4)
        if i: x = int(L_ * eio(P(v, .1, .9))); cv2.rectangle(g, (374, y + 4), (370 + max(x - 4, 5), y + 80), R3[::-1], -1)
        else: cv2.rectangle(g, (374, y + 4), (377, y + 80), LIME[::-1], -1)
    if c >= 0: ring(g, 376, 312, 74, c, YEL, 12); put(g, txt('← 20分、ここ', 'gothic', 70, YEL, INK, 16), 470, 312, back(P(c, .2, .25)), ax=0)
    cap(g, '画像：『ダンガンロンパ』公式ストアより　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'); return g
def nen(t, ev, arg):  # 20分 → 16年
    a, b = E(ev, 'a'), E(ev, 'b'); g = vig(scr('s0', t, .42, blur=2), .3).copy(); a >= 0 and (put(g, txt('作った時間', 'gothic', 70, WHITE, INK, 15), 470, 250, back(P(a, 0, .25))), put(g, txt('20分', 'gothic', 176, LIME, INK, 28, (0, 0, 0)), 470, 420, back(P(a, .1, .25)), -3))
    if b >= 0: n = min(16, int(16 * P(b, 0, 1.25) + .01)); put(g, txt('→', 'gothic', 150, WHITE, INK, 24), 845, 420, back(P(b, 0, .2))); put(g, txt('愛された時間', 'gothic', 70, WHITE, INK, 15), 1310, 200, back(P(b, 0, .25))); put(g, txt(f'{n}年', 'gothic', 270, YEL, INK, 36, (0, 0, 0)), 1290, 430, 1 + (.12 * math.exp(-5 * (b - 1.25)) if b > 1.25 else .03 * math.sin(b * 40)), -3); b > 1.25 and (confetti(g, b - 1.25, 50), put(g, txt('2010年 → 2026年', 'round', 54, WHITE, INK, 12), 1310, 660, back(P(b, 1.4, .3))))
    cap(g); return g
# ---------- 締め切り ----------
def kansou(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = grad((70, 96, 60), (28, 40, 26)).copy(); q = back(P(t, 0, .3)); put(g, shape('gk', 1120, 800, lambda c: (c.rectangle(8, 8, 1104, 784), fill(c, (255, 252, 242), 1, INK, 12), [(c.rectangle(70 + i * 70, 210 + j * 90, 62, 62), rgb(c, (190, 120, 90)), c.set_line_width(3), c.stroke()) for i in range(14) for j in range(6)])), 960, 450, q, -1.5)
    put(g, txt('宿題：？？？？' if a < 0 else '宿題：読書感想文', 'gothic', 88, INK if a < 0 else R3), 950, 140, q if a < 0 else back(P(a, 0, .2)) * 1.05, -1.5); put(g, txt('名前 ずんだもん', 'round', 40, INK), 1330, 218, q, -1.5)
    if b >= 0: slam(g, txt('0文字', 'gothic', 360, R3, WHITE, 28, (0, 0, 0)), 960, 510, P(b, 0, .2), -7); b > .9 and slam(g, stamp('再提出', RED, 170), 1320, 730, P(b, .9, .2), -12)
    return g
def ask(t, ev, arg):
    g = vig(scr('tri', t, .45, blur=3), .4).copy(); band(g, 110, 480, 60, BLK, .86); stripes(g, 480, 508, 60, PK); put(g, txt('あなたの 好きな曲は？', 'gothic', 150, YEL, INK, 26, (0, 0, 0)), 960, 270, back(P(t, .2, .3)), -1.8); put(g, bubble(1000, 190, WHITE, INK, 40, .3), 960, 660, back(P(t, .9, .3))); put(g, txt('コメントで 教えてね', 'gothic', 80, INK), 960, 638, back(P(t, .95, .3))); cap(g); return g
def end(t, ev, arg):
    g = scr('s0', t, .55, (.5, .5, 1.0, 1.06), blur=2); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (170, 20, 90), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 560, WHITE, INK, 40), W / 2, 470, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で^次の授業も とどきます', 'gothic', 44, INK), W / 2, 295, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^画像・映像：©Spike Chunsoft Co., Ltd.^VOICEVOX：ずんだもん／四国めたん^立ち絵：坂本アヒル　音楽：魔王魂・自作^効果音：効果音ラボ・自作', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 540, 1, 0, P(t, .6, .3)); return g
B = {k: wrap(v) for k, v in dict(cttv=cttv, ctz0=ctz0, ctm0=ctm0, ctz=ctz, title=title, ctp=ctp, pg=pg, meishi=meishi, sayc=sayc, hatchu=hatchu, prow=prow, ctring=ctring, tenkin=tenkin, gosen=gosen, koe=koe, koe2=koe2, senkyo=senkyo, trk=trk, t20=t20, trz=trz, ctfull=ctfull, negai=negai, ramen=ramen, hikaku=hikaku, nen=nen, kansou=kansou, ask=ask, end=end).items()}
