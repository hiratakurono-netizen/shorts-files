# 『ペルソナ4』「雨の日だけ、曲が消える」ショート：黄色と黒、テレビの色じま、商店街。町・人・肉丼・曲・雨音は自作。公式の画像は、形も色も変えずに四角のまま置く
from vkit import *
ZSPR = {}
P4Y, P4O, BK, RB = (255, 222, 20), (255, 140, 20), (20, 18, 16), ((230, 50, 50), (250, 140, 30), (255, 222, 20), (60, 180, 80), (40, 120, 220))
CR = '©ATLUS ©SEGA　画像：『ペルソナ4 ザ・ゴールデン』　※個人の非公式チャンネルです'
GY = 1235   # 道の線
def raw(n): return memo(('p', n), lambda: cv2.imread(f'img/1113000/{n}.jpg'))
def big(g, s, x, y, q, px, col=BK, st=P4Y, sw=None, rot=0, fn='gothic', sh=(0, 0, 0)): put(g, txt(s, fn, px, col, st, sw or max(12, px // 7), sh), x, y, q, rot)
# ---------- 町（横に流れる商店街） ----------
PER = 2640
def shops():  # 店なみ（1周分）。透明な絵
    def f(c):
        def tx(s, x, y, px, col): im = txt(s, 'gothic', px, col); JOB.append((im, x, y))
        def house(x, w, h, wall, roof, sign, sc, aw, kind):
            y = 1000 - h; c.rectangle(x, y, w, h); fill(c, wall, 1, INK, 8); poly(c, [(x - 22, y + 6), (x + 26, y - 74), (x + w - 26, y - 74), (x + w + 22, y + 6)]); fill(c, roof, 1, INK, 8)
            for i in range(int(w // 34)): c.move_to(x + 10 + i * 34, y + 2); c.line_to(x + 34 + i * 32, y - 70); rgb(c, INK, .3); c.set_line_width(4); c.stroke()
            for i in range(2): xx = x + w * (.14 + .44 * i); c.rectangle(xx, y + 44, w * .28, 108); fill(c, (214, 236, 244), 1, INK, 7); c.rectangle(xx + w * .13, y + 44, 6, 108); fill(c, INK); c.rectangle(xx - 8, y + 152, w * .28 + 16, 12); fill(c, (120, 86, 60), 1, INK, 5)
            c.rectangle(x + 14, y + 190, w - 28, 92); fill(c, sc, 1, INK, 8); tx(sign, x + w / 2, y + 236, 74, WHITE if sum(sc) < 460 else INK)
            ya = y + 296
            if kind == 'aw':
                n = 7; ww = (w + 20) / n
                for i in range(n): poly(c, [(x - 10 + i * ww + 8, ya), (x - 10 + (i + 1) * ww + 8, ya), (x - 10 + (i + 1) * ww, ya + 78), (x - 10 + i * ww, ya + 78)]); fill(c, aw if i % 2 == 0 else (250, 246, 236), 1, INK, 6)
                for i in range(n): c.arc(x - 10 + (i + .5) * ww, ya + 78, ww / 2, 0, math.pi); fill(c, aw if i % 2 == 0 else (250, 246, 236), 1, INK, 6)
            else:  # のれん
                c.rectangle(x + 30, ya + 6, w - 60, 10); fill(c, (90, 60, 40), 1, INK, 5); m = 4; ww = (w - 90) / m
                for i in range(m): c.rectangle(x + 45 + i * ww + 3, ya + 14, ww - 6, 128); fill(c, aw, 1, INK, 6)
            yb = ya + (100 if kind == 'aw' else 150); c.rectangle(x + 26, yb, w - 52, 1000 - yb); fill(c, (74, 52, 44), 1, INK, 7)
            c.rectangle(x + 44, yb + 16, w * .42, 1000 - yb - 60); fill(c, (255, 236, 170), 1, INK, 6); c.rectangle(x + w * .56, yb + 16, w * .30, 1000 - yb - 16); fill(c, (150, 104, 66), 1, INK, 6); c.rectangle(x + w * .59, yb + 34, w * .24, 120); fill(c, (255, 236, 170), 1, INK, 5)
            if kind == 'aw':
                for i in range(4): c.arc(x + 74 + i * w * .1, 1000 - 66, 22, 0, 7); fill(c, ((230, 90, 60), (255, 200, 60), (120, 180, 70), (240, 150, 60))[i], 1, INK, 5)
        house(30, 470, 700, (232, 214, 180), (92, 88, 104), 'ほん', (46, 110, 70), (70, 160, 90), 'aw')
        house(560, 440, 640, (206, 186, 160), (128, 66, 52), 'とうふ', (40, 74, 150), (54, 100, 190), 'noren')
        house(1080, 500, 730, (240, 226, 196), (76, 92, 96), 'そうざい', (200, 60, 40), (232, 90, 50), 'aw')
        house(1660, 450, 660, (216, 160, 130), (96, 72, 88), '中華', (190, 24, 30), (214, 34, 40), 'noren')
        house(2170, 420, 690, (222, 222, 210), (70, 100, 84), '花や', (150, 80, 150), (190, 120, 200), 'aw')
        for x in (522, 1622): c.rectangle(x - 13, 20, 26, 980); fill(c, (130, 124, 124), 1, INK, 7); c.rectangle(x - 90, 90, 180, 16); fill(c, (110, 104, 104), 1, INK, 6); [(rrect(c, x + d, 60, 20, 32, 5), fill(c, (230, 230, 224), 1, INK, 5)) for d in (-80, -30, 14, 62)]
        rrect(c, 1012, 770, 64, 110, 18); fill(c, (222, 40, 36), 1, INK, 7); c.rectangle(1026, 880, 36, 120); fill(c, (190, 30, 30), 1, INK, 6); c.rectangle(1024, 806, 40, 10); fill(c, INK)
    JOB.clear(); a = shape('shops', PER, 1010, f).copy(); al = a[:, :, 3:].copy(); q = a[:, :, :3].copy(); [put(q, im, x, y) for im, x, y in JOB]; return np.dstack([q, al])
JOB = []
def grade(a, r):  # 雨の日の色：くらく、青く
    x = a[:, :, :3].astype(np.float32); g = x @ np.array([.114, .587, .299], np.float32); y = (x * .42 + g[:, :, None] * .58) * np.array([.86, .68, .60], np.float32) * .92; z = np.clip(y, 0, 255).astype(np.uint8); return np.dstack([z, a[:, :, 3]]) if a.shape[2] == 4 else z
def sky(r):
    def mk():
        k = np.linspace(0, 1, GY)[:, None, None]; c0, c1 = (((40, 170, 255), (190, 240, 255)) if not r else ((66, 54, 48), (140, 124, 116))); a = np.array(c0) * (1 - k) + np.array(c1) * k; a = np.broadcast_to(a, (GY, VW, 3)).astype(np.uint8).copy()
        if not r: blend(a, shape('ray', VW, GY, lambda c: ([(poly(c, [(860, 360), (860 + 1800 * math.cos(i * .349), 360 + 1800 * math.sin(i * .349)), (860 + 1800 * math.cos(i * .349 + .17), 360 + 1800 * math.sin(i * .349 + .17))]), fill(c, WHITE, .20)) for i in range(18)], c.arc(860, 360, 92, 0, 7), fill(c, (255, 250, 220), 1, P4O, 12))), 0, 0)
        for i, (x, y, s) in enumerate(((180, 330, 1.), (560, 420, .8), (900, 300, 1.1), (330, 250, .9))): (blend(a, cv2.resize(cloud(1), None, fx=s * 1.5, fy=s * 1.5), x - 260, y - 160, .8) if r else blend(a, cv2.resize(cloud(0), None, fx=s * .8, fy=s * .8), x - 150, y - 60, .95) if i in (0, 1) else None)
        blend(a, shape(('hill', r), VW, 400, lambda c: (c.move_to(0, 400), c.line_to(0, 210), c.curve_to(200, 40, 420, 60, 620, 190), c.curve_to(760, 90, 960, 80, 1080, 170), c.line_to(1080, 400), c.close_path(), fill(c, (96, 160, 90) if not r else (74, 90, 100)))), 0, GY - 640); return a
    return memo(('sky', r), mk)
def cloud(r): return shape(('cld', r), 420, 220, lambda c: ([c.arc(x, y, q, 0, 7) or c.close_path() for x, y, q in ((110, 130, 64), (190, 92, 78), (280, 110, 70), (335, 150, 46), (80, 160, 40))], c.rectangle(80, 130, 260, 66), fill(c, (255, 255, 255) if not r else (92, 98, 112))))
def strip(r): return memo(('strip', r), lambda: grade(shops(), 1) if r else shops())
def road(r):
    def f(c):
        c.rectangle(0, 0, VW, VH - GY); fill(c, (176, 168, 160) if not r else (74, 80, 94)); c.rectangle(0, 0, VW, 46); fill(c, (206, 198, 186) if not r else (98, 104, 118)); c.rectangle(0, 44, VW, 8); fill(c, INK, .6)
    return shape(('road', r), VW, VH - GY, f)
def town0(off, r):
    g = np.zeros((VH, VW, 3), np.uint8); g[:GY] = sky(r); st = strip(r); o = int(off) % PER; y = GY - 1000
    for x in (-o, PER - o):
        if x < VW and x + PER > 0: blend(g, st, x, y)
    blend(g, road(r), 0, GY)
    if r:  # ぬれた道に、町がうつる
        h = 420; ref = cv2.flip(g[GY - h * 2:GY], 0); ref = cv2.resize(ref, (VW, h)); ts = TS(); mx = np.tile(np.arange(VW, dtype=np.float32), (h, 1)); yy = np.arange(h, dtype=np.float32)[:, None]; mx += 7 * np.sin(yy * .09 + ts * 3.2) * (yy / h + .2); ref = cv2.remap(ref, mx, np.broadcast_to(yy, (h, VW)).astype(np.float32).copy(), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); g[GY + 50:GY + h] = cv2.addWeighted(g[GY + 50:GY + h], .56, ref[50:], .44, 0)
    return g
def town(off, r):
    if r <= 0 or r >= 1: return town0(off, int(r >= 1))
    return cv2.addWeighted(town0(off, 0), 1 - r, town0(off, 1), r, 0)
def rain(g, a=1., slow=1.):  # 雨のすじ（2まい）と、地面の輪
    if a <= 0: return
    def mk(n, L, w, seed):
        r = np.random.default_rng(seed); return shape(('rn', seed), VW + 200, VH, lambda c: [(c.move_to(x, y), c.line_to(x - L * .13, y + L), rgb(c, (226, 238, 255), al), c.set_line_width(w), c.stroke()) for x, y, al in zip(r.uniform(0, VW + 200, n), r.uniform(-L, VH, n), r.uniform(.25, .75, n))])
    ts = TS() * slow
    for n, L, w, sd, v in ((130, 90, 3, 1, 2300), (90, 170, 5, 2, 3300)):
        s = mk(n, L, w, sd); y = int(ts * v) % VH; x = -100 - int(y * .13) % 100
        blend(g, s, x, y - VH, a * .8); blend(g, s, x, y, a * .8)
    for i in range(16):
        ph = ts * 1.5 + i * .618; k = ph % 1; r_ = np.random.default_rng(int(ph) * 37 + i); x, y = r_.integers(20, VW - 20), r_.integers(GY + 60, GY + 330); q = int(10 + 60 * k); cv2.ellipse(g, (int(x), int(y)), (q, int(q * .3)), 0, 0, 360, (240, 226, 214), 3, cv2.LINE_AA) if a * (1 - k) > .35 else None
def umb(col): return shape(('umb', col), 520, 560, lambda c: (c.rectangle(254, 60, 12, 420), fill(c, (90, 70, 60), 1, INK, 6), c.move_to(20, 236), c.curve_to(40, 20, 480, 20, 500, 236), [c.curve_to(500 - 96 * i - 20, 196, 500 - 96 * i - 76, 196, 500 - 96 * (i + 1), 236) for i in range(5)], c.close_path(), fill(c, col, 1, INK, 10), [(c.move_to(260, 72), c.curve_to(260 + d * .7, 90, 260 + d, 150, 260 + d, 226), rgb(c, INK, .55), c.set_line_width(5), c.stroke()) for d in (-144, -48, 48, 144)], c.arc(260, 62, 12, 0, 7), fill(c, INK)))
def man(g, w, e, x, foot, s, um=0, walk=0, rot=0.):
    ts = TS(); a = spr(w, e); b = abs(math.sin(ts * 9)) * 22 * walk; rr = rot + (4 * math.sin(ts * 9) if walk else 1.2 * math.sin(ts * 1.7 + (w == 'M'))); b += (4 if CALM else 7) * abs(math.sin(ts * (5 if CALM else 8.2))) if talking(w) else 0
    if um: u = umb((120, 200, 70) if w == 'Z' else (250, 130, 180)); q = back(um); h = a.shape[0] * s; put(g, u, x + (110 if w == 'Z' else -100) * s, foot - h - 40 * s, q * s * 1.75, (5 if w == 'Z' else -5) + 1.5 * math.sin(ts * 1.4), ay=.42)
    foot += (a.shape[0] - memo(('ft', id(a)), lambda: int(np.where(a[:, :, 3].max(1) > 40)[0].max()))) * s; fy = foot - (a.shape[0] - memo(('ft', id(a)), lambda: 0)) * s
    cv2.ellipse(g, (int(x), int(fy - 4)), (int(150 * s), int(26 * s)), 0, 0, 360, (40, 36, 40), -1, cv2.LINE_AA); put(g, a, x, foot - b, s, rr, ay=1.)
# ---------- 画面の部品（黄色と黒） ----------
def stripe(w, h, key='st'): return shape((key, w, h), w, h, lambda c: (c.rectangle(0, 0, w, h), fill(c, P4Y), [(poly(c, [(x, h), (x + h, 0), (x + h + 34, 0), (x + 34, h)]), fill(c, BK)) for x in range(-h - 40, w + 40, 72)]))
def head2(g, s, px=112, q=1., sub=None):
    y0 = -230 * (1 - q); blend(g, shape('hd30', VW, 300, lambda c: (poly(c, [(0, 0), (VW, 0), (VW, 200), (0, 262)]), fill(c, P4Y), [(poly(c, [(0, 262 + i * 7), (VW, 200 + i * 7), (VW, 207 + i * 7), (0, 269 + i * 7)]), fill(c, RB[i])) for i in range(5)])), 0, y0)
    im = txt(s, 'gothic', px, BK); z = min(1, 1020 / im.shape[1]); put(g, im, VW / 2, 122 + y0, z, -3.2)
def sub(g):  # 字幕：黒い札、名前は黄色い札（ななめ）
    it = cur(); ts = TS()
    if not it['text'] or ts < it['vs'] - .1: return
    e = eo((ts - it['vs'] + .1) / .14); a, n = subimg(it, 'gothic', 78, 980, {'w': WHITE, 'y': P4Y, 'r': (255, 130, 90)}, BK, 6, 1.32); y0 = 1395 + 30 * (1 - e)
    blend(g, shape('sb30', VW, 330, lambda c: (poly(c, [(0, 52), (VW, 14), (VW, 300), (0, 322)]), fill(c, BK, .95), poly(c, [(0, 46), (VW, 8), (VW, 20), (0, 58)]), fill(c, P4Y), poly(c, [(0, 322), (VW, 300), (VW, 312), (0, 330)]), fill(c, P4Y))), 0, y0, e)
    nm = 'ずんだもん' if it['who'] == 'Z' else '四国めたん'; blend(g, shape(('nm30', it['who']), 420, 80, lambda c: (poly(c, [(0, 12), (396, 0), (416, 62), (0, 78)]), fill(c, (150, 214, 60) if it['who'] == 'Z' else (255, 140, 190), 1, BK, 6))), 0, y0 - 34, e); put(g, txt(nm, 'gothic', 46, BK), 200, y0 + 4, 1, -1.6, e); put(g, a, VW / 2, y0 + 188, 1, -1.2, e)
def foot(g, note=1): put(g, txt(CR, 'round', 25, WHITE, BK, 5), 20, 1886, ax=0); note and put(g, txt('※町・曲・雨の音は 自作の再現です', 'round', 30, P4Y, BK, 5), 20, 1842, ax=0)
def sndbar(g, s, lv, x=60, y=1140, col=P4Y, on=1):  # いま聞こえている音
    blend(g, shape(('sb', len(s) > 5), 960, 128, lambda c: (poly(c, [(8, 16), (952, 2), (944, 112), (0, 124)]), fill(c, BK, .92, col, 7))), x, y); im = txt(s, 'gothic', 62, WHITE if on else (150, 150, 156)); put(g, im, x + 34, y + 64, min(1, 470 / im.shape[1]), -.8, ax=0); ts = TS()
    for i in range(16): h = 10 + (80 * lv * (.3 + .7 * abs(math.sin(i * 1.9 + ts * 9) * math.cos(i * .7 - ts * 5))) if on else 0); xx = x + 540 + i * 24; cv2.rectangle(g, (xx, int(y + 60 - h / 2)), (xx + 13, int(y + 60 + h / 2)), (col if on else (120, 120, 126))[::-1], -1)
def kk(): return shape('kk30', 1000, 190, lambda c: (poly(c, [(20, 26), (990, 6), (975, 164), (6, 184)]), fill(c, BK, 1, WHITE, 8)))
def ray2(): return shape('ray2', 2400, 2400, lambda c: [(poly(c, [(1200, 1200), (1200 + 1700 * math.cos(i * .349), 1200 + 1700 * math.sin(i * .349)), (1200 + 1700 * math.cos(i * .349 + .17), 1200 + 1700 * math.sin(i * .349 + .17))]), fill(c, WHITE, .45)) for i in range(18)])
def drop(g, x, y, k):  # しずく
    if k < 0 or k > .5: return
    q = P(k, 0, .12); yy = lerp(y - 460, y, q ** 1.6); put(g, shape('dr30', 90, 130, lambda c: (c.move_to(45, 8), c.curve_to(60, 50, 84, 70, 82, 90), c.arc(45, 88, 36, 0, math.pi), c.curve_to(6, 70, 30, 50, 45, 8), fill(c, (130, 200, 255), 1, INK, 7), c.arc(32, 88, 9, 0, 7), fill(c, WHITE))), x, yy, 1.1) if q < 1 else [put(g, shape('dr30', 90, 130, lambda c: 0), x + d * 220 * (k - .12), y - 60 * math.sin(P(k, .12, .3) * math.pi), .42, 0, 1 - P(k, .3, .2)) for d in (-1, 1)]
# ---------- 場面 ----------
def ctwalk(t, ev, arg):  # 晴れ → ポツ、ポツ → ザーッ
    ts = TS(); a, b, c = E(ev, 'a'), E(ev, 'b'), E(ev, 'c'); t0 = t; stop = c if c >= 0 else 0; off = 180 + 340 * (t - stop) + (340 * .5 * (1 - (1 - P(c, 0, .5)) ** 2) * .5 if c >= 0 else 0); r = P(c, 0, .35) if c >= 0 else 0
    g = town(off, r); wk = 1 if a < 0 else 0 if c >= 0 else .5; em = 'happy' if a < 0 else 'hip' if b < 0 else 'shock' if c < 0 else ('panic' if c < .9 else 'scared' if not cur()['text'] else 'shock')
    man(g, 'Z', em, 540, 1350, .86, 0, wk); 
    if a >= 0: drop(g, 500, 520, a)
    if b >= 0: drop(g, 590, 500, b)
    if 0 <= a and c < 0: big(g, 'ポツ…', 300, 690, back(P(a, .1, .15)), 120, WHITE, (30, 80, 160), 20, -8); b >= 0 and big(g, 'ポツ…', 800, 600, back(P(b, .1, .15)), 120, WHITE, (30, 80, 160), 20, 7)
    if c >= 0: rain(g, min(1, c / .2)); q = back(P(c, .02, .18)); s = 1 - P(c, 1.0, .3); s > 0 and big(g, 'ザーッ！', 540, 560, q * (1 + .02 * math.sin(ts * 60)), 230, WHITE, (30, 80, 160), 34, -6) if 1 - s < 1 else None
    if c < 0: head2(g, 'この町 雨がふると…')
    else: head2(g, '曲が 消えた！' if c > .9 else 'この町 雨がふると…')
    if not cur()['text'] or c >= 0: sndbar(g, '♪ 町の曲' if c < 0 else '♪ 町の曲…', 1, 60, 1120 if cur()['text'] else 1430, on=c < 0) if not cur()['text'] or c > .9 else None
    sub(g); foot(g); return g
def panel(g, n, y, q=1.):  # 公式の画像
    p = memo(('pp', n), lambda: fit(raw(n), VW)); X = int((1 - eo(q)) * VW); paste(g, p, X, y); h = p.shape[0]
    for i in range(5): cv2.rectangle(g, (X, y - 30 + i * 6), (VW, y - 25 + i * 6), RB[i][::-1], -1); cv2.rectangle(g, (X, y + h + i * 6), (VW, y + h + 5 + i * 6), RB[4 - i][::-1], -1)
    return h
def ybg(k=0):  # 黄色い背景：ゆっくり流れるななめの帯と点
    ts = TS(); g = np.empty((VH, VW, 3), np.uint8); g[:] = P4Y[::-1] if not k else (34, 28, 26); d = shape(('yd', k), VW + 160, VH + 160, lambda c: [(c.arc(i * 80 + (j % 2) * 40, j * 40, 13 - 9 * j / 52, 0, 7), fill(c, P4O if not k else P4Y, .55 if not k else .13)) for j in range(52) for i in range(16)]); blend(g, d, -(ts * 26) % 80 - 80, -80 - (ts * 14) % 80); return g
def ctgame(t, ev, arg):  # 『ペルソナ4』の商店街（公式の画像）
    a, b = E(ev, 'a'), E(ev, 'b'); g = ybg(); head2(g, '『ペルソナ4』の 商店街'); panel(g, 's2', 420, P(t, 0, .22))
    if a >= 0: put(g, kk(), 540, 1190, back(P(a, 0, .2))); big(g, '雨の日だけ', 280, 1192, back(P(a, 0, .2)), 86, WHITE, BK, 6, -1.4); a > .35 and big(g, '曲が 消える', 760, 1184, back(P(a, .35, .2)), 92, P4Y, BK, 6, -1.4)
    sub(g); foot(g, 0); return g
def ctenshutsu(t, ev, arg):
    a = E(ev, 'a'); g = ybg(1); head2(g, 'バグ？ わすれた？' if a < 0 else 'わざと 静かにした'); panel(g, 's2', 420); g[420:1028] = cv2.convertScaleAbs(g[420:1028], alpha=1.)
    if a < 0: man(g, 'Z', 'jito', 800, 1400, .52)
    else: put(g, kk(), 540, 1190, back(P(a, 0, .2))); big(g, '雨の音だけの', 300, 1194, back(P(a, 0, .2)), 78, WHITE, BK, 6, -1.4); big(g, '演出', 800, 1184, back(P(a, .3, .2)), 150, P4Y, BK, 8, -1.4)
    sub(g); foot(g, 0); return g
def scene_rain(g_off, t, em='normal', um=1., z=1.):
    g = town0(g_off, 1); man(g, 'M', 'smile' if em != 'sad' else 'normal', 270, 1345, .74, um); man(g, 'Z', em, 800, 1350, .74, um); rain(g, .95)
    if z != 1: g = cv2.warpAffine(g, np.float32([[z, 0, 540 - 540 * z], [0, z, 900 - 900 * z]]), (VW, VH), flags=cv2.INTER_LINEAR)
    return g
def ctlisten(t, ev, arg):  # 雨だけを聞く
    g = scene_rain(1240, t, 'normal' if t < 4 else 'sad', back(P(t, .1, .25)), 1 + .05 * eio(t / 7)); head2(g, '耳を すませてみて')
    if not cur()['text']: sndbar(g, '雨の音 だけ', .5, 60, 1420, (150, 210, 255)); big(g, '曲なし', 540, 1660, back(P(t - (cur()['t0'] - (TS() - t)), 0, .2)), 120, WHITE, BK, 16)
    sub(g); foot(g); return g
def ctremake(t, ev, arg):
    a = E(ev, 'a'); g = ybg(); head2(g, 'リメイクの 作曲者'); panel(g, 's6', 420, P(t, 0, .22)); put(g, kk(), 540, 1150, back(P(t, .1, .2))); big(g, '『ペルソナ4 リバイバル』', 540, 1118, back(P(t, .1, .2)), 66, P4Y, BK, 4, -1.4); big(g, '2027年 2月18日 発売', 540, 1192, back(P(t, .2, .2)), 58, WHITE, BK, 4, -1.4)
    if a >= 0: big(g, 'すごく 悩んだ', 540, 1150, 2 - back(P(a, 0, .2)), 150, WHITE, (30, 80, 160), 28, -4)
    sub(g); foot(g, 0); return g
def tv(g, x, y, w, h, scr, lab, on, col):  # 自作のテレビ
    k = f'tv{w}{on}{col}'; blend(g, shape(k, w + 60, h + 150, lambda c: (c.move_to(w * .35, 70), c.line_to(w * .22, 4), rgb(c, BK), c.set_line_width(10), c.stroke(), c.move_to(w * .6, 70), c.line_to(w * .75, 4), c.stroke(), rrect(c, 8, 62, w + 44, h + 60, 36), fill(c, (col if on else (120, 116, 110)), 1, BK, 12))), x - 30, y - 92); g[y:y + h, x:x + w] = scr if on else cv2.convertScaleAbs(scr, alpha=.35); cv2.rectangle(g, (x, y), (x + w, y + h), BK[::-1], 12)
def mini(k):
    def mk(): a = town0(1240, 1); (man(a, 'Z', 'sad', 540, 1350, .8, 1), None); rain(a, .95); return cv2.resize(a[430:1390, 60:1020], (440, 440), interpolation=cv2.INTER_AREA)
    return memo('mini30', mk).copy()
def ctdocchi(t, ev, arg):  # 静かなまま？ 曲を付ける？
    a, b, c = E(ev, 'a'), E(ev, 'b'), E(ev, 'c'); ts = TS(); g = ybg(); head2(g, 'どうする…？'); m = mini(0)
    for i, (x, l, e, col) in enumerate(((60, '静かなまま', a, (110, 190, 255)), (580, '曲をつける', b, P4O))):
        s = m.copy(); i and [put(s, txt('♪', 'gothic', 130, P4Y, BK, 16), 80 + 90 * j, 120 + 40 * math.sin(ts * 5 + j), 1, 10 * math.sin(ts * 4 + j)) for j in range(4)]; tv(g, x, 470, 440, 440, s, l, e >= 0, col); e >= 0 and big(g, l, x + 220, 1010, back(P(e, 0, .2)), 84, WHITE, BK, 16, -3 if i == 0 else 3)
    if c >= 0: big(g, 'どっち！？', 540, 1200, back(P(c, 0, .18)), 210, (230, 40, 40), WHITE, 22, -5)
    sub(g); foot(g, 0); return g
def ctnew(t, ev, arg):
    a = E(ev, 'a'); ts = TS(); g = ybg(); blend(g, ray2(), -660, -400); head2(g, '答えは…')
    if a < 0: big(g, '雨の日のために…', 540, 700, back(P(t, .05, .2)), 118, WHITE, BK, 20, -4)
    else: q = 2 - back(P(a, 0, .2)); big(g, '新しい', 540, 560, q, 230, WHITE, BK, 34, -6); big(g, '曲！', 540, 850, q, 330, (230, 40, 40), WHITE, 40, -6); [put(g, txt('♪', 'gothic', 150, BK, WHITE, 14), 540 + 520 * eo(a * 1.4) * math.cos(i * .9) * 1., 720 + 520 * eo(a * 1.4) * math.sin(i * .9), 1, 30 * math.sin(ts * 4 + i), 1 - P(a, 1.6, .5)) for i in range(7)]; stand(g, 'Z', 'happy', 820, 1060, .56); stand(g, 'M', 'smile', 250, 1040, .56)
    sub(g); foot(g, 0); return g
def ctab(t, ev, arg):  # 聞きくらべ：A 雨だけ／B 曲つき
    ts = TS(); B2 = arg == 'B'; g = scene_rain(1240 if not B2 else 1240, t, 'normal' if not B2 else 'smile', 1, 1.04); col = (150, 210, 255) if not B2 else P4O; head2(g, '聞きくらべ')
    big(g, 'A' if not B2 else 'B', 150, 450, back(P(t, 0, .2)), 300, WHITE, (30, 90, 180) if not B2 else (220, 90, 0), 30, -6); big(g, '雨の音だけ' if not B2 else '雨と曲', 660, 460, back(P(t, .1, .2)), 128, WHITE, BK, 22, -3)
    if B2: [put(g, txt('♪', 'gothic', 120, P4Y, BK, 16), 120 + 210 * j + 20 * math.sin(ts * 2 + j), 640 + 60 * math.sin(ts * 2.2 + j * 1.3), 1, 14 * math.sin(ts * 3 + j)) for j in range(5)]
    if not cur()['text']: sndbar(g, '雨の音 だけ' if not B2 else '♪ 雨の日の曲', .5 if not B2 else 1, 60, 1450, col); B2 and put(g, txt('※この曲は 自作です（ゲームの曲ではありません）', 'round', 36, WHITE, BK, 6), 540, 1640)
    sub(g); foot(g); return g
def ctwhich(t, ev, arg):
    ts = TS(); g = np.zeros((VH, VW, 3), np.uint8); a = scene_rain(1240, t); g[:] = a; blend(g, shape('half30', VW, VH, lambda c: (poly(c, [(0, 0), (620, 0), (460, VH), (0, VH)]), fill(c, (30, 90, 180), .62), poly(c, [(620, 0), (VW, 0), (VW, VH), (460, VH)]), fill(c, (240, 110, 0), .62), poly(c, [(610, 0), (630, 0), (470, VH), (450, VH)]), fill(c, WHITE))), 0, 0); head2(g, 'あなたは どっち派？')
    for i, (x, s, l) in enumerate(((270, 'A', '雨の音だけ'), (800, 'B', '雨と曲'))): z = back(P(t, .1 + .15 * i, .2)) * (1 + .04 * math.sin(ts * 6 + i * 3)); big(g, s, x, 640, z, 420, WHITE, BK, 34); big(g, l, x, 950, z, 84, WHITE, BK, 16)
    big(g, 'コメントで 教えて！', 540, 1180, back(P(t, .6, .2)), 92, P4Y, BK, 18, -3); sub(g); foot(g, 0); return g
def donburi():  # 肉の山もりの丼（自作）
    def f(c):
        r = np.random.default_rng(4); c.save(); c.translate(450, 560); c.scale(1, .28); c.arc(0, 0, 400, 0, 7); c.restore(); fill(c, (250, 246, 236), 1, INK, 14)
        for lay in range(6):
            y = 520 - lay * 66; w = 380 - lay * 52
            for i in range(9 - lay): x = 450 + (i - (8 - lay) / 2) * (2 * w / (9 - lay)); a = r.uniform(-.35, .35); c.save(); c.translate(x, y + r.uniform(-14, 14)); c.rotate(a); c.scale(1, .5); c.arc(0, 0, 92, 0, 7); c.restore(); fill(c, ((150, 78, 40), (176, 96, 50), (132, 62, 34))[int(r.integers(0, 3))], 1, INK, 8); c.save(); c.translate(x - 10, y - 8); c.rotate(a); c.scale(1, .3); c.arc(0, 0, 56, math.pi, 5.6); c.restore(); rgb(c, (236, 180, 120)); c.set_line_width(9); c.stroke()
        [(c.arc(450 + 300 * math.cos(q), 300 + 180 * math.sin(q), 13, 0, 7), fill(c, (120, 200, 80), 1, INK, 4)) for q in np.arange(-2.6, -.4, .32)]; c.arc(450, 170, 58, 0, 7); fill(c, (255, 252, 240), 1, INK, 8); c.arc(450, 164, 30, 0, 7); fill(c, (255, 180, 30))
        c.move_to(44, 560); c.curve_to(80, 860, 250, 900, 300, 900); c.line_to(600, 900); c.curve_to(650, 900, 820, 860, 856, 560); c.curve_to(700, 660, 200, 660, 44, 560); c.close_path(); fill(c, (206, 30, 34), 1, INK, 14); c.move_to(120, 720); c.curve_to(300, 780, 600, 780, 780, 720); rgb(c, P4Y); c.set_line_width(20); c.stroke(); rrect(c, 300, 890, 300, 50, 12); fill(c, (160, 20, 26), 1, INK, 12)
    return shape('don30', 900, 960, f)
def ctniku(t, ev, arg):  # 雨の日の肉丼
    a = E(ev, 'a'); ts = TS(); g = ybg(1); blend(g, ray2(), -660, -300, .35)
    if a < 0: stand(g, 'Z', 'smug', 540, 460, 1.25); head2(g, 'ぼくは…'); sub(g); foot(g, 0); return g
    q = back(P(a, 0, .22)); head2(g, '雨の日 といえば…'); put(g, donburi(), 540, 800 + (1 - q) * 500, q * .98, 1.5 * math.sin(ts * 3)); [put(g, memo('stm', lambda: steam()), 260 + 190 * i, 470 - 60 * ((ts * .8 + i * .37) % 1), 1, 0, .55 * math.sin(math.pi * ((ts * .8 + i * .37) % 1))) for i in range(4)]
    e = E(ev, 'b'); u = eio(P(e, 0, .25)) if e >= 0 else 0; big(g, '肉丼！', 540, 1150 - 270 * u, (2 - back(P(a, .12, .2))) * (1 - .14 * u), 260, (230, 40, 40), WHITE, 36, -6)
    if e >= 0: big(g, '雨の日限定', 260, 420, back(P(e, 0, .2)), 92, BK, P4Y, 18, -12)
    if cur()['who'] == 'M' or e >= 0: stand(g, 'M', 'smile', 180, 960, .55); stand(g, 'Z', 'happy', 900, 980, .55)
    sub(g); foot(g, 0); return g
def steam(): a = np.zeros((300, 120, 4), np.uint8); a[:, :, :3] = 255; y, x = np.mgrid[0:300, 0:120]; a[:, :, 3] = (np.clip(1 - np.abs(x - 60 - 22 * np.sin(y / 38)) / 26, 0, 1) * np.sin(y / 300 * math.pi) * 150).astype(np.uint8); return a
B = {k: v for k, v in globals().items() if k.startswith('ct') and callable(v)}
