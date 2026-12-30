# ダンガンロンパ「半年分の企画書を捨てて生まれた」の画面。場面の元ネタ＝原作の焼却炉・自由行動・閃きアナグラム・通信簿・『千本ノック』（絵はすべて自作）。画像は公式のもの
from boards_28 import *
import boards_28 as b8; b8.clk = lambda g: None
ORG = (255, 140, 30)
def bigt(g, s, x, y, q, px, col=WHITE, st=INK, sw=None, rot=0, fn='gothic'): put(g, txt(s, fn, px, col, st, sw or max(12, px // 7), (0, 0, 0)), x, y, q, rot)
# ---------- 焼却炉 ----------
def firetex():  # 炎の動く絵（48まい・くり返し）
    r = np.random.default_rng(9); h, w = 176, 256; n = np.zeros((h * 2, w), np.float32)
    for s, a in ((8, 1.), (16, .6), (32, .35)): z = r.uniform(0, 1, (h * 2 // s + 1, w // s)).astype(np.float32); z[-1] = z[0]; z = np.hstack([z, z[:, :1]]); n += a * cv2.resize(z, (w, h * 2), interpolation=cv2.INTER_CUBIC)
    n = (n - n.min()) / (n.max() - n.min()); y = np.linspace(0, 1, h)[:, None]; x = np.abs(np.linspace(-1, 1, w))[None]; out = []
    for i in range(48):
        a = np.roll(n, -int(i * h * 2 / 48), 0)[:h]; b = np.roll(np.roll(n, -int(i * h * 4 / 48), 0), 40, 1)[:h]; v = np.clip((a * .6 + b * .5) * 1.1 - (1 - y) * .95 + .32 - x ** 3 * .25, 0, 1); v = np.clip(v * 1.7, 0, 1)
        c = np.dstack([np.clip(v * 3 - 2.3, 0, 1) * 200, np.clip(v * 1.9 - .35, 0, 1) * 235, np.clip(v * 2.6, 0, 1) * 255]).astype(np.uint8); out.append(np.dstack([c, np.clip(v * 700, 0, 255).astype(np.uint8)]))
    return out
def fire(w, h, sp=1.): im = memo('firet', firetex)[int(TS() * 24 * sp) % 48]; return cv2.resize(im, (int(w), int(h)), interpolation=cv2.INTER_LINEAR)
def furnace(flare=0.):
    def f(c):
        gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, .09, .05, .09); gr.add_color_stop_rgb(1, .20, .09, .10); c.set_source(gr); c.paint(); r = np.random.default_rng(3)
        for j in range(14):
            for i in range(-1, 15): x = i * 140 + (j % 2) * 70; c.rectangle(x + 4, j * 66 + 4, 132, 58); fill(c, (58 + int(r.integers(0, 14)), 34, 44))
        c.rectangle(0, 900, W, 200); fill(c, (40, 26, 34)); c.rectangle(0, 894, W, 14); fill(c, INK)
        rrect(c, 330, 90, 980, 830, 40); fill(c, (86, 88, 104), 1, INK, 16); rrect(c, 356, 116, 928, 778, 28); fill(c, (112, 114, 132), 1, INK, 6)
        for x in (384, 1256): [(c.arc(x, y, 14, 0, 7), fill(c, (60, 62, 76), 1, INK, 5)) for y in range(150, 880, 90)]
        c.save(); rrect(c, 420, 210, 800, 600, 26); c.clip(); c.rectangle(420, 210, 800, 600); fill(c, (24, 6, 6)); c.restore(); rrect(c, 420, 210, 800, 600, 26); rgb(c, INK); c.set_line_width(18); c.stroke()
        c.rectangle(356, 128, 928, 58); fill(c, YEL, 1, INK, 6); c.save(); c.rectangle(356, 128, 928, 58); c.clip(); [(poly(c, [(x, 190), (x + 60, 124), (x + 96, 124), (x + 36, 190)]), fill(c, INK)) for x in range(300, 1300, 72)]; c.restore()
        c.rectangle(1330, 200, 60, 500); fill(c, (70, 72, 88), 1, INK, 8); rrect(c, 1302, 300, 116, 170, 16); fill(c, (150, 26, 40), 1, INK, 8); c.arc(1360, 385, 34, 0, 7); fill(c, (255, 80, 60), 1, INK, 7)
    g = memo('furn', lambda: shape('furns', W, H, f)[:, :, :3].copy()).copy(); fh = 560 + 260 * flare; im = fire(900, fh, 1 + flare); x0, y0 = 370, 806 - fh; sub_ = im.copy()
    clip = np.zeros((H, W), np.uint8) if 0 else None; y1 = max(0, int(218 - y0)) if flare < .3 else 0; xx = 58; blend(g, sub_[y1:, xx:-xx], x0 + xx, y0 + y1)
    for i in range(9): x = 470 + i * 88; cv2.rectangle(g, (x, 216), (x + 12, 806), (34, 24, 26), -1) if flare < .3 else None
    gl = memo('fglow', lambda: (lambda y, x: np.dstack([np.full((H // 4, W // 4, 3), (40, 110, 255), np.uint8), (np.clip(1 - np.hypot((x - 205) / 330, (y - 130) / 190), 0, 1) ** 1.5 * 150).astype(np.uint8)]))(*np.mgrid[0:H // 4, 0:W // 4])); blend(g, cv2.resize(gl, (W, H)), 0, 0, min(1, .62 + .12 * math.sin(TS() * 13) + .5 * flare)); return g
def papers(n=1): return shape(('ppr', n), 460, 380, lambda c: ([(c.save(), c.translate(230, 330 - i * 13), c.rotate(.05 * math.sin(i * 2.3)), c.rectangle(-190, -26, 380, 26), fill(c, (250, 246, 236) if i % 2 else (232, 226, 214), 1, INK, 5), c.restore()) for i in range(18)], c.save(), c.translate(230, 100), c.rotate(-.04), c.rectangle(-196, -34, 392, 40), fill(c, PK, 1, INK, 7), c.restore()))
def sheet(): return shape('sht', 190, 250, lambda c: (c.rectangle(8, 8, 174, 234), fill(c, (252, 248, 238), 1, INK, 7), [(c.rectangle(30, 40 + i * 32, 130 - 40 * (i % 3 == 2), 9), fill(c, (150, 140, 150))) for i in range(6)]))
def ctfire(t, ev, arg):  # 企画書（または宿題）を、焼却炉へ
    ts = TS(); a, b, c = (E(ev, k) for k in 'abc'); hw = arg.startswith('2'); fl = max(0, 1 - P(b, .45, .7)) * (b >= .3) if b >= 0 else 0; g = furnace(fl); lab = '宿題' if hw else '企画書'
    if b < .45:
        k = eio(P(b, 0, .45)) if b >= 0 else 0; x, y = lerp(1390, 820, k), lerp(560, 560, k) - 330 * math.sin(math.pi * k) + (8 * math.sin(ts * 9) if b < 0 else 0); s = lerp(1.05, .42, k); put(g, papers(), x, y, s, -10 * math.sin(ts * 5) * (b < 0) + 420 * k); (b < 0) and bigt(g, '半年分' if not hw else '宿題', x, y + 40, .9, 118, YEL, INK, 18, -5)
    if b >= .45: [put(g, sheet(), 820 + 900 * math.cos(q * 1.7) * eo((b - .45) * .8), 520 - 420 * eo((b - .45) * .9) * abs(math.sin(q * 2.1)) + 160 * (b - .45) ** 2, .75, q * 70 + 260 * (b - .45), cl(2.6 - b)) for q in range(9)]; [put(g, memo('embr', lambda: cv2.GaussianBlur(np.dstack([np.full((40, 40, 3), (60, 170, 255), np.uint8), (np.hypot(*(np.mgrid[0:40, 0:40] - 20)) < 9).astype(np.uint8) * 255]), (0, 0), 3)), 820 + 700 * math.sin(q * 2.4 + ts), 820 - ((ts * 330 + q * 97) % 900), .8 + .5 * (q % 3)) for q in range(14)]
    e = 'angry' if b < 0 else 'banzai' if not hw else 'happy'
    if not arg.endswith('m'): put(g, spr30('Z', e), 1700, 300 + (0 if b < 0 else -16 * abs(math.sin(ts * 9)) * (b < 1.2)), 1.05, 0, ay=0.)
    if arg.endswith('m'): put(g, spr30('Z', 'happy' if hw else 'shock'), 1700, 330, 1.0, 0, ay=0.); put(g, spr30('M', 'jito' if hw else 'shock'), 250, 250 + 500 * (1 - eo(P(t, 0, .25))), 1.06, 0, ay=0.)
    if a >= 0 and b < 0: ptxt(g, word(('半年かけた 企画書' if not hw else '半年分の 宿題'), 150, YEL), 830, 170, inn(a), 8, 0, -3, cl(a * 8))
    if b >= .3: ptxt(g, word('ぜんぶ 燃やす！' if not hw else 'さようならーっ！', 190, WHITE, (120, 10, 10), (255, 90, 30)), 830, 820, inn(b - .3), -8, 0, -4, cl((b - .3) * 8) * (1 - P(b, 2.4, .3)))
    if c >= 0: slam(g, txt('ただの 未提出', 'mincho', 190, R3, INK, 28, (0, 0, 0)), 860, 480, P(c, 0, .2), -5)
    if t > .25: put(g, txt('※原作の「焼却炉」のパロディです。本当は、燃やさずに「捨てた」という話です', 'round', 28, WHITE, INK, 6), 14, 1052, ax=0)
    return g
def spr30(w, e):
    it = C.RM.its[C.RM.idx[C.FR]]; ts = TS(); m = C.RM.mouth[C.FR] if it['who'] == w and it['vs'] <= ts < it['vs'] + it['dur'] else ('h' if w == 'Z' and e in ('panic', 'shock', 'scared', 'cry') else 'c'); return C.RM.chara(w, e, m, int((C.RM.blinkZ if w == 'Z' else C.RM.blinkM)[C.FR]) if e != 'panic' else 0)
# ---------- 題 ----------
def title30(t, ev, arg):
    g = scr('s0', t, .34, (.5, .4, 1.0, 1.1), blur=7).copy(); stripes(g, 60, 130, 70, (120, 16, 70)); k = eo(P(t, .0, .35)); quad(g, cv2.resize(raw('mk1')[:, 260:1660], (840, 648)), [(x + 900 * (1 - k), y) for x, y in ((1190, 170), (1900, 100), (1880, 800), (1150, 840))], PK, 16)
    band(g, 130, 264, 40, BLK, .95, -10, 1240)
    for s, fn, px, c, x, y, d in (('ダンガンロンパは なぜ', 'gothic', 88, WHITE, 590, 186, .1), ('半年分の 企画書を', 'gothic', 138, YEL, 640, 400, .5), ('捨てて 生まれた？', 'mincho', 158, R3, 660, 620, .95)): slam(g, txt(s, fn, px, c, INK if y > 300 else None, 26 if y > 300 else 0, (0, 0, 0) if y > 300 else None), x, y, P(t, d, .2), -2 if y < 300 else -3)
    cap(g); return g
def note(g, s): put(g, txt(s, 'round', 26, WHITE, INK, 6), 14, 24, ax=0)
# ---------- 20代 ----------
def money(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's8', .34); head(g, '小高さんの 20代', back(P(t, .05, .25))); bigt(g, '10年で かせいだ お金', 960, 330, back(P(t, .1, .25)), 96, WHITE, INK, 16, -1.5)
    if a >= 0: v = int(200 * eo(P(a, 0, .9))); bigt(g, f'{v}万円' if a < 1 else '200万円', 960, 560, back(P(a, 0, .2)), 270, YEL, INK, 36, -2); a > 1 and bigt(g, 'に とどかない', 1290, 760, back(P(a, 1., .2)), 120, R3, WHITE, 18, -4)
    cap(g); return g
def shigoto(t, ev, arg):  # 仕事の順番
    es = [E(ev, k) for k in 'abc']; g = dkbg(t, 'cast', .34); head(g, '会社での 仕事', back(P(t, .05, .25)))
    for i, (s, u, e, col) in enumerate((('『ドラゴンボール』', 'ゲームの シナリオ', es[0], ORG), ('『コナン』と『金田一』', 'ゲームの シナリオ', es[1], (90, 170, 255)), ('自分の オリジナル', '仕事が 終わったあとに…', es[2], PK))):
        if e < 0: continue
        k = eo(P(e, 0, .25)); y = 330 + i * 205; blend(g, shape(('sgt', i), 1300, 176, lambda c, col=col: (poly(c, [(40, 8), (1292, 8), (1258, 168), (8, 168)]), fill(c, BLK, .94, col, 9))), 310 + 1500 * (1 - k), y - 88); x = 1500 * (1 - k); put(g, txt(s, 'gothic', 84, WHITE), 380 + x, y - 24, ax=0); put(g, txt(u, 'round', 46, col), 384 + x, y + 48, ax=0)
    cap(g); return g
def sil(k=0, cig=0, lit=(255, 120, 190)):  # 黒い人の影（自作）
    def f(c):
        for pas in (0, 1):
            c.save(); 
            if not pas: c.set_line_join(cairo.LINE_JOIN_ROUND)
            def part(fn):
                fn()
                if pas: fill(c, (22, 18, 30))
                else: rgb(c, lit); c.set_line_width(20); c.stroke()
            part(lambda: (c.save(), c.translate(230, 118), c.scale(.86, 1), c.arc(0, 0, 82, 0, 7), c.restore()))
            part(lambda: poly(c, [(150, 110), (140, 60), (176, 74), (190, 22), (224, 52), (262, 16), (272, 62), (318, 56), (308, 112)] if k == 0 else [(152, 118), (150, 60), (190, 26), (262, 22), (306, 56), (310, 116), (290, 84), (180, 80)]))
            part(lambda: c.rectangle(200, 180, 60, 50))
            part(lambda: poly(c, [(110, 236), (200, 206), (260, 206), (350, 236), (366, 470), (340, 520), (120, 520), (94, 470)]))
            part(lambda: poly(c, [(132, 510), (222, 510), (216, 860), (140, 860)])); part(lambda: poly(c, [(238, 510), (328, 510), (322, 860), (246, 860)]))
            part(lambda: poly(c, [(118, 236), (150, 250), (130, 430), (118, 560), (76, 556), (78, 430)]))
            part(lambda: poly(c, [(342, 236), (376, 280), (392, 400), (330, 300)] if cig else [(342, 236), (310, 250), (330, 430), (342, 560), (384, 556), (382, 430)]))
            if cig: part(lambda: poly(c, [(392, 408), (356, 396), (300, 196), (330, 180)]))
            c.restore()
        poly(c, [(216, 214), (244, 214), (250, 330), (230, 360), (210, 330)]); fill(c, ((70, 130, 220), (200, 60, 80))[k])
        if cig: c.rectangle(300, 166, 54, 11); fill(c, WHITE); c.arc(300, 171, 8, 0, 7); fill(c, (255, 120, 40))
    return shape(('sil', k, cig, lit), 460, 880, f)
# ---------- 自由行動（原作の遊びのパロディ）：喫煙所で、仲良くなる ----------
def jiyuu(t, ev, arg):
    ts = TS(); a, b = E(ev, 'a'), E(ev, 'b')
    def f(c):
        gr = cairo.LinearGradient(0, 0, 0, H); gr.add_color_stop_rgb(0, .34, .16, .34); gr.add_color_stop_rgb(1, .14, .07, .16); c.set_source(gr); c.paint(); [(c.rectangle(i * 240 + 20, 120, 200, 620), fill(c, (104, 54, 96), .7, INK, 6)) for i in range(8)]; c.rectangle(0, 760, W, 330); fill(c, (52, 30, 52)); c.rectangle(0, 754, W, 12); fill(c, INK)
        rrect(c, 760, 70, 400, 120, 18); fill(c, (240, 236, 226), 1, INK, 10); c.rectangle(926, 560, 70, 250); fill(c, (150, 152, 168), 1, INK, 9); c.save(); c.translate(961, 560); c.scale(1, .32); c.arc(0, 0, 92, 0, 7); c.restore(); fill(c, (190, 192, 206), 1, INK, 9)
    g = memo('jyu', lambda: shape('jyus', W, H, f)[:, :, :3].copy()).copy(); put(g, txt('喫煙所', 'gothic', 88, INK), 960, 128)
    for i, (x, col, nm) in enumerate(((560, (70, 90, 140), '小高さん'), (1370, (130, 60, 80), '寺澤さん'))): xx = x + (0 if i else lerp(-500, 0, eio(P(t, .1, .8)))) + (i == 0) * 130 * eio(P(a, 0, .5)); s_ = sil(i, 0, ((120, 190, 255), (255, 130, 160))[i]); put(g, s_ if i == 0 else cv2.flip(s_, 1), xx, 900 + 4 * math.sin(ts * 1.6 + i), .74, 0, ay=1.); bigt(g, nm, xx, 208, 1, 50, WHITE, INK, 10)
    for q in range(5): k = (ts * .3 + q * .2) % 1; put(g, memo('smk30', lambda: cv2.GaussianBlur(np.dstack([np.full((160, 160, 3), 235, np.uint8), (np.hypot(*(np.mgrid[0:160, 0:160] - 80)) < 34).astype(np.uint8) * 200]), (0, 0), 14)), 961 + 60 * math.sin(q + ts), 540 - 330 * k, 1 + k, 0, .45 * (1 - k))
    if a >= 0:
        blend(g, shape('msgj', 1320, 170, lambda c: (poly(c, [(30, 6), (1312, 6), (1290, 160), (6, 160)]), fill(c, BLK, .95, PK, 9))), 300, 668 + 60 * (1 - eo(P(a, 0, .2)))); put(g, txt('寺澤さんと 仲良くなった！', 'gothic', 84, WHITE), 960, 752, back(P(a, 0, .2)))
        for i in range(5): put(g, shape(('hrt', i < 4), 110, 100, lambda c, i=i: (c.move_to(55, 90), c.curve_to(-10, 46, 14, 4, 40, 10), c.curve_to(50, 12, 55, 22, 55, 28), c.curve_to(55, 22, 60, 12, 70, 10), c.curve_to(96, 4, 120, 46, 55, 90), c.close_path(), fill(c, PK if i < 4 else (90, 70, 90), 1, INK, 7))), 740 + i * 112, 600, back(P(a, .25 + .13 * i, .18)) * (1 + .06 * math.sin(ts * 7 + i)))
    if b >= 0: put(g, bubble(900, 230, WHITE, INK, 40, .82), 880, 430, back(P(b, 0, .25))); put(g, txt('「オリジナルの 企画が^あったら 見せて」', 'gothic', 64, INK), 880, 412, back(P(b, .05, .25)))
    note(g, '※原作の「自由行動」のパロディです（人物・場所は自作のイメージ）'); return g
# ---------- 半年 ----------
def hantoshi(t, ev, arg):
    ts = TS(); a, b, c = (E(ev, k) for k in 'abc'); g = dkbg(t, 's3', .30); n = min(6, 1 + int(max(0, a) / .28)) if a >= 0 else 1; k = (max(0, a) % .28) / .28 if a >= 0 and n < 6 else 1
    put(g, shape('cal', 560, 600, lambda q: (rrect(q, 10, 40, 540, 550, 24), fill(q, WHITE, 1, INK, 12), rrect(q, 10, 40, 540, 130, 24), fill(q, PK, 1, INK, 12), [(rrect(q, x, 10, 34, 80, 12), fill(q, (90, 90, 104), 1, INK, 7)) for x in (120, 400)])), 560, 520, back(P(t, .05, .25)), -3); put(g, txt('企画書づくり', 'gothic', 60, WHITE), 556, 336, 1, -3); bigt(g, f'{n}', 500, 580, 1 + .25 * (1 - eo(k)), 330, INK, WHITE, 10, -3); put(g, txt('か月目', 'gothic', 64, INK), 712, 690, 1, -3)
    for i in range(n * 3): put(g, shape('ps1', 420, 60, lambda q: (q.rectangle(6, 14, 408, 36), fill(q, (250, 246, 236), 1, INK, 6), q.rectangle(6, 38, 408, 12), fill(q, (216, 208, 198)))), 1270 + 10 * math.sin(i * 2.7), 850 - i * 32, 1, 2 * math.sin(i * 1.9))
    if b >= 0: [slam(g, stamp('イマイチ', RED, 118), x, y, P(b, d, .18), r) for x, y, r, d in ((1290, 420, -9, 0),)]
    if c >= 0: bigt(g, '夏休み 4回分', 960, 880, back(P(c, 0, .2)), 110, YEL, INK, 20, -3)
    cap(g); return g
# ---------- 一服 → 閃きアナグラム（原作の遊びのパロディ） ----------
def ippuku(t, ev, arg):
    ts = TS(); g = memo('nit', lambda: (lambda a: (blend(a, shape('nits', W, H, lambda c: ([(c.arc(x, y, r, 0, 7), fill(c, (255, 250, 220), .8)) for x, y, r in zip(np.random.default_rng(1).uniform(0, W, 90), np.random.default_rng(2).uniform(0, 620, 90), np.random.default_rng(3).uniform(1.5, 4.5, 90))], c.arc(1560, 220, 90, 0, 7), fill(c, (255, 244, 200)), [(c.rectangle(x, 1080 - h, w, h), fill(c, (24, 20, 44))) for x, w, h in ((0, 210, 330), (220, 170, 260), (400, 260, 390), (680, 200, 290), (900, 240, 350), (1160, 190, 280), (1370, 260, 400), (1650, 300, 320))], c.rectangle(0, 860, W, 230), fill(c, (52, 42, 70), 1, INK, 10), [(c.rectangle(x, 700, 16, 170), fill(c, (92, 78, 112), 1, INK, 5)) for x in range(20, W, 96)], c.rectangle(0, 690, W, 26), fill(c, (112, 96, 134), 1, INK, 7))), 0, 0), a)[1])(grad((26, 22, 62), (70, 44, 92)).copy())).copy()
    put(g, sil(0, 0, (150, 140, 230)), 820, 1010, .86, .5 * math.sin(ts * 1.2), ay=1.)
    for q in range(6): k = (ts * .22 + q / 6) % 1; put(g, memo('smk30', lambda: cv2.GaussianBlur(np.dstack([np.full((160, 160, 3), 235, np.uint8), (np.hypot(*(np.mgrid[0:160, 0:160] - 80)) < 34).astype(np.uint8) * 200]), (0, 0), 14)), 1000 + 80 * k + 30 * math.sin(q * 2 + ts), 560 - 360 * k, .7 + 1.1 * k, 0, .6 * (1 - k))
    bigt(g, '家で 一服…', 400, 200, back(P(t, .2, .3)), 100, WHITE, (40, 30, 80), 18, -3); note(g, '※人物・場所は、自作のイメージです'); return g
ROWS = (('高校生が 殺し合う', 250, YEL), ('推理で あばく', 480, (120, 230, 255)), ('全員 超高校級', 730, R3))
def anag(t, ev, arg):  # 文字の玉が集まって、言葉になる
    ts = TS(); es = [E(ev, k) for k in 'abc']; g = memo('ang30', lambda: vig(cv2.addWeighted(grad((20, 30, 70), (8, 6, 26)), 1, shape('angs', W, H, lambda c: [(c.arc(x, y, r, 0, 7), fill(c, (170, 220, 255), .8)) for x, y, r in zip(np.random.default_rng(5).uniform(0, W, 220), np.random.default_rng(6).uniform(0, H, 220), np.random.default_rng(7).uniform(1, 5, 220))])[:, :, :3], .8, 0), .5)).copy()
    for i, r in enumerate((300, 470, 640)): cv2.ellipse(g, (960, 540), (r, int(r * .6)), ts * (18 - 12 * i), 0, 300, ((190, 70, 170), (190, 140, 40), (120, 50, 150))[i], 5, cv2.LINE_AA)
    rg = np.random.default_rng(12)
    for j, (s, y, col) in enumerate(ROWS):
        e = es[j]; cs = [c for c in s]; px = 170 if j < 2 else 200; w = px * 1.0; tot = sum(w if c != ' ' else w * .4 for c in cs); x = 960 - tot / 2; big_ = 1
        for i, c in enumerate(cs):
            ww = w if c != ' ' else w * .4; tx = x + ww / 2; x += ww; r_, th, sp = rg.uniform(260, 860), rg.uniform(0, 6.28), rg.uniform(.35, .9)
            if c == ' ': continue
            fx, fy = 960 + r_ * math.cos(th + ts * sp), 520 + r_ * .55 * math.sin(th + ts * sp); k = eio(P(e, .02 * i, .34)) if e >= 0 else 0; vis = 1 if e >= 0 else cl((t - .1 * j) * 3) * .92; X, Y = lerp(fx, tx, k), lerp(fy, y, k)
            put(g, shape(('ball30', j), 180, 180, lambda c_, col=col: (c_.arc(90, 90, 78, 0, 7), fill(c_, col, .96, WHITE, 9))), X, Y, lerp(.62, .98 if j < 2 else 1.12, k), 0, vis); put(g, txt(c, 'gothic', 110, INK), X, Y - 4, lerp(.62, 1. if j < 2 else 1.14, k), 0, vis)
        if e >= 0 and .34 < e < .75: C.speed(g, ts, col, .35 * (1 - P(e, .4, .35)))
    put(g, txt('※原作の「閃きアナグラム」のパロディです（絵は自作）', 'round', 28, WHITE, INK, 6), 14, 40, ax=0); return g
def zenbu(t, ev, arg):  # ぜんぶ捨てて、書き直し → 次の日
    a, b, c = (E(ev, k) for k in 'abc'); g = dkbg(t, 'mk1', .36); head(g, 'その時の 小高さん', back(P(t, .05, .25)))
    for i, (s, u, e, col) in enumerate((('半年分', 'ぜんぶ 捨てる', a, (150, 150, 164)), ('ゼロから', 'ぜんぶ 書き直す', b, (90, 200, 255)), ('次の日', '上司に 見せる', c, YEL))):
        if e < 0: continue
        q = back(P(e, 0, .22)); x = 390 + i * 520; put(g, shape(('zb', i), 520, 470, lambda k, col=col: (poly(k, [(50, 10), (512, 10), (470, 460), (8, 460)]), fill(k, BLK, .95, col, 11))), x, 540, q * .9); bigt(g, s, x, 440, q, 100, col, INK, 14, -2); put(g, txt(u, 'gothic', 48, WHITE, INK, 8), x, 610, q, -2)
        if i < 2 and (b, c)[i] >= 0: put(g, shape('tri30', 90, 100, lambda k: (poly(k, [(10, 10), (80, 50), (10, 90)]), fill(k, PK, 1, INK, 9))), x + 260, 540, back(P((b, c)[i], 0, .2)))
    cap(g); return g
# ---------- 通信簿（会社の会議の結果） ----------
def plate30(t, ev, arg):  # 区切りの札
    u, s, im = arg.split('|')[:3]; g = grad((40, 10, 34), (10, 6, 14)).copy(); q = eo(P(t, 0, .25)); a = cv2.resize(raw(im), (1200, 675)); quad(g, a, [(x + 1300 * (1 - q), y) for x, y in ((900, 90), (2040, 20), (1960, 960), (760, 1010))], PK, 18)
    band(g, 330, 700, 90, BLK, .97, -10, 1320); stripes(g, 700, 736, 90, PK); put(g, txt(u, 'gothic', 84, WHITE, PK, 18), 470, 326, back(P(t, .12, .25)), -2.7); slam(g, txt(s, 'mincho', 160, YEL, INK, 26, (0, 0, 0)), 640, 500, P(t, .32, .2), -2.7); cap(g); return g
def tsushin(t, ev, arg):
    es = [E(ev, k) for k in 'abcd']; g = dkbg(t, 'tri', .30); q = back(P(t, .05, .3)); put(g, shape('tsb', 1240, 800, lambda c: (rrect(c, 10, 10, 1220, 780, 18), fill(c, (252, 246, 232), 1, INK, 13), c.rectangle(10, 10, 1220, 120), fill(c, (46, 96, 78), 1, INK, 9), [(c.rectangle(60, 160 + i * 150, 1120, 5), fill(c, (190, 176, 160))) for i in range(1, 5)])), 960, 500, q, -1.2); put(g, txt('企画の 通信簿（1回目）', 'gothic', 74, WHITE), 960, 178, q, -1.2)
    for i, (s, m, col) in enumerate((('キャラクター', '◎', (40, 150, 90)), ('センス', '◎', (40, 150, 90)), ('売りが 分かりやすい', '×', RED), ('売れる 見こみ', '4万本まで', RED))):
        y = 335 + i * 150; put(g, txt(s, 'gothic', 66, INK), 430, y, q, -1.2, ax=0)
        if es[i] >= 0:
            if m == '◎': put(g, shape('nij', 130, 130, lambda c: [(c.arc(65, 65, r, 0, 7), rgb(c, (40, 150, 90)), c.set_line_width(13), c.stroke()) for r in (52, 25)]), 1430, y - 14, back(P(es[i], 0, .2)))
            elif m == '×': put(g, shape('bts', 130, 130, lambda c: (rgb(c, RED), c.set_line_width(19), c.move_to(20, 20), c.line_to(110, 110), c.move_to(110, 20), c.line_to(20, 110), c.stroke())), 1430, y - 14, back(P(es[i], 0, .2)))
            else: put(g, txt(m, 'gothic', 78, col, WHITE, 8), 1360, y - 12, back(P(es[i], 0, .2)), -2)
    f = E(ev, 'e'); f >= 0 and slam(g, stamp('不合格', RED, 200), 960, 560, P(f, 0, .2), -12); note(g, '※成績表は、自作のイメージです。言葉は、講演の記事より（要旨）'); return g
# ---------- 会議室で『千本ノック』を見せる ----------
KN = lambda i: memo(('kn', i), lambda: cv2.imread(f'work_30/kn_{i:03d}.jpg'))
def knock(t): return KN(min(89, max(1, 1 + int(t * 15))))
def kaigi(t, ev, arg):
    ts = TS(); a, b, c = (E(ev, k) for k in 'abc'); on = a >= 0 and c < 0
    g = memo('kgi', lambda: shape('kgis', W, H, lambda k: (k.rectangle(0, 0, W, H), fill(k, (34, 32, 52)), [(k.rectangle(x, 0, 6, 820), fill(k, (52, 48, 74))) for x in range(80, W, 220)], k.rectangle(0, 820, W, 270), fill(k, (26, 22, 36)), rrect(k, 380, 60, 1160, 680, 12), fill(k, (240, 238, 244), 1, INK, 14)))[:, :, :3].copy()).copy()
    x0, y0, w, h = 400, 80, 1120, 630
    if on: g[y0:y0 + h, x0:x0 + w] = cv2.resize(knock(a), (w, h), interpolation=cv2.INTER_CUBIC)
    elif c >= 0: g[y0:y0 + h, x0:x0 + w] = cv2.convertScaleAbs(cv2.resize(KN(89), (w, h)), alpha=.25)
    else: s = np.full((h, w, 3), (36, 14, 30), np.uint8); g[y0:y0 + h, x0:x0 + w] = s; bigt(g, '2回目の 会議', 960, 250, back(P(t, .1, .25)), 120, WHITE, INK, 18, -2); bigt(g, 'おしおきの 動画', 960, 440, back(P(b, 0, .2)) if b >= 0 else 0, 130, YEL, INK, 20, -3)
    if on: g = cv2.convertScaleAbs(g, alpha=1.0); 0
    for i in range(6): put(g, sil(i % 2, 0, (96, 84, 130))[:430], 180 + i * 312, 1150, .82, 0 if c < 0 else 5 * math.sin(i * 2.2), ay=1.)
    if on: put(g, txt('『千本ノック』', 'mincho', 120, WHITE, (150, 10, 30), 20, (0, 0, 0)), 960, 725, back(P(a, .1, .2)), -2)
    if c >= 0: ptxt(g, word('「生理的に', 170, WHITE, (30, 10, 60)), 860, 260, inn(c), 10, 0, -3, cl(c * 8)); ptxt(g, word('受け付けない」', 190, R3, (40, 0, 10)), 1000, 500, inn(c - .45) if c > .45 else 0, 10, 0, -3)
    note(g, '※絵と動画は、自作のイメージです。言葉は、講演の記事より（要旨）'); return g
def iken2(t, ev, arg):  # ほかの意見
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's1', .34); C.speed(g, TS(), (120, 20, 40), .3)
    if a >= 0: ptxt(g, word('「残酷すぎる」', 210, R3, (40, 0, 10)), 820, 330, inn(a), 12, 0, -4, cl(a * 8))
    if b >= 0: ptxt(g, word('「いじめを 助長する」', 160, WHITE, (30, 10, 60)), 1010, 640, inn(b), -10, 0, 3, cl(b * 8))
    cap(g); return g
# ---------- 社長へ、直談判 ----------
def shacho(t, ev, arg):
    ts = TS(); a, b = E(ev, 'a'), E(ev, 'b')
    def f(c):
        gr = cairo.RadialGradient(960, 420, 60, 960, 420, 1100); gr.add_color_stop_rgb(0, .72, .14, .16); gr.add_color_stop_rgb(1, .06, .02, .06); c.set_source(gr); c.paint(); [(poly(c, [(960, 420), (960 + 1500 * math.cos(q), 420 + 1500 * math.sin(q)), (960 + 1500 * math.cos(q + .1), 420 + 1500 * math.sin(q + .1))]), fill(c, (255, 200, 120), .10)) for q in np.arange(0, 6.28, .26)]
        c.arc(960, 330, 150, 0, 7); fill(c, (12, 8, 16)); c.move_to(560, 860); c.curve_to(580, 520, 800, 480, 960, 480); c.curve_to(1120, 480, 1340, 520, 1360, 860); c.close_path(); fill(c, (12, 8, 16)); [(poly(c, [(960 + s * 26, 316), (960 + s * 120, 296), (960 + s * 108, 340), (960 + s * 34, 348)]), fill(c, (255, 240, 210))) for s in (-1, 1)]
        poly(c, [(330, 800), (1590, 800), (1720, 1090), (200, 1090)]); fill(c, (62, 32, 30), 1, INK, 14); rrect(c, 830, 850, 260, 90, 10); fill(c, (226, 190, 90), 1, INK, 9)
    g = memo('shc', lambda: shape('shcs', W, H, f)[:, :, :3].copy()).copy(); z = 1 + .05 * eio(t / 5); g = cv2.warpAffine(g, np.float32([[z, 0, 960 - 960 * z], [0, z, 400 - 400 * z]]), (W, H)); put(g, txt('社長', 'mincho', 66, INK), 960, 400 + (895 - 400) * z)
    if a >= 0 and b < 0: C.speed(g, ts, YEL, .4); ptxt(g, word('「どうしても', 180, YEL, (90, 10, 20)), 700, 210, inn(a), 14, 0, -5, cl(a * 8)); a > .55 and ptxt(g, word('作りたいんです！」', 172, WHITE, (120, 10, 20), (255, 80, 60)), 1120, 640, inn(a - .55), -10, 0, -4, 1); put(g, spr30('Z', 'angry'), 190, 500, .9, 0, ay=0.)
    if b >= 0: bigt(g, '…', 960, 640, back(P(b, 0, .2)), 260, WHITE, INK, 24)
    note(g, '※社長のすがたは、自作のイメージです'); return g
def iiyo(t, ev, arg):
    ts = TS(); g = grad((190, 236, 255), (255, 226, 240)).copy()[:, :, ::1]; blend(g, shape('fl30', W, H, lambda c: [(c.save(), c.translate(x, y), [(c.arc(26 * math.cos(q), 26 * math.sin(q), 20, 0, 7), fill(c, col)) for q in np.arange(0, 6.28, 1.257)], c.arc(0, 0, 16, 0, 7), fill(c, YEL), c.restore()) for x, y, col in zip(np.random.default_rng(3).uniform(40, W - 40, 26), np.random.default_rng(4).uniform(60, H - 60, 26), [(255, 150, 190), (255, 255, 255), (170, 210, 255)] * 9)]), 0, 0, .85)
    put(g, shape('sc2', 700, 700, lambda c: (c.arc(350, 200, 130, 0, 7), fill(c, (70, 66, 92)), c.move_to(40, 690), c.curve_to(50, 380, 230, 340, 350, 340), c.curve_to(470, 340, 650, 380, 660, 690), c.close_path(), fill(c, (70, 66, 92)), [(c.arc(350 + s * 50, 196, 20, math.pi, 0), rgb(c, WHITE), c.set_line_width(10), c.stroke()) for s in (-1, 1)], c.arc(350, 226, 44, .3, 2.84), rgb(c, WHITE), c.set_line_width(10), c.stroke())), 520, 900 + 10 * math.sin(ts * 6), 1, 3 * math.sin(ts * 4), ay=1.)
    put(g, bubble(960, 420, WHITE, INK, 60, .2), 1260, 420, back(P(t, .05, .25))); put(g, txt('「いいよ」', 'pop', 190, (240, 90, 150)), 1260, 385, back(P(t, .1, .25)), -3); return g
# ---------- 作る条件 ----------
def joken(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's3', .34); head(g, '作る 条件', back(P(t, .05, .25)))
    if a >= 0: [put(g, sil(i % 2, 0, (PK, YEL, (120, 220, 255))[i % 3]), 330 + i * 142, 590, .42 * back(P(a, .05 * i, .2)), ay=1.) for i in range(9)]; bigt(g, '10人も いない', 900, 690, back(P(a, .4, .2)), 110, YEL, INK, 18, -2)
    if b >= 0: bigt(g, '時間は 約1年', 1000, 850, back(P(b, 0, .2)), 130, R3, WHITE, 20, -3)
    cap(g); return g
def osusume(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 'cast', .36); head(g, 'おすすめした 人たち', back(P(t, .05, .25)))
    for i, (s, u, e, col) in enumerate((('虚淵玄 さん', '『魔法少女まどか☆マギカ』の 脚本', a, (255, 130, 190)), ('奈須きのこ さん', '『Fate』の シナリオ', b, (110, 180, 255)))):
        if e >= 0: k = eo(P(e, 0, .25)); y = 390 + i * 270; blend(g, shape(('oss', i), 1420, 226, lambda c, col=col: (poly(c, [(46, 8), (1412, 8), (1370, 218), (8, 218)]), fill(c, BLK, .94, col, 10))), 250 + 1600 * (1 - k), y - 113); put(g, txt(s, 'mincho', 112, WHITE), 340 + 1600 * (1 - k), y - 34, ax=0); put(g, txt(u, 'round', 46, col), 346 + 1600 * (1 - k), y + 62, ax=0)
    cap(g); return g
def manbon(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); g = scr('tri', t, .42, (.5, .5, 1.0, 1.1), blur=3).copy(); band(g, 120, 760, 60, BLK, .80); bigt(g, '会社の 予想', 340, 310, back(P(t, .05, .2)), 60, (200, 200, 214), INK, 12, -2); bigt(g, '4万本', 340, 430, back(P(t, .1, .2)), 116, (200, 200, 214), INK, 20, -2)
    if a >= 0: v = int(4 + 1196 * eio(P(a, 0, 1.4))); bigt(g, 'いま（シリーズ合計）', 1230, 260, back(P(a, 0, .2)), 70, YEL, INK, 12, -2); bigt(g, f'{v:,}万本' + ('以上' if a > 1.4 else ''), 1230, 430, (1 + .06 * math.exp(-max(0, a - 1.4) * 7) * (a > 1.4)) * min(1, 1), 170 if a < 1.4 else 144, YEL, (120, 10, 60), 26, -2)
    if b >= 0: slam(g, txt('300倍！', 'gothic', 230, R3, WHITE, 34, (0, 0, 0)), 960, 690, P(b, 0, .2), -6)
    cap(g); return g
def kotae(t, ev, arg):  # 答え
    a = E(ev, 'a'); g = scr('mk1', t, .40, (.5, .42, 1.0, 1.12), blur=2).copy(); band(g, 150, 740, 60, BLK, .80); stripes(g, 740, 768, 60, PK); stripes(g, 122, 150, 60, PK); put(g, txt('捨てられた 理由は', 'gothic', 96, WHITE, INK, 14), 960, 262, back(P(t, .1, .25)), -1.8)
    if a >= 0: put(g, txt('もっと おもしろいものを^見つけたから', 'mincho', 138, YEL, INK, 20, (0, 0, 0)), 960, 510, back(P(a, 0, .25)), -1.8)
    cap(g); return g
def oshioki2(t, ev, arg):  # オチ：千本ノック
    ts = TS(); g = cv2.resize(knock(1.25 + t * 1.1 if t < 1.2 else 2.6 + (t - 1.2) * 1.35), (W, H), interpolation=cv2.INTER_CUBIC); g = np.ascontiguousarray(g); bigt(g, 'おしおき', 960, 170, 2 - back(P(t, .05, .2)), 200, WHITE, (190, 10, 40), 34, -5, 'mincho'); bigt(g, 'のこり 1,000球', 960, 960, back(P(t, .4, .2)), 110, YEL, INK, 20, -2); return g
def ask30(t, ev, arg):
    g = vig(scr('s0', t, .5, blur=3), .4).copy(); band(g, 110, 520, 60, BLK, .86); stripes(g, 520, 548, 60, PK); put(g, txt('ダンガンロンパに^出会ったのは いつ？', 'gothic', 136, YEL, INK, 24, (0, 0, 0)), 960, 300, back(P(t, .2, .3)), -1.8); put(g, bubble(1000, 190, WHITE, INK, 40, .3), 960, 690, back(P(t, .9, .3))); put(g, txt('コメントで 教えてね', 'gothic', 80, INK), 960, 668, back(P(t, .95, .3))); cap(g); return g
def end30(t, ev, arg):
    g = scr('s0', t, .55, (.5, .5, 1.0, 1.06), blur=2); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (170, 20, 90), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 560, WHITE, INK, 40), W / 2, 470, back(P(t, .3, .4)), 0, .95); put(g, txt('高評価と チャンネル登録で^次の動画も とどきます', 'gothic', 44, INK), W / 2, 295, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^画像・映像：©Spike Chunsoft Co., Ltd.^VOICEVOX：ずんだもん／四国めたん^立ち絵：坂本アヒル　音楽：魔王魂・自作^効果音：効果音ラボ・自作', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 540, 1, 0, P(t, .6, .3)); return g
B = dict(b8.B); B.update({k: globals()[k] for k in 'ctfire plate30 title30 money shigoto jiyuu hantoshi ippuku anag zenbu tsushin kaigi iken2 shacho iiyo joken osusume manbon kotae oshioki2 ask30 end30'.split()})
