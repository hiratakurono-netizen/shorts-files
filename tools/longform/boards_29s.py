# ダンガンロンパ「裁判の前の曲は、もとは"おしおき"の曲」ショート。同じ曲のまま、場面だけを変える（1本目の逆）。昇降機・もちつきは自作
from boards_28s import *
import boards_28s as b8, wave
B8 = b8.B; MO = (150, 214, 84)
def env_():
    def mk():
        w = wave.open('bgm/own_omoi30.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).mean(1) / 32768.; k = w.getframerate() // FPS; a = a[:len(a) // k * k].reshape(-1, k); r = np.sqrt((a ** 2).mean(1)); return r / r.max()
    return memo('env30', mk)
def songbar(g, t, y=1560, lab='♪ この曲', col=R3, a=1.):  # 曲の動き
    f = int(t * FPS); e = env_(); lv = float(e[f]) if 0 <= f < len(e) else 0
    band(g, y - 150, y + 150, 36, BLK, .92 * a); stripes(g, y + 150, y + 176, 36, PK)
    for i in range(16): h = int((16 + 190 * lv) * (.35 + .65 * abs(math.sin(i * 1.9 + t * 7)))); x = 520 + i * 34; yy = y - int((x - 540) * .033); cv2.rectangle(g, (x, yy - h // 2), (x + 20, yy + h // 2), col[::-1], -1)
    put(g, txt(lab, 'gothic', 104, WHITE, INK, 12), 280, y + 6, 1 + .05 * lv, -1.9); put(g, txt('※曲と場面は 自作の再現です', 'round', 30, (230, 230, 240), INK, 5), 20, 1846, ax=0)
# ---------- ① 昇降機（自作）：裁判へ、下りていく ----------
def shaft(t, k):  # 流れていく壁と、赤いランプ
    g = np.empty((VH, VW, 3), np.uint8); g[:] = (20, 14, 30); oy = t * 620
    for i in range(-1, 9): y = int(i * 270 - oy % 270); cv2.rectangle(g, (0, y), (VW, y + 18), (58, 34, 66), -1); cv2.rectangle(g, (0, y + 18), (VW, y + 26), (12, 6, 18), -1); [cv2.circle(g, (x, y + 9), 6, (110, 80, 120), -1, cv2.LINE_AA) for x in range(60, VW, 120)]
    lamp = memo('lamp30', lambda: cv2.GaussianBlur(shape('lamp30s', 900, 620, lambda c: (c.arc(450, 310, 90, 0, 7), fill(c, (255, 44, 80), .95)))[:, :, :].copy(), (0, 0), 62))
    for i in range(-1, 3): y = i * 1080 - (oy * 1.0) % 1080 + 300; blend(g, lamp, -330, y, .95); blend(g, lamp, 510, y, .95); [cv2.circle(g, (x, int(y + 310)), 34, (150, 170, 255), -1, cv2.LINE_AA) for x in (120, 960)]
    return g
def cage():  # 手前のかご
    def f(c):
        for x in (0, 1040): c.rectangle(x, 0, 40, VH); fill(c, (92, 60, 40), 1, INK, 8); c.rectangle(x + 14, 0, 7, VH); fill(c, (214, 164, 90))
        c.rectangle(0, 0, VW, 46); fill(c, (92, 60, 40), 1, INK, 8)
        rgb(c, (150, 108, 66)); c.set_line_width(9)
        for i in range(-12, 24): c.move_to(i * 120, 0); c.line_to(i * 120 + 1500, 1500)
        for i in range(0, 34): c.move_to(i * 120, 0); c.line_to(i * 120 - 1500, 1500)
        c.stroke(); c.rectangle(0, 1330, VW, 600); fill(c, (44, 26, 40), 1, INK, 10); c.rectangle(0, 1330, VW, 20); fill(c, (214, 164, 90))
    return shape('cage30', VW, VH, f)
def gloom(g, k=.62):  # まわりを暗く、少し赤く
    m = memo(('gl30', k), lambda: (lambda y, x: np.clip(1.12 - k * ((x - 540) ** 2 / 760 ** 2 + (y - 900) ** 2 / 1150 ** 2), .25, 1.05)[:, :, None] * np.array((.86, .80, 1.08)))(*np.mgrid[0:VH, 0:VW]).astype(np.float32)); return np.clip(g * m, 0, 255).astype(np.uint8)
def ctel(t, ev, arg):
    ts = TS(); op = E(ev, 'op'); sh = 3.2 * math.sin(ts * 31) * (op < 0); fl = 1 + min(6, int(t / 6.0 * 7)); q = eio(P(op, 0, .42)) if op >= 0 else 0
    if q < 1:
        g = shaft(t, 0); 
    if q > 0:
        c_ = court(ts, 0, 1, '', 'normal', 'normal', C.around(2.0 + .05 * t, 3.4, 2.1, 1.2, 0, -4, .9, 10)); d = int(540 * q)
        if q < 1: g[:, 540 - d:540 + d] = c_[:, 540 - d:540 + d]
        else: g = c_
    if q < 1:
        cg = cage(); d = int(540 * q); L_ = cg[:, d:540] if d < 540 else None
        if d == 0: blend(g, cg, 0, 0, .96)
        else: blend(g, cg[:, d:540], 0, 0, .96); blend(g, cg[:, 540:1080 - d], 540 + d, 0, .96)
    e1 = 'scared' if arg != 'end' else 'panic'; lean = 1.6 * math.sin(ts * 1.9)
    stand(g, 'M', 'serious' if arg != 'end' else 'jito', 300, 620 + sh, .84, -lean * .5); stand(g, 'Z', e1, 770, 690 + sh, .84, lean)
    if op < 0: g = gloom(g)
    if op < 0:  # 階の表示
        put(g, shape('flr', 520, 250, lambda c: (rrect(c, 8, 8, 504, 234, 30), fill(c, BLK, 1, (214, 164, 90), 14))), VW / 2, 420, 1); put(g, txt(f'▼ B{fl}', 'dot', 190, (255, 70, 70)), VW / 2, 418, 1)
    else: speed(g, ts, (255, 60, 90), .5 * (1 - P(op, .3, .6))); slam(g, txt('学級裁判', 'mincho', 250, WHITE, (170, 10, 40), 40, (0, 0, 0)), VW / 2, 470, P(op, .05, .2), -6); 
    hdr(g, 'この曲 おぼえてね' if arg == '' else 'もう 乗れない…', back(P(t + .2, 0, .2)), YEL if arg == '' else WHITE, 104)
    if arg == '' and not cur()['text']: songbar(g, t, 1665); put(g, txt('場面1  裁判の前', 'gothic', 62, YEL, INK, 10), 40, 1476, 1, -1.9, ax=0)
    return g
# ---------- つなぎ：曲は同じ、場面だけ変える ----------
def ctsame(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 1.2, .5); hdr(g, '次は…', back(P(t + .1, 0, .2)))
    for i, (s, v, c) in enumerate((('曲', 'さっきと 同じ', R3), ('場面', 'ちがう！', YEL))):
        q = back(P(t, .12, .22)) if i == 0 else back(P(a, 0, .22)) if a >= 0 else 0; y = 560 + i * 400; put(g, shape(('sm30', i), 980, 330, lambda k: (rrect(k, 10, 10, 960, 310, 40), fill(k, BLK, .95, c, 16), rrect(k, 34, 34, 300, 262, 26), fill(k, c))), VW / 2, y, q, -2.4 + 4 * i); put(g, txt(s, 'gothic', 150 if i == 0 else 118, INK), 246, y + (10 if i == 0 else 0), q, -2.4 + 4 * i); put(g, txt(v, 'gothic', 90 if i == 0 else 128, WHITE), 688, y, q, -2.4 + 4 * i)
    return g
# ---------- ② おしおき「ずんだもち つき」（自作） ----------
KX = (330, 470, 640)
def strike(t):  # 0..1（2・4・6秒でドン）
    for k in (2., 4., 6.):
        d = t - k
        if -.13 <= d < 0: return ((d + .13) / .13) ** 2.4
        if 0 <= d < .26: return 1.
        if .26 <= d < 1.0: return 1 - eio((d - .26) / .74)
    return 0.
def stage(t):
    def mk():
        def f(c):
            gr = cairo.LinearGradient(0, 0, 0, VH); gr.add_color_stop_rgb(0, .10, .02, .08); gr.add_color_stop_rgb(.62, .42, .05, .14); gr.add_color_stop_rgb(1, .10, .02, .06); c.set_source(gr); c.paint()
            c.save(); c.translate(540, 860)
            for i in range(24): a0, a1 = i * math.pi / 12, (i + .5) * math.pi / 12; poly(c, [(0, 0), (1500 * math.cos(a0), 1500 * math.sin(a0)), (1500 * math.cos(a1), 1500 * math.sin(a1))]); fill(c, (150, 20, 50), .5)
            c.restore()
            for sg, x in ((1, 0), (-1, VW)):
                for d in range(4): c.move_to(x + sg * d * 58, 0); c.curve_to(x + sg * (d * 58 + 90), 600, x + sg * (d * 34), 1000, x + sg * (d * 40 + 50), 1500); c.line_to(x + sg * (d * 40 - 10), 1500); c.curve_to(x + sg * (d * 34 - 40), 1000, x + sg * (d * 58 + 10), 600, x + sg * (d * 58 - 60), 0); c.close_path(); fill(c, (128, 12, 40) if d % 2 else (168, 20, 52), 1, (60, 4, 20), 5)
            c.rectangle(0, 1470, VW, 450); fill(c, (60, 30, 24)); [(c.rectangle(0, 1470 + i * 74, VW, 6), fill(c, (30, 14, 12))) for i in range(7)]
        return shape('stg30', VW, VH, f)[:, :, :3].copy()
    return memo('stg30b', mk).copy()
def kine():  # 杵
    def f(c):
        c.rectangle(236, 0, 88, 760); fill(c, (176, 122, 72), 1, INK, 11); c.rectangle(256, 0, 14, 760); fill(c, (214, 164, 106))
        rrect(c, 60, 700, 440, 520, 46); fill(c, (204, 150, 94), 1, INK, 14); rrect(c, 84, 724, 60, 470, 28); fill(c, (236, 190, 134))
        for y in (770, 1130): c.rectangle(60, y, 440, 38); fill(c, (150, 30, 44), 1, INK, 8)
    return shape('kine30', 560, 1240, f)
def usu(part):
    if part == 'back': return shape('usub', 1020, 300, lambda c: (c.save(), c.translate(510, 150), c.scale(1, .27), c.arc(0, 0, 490, 0, 7), c.restore(), fill(c, (150, 100, 60), 1, INK, 14), c.save(), c.translate(510, 156), c.scale(1, .25), c.arc(0, 0, 440, 0, 7), c.restore(), fill(c, (60, 34, 24)), c.save(), c.translate(510, 176), c.scale(1, .22), c.arc(0, 0, 410, 0, 7), c.restore(), fill(c, MO, 1, (70, 120, 30), 8)))
    def f(c):
        c.save(); c.translate(510, 0); c.scale(1, .27); c.arc(0, 0, 490, 0, math.pi); c.restore(); c.curve_to(30, 200, 150, 330, 170, 430); c.line_to(850, 430); c.curve_to(870, 330, 990, 200, 1000, 0); c.close_path(); fill(c, (188, 132, 80), 1, INK, 14)
        for y, w in ((210, 420), (300, 370), (372, 340)): c.move_to(510 - w, y); c.curve_to(510 - w * .4, y + 34, 510 + w * .4, y + 34, 510 + w, y); rgb(c, (140, 92, 54)); c.set_line_width(7); c.stroke()
        rrect(c, 380, 190, 260, 150, 20); fill(c, (240, 232, 214), 1, INK, 9)
    return shape('usuf', 1020, 460, f)
def ctmochi(t, ev, arg):
    ts = TS(); fin = t >= 6.0
    if fin:
        g = np.zeros((VH, VW, 3), np.uint8); slam(g, txt('ぺったん。', 'mincho', 210, WHITE, (90, 150, 40), 26, (0, 0, 0)), VW / 2, 820, P(t, 6.05, .16), -5); songbar(g, t, 1665); put(g, txt('場面2  おしおき', 'gothic', 62, YEL, INK, 10), 40, 1476, 1, -1.9, ax=0); return g
    g = stage(t); d = strike(t); n = int((t + 1e-6) // 2); k = t - 2 * n; hit = n >= 1 and k < .8; x0 = KX[min(n, 2)]; px = KX[min(max(n - 1, 0), 2)]; kx = lerp(px, x0, eio(P(k, .5, .8))) if n >= 1 else 330; sq = .20 * math.exp(-k * 6) * math.cos(k * 22) if n >= 1 else 0
    put(g, usu('back'), VW / 2, 1090); fear = cl(t / 6); em = 'scared' if t < 2 else 'cry' if k > 1.0 and n < 2 else 'panic'
    put(g, spr('Z', em), 760 + (2 + 7 * fear) * math.sin(ts * 47), 1290 - (60 * math.sin(math.pi * P(k, 0, .4)) if hit else 0), .86, (1.5 + 4 * fear) * math.sin(ts * 11), 1, 1 - sq * .4, 1 + sq * .6, ay=1.)
    ky = lerp(360, 1128, d) + (5 * math.sin(ts * 60) if (t % 2) > 1.45 and d == 0 else 0)
    if d < .6: put(g, shape('ksh', 460, 90, lambda c: (c.save(), c.translate(230, 45), c.scale(1, .19), c.arc(0, 0, 210, 0, 7), c.restore(), fill(c, (20, 40, 10), .5))), kx, 1118, .7 + .3 * P(t % 2, 1.2, .7))
    put(g, kine(), kx, ky, 1, 0, 1, ay=1.)
    if hit:  # もちが飛ぶ
        for j in range(16): a = -math.pi * (.08 + .84 * ((j * 7) % 16) / 15); v = 700 + (j * 211 % 620); put(g, shape(('mc', j % 3), 90, 90, lambda c, j=j: (c.arc(45, 45, 26 + 8 * (j % 3), 0, 7), fill(c, MO, 1, (70, 120, 30), 7))), x0 * 0 + px + math.cos(a) * v * k, 1100 + math.sin(a) * v * 1.5 * k + 1900 * k * k, 1, 0, 1 - P(k, .55, .25))
    blend(g, usu('front'), 30, 1086); put(g, txt('ずんだ', 'gothic', 84, (70, 120, 30)), VW / 2, 1352)
    z = 1 + .22 * eio((t - 4.3) / 1.6); s = 24 * math.exp(-k * 9) if n >= 1 else 0
    if z > 1.001 or s > .4: g = np.ascontiguousarray(cv2.warpAffine(g, np.float32([[z, 0, VW / 2 - lerp(540, 640, P(t, 4.3, 1.6)) * z + s * math.sin(t * 90)], [0, z, 900 - 900 * z + s * math.sin(t * 77)]]), (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
    if t < 1.7: q = 1 - eo(P(t, 1.45, .25)); slam(g, txt('おしおき', 'mincho', 270, WHITE, (190, 10, 40), 44, (0, 0, 0)), VW / 2 - 1100 * (1 - q), 250, P(t, .02, .16), -6); put(g, txt('『ずんだもち つき』', 'gothic', 92, YEL, INK, 14), VW / 2 + 1100 * (1 - q), 452, back(P(t, .4, .2)), -4)
    else: hdr(g, 'さっきと 同じ曲', back(P(t, 1.75, .2)), YEL, 112)
    songbar(g, t, 1665); put(g, txt('場面2  おしおき', 'gothic', 62, YEL, INK, 10), 40, 1476, 1, -1.9, ax=0); return g
def ctflat(t, ev, arg):  # おもちになった
    ts = TS(); g = court(t, 3, .8); speed(g, ts, LIME, .3); w = .03 * math.sin(ts * 9); put(g, shape('dish', 960, 240, lambda c: (c.save(), c.translate(480, 120), c.scale(1, .22), c.arc(0, 0, 460, 0, 7), c.restore(), fill(c, (250, 246, 240), 1, INK, 14))), VW / 2, 1180)
    put(g, shape('mochi30', 860, 330, lambda c: (c.move_to(30, 290), c.curve_to(10, 20, 850, 20, 830, 290), c.curve_to(700, 330, 160, 330, 30, 290), fill(c, MO, 1, (60, 104, 26), 14), c.save(), c.translate(250, 100), c.rotate(-.25), c.scale(1, .4), c.arc(0, 0, 90, 0, 7), c.restore(), fill(c, (226, 250, 190), .8))), VW / 2, 1120, back(P(t + .1, 0, .25)), 0, 1, 1 + w, 1 - w)
    put(g, spr('Z', 'panic'), VW / 2, 1150, .98 * back(P(t + .1, 0, .25)), 3 * math.sin(ts * 8), 1, 1.35 + w, .42 - w, ay=1.); ptxt(g, word('もちもち', 230, YEL, (24, 60, 10), (120, 220, 60)), VW / 2, 330, inn(t + .1), 12, 0, -6); return g
def mini(k, t):  # 見くらべ用の小さい場面
    def mk(): 
        f = B0[k]; a = f(t, {}, ''); return a[380:1330].copy()
    return memo(('mini', k), mk)
def ctboth(t, ev, arg):
    a, b, c = (E(ev, q) for q in 'abc'); g = court(t, 1.6, .5); hdr(g, 'どっちも 合う！？', back(P(t + .1, 0, .2)), YEL)
    for i, (k, tt, s, x, y) in enumerate((('ctel', 3.0, '裁判の前', 290, 680), ('ctmochi', 3.45, 'おしおき', 790, 730))):
        v = (a, b)[i]; q = back(P(v, 0, .22)) if v >= 0 else 0
        if q > .02: m = memo(('mn', i), lambda: cv2.copyMakeBorder(cv2.resize(mini(k, tt), (470, 414 + 90), interpolation=cv2.INTER_AREA), 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=(YEL if i else PK)[::-1])); put(g, np.dstack([m, np.full(m.shape[:2], 255, np.uint8)]), x, y, q, -3 + 6 * i); put(g, txt(s, 'gothic', 100, WHITE, INK, 16), x, y + 268, q, -3 + 6 * i)
    if c >= 0: slam(g, txt('同じ曲！', 'gothic', 210, WHITE, (200, 10, 90), 34, (0, 0, 0)), VW / 2, 1168, P(c, 0, .2), -5)
    return g
def note8(col, s, key):  # 曲のカード
    return shape(('nc30', key), 440, 300, lambda c: (rrect(c, 10, 10, 420, 280, 34), fill(c, BLK, 1, col, 16)))
def ctmoto(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 2, .55); quad(g, cut('tri', (0, 0, 1, 1), 960, 540), [(40, 390), (1050, 330), (1040, 880), (60, 940)]); hdr(g, '裁判の前の 重い曲', back(P(t + .1, 0, .2)), WHITE, 104)
    if a < 0: big(g, 'じつは…', VW / 2, 1110, back(P(t, .9, .2)), 190, YEL)
    else: ptxt(g, word('おしおき', 250, YEL, (120, 10, 20), (255, 60, 40)), VW / 2, 690, inn(a), -8, 0, -6); slam(g, txt('の曲だった！', 'gothic', 160, WHITE, (200, 10, 40), 28, (0, 0, 0)), VW / 2, 1090, P(a, .12, .2), -6); speed(g, TS(), (255, 80, 90), .5 * (1 - P(a, .3, .5)))
    return g
def ctswap(t, ev, arg):
    f, m = E(ev, 'f'), E(ev, 'm'); ts = TS(); g = court(t, 2.6, .5); two = f >= 0; hdr(g, '小高さん「悪ふざけに したい」' if not two else '曲の お引っこし', back(P(t + .1, 0, .2)) if not two else 1, YEL if not two else WHITE, 74 if not two else 112)
    for i, (s, c, x) in enumerate((('裁判の前', (110, 180, 255), 285), ('おしおき', R3, 795))): put(g, shape(('rm30', i), 480, 720, lambda k: (rrect(k, 10, 10, 460, 700, 40), fill(k, (30, 22, 40), .94, c, 14), rrect(k, 10, 10, 460, 130, 40), fill(k, c))), x, 790, back(P(t, .05 + .1 * i, .2))); put(g, txt(s, 'gothic', 92, WHITE, INK, 8), x, 505, back(P(t, .05 + .1 * i, .2)))
    q = eio(P(m, 0, .5)) if m >= 0 else 0; hx, hy = lerp(795, 285, q), lerp(700, 800, q) - 150 * math.sin(math.pi * q); w = 6 * math.sin(ts * 9) * (not two); put(g, note8((255, 96, 100), 0, 'h'), hx, hy, back(P(t, .3, .2)), w); put(g, txt('重い曲', 'mincho', 116, (255, 96, 100)), hx, hy, back(P(t, .3, .2)), w)
    if two: q2 = back(P(f, 0, .25)); by = 14 * abs(math.sin(ts * 8)); put(g, note8(YEL, 0, 'f'), 795, 985 - by if m < 0 else lerp(985, 800, q) - by, q2); put(g, txt('楽しい曲', 'pop', 96, YEL), 795, 985 - by if m < 0 else lerp(985, 800, q) - by, q2)
    if m >= .45: big(g, '捨てずに 使った！', VW / 2, 1240, back(P(m, .45, .2)), 116, YEL)
    return g
def ctkiku(t, ev, arg):  # ずっと聞かされていた
    a = E(ev, 'a'); ts = TS(); g = court(t, 5, .5); quad(g, cut('cast', (0, 0, 1, .78), 960, 500), [(40, 360), (1050, 300), (1040, 800), (60, 860)], (110, 180, 255)); hdr(g, '裁判の前から…', back(P(t + .1, 0, .2)))
    if a >= 0: [put(g, txt('♪', 'gothic', 150, R3, INK, 14), 160 + i * 190, 560 + 60 * math.sin(ts * 4 + i), back(P(a, .05 * i, .2)), 10 * math.sin(ts * 5 + i)) for i in range(5)]; slam(g, txt('おしおきの曲', 'mincho', 160, WHITE, (190, 10, 40), 28, (0, 0, 0)), VW / 2 - 10, 878, P(a, .2, .2), -5)
    stand(g, 'Z', 'scared' if a < 0 else 'panic', 880, 985, .54); return g
def ctowari(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 7, .55); quad(g, cut('mk1', (.18, 0, .82, 1), 900, 700) if a < 0 else cut('s0', (0, 0, 1, 1), 960, 540), [(110, 350), (970, 300), (960, 860), (130, 910)] if a < 0 else [(40, 400), (1050, 340), (1040, 890), (60, 940)]); hdr(g, 'トラウマの曲は？' if a < 0 else 'くわしくは 長い動画で', 1, YEL, 112 if a < 0 else 84); stand(g, 'Z', 'scared' if a < 0 else 'happy', 790, 880, .66); stand(g, 'M', 'smile', 260, 860, .66); return g
B0 = {k: v for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v) and k != 'ct'}
def fin2(f): return lambda t, ev, arg: (lambda g: (sub(g), cr(g), g)[2])(np.ascontiguousarray(f(t, ev, arg)))
B = {k: fin2(v) for k, v in B0.items()}
