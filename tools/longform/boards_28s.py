# ダンガンロンパ「テーマ曲20分」ショート：自作の学級裁判の法廷＋黒とピンクのななめの帯（design_mock2 の DR）
from vkit import *
from court import word, ptxt, speed, burst, shards
import boards_ct as ct
ZSPR = {}; PK, BLK, LIME = (255, 30, 130), (16, 12, 22), (150, 220, 70); inn = lambda v, d=.2: (1.25 - .25 * eo(P(v, 0, d))) if CALM else 2.2 - 1.2 * back(P(v, 0, d), 1.4)
CR = '画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'
def raw(n): return memo(('r28', n), lambda: cv2.imread(f'img/dr1/{n}.jpg'))
def band(g, y0, y1, dy, col, a=1.): blend(g, shape(('vb', y0, y1, dy, col, a), VW, VH, lambda c: (poly(c, [(-10, y0), (1090, y0 - dy), (1090, y1 - dy), (-10, y1)]), fill(c, col, a))), 0, 0)
def stripes(g, y0, y1, dy, col):
    def f(c):
        poly(c, [(-10, y0), (1090, y0 - dy), (1090, y1 - dy), (-10, y1)]); c.clip()
        for x in range(-300, 1400, 64): poly(c, [(x, y1 + 40), (x + 32, y1 + 40), (x + 292, y0 - dy - 60), (x + 260, y0 - dy - 60)]); fill(c, col)
    blend(g, shape(('vs2', y0, y1, dy, col), VW, VH, f), 0, 0)
def quad(g, img, pts, col=PK, lw=16):
    h, w = img.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(pts)); a = cv2.warpPerspective(img, M, (VW, VH), flags=cv2.INTER_AREA); m = np.zeros((VH, VW), np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255, cv2.LINE_AA); m3 = cv2.merge([m] * 3); g[:] = cv2.add(cv2.multiply(a, m3, scale=1 / 255.), cv2.multiply(g, 255 - m3, scale=1 / 255.)); cv2.polylines(g, [np.int32(pts)], True, INK[::-1], lw + 14, cv2.LINE_AA); cv2.polylines(g, [np.int32(pts)], True, col[::-1], lw, cv2.LINE_AA)
def cut(n, bx, w, h): return memo(('ct_', n, bx, w, h), lambda: (lambda a: (lambda b, k: cv2.resize(b, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC))(a, max(w / a.shape[1], h / a.shape[0]))[:h, :w].copy())(raw(n)[int(bx[1] * raw(n).shape[0]):int(bx[3] * raw(n).shape[0]), int(bx[0] * raw(n).shape[1]):int(bx[2] * raw(n).shape[1])]))
def court(t, seed=0, dim=1., who='', ez='normal', em='normal', cam=None): cam = cam or C.around(1.9 + seed + .05 * t, 2.8, 1.8, 1.25, 0, -6, 1, 10); g = np.ascontiguousarray(C.court(cam, TS(), ez, em, who)); return cv2.convertScaleAbs(g, alpha=dim) if dim < 1 else g
def hdr(g, s, q=1, col=WHITE, px=112, no=None):
    band(g, 70, 236, 50, BLK); stripes(g, 236, 264, 50, PK); s_ = txt(s, 'gothic', px, col); z = min(1, 1000 / s_.shape[1]); put(g, s_, VW / 2, 128, z * q, -2.6)
def big(g, s, x, y, q, px, col=WHITE, fn='gothic', rot=-3, st=INK, sw=None): put(g, txt(s, fn, px, col, st, sw or max(14, px // 7), (0, 0, 0)), x, y, q, rot)
def sub(g):  # 裁判の字幕：黒いななめの帯、名札つき
    it = cur(); ts = TS()
    if not it['text'] or ts < it['vs'] - .1: return
    e = eo((ts - it['vs'] + .1) / .14); z = it['who'] == 'Z'; nc = (110, 180, 60) if z else (225, 60, 140); a, n = subimg(it, 'maru', 86, 1000, {'w': WHITE, 'y': YEL, 'r': R3}, BLK, 6); y0 = 1395
    band(g, y0, y0 + 262, 36, BLK, .95); stripes(g, y0 + 262, y0 + 290, 36, PK); band(g, y0 - 66, y0, 36, nc); put(g, txt('ずんだもん' if z else '四国めたん', 'round', 46, WHITE), 170, y0 - 40, 1, -1.9); put(g, a, VW / 2 + 40 * (1 - e), y0 + 112, 1, -1.9, e)
def cr(g): put(g, txt(CR, 'round', 24, (230, 230, 240), INK, 5), 20, 1885, ax=0)
# ---------- 場面 ----------
def ctop(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 0, .7); speed(g, TS(), PK, .4, .5, .45)
    if a < 0: quad(g, cut('mk3', (.14, 0, .86, 1), 900, 700), [(70, 560), (1030, 470), (990, 1240), (120, 1300)]); band(g, 90, 270, 60, BLK); band(g, 270, 500, 60, PK); stripes(g, 500, 530, 60, WHITE); big(g, 'ダンガンロンパの', VW / 2, 146, 1, 104, WHITE, 'gothic', -3, BLK, 2); big(g, '【テーマ曲】は', VW / 2, 355, 1, 156)
    else: speed(g, TS(), WHITE, .5 * (1 - P(a, .3, .5))); band(g, 90, 270, 60, BLK); big(g, '締め切り 当日まで', VW / 2, 146, 1, 104, YEL, 'gothic', -3, BLK, 2); ptxt(g, word('0', 760, (255, 214, 50), (120, 10, 20), (255, 60, 40)), VW / 2, 640, inn(a), -8, 0, -6); ptxt(g, word('小節', 330, WHITE, (24, 6, 34), (255, 30, 90)), VW / 2 + 60, 1130, inn(a - .12) if a > .12 else 0, 8, 0, -5)
    return g
def ctz(t, ev, arg):  # 法廷のずんだもん＋飛ぶ言葉
    e, s = arg.split('|')[:2]; q = eo(P(t, 0, .3)); cam = ct.look('Z', t, lerp(2.9, 2.35, q), 1.15, 1.06, 0, {'panic': 6, 'hip': -4, 'shock': -7, 'smug': 4}[e], 1, lerp(24, -8, q) - 5 * t); g = court(t, 0, 1, 'Z', e, 'normal', cam); speed(g, TS(), WHITE if e in ('panic', 'shock') else LIME, .35); px = min(250, int(960 / len(s)) + 10); ptxt(g, word(s, px, YEL, (24, 6, 34), (255, 30, 90)), VW / 2, 300, inn(t), 14, 0, -6); return g
def ctm(t, ev, arg): e, s = arg.split('|')[:2]; cam = ct.look('M', t, 2.4, 1.2, 1.08, 0, 4, 1, 14 - 6 * t); g = court(t, 0, 1, 'M', 'smug', e, cam); ptxt(g, word(s, 230, WHITE, (24, 6, 34), (255, 30, 90)), VW / 2, 300, inn(t - .4) if t > .4 else 0, -12, 0, -5); return g
def ctkoe(t, ev, arg):
    a = E(ev, 'a'); g = court(t, .8, .62); hdr(g, '決まっていた事', back(P(t, 0, .2)))
    if a < 0: big(g, '1つ', VW / 2, 620, back(P(t, .15, .2)), 420, YEL); big(g, 'だけ！', VW / 2, 960, back(P(t, .3, .2)), 200)
    else:
        put(g, shape('mega', 420, 360, lambda c: (poly(c, [(30, 130), (150, 130), (390, 20), (390, 340), (150, 230), (30, 230)]), fill(c, PK, 1, INK, 14), c.rectangle(90, 230, 60, 110), fill(c, (90, 86, 100), 1, INK, 12))), 260, 480, back(P(a, 0, .2)) * (1 + .04 * math.sin(a * 30) * (a < 1.4)), -10); ptxt(g, word('「ダンガン', 200, YEL, (24, 6, 34), (255, 30, 90)), 560, 760, inn(a), 10, 0, -5); ptxt(g, word('ロンパ！」', 200, YEL, (24, 6, 34), (255, 30, 90)), 590, 980, inn(a - .1) if a > .1 else 0, 10, 0, -5); big(g, '名前を言う', VW / 2, 1190, back(P(a, .8, .2)), 130)
    return g
def ctmu(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = court(t, 2, .6); quad(g, cut('s0', (0, 0, 1, 1), 960, 540), [(40, 380), (1050, 320), (1040, 880), (60, 930)]); hdr(g, 'なぜ 名前を言う？', back(P(t, 0, .2)))
    if a >= 0 and b < 0: slam(g, txt('無名', 'mincho', 360, WHITE, (200, 10, 40), 46, (0, 0, 0)), VW / 2 + 40, 1060, P(a, 0, .2), -8)
    if b >= 0: ptxt(g, word('曲で', 170), 300, 1030, inn(b), 12, 0, -5); ptxt(g, word('自己紹介', 240, YEL, (24, 6, 34), (255, 30, 90)), VW / 2, 1190, inn(b - .12) if b > .12 else 0, -10, 0, -5)
    return g
def ctcar(t, ev, arg):  # 選挙カー（自作）
    ts = TS(); g = np.empty((VH, VW, 3), np.uint8); g[:] = (np.linspace(235, 255, VH)[:, None, None] * np.array((1., .88, .66))).astype(np.uint8)
    for i in range(7): x = (i * 260 - ts * 420) % 1820 - 300; h = 380 + (i * 97) % 300; cv2.rectangle(g, (int(x), 1180 - h), (int(x + 210), 1180), ((200, 170, 150), (214, 190, 170), (190, 180, 176))[i % 3], -1); [cv2.rectangle(g, (int(x + 30 + 84 * j), 1220 - h + 86 * k), (int(x + 80 + 84 * j), 1270 - h + 86 * k), (250, 240, 226), -1) for j in range(2) for k in range(int((h - 80) // 86))]
    cv2.rectangle(g, (0, 1180), (VW, VH), (112, 104, 102), -1); by = 6 * math.sin(ts * 17); stand(g, 'Z', 'banzai', 420, 330 + by, .82)
    car = shape('skv', 1060, 560, lambda c: (rrect(c, 30, 150, 1000, 300, 50), fill(c, (250, 250, 250), 1, INK, 14), poly(c, [(800, 160), (930, 160), (1020, 300), (800, 300)]), fill(c, (130, 200, 236), 1, INK, 12), c.rectangle(130, 50, 580, 110), fill(c, (120, 200, 60), 1, INK, 12), [(c.arc(x, 450, 82, 0, 7), fill(c, (40, 40, 48), 1, INK, 10), c.arc(x, 450, 36, 0, 7), fill(c, (210, 210, 220))) for x in (230, 820)])); x0 = VW / 2 - 700 * (1 - eo(P(t, 0, .35))); put(g, car, x0, 1040 + by); put(g, txt('ずんだもん', 'gothic', 88, WHITE, INK, 10), x0 - 110, 866 + by); put(g, txt('よろしくなのだ！', 'gothic', 78, R3), x0 - 100, 1050 + by)
    hdr(g, '選挙カー作戦', back(P(t, 0, .2)), YEL); put(g, txt('※政党などとは関係ありません', 'round', 32, WHITE, INK, 8), 1060, 300, ax=1); return g
TR = (('声', PK), ('伴奏', (90, 170, 255)), ('メロディー', YEL))
def cttrk(t, ev, arg):
    b, n, r, c = (E(ev, k) for k in 'bnrc'); two = arg.startswith('2'); g = court(t, 3, .5); hdr(g, '作り方', back(P(t, 0, .2)) if not two else 1); rec = r >= 0 and r * 2 % 1 < .6
    for i, (s, col) in enumerate(TR):
        q = 1 if two or i == 0 else back(P(b, 0, .2)) if i == 1 else back(P(b, 1.0, .2)); y = 430 + i * 270; act = two and i == 2; put(g, shape(('vln', col, act), 1020, 236, lambda k: (rrect(k, 8, 8, 1004, 220, 26), fill(k, (30, 22, 40), .96, col if act else (120, 110, 134), 10 if act else 6), rrect(k, 24, 24, 300, 188, 16), fill(k, col))), VW / 2, y, q, -1.6); put(g, txt(s, 'gothic', 96 if len(s) < 3 else 54, INK), 204, y + 8, q, -1.6)
        fk = (1 if i < 2 else P(c, 0, .4) if c >= 0 else 0) if two else (1 if i == 0 else P(b, .1, .6) if i == 1 else 0); w = memo(('w', i), lambda: np.random.default_rng(i + 4).uniform(.25, 1, 34)); x0 = 372
        if q > .95: [cv2.rectangle(g, (int(x0 + j * 18), int(y - 86 * w[j] - (j - 9) * .5)), (int(x0 + j * 18 + 10), int(y + 86 * w[j] - (j - 9) * .5)), col[::-1], -1) for j in range(int(34 * fk))]
    if n >= 0 and not two: slam(g, txt('なし！', 'gothic', 190, WHITE, (200, 10, 40), 30, (0, 0, 0)), 690, 965, P(n, 0, .2), -6)
    if two: 
        if c < 0: big(g, '録音中…', 690, 975, 1, 120, R3); rec and cv2.circle(g, (440, 978), 34, (60, 60, 240), -1, cv2.LINE_AA)
        else: speed(g, TS(), YEL, .5 * (1 - P(c, .4, .5)), .6, .5); slam(g, txt('生まれた！', 'gothic', 190, WHITE, (200, 10, 90), 32, (0, 0, 0)), 600, 1130, P(c, 0, .2), -6)
    return g
def ct20(t, ev, arg):
    d = E(ev, 'd'); g = court(t, 4, .55); hdr(g, '締め切り 当日', back(P(t, 0, .2)), YEL); s = int(1200 * P(t, .05, 1.0)); put(g, shape('tmv', 1000, 440, lambda c: (rrect(c, 10, 10, 980, 420, 60), fill(c, BLK, 1, PK, 18))), VW / 2, 640, back(P(t, 0, .2)), -3); put(g, txt(f'{s // 60:02d}:{s % 60:02d}', 'dot', 330, LIME if d < 0 else YEL), VW / 2, 636, back(P(t, 0, .2)), -3)
    if d >= 0: slam(g, txt('完成！', 'mincho', 330, WHITE, (200, 10, 40), 44, (0, 0, 0)), VW / 2, 1060, P(d, 0, .2), -8); speed(g, TS(), YEL, .4 * (1 - P(d, .4, .5)))
    return g
def ctcup(t, ev, arg):
    g = court(t, 5, .5); hdr(g, '3分 × 6個 ＝ 18分', back(P(t, 0, .2)), WHITE, 96); cup = shape('cupv', 300, 340, lambda c: (poly(c, [(30, 56), (270, 56), (232, 324), (68, 324)]), fill(c, (250, 246, 236), 1, INK, 12), poly(c, [(44, 140), (256, 140), (242, 244), (58, 244)]), fill(c, R3), c.rectangle(16, 26, 268, 40), fill(c, WHITE, 1, INK, 11)))
    for i in range(6): q = back(P(t, .1 * i, .22)); x, y = 200 + (i % 3) * 340, 480 + (i // 3) * 340; put(g, cup, x, y, q, (-4, 3, -2, 4, -3, 2)[i]); put(g, txt('3分', 'gothic', 76, WHITE), x, y + 22, q)
    if t > .7: C.RM and stand(g, 'Z', 'panic', 850, 960, .56)
    return g
def ct16(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = court(t, 6, .5); quad(g, cut('tri', (0, 0, 1, 1), 960, 540), [(40, 420), (1050, 350), (1040, 900), (60, 960)], PK); hdr(g, '【20分】で 作った曲', back(P(a, 0, .2)) if a >= 0 else 0) if a >= 0 else None
    if b >= 0: n = min(16, int(16 * P(b, 0, .7) + .01)); ptxt(g, word(f'{n}年', 390, YEL, (120, 10, 60), (255, 30, 130)), VW / 2, 830, inn(b), -8, 0, -6); b > .8 and (big(g, '今も 流れている！', VW / 2, 1170, back(P(b, .8, .2)), 106), confetti(g, b - .8, 40))
    return g
def loud():
    def mk(): import subprocess as sp; a = np.frombuffer(sp.run(['ffmpeg', '-v', 'error', '-i', 'se/own28_short.mp3', '-f', 'f32le', '-ac', '1', '-ar', '12000', '-'], capture_output=True).stdout, np.float32); k = 12000 // FPS; a = a[:len(a) // k * k].reshape(-1, k); r = np.sqrt((a ** 2).mean(1)); return r / r.max()
    return memo('ld', mk)
def ctlive(t, ev, arg):
    ts = TS(); bt = 60 / 132; bar = 4 * bt; h = abs(math.sin(math.pi * t / bt)) if t < 2 * bar else 0; l = loud(); f = int(t * FPS); lv = float(l[f]) if f < len(l) else 0; fin = t >= 2 * bar; k = int(t // bar)
    cam = ct.look('Z', t, 2.6 - .25 * t, 1.1, 1.06, 0, -5 + 5 * t, 1, 24 - 22 * t) if k == 0 else C.around(math.pi, 2.6, 1.2, 1.0, 0, 4, 1, -16 + 14 * (t - bar)) if k == 1 else ct.look('Z', t, 2.25, .95, 1.1, 0, -4, 1, 5); g = C.court(cam, ts, 'banzai' if fin else 'happy', 'smile', 'Z' if k != 1 else 'M', dict(dy=.11 * h, rot=5 * math.sin(math.pi * t / bt)), dict(dy=.09 * h, rot=-4 * math.sin(math.pi * t / bt))); g = np.ascontiguousarray(g); speed(g, ts, LIME if k != 1 else (255, 120, 190), .2 + .25 * h)
    hdr(g, '♪ ずんだもんのテーマ', 1, YEL, 84)
    for s, a, e, px, c in (('ずんだもん', 0, bar + 2 * bt, 190, YEL), ('ずんだ！', bar + 2.5 * bt, 2 * bar, 230, LIME), ('ずんだもーん！', 2 * bar, 99, 148, YEL)):
        if a <= t < e: ptxt(g, word(s, px, c, (20, 50, 20), (120, 255, 60)), VW / 2, 1370, inn(t - a, .16) * (1 + .05 * h), 0, 0, -4)
    for i in range(18): hh = int((30 + 260 * lv) * (.35 + .65 * abs(math.sin(i * 1.9 + ts * 9)))); cv2.rectangle(g, (i * 60 + 8, 1760 - hh), (i * 60 + 46, 1760), PK[::-1], -1)
    fin and confetti(g, t - 2 * bar, 50); put(g, txt('※このチャンネルの自作曲です', 'round', 32, WHITE, INK, 8), 1060, 300, ax=1); return g
def ctq(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 7, .55); quad(g, cut('grid', (0, 0, 1, 1), 960, 540), [(40, 400), (1050, 340), (1040, 890), (60, 940)]); hdr(g, '好きな曲は？' if a < 0 else 'くわしくは 長い動画で', 1, YEL, 112 if a < 0 else 84); stand(g, 'Z', 'happy', 790, 880, .66); stand(g, 'M', 'smile', 260, 860, .66); return g
def fin(f): return lambda t, ev, arg: (lambda g: (sub(g), cr(g), g)[2])(np.ascontiguousarray(f(t, ev, arg)))
B = {k: fin(v) for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v) and k != 'ct'}
