# FF7「熱血刑事ジョー」ショート：昔の刑事ドラマふう＋魔晄の緑。公式の画像は、形も色も変えずに四角のまま置く
from vkit import *
ZSPR = {}
MAKO, ORG, GD = (110, 255, 190), (255, 106, 40), (255, 212, 70)
CR = '© SQUARE ENIX　CHARACTER DESIGN: TETSUYA NOMURA ／ ROBERTO FERRARI^LOGO ILLUSTRATION: © YOSHITAKA AMANO　※個人の非公式チャンネルです'
def raw(n): return memo(('j', n), lambda: cv2.imread(f'img/ff7/{n}.jpg'))
def classic(n): return memo(('jc', n), lambda: (lambda a, x: a[10:1035, 243:1677].copy())(raw(n), 0))   # 左右の黒い余白だけを外す
def night(t, seed=1, glow=1., red=0):  # 自作の夜の街：ビルの影と、下からの緑の光
    def mk():
        k = np.linspace(0, 1, VH)[:, None, None]; a = (np.array((26, 14, 8)) * (1 - k) + np.array((66, 70, 16) if not red else (20, 22, 70)) * k); a = np.broadcast_to(a, (VH, VW, 3)).astype(np.uint8).copy(); r = np.random.default_rng(seed)
        def f(c):
            for z, col, lit in ((0, (20, 40, 46), (60, 120, 104)), (1, (10, 22, 28), (120, 230, 180))):
                x = -40
                while x < VW + 40:
                    w = int(r.uniform(90, 190)); h = int(r.uniform(520, 1150) * (1 if z == 0 else .72)); y = 1500 - h; c.rectangle(x, y, w, 1500 - y + 420); fill(c, col); 
                    if r.random() < .4: c.rectangle(x + w / 2 - 3, y - 90, 6, 90); fill(c, col)
                    for yy in range(y + 26, 1500, 46):
                        for xx in range(x + 14, x + w - 22, 34):
                            if r.random() < (.16 if z else .22): c.rectangle(xx, yy, 14, 22); fill(c, lit if r.random() < .8 else (255, 214, 120), .75)
                    x += w + int(r.uniform(-8, 26))
        blend(a, shape(('ngt', seed, red), VW, VH, f), 0, 0); g = shape(('nglow', red), VW, VH, lambda c: [(c.rectangle(0, y, VW, 8), rgb(c, MAKO if not red else (255, 90, 60), .34 * ((y - 700) / 1220) ** 1.6), c.fill()) for y in range(700, VH, 8)]); blend(a, g, 0, 0); return a
    g = memo(('night', seed, red), mk).copy(); ts = TS()
    for i in range(5): x = (i * 260 + ts * 22) % 1400 - 160; y = 1230 + 40 * math.sin(i * 2.1); put(g, memo(('smk', red), lambda: smoke(red)), x, y, 1.2 + .3 * (i % 3), i * 40 + ts * 4, .34)
    return g
def smoke(red):
    a = np.zeros((420, 420, 4), np.uint8); a[:, :, :3] = ((190, 255, 150) if not red else (120, 140, 255)); y, x = np.mgrid[0:420, 0:420]; d = np.hypot(x - 210, y - 210) / 210; a[:, :, 3] = (np.clip(1 - d, 0, 1) ** 2 * 170).astype(np.uint8); return a
def grain(g, k=3):  # フィルムのざらつきと、上下の黒い帯
    n = memo('grn', lambda: [np.random.default_rng(i).integers(0, k * 2, (VH // 2, VW // 2, 1), np.uint8).repeat(3, 2) for i in range(4)])[int(TS() * 12) % 4]; n = cv2.resize(n, (VW, VH), interpolation=cv2.INTER_NEAREST); return cv2.subtract(cv2.add(g, n), np.full_like(g, k))
def bars(g): cv2.rectangle(g, (0, 0), (VW, 66), (0, 0, 0), -1); cv2.rectangle(g, (0, 1790), (VW, VH), (0, 0, 0), -1); put(g, txt(CR, 'round', 23, (214, 220, 216), None, 0, None, 1.3, 'l'), 24, 1852, ax=0)
def tape(g, y, rot, s='捜査中　立入禁止　KEEP OUT　捜査中　立入禁止　', off=0):
    a = shape(('tp', s), 2400, 92, lambda c: (c.rectangle(0, 0, 2400, 92), fill(c, GD), c.rectangle(0, 0, 2400, 8), fill(c, INK), c.rectangle(0, 84, 2400, 8), fill(c, INK))).copy(); q = memo(('tpq', s), lambda: (lambda im: (put(im, txt(s * 3, 'gothic', 50, INK), 10, 48, ax=0), im)[1])(a[:, :, :3].copy())); a[:, :, :3] = q; put(g, a, VW / 2 + off, y, 1, rot)
def big(g, s, x, y, q, px, col=WHITE, fn='mincho', rot=0, st=INK, sw=None): put(g, txt(s, fn, px, col, st, sw or max(12, px // 7), (0, 0, 0)), x, y, q, rot)
def pic(g, a, y, q=1., x=0, w=VW, col=None):  # 公式の画像を、そのまま横いっぱいに
    p = memo(('pc', id(a), w), lambda: fit(a, w)); X = x + int((1 - eo(q)) * VW); paste(g, p, X, y); h = p.shape[0]; cv2.rectangle(g, (X, y), (X + w - 1, y + h - 1), (0, 0, 0), 10); cv2.line(g, (X, y - 6), (X + w, y - 6), (col or MAKO)[::-1], 6); cv2.line(g, (X, y + h + 5), (X + w, y + h + 5), (col or MAKO)[::-1], 6); return h
def hat(k=1.):  # 刑事の帽子（自作）
    return shape('hat', 520, 260, lambda c: (c.move_to(120, 190), c.curve_to(110, 60, 160, 20, 215, 34), c.curve_to(250, 52, 270, 52, 305, 34), c.curve_to(360, 20, 410, 60, 400, 190), c.close_path(), fill(c, (92, 66, 46), 1, INK, 11), c.move_to(118, 150), c.line_to(402, 150), c.line_to(404, 192), c.line_to(116, 192), c.close_path(), fill(c, (36, 26, 26), 1, INK, 8), c.move_to(14, 196), c.curve_to(120, 160, 400, 160, 506, 196), c.curve_to(470, 250, 50, 250, 14, 196), fill(c, (112, 80, 54), 1, INK, 11)))
def shades(): return shape('shd', 250, 90, lambda c: ([(rrect(c, 8 + i * 128, 14, 106, 62, 22), fill(c, (16, 16, 22), 1, INK, 8), poly(c, [(28 + i * 128, 26), (58 + i * 128, 26), (38 + i * 128, 56), (24 + i * 128, 56)]), fill(c, (150, 170, 190), .8)) for i in (0, 1)], c.rectangle(108, 26, 34, 10), fill(c, INK)))
def deka(g, e, x, y, s=1., rot=0.):  # 刑事ずんだもん（帽子とサングラス）
    a = spr('Z', e); ts = TS(); b = 9 * abs(math.sin(ts * 8.2)) if talking('Z') else 3 * math.sin(ts * 1.7)
    def mk(): o = np.zeros((a.shape[0] + 60, a.shape[1], 4), np.uint8); o[60:] = a; k = .95; w = a.shape[1]; q = o[:, :, :3].copy(); m = o[:, :, 3].copy(); [put_a(o, h, px, py, z, r) for h, px, py, z, r in ((shades(), 326 * k, 306 * k + 60, .98, 3), (hat(), 392 * k, 118 * k + 60, .92, 2))]; return o
    put(g, memo(('deka', id(a)), mk), x, y - b - 60 * s, s, rot, 1, 1, 1 + .008 * math.sin(ts * 2.3), ay=0.)
def put_a(o, h, x, y, z, r):  # 透明な絵の上に、透明な絵を重ねる
    t = np.zeros_like(o[:, :, :3]); m = np.zeros_like(t); put(t, h, x, y, z, r); w = h.copy(); w[:, :, :3] = 255; put(m, w, x, y, z, r); al = m[:, :, :1].astype(np.float32) / 255; o[:, :, :3] = (o[:, :, :3] * (1 - al) + t).clip(0, 255).astype(np.uint8); o[:, :, 3] = np.maximum(o[:, :, 3], m[:, :, 0])
def sub(g):  # 刑事ドラマの字幕ふう：黒い帯、名前は緑か桃、字は大きく白
    it = cur(); ts = TS()
    if not it['text'] or ts < it['vs'] - .1: return
    e = eo((ts - it['vs'] + .1) / .14); cols = {'w': WHITE, 'y': GD, 'r': R3}; a, n = subimg(it, 'maru', 82, 990, cols, (0, 0, 0), 12); y0 = 1390
    blend(g, shape('sbar', VW, 300, lambda c: [(c.rectangle(0, i * 6, VW, 6), rgb(c, (0, 0, 0), .84 * min(1, i / 8, (50 - i) / 8)), c.fill()) for i in range(50)]), 0, y0 - 10, e); nm, nc = ('ずんだもん', (170, 240, 90)) if it['who'] == 'Z' else ('四国めたん', (255, 150, 210)); put(g, txt(nm, 'round', 40, nc), 60, y0 + 34, 1, 0, e, ax=0); put(g, a, VW / 2, y0 + 160 + 12 * (1 - e), 1, 0, e)
# ---------- 場面 ----------
def ctopen(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = night(t); big(g, 'FF7の 最初の案', VW / 2, 180, back(P(t, 0, .2)) if t > .02 else 1, 116); pic(g, raw('3837340_11'), 300, 1)
    if b < 0: big(g, '主人公を 追いかける…', VW / 2, 1030, back(P(a, 0, .2)) if a >= 0 else 0, 92, MAKO); deka(g, 'angry', 780 - 60 * (1 - eo(P(t, .1, .4))), 1010, .62) if 0 else None
    if b >= 0: C.speed(g, TS(), GD, .4 * (1 - P(b, .5, .5)), .5, .55); big(g, '刑事が いた！？', VW / 2, 1040, 2 - back(P(b, 0, .2)), 126, ORG, 'mincho', -4, (0, 0, 0)); deka(g, 'smug', 820 + 500 * (1 - eo(P(b, .1, .3))), 1130, .62, 3); stand(g, 'M', 'secret', 250, 1130, .60)
    else: stand(g, 'M', 'secret', 250, 1130, .60)
    return g
def ctz(t, ev, arg):  # ずんだもんのアップ
    e = arg.split('|')[0]; g = night(t, 2); C.speed(g, TS(), MAKO if e != 'cry' else (120, 170, 255), .45 if e in ('shock', 'cry') else .15); (deka if e == 'cry' else lambda g, e, x, y, s: stand(g, 'Z', e, x, y, s))(g, e, VW / 2, 420, 1.42); 
    if e == 'shock': big(g, '刑事！？', VW / 2, 270, back(P(t, .05, .2)), 230, ORG, 'mincho', -5, (0, 0, 0))
    if e == 'cry': big(g, 'むだじゃ なかった！', VW / 2, 260, back(P(t, .5, .25)), 104, GD, 'mincho', -3)
    if e == 'hip': big(g, 'ジョーは？', VW / 2, 270, back(P(t, .1, .2)), 170, GD, 'mincho', -4)
    return g
def ctm(t, ev, arg): g = night(t, 3); stand(g, 'M', arg.split('|')[0], VW / 2, 420, 1.36); big(g, '出ない', VW / 2, 270, back(P(t, .3, .2)), 180, WHITE, 'mincho'); return g
def rays(t, c1, c2, cy=.5):
    s = memo(('ry', c1, c2), lambda: shape(('ryy', c1, c2), 2600, 2600, lambda c: (rgb(c, c1), c.paint(), c.translate(1300, 1300), [(c.move_to(0, 0), c.arc(0, 0, 1840, i * math.pi / 11, i * math.pi / 11 + math.pi / 22), c.close_path(), fill(c, c2)) for i in range(22)]))); M = cv2.getRotationMatrix2D((1300, 1300), t * 5, 1.); M[:, 2] += (VW / 2 - 1300, VH * cy - 1300); return cv2.warpAffine(s[:, :, :3], M, (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def joe_sil(col=(20, 12, 14)):  # ジョーの影（自作の想像）
    return shape(('joe', col), 700, 900, lambda c: (c.move_to(60, 900), c.curve_to(70, 640, 130, 560, 260, 520), c.line_to(300, 430), c.line_to(400, 430), c.line_to(440, 520), c.curve_to(570, 560, 630, 640, 640, 900), c.close_path(), fill(c, col), c.save(), c.translate(350, 330), c.scale(1, 1.2), c.arc(0, 0, 108, 0, 7), c.restore(), fill(c, col), c.move_to(236, 250), c.curve_to(230, 130, 290, 90, 350, 110), c.curve_to(410, 90, 470, 130, 464, 250), c.close_path(), fill(c, col), c.save(), c.translate(350, 258), c.scale(1, .20), c.arc(0, 0, 210, 0, 7), c.restore(), fill(c, col), poly(c, [(262, 520), (350, 690), (438, 520), (520, 590), (400, 900), (300, 900), (180, 590)]), fill(c, tuple(min(255, v + 26) for v in col)), poly(c, [(330, 540), (370, 540), (382, 700), (350, 760), (318, 700)]), fill(c, (190, 30, 40))))
def ctjoe(t, ev, arg):  # 題字：熱血刑事ジョー
    a = E(ev, 'a')
    if a < 0: g = night(t, 4); put(g, joe_sil(), VW / 2, 900, 1.25 + .08 * t); big(g, 'その名も…', VW / 2, 250, back(P(t, .0, .2)), 140); return g
    g = rays(t, (190, 24, 20), (255, 120, 30), .48); put(g, joe_sil(), VW / 2, 850 - 10 * a, 1.45 + .03 * a); q = P(a, .0, .18); slam(g, txt('熱血刑事', 'mincho', 230, WHITE, (0, 0, 0), 34, (0, 0, 0)), VW / 2, 300, q, -5); slam(g, txt('ジョー', 'mincho', 340, GD, (0, 0, 0), 48, (0, 0, 0)), VW / 2, 1080, P(a, .24, .18), -6); g = C.white(g, .5 * (1 - P(a, .24, .12))) if a > .24 else g; put(g, txt('※姿は、自作の想像です', 'round', 34, WHITE, INK, 8), VW - 24, 1350, ax=1); return g
def ctworld(t, ev, arg):  # 剣と魔法 と 刑事
    a, b = E(ev, 'a'), E(ev, 'b'); g = night(t, 5); big(g, '世界観が ちがう', VW / 2, 165, back(P(t, 0, .2)), 124, ORG, 'mincho', -2)
    p = memo('cwp', lambda: fit(classic('3837340_08'), 760)); 
    if a >= 0: paste(g, p, int(-40 - 700 * (1 - eo(P(a, 0, .2)))) + 70, 270); cv2.rectangle(g, (30, 270), (30 + 760, 270 + p.shape[0]), MAKO[::-1], 8) if a > .2 else None; big(g, '剣と 必殺技', 300, 872, back(P(a, .1, .2)), 86, WHITE)
    if b >= 0: put(g, shape('jb', 520, 460, lambda c: (c.rectangle(6, 6, 508, 448), fill(c, (230, 90, 30), 1, WHITE, 12))), 790, 1130, .88 * back(P(b, 0, .2)), 3); put(g, joe_sil(), 790, 1125, .40 * back(P(b, 0, .2)), 3); big(g, '刑事', 610, 1270, back(P(b, .15, .2)), 150, GD, 'mincho', -5)
    stand(g, 'Z', 'jito', 230, 960, .62); return g
def ctfile(t, ev, arg):  # 捜査ファイル：最初の案
    a, b, c = (E(ev, k) for k in 'abc'); g = night(t, 6); X = VW / 2 + 1100 * (1 - eo(P(t, 0, .25)))
    put(g, shape('fil', 1000, 1080, lambda c: (rrect(c, 20, 10, 380, 120, 20), fill(c, (196, 150, 90), 1, INK, 10), c.rectangle(10, 70, 980, 1000), fill(c, (214, 170, 104), 1, INK, 12), c.rectangle(60, 130, 880, 880), fill(c, (250, 246, 234), 1, INK, 6))), X, 760, 1, -1.5); put(g, txt('捜査ファイル', 'gothic', 46, INK), X - 290, 262, 1, -1.5); put(g, txt('FF7 最初の案', 'mincho', 100, INK), X, 400, 1, -1.5)
    if a >= 0 and b < 0: put(g, txt('考えた人', 'gothic', 56, (120, 110, 100)), X, 560, back(P(a, 0, .2)), -1.5); put(g, txt('坂口 博信さん', 'mincho', 120, INK), X, 700, back(P(a, .05, .2)), -1.5); put(g, txt('（FFの 生みの親）', 'gothic', 64, (30, 120, 90)), X, 840, back(P(a, .3, .2)), -1.5)
    if b >= 0:
        put(g, shape('ny', 800, 420, lambda c: (c.rectangle(0, 0, 800, 420), fill(c, (24, 34, 66)), c.arc(640, 90, 44, 0, 7), fill(c, (255, 240, 190)), [(c.rectangle(x, 420 - h, w, h), fill(c, (10, 14, 28)), [(c.rectangle(xx, yy, 9, 14), fill(c, (255, 220, 120), .8)) for xx in range(x + 10, x + w - 12, 22) for yy in range(434 - h, 410, 30) if (xx * 7 + yy * 3) % 5 < 2]) for x, w, h in ((0, 90, 210), (96, 70, 290), (172, 100, 240), (278, 60, 340), (344, 110, 270), (460, 80, 320), (546, 96, 230), (648, 70, 300), (724, 80, 200))], poly(c, [(296, 90), (320, 90), (308, 10)]), fill(c, (10, 14, 28)))), X, 680, back(P(b, 0, .25)), -1.5); put(g, txt('舞台：ニューヨークの 摩天楼', 'gothic', 56, INK), X, 930, back(P(b, .2, .2)), -1.5)
        if c >= 0: slam(g, txt('刑事ドラマ', 'mincho', 170, (214, 20, 30), WHITE, 18, (0, 0, 0)), VW / 2, 1100, P(c, 0, .2), -8)
    stand(g, 'M', 'explain' if a < 0 else 'normal', 900, 1080, .56) if b < 0 else None; return g
def boom(g, x, y, t, s=1.):  # まるい煙の爆発（自作）
    if t < 0: return
    for i, (dx, dy, r) in enumerate(((0, 0, 230), (-170, 60, 160), (170, 50, 170), (-80, -120, 170), (100, -130, 150))): q = back(P(t, .04 * i, .22)); cv2.circle(g, (int(x + dx * s * q), int(y + dy * s * q - 30 * t)), max(1, int(r * s * q)), (30, 90, 240), -1, cv2.LINE_AA); 
    for i, (dx, dy, r) in enumerate(((0, 10, 170), (-150, 70, 100), (150, 60, 110), (-70, -100, 110), (90, -110, 90))): q = back(P(t, .06 + .04 * i, .22)); cv2.circle(g, (int(x + dx * s * q), int(y + dy * s * q - 30 * t)), max(1, int(r * s * q)), (70, 200, 255), -1, cv2.LINE_AA)
def ctchase(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = night(t, 7, 1, a >= 0); 
    if b < 0: big(g, '主人公が 街を…', VW / 2, 190, back(P(t, 0, .2)), 120); boom(g, VW / 2, 760, a, 1.7); a >= 0 and slam(g, txt('爆破！', 'mincho', 330, WHITE, (170, 10, 10), 44, (0, 0, 0)), VW / 2, 760, P(a, .1, .18), -6); a >= 0 and C.speed(g, TS(), ORG, .5 * (1 - P(a, .4, .5)), .5, .4)
    else: pic(g, classic('3837340_02'), 330, P(b, 0, .2) if 0 else 1, 0, VW, GD); big(g, 'それを ジョーが 追う！', VW / 2, 190, back(P(b, 0, .2)), 92, GD, 'mincho', -2); put(g, txt('※画面は、製品版のFF7です', 'round', 34, WHITE, INK, 8), VW - 20, 1140, ax=1); tape(g, 1230, -4, off=-120 * b)
    return g
def ctrun(t, ev, arg):  # 刑事ずんだもん、走る
    ts = TS(); g = night(t, 8).copy(); M = np.float32([[1, 0, -((ts * 900) % 1080)], [0, 1, 0]]); a = memo('n8', lambda: np.hstack([g, g[:, ::-1]])) ; x = int((ts * 900) % 1080); g = a[:, x:x + VW].copy(); C.speed(g, ts, WHITE, .6, .5, .5); h = abs(math.sin(ts * 11)); deka(g, 'angry', VW / 2 + 40 * math.sin(ts * 5), 470 - 70 * h, 1.3, 8 * math.sin(ts * 11)); big(g, '待つのだーっ！', VW / 2, 230, back(P(t, 0, .15)), 138, GD, 'mincho', -5) if t < 1.15 else big(g, '逮捕なのだーっ！', VW / 2, 230, back(P(t, 1.15, .15)), 120, R3, 'mincho', -5); return g
def ctgone(t, ev, arg):  # 夕日と、帽子だけ
    a, b = E(ev, 'a'), E(ev, 'b')
    def mk():
        k = np.linspace(0, 1, VH)[:, None, None]; q = np.broadcast_to(np.array((60, 40, 120)) * (1 - k) + np.array((40, 130, 255)) * k, (VH, VW, 3)).astype(np.uint8).copy(); cv2.circle(q, (VW // 2, 900), 330, (90, 200, 255), -1, cv2.LINE_AA); q = cv2.GaussianBlur(q, (0, 0), 6); cv2.rectangle(q, (0, 1180), (VW, VH), (34, 24, 40), -1); [cv2.line(q, (0, 1180 + i * i * 9), (VW, 1180 + i * i * 9), (56, 60, 110), 4) for i in range(9)]; return q
    g = memo('sunset', mk).copy()
    if a < 0: put(g, joe_sil((40, 20, 40)), VW / 2, 860, .95 - .12 * t, 0, 1); big(g, '作っていくうちに…', VW / 2, 230, back(P(t, .1, .25)), 110)
    else:
        fade = 1 - P(a, 0, .5); put(g, joe_sil((40, 20, 40)), VW / 2, 860, .75, 0, fade); y = lerp(560, 1190, P(a, .1, .5) ** 2); put(g, hat(), VW / 2 + 40 * math.sin(a * 5) * (a < .6), y, .95, (20 * math.sin(a * 7) if a < .6 else -5)); b < 0 and big(g, 'ジョー いなくなる', VW / 2, 230, back(P(a, .2, .25)), 122, WHITE, 'mincho')
    if b >= 0: C.speed(g, TS(), WHITE, .4); stand(g, 'Z', 'cry', VW / 2, 480 - 30 * abs(math.sin(b * 6)), 1.25); big(g, 'ジョーーーっ！！', VW / 2, 230, back(P(b, 0, .15)), 134, GD, 'mincho', -5)
    return g
def ctboard(t, ev, arg):  # 捜査ボード：ジョーの敵は？
    a, b, c, d = (E(ev, k) for k in 'abcd'); g = memo('cork', lambda: (lambda n: np.clip(np.array((70, 116, 160)) + n * 16, 0, 255).astype(np.uint8))(cv2.GaussianBlur(np.random.default_rng(2).normal(0, 1, (VH, VW, 1)).astype(np.float32), (0, 0), 1.4)[:, :, None] * 2)).copy(); g = cv2.convertScaleAbs(g, alpha=.72); d < 0 and big(g, 'ジョーの 敵は…', VW / 2, 180, back(P(t, 0, .2)), 126, WHITE)
    card = lambda col: shape(('cd', col), 460, 560, lambda k: (k.rectangle(8, 8, 444, 544), fill(k, (250, 248, 240), 1, INK, 8), k.rectangle(34, 34, 392, 400), fill(k, col)))
    if c < 0 or 1:
        p1, p2 = (290, 600), (790, 760)
        if a >= 0: q = eo(P(a, .1, .4)); cv2.line(g, p1, (int(lerp(p1[0], p2[0], q)), int(lerp(p1[1], p2[1], q))), (40, 40, 220), 12, cv2.LINE_AA)
        put(g, card((230, 110, 50)), *p1, back(P(t, .1, .25)), -4); put(g, joe_sil(), p1[0] - 6, p1[1] - 50, .40 * back(P(t, .1, .25)), -4); put(g, txt('ジョー', 'mincho', 84, INK), p1[0] + 14, p1[1] + 206, back(P(t, .1, .25)), -4)
        if a >= 0: put(g, card((40, 60, 70)), *p2, back(P(a, .3, .25)), 4); 
        if a >= 0 and c < 0: put(g, txt('？', 'gothic', 300, GD, INK, 24), p2[0] + 6, p2[1] - 50, back(P(a, .4, .25)), 4); put(g, txt('敵', 'mincho', 96, INK), p2[0] - 12, p2[1] + 206, back(P(a, .4, .25)), 4)
        if c >= 0: put(g, shape('bld', 300, 380, lambda k: (k.rectangle(60, 60, 180, 320), fill(k, (150, 164, 176), 1, INK, 8), k.rectangle(100, 16, 100, 50), fill(k, (120, 134, 146), 1, INK, 8), [(k.rectangle(82 + i * 50, 90 + j * 46, 30, 26), fill(k, MAKO)) for i in range(3) for j in range(6)])), p2[0] + 6, p2[1] - 44, back(P(c, 0, .2)), 4); put(g, txt('大企業', 'mincho', 96, (200, 20, 30)), p2[0] - 12, p2[1] + 206, back(P(c, .05, .2)), 4)
    if c >= 0 and d < 0: slam(g, txt('大企業', 'mincho', 260, GD, (0, 0, 0), 36, (0, 0, 0)), VW / 2, 1190, P(c, 0, .2), -5)
    elif c < 0: stand(g, 'M', cur()['em'], 250, 1010, .62)
    if d >= 0: g = cv2.convertScaleAbs(g, alpha=.6); stand(g, 'Z', 'shock', VW / 2, 560, 1.2); big(g, 'まさか…', VW / 2, 330, back(P(d, 0, .2)), 210, WHITE, 'mincho')
    return g
def ctshinra(t, ev, arg):
    a = E(ev, 'a'); g = rays(t, (4, 40, 30), (10, 74, 54), .5); pic(g, raw('1462040_01'), 560, 1); 
    if a >= 0: slam(g, txt('神羅', 'mincho', 330, WHITE, (0, 0, 0), 44, (0, 0, 0)), VW / 2, 300, P(a, 0, .18), -4); big(g, 'カンパニー', VW / 2, 1270, back(P(a, .2, .2)), 178, MAKO, 'mincho', -4, (0, 0, 0)); C.speed(g, TS(), MAKO, .45 * (1 - P(a, .6, .5)), .5, .45)
    else: big(g, 'そう。', VW / 2, 300, back(P(t, 0, .15)), 200)
    return g
def ctba(t, ev, arg):  # 名残：街と爆破
    a, b = E(ev, 'a'), E(ev, 'b'); g = night(t, 9)
    im, s1, s2, v = (raw('3837340_11'), 'ビルの街', 'ミッドガル', a) if b < 0 else (classic('3837340_07'), '街を爆破', '魔晄炉を 爆破', b)
    if v >= 0: big(g, s1, VW / 2, 160, back(P(v, 0, .2)), 110, (214, 220, 226)); big(g, '↓', VW / 2, 268, back(P(v, .1, .2)), 90, GD, 'gothic'); h = pic(g, im, 335 if b < 0 else 335, 1); big(g, s2, VW / 2, 335 + h + 110, 2 - back(P(v, .35, .2)) if v > .35 else 0, 170 if len(s2) < 6 else 142, MAKO, 'mincho', -3, (0, 0, 0)); (put(g, txt('※画面は、製品版とリメイク版の公式画像です', 'round', 32, WHITE, INK, 8), VW - 20, 1345, ax=1))
    return g
def ctdate(t, ev, arg): g = night(t, 10); big(g, '完結編も 出る！', VW / 2, 190, back(P(t, .05, .2)), 128, WHITE); pic(g, raw('rev_date'), 320, 1); big(g, '2027年 4月8日', VW / 2, 1080, back(P(t, .3, .2)), 136, GD, 'mincho', -2); return g
def ctend(t, ev, arg):  # 夕日のブラインドごしの刑事ずんだもん
    g = memo('sunset2', lambda: cv2.GaussianBlur(np.broadcast_to(np.array((20, 60, 200)) * (1 - np.linspace(0, 1, VH)[:, None, None]) + np.array((60, 190, 255)) * np.linspace(0, 1, VH)[:, None, None], (VH, VW, 3)).astype(np.uint8), (0, 0), 3)).copy(); deka(g, 'smug', VW / 2, 430, 1.42 + .02 * t); blend(g, shape('bld2', VW, VH, lambda c: [(c.rectangle(0, y, VW, 34), rgb(c, (20, 8, 10), .55), c.fill()) for y in range(60, 1400, 96)]), 0, 0); big(g, '熱血刑事 ずんだもん', VW / 2, 200, 1, 98, WHITE, 'mincho', -2); 
    if t > 1.9: slam(g, txt('つづく…？', 'mincho', 190, GD, (0, 0, 0), 28, (0, 0, 0)), VW / 2, 1200, P(t, 1.9, .2), -6)
    return g
def fin(f): return lambda t, ev, arg: (lambda g: (sub(g), bars(g), g)[2])(grain(np.ascontiguousarray(f(t, ev, arg))))
B = {k: fin(v) for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
