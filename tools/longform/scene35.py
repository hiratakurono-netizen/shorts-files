# 「血の色を変える」実験の部屋（自作）。縦・横どちらでも使う。飛びちった色は、アニメ塗りの絵の具ふう（体や傷は描かない）。被害者は「ずんだもち」
from hqlib import *
TILE, TILE2, NAVY2 = (222, 220, 236), (196, 192, 216), (34, 24, 52)
COLS = {'r': (188, 14, 30), 'b': (36, 126, 255), 'g': (150, 206, 58), 'y': (255, 188, 20), 'p': (255, 36, 146)}
NAMES = {'r': '赤', 'b': '青', 'g': '緑', 'y': '黄色', 'p': 'ピンク'}
LAY = lambda w, h: dict(fy=1040, cx=560, cy=700, R=250, ox=520, oy=1205) if h > w else dict(fy=720, cx=960, cy=395, R=205, ox=960, oy=868)
def room35(w, h):
    L = LAY(w, h); fy = L['fy']
    def f(c):
        gr = cairo.LinearGradient(0, 0, 0, fy); gr.add_color_stop_rgb(0, *[v / 255 for v in TILE2]); gr.add_color_stop_rgb(1, *[v / 255 for v in TILE]); c.rectangle(0, 0, w, fy); c.set_source(gr); c.fill()
        s = 135 if h > w else 120; rgb(c, (150, 144, 178)); c.set_line_width(5)
        for x in range(0, w + s, s): c.move_to(x, 0); c.line_to(x, fy)
        for y in range(int(fy % s), fy, s): c.move_to(0, y); c.line_to(w, y)
        c.stroke()
        for j in range(26):
            for i in range(w // 26 + 2): r = 9 * (1 - j / 26); c.arc(i * 26 + (j % 2) * 13, j * 22, r, 0, 7); fill(c, (120, 104, 160), .34)      # 上からの網かけ
        # 鉄板でふさがれた窓・モニター・配管
        def plate(x, y, ww, hh):
            rrect(c, x, y, ww, hh, 10); fill(c, (92, 92, 116), 1, INK, 11); rrect(c, x + 16, y + 16, ww - 32, hh - 32, 6); fill(c, (122, 122, 148), 1, INK, 5)
            for a, b in ((30, 30), (ww - 30, 30), (30, hh - 30), (ww - 30, hh - 30), (ww / 2, 30), (ww / 2, hh - 30)): c.arc(x + a, y + b, 12, 0, 7); fill(c, (60, 60, 82), 1, INK, 5)
            c.move_to(x + 46, y + hh - 60); c.line_to(x + ww * .45, y + 60); rgb(c, (170, 170, 196)); c.set_line_width(16); c.stroke()
        if h > w: plate(-120, 330, 260, 330); plate(955, 470, 260, 330)
        else: plate(110, 130, 330, 330); plate(1480, 130, 330, 330)
        c.rectangle(0, fy - 54, w, 54); fill(c, (74, 60, 104), 1, INK, 9); c.rectangle(0, fy - 46, w, 12); fill(c, (112, 94, 150))
        c.rectangle(0, fy, w, h - fy); fill(c, (30, 24, 44)); vx, vy = L['cx'], fy - (430 if h > w else 330)          # 市松の床
        rows = [0, .10, .22, .37, .56, .80, 1.12]; ys = [fy + (h - fy) * v / 1.12 for v in rows]
        for j in range(6):
            for i in range(-12, 13):
                if (i + j) % 2: continue
                q = lambda k, y: vx + k * 150 * (y - vy) / (fy - vy); poly(c, [(q(i, ys[j]), ys[j]), (q(i + 1, ys[j]), ys[j]), (q(i + 1, ys[j + 1]), ys[j + 1]), (q(i, ys[j + 1]), ys[j + 1])]); fill(c, (206, 202, 224))
        c.rectangle(0, fy - 4, w, 9); fill(c, INK)
    return shape(('room35', w, h), w, h, f)[:, :, :3]
def outline(w, h):  # 床の白いテープ：お月見だんごのように積んだ、ずんだもちの形
    L = LAY(w, h); s = 1.25 if h > w else 1.0
    def f(c):
        c.translate(300, 120); c.scale(s, s * .46)
        def path(): c.new_path(); c.move_to(-170, 120); c.curve_to(-235, 120, -240, 10, -150, 0); c.curve_to(-125, 2, -110, -10, -92, -20); c.curve_to(-120, -140, 100, -150, 88, -20); c.curve_to(105, -10, 125, 2, 150, 0); c.curve_to(240, 10, 235, 120, 170, 120); c.close_path()
        c.set_line_join(1)
        path(); rgb(c, INK); c.set_line_width(40); c.stroke(); path(); rgb(c, WHITE); c.set_line_width(25); c.stroke()
    return shape(('outl35', w, h), 640, 260, f)
def tent(n): return shape(('tent35', n), 110, 100, lambda c: (poly(c, [(22, 8), (88, 8), (102, 90), (8, 90)]), fill(c, YEL, 1, INK, 8)))
def tape(w): return shape(('tape35', w), w + 200, 96, lambda c: (c.rectangle(0, 10, w + 200, 76), c.clip_preserve(), fill(c, YEL), [(poly(c, [(x, 96), (x + 60, 0), (x + 110, 0), (x + 50, 96)]), fill(c, INK)) for x in range(-100, w + 260, 120)], c.reset_clip(), c.rectangle(-9, 10, w + 220, 76), rgb(c, INK), c.set_line_width(8), c.stroke()))
def splat(w, h, dr=1.):  # 飛びちった形（白黒のマスク）。dr=したたりの長さ
    dr = round(dr * 10) / 10
    def mk():
        L = LAY(w, h); R, cx, cy = L['R'], L['cx'], L['cy']; r = np.random.default_rng(35)
        def f(c):
            c.translate(cx, cy); th = np.linspace(0, 2 * math.pi, 90, endpoint=False); ph = r.uniform(0, 6.28, 6); rad = [R * (1 + .13 * math.sin(3 * a + ph[0]) + .09 * math.sin(5 * a + ph[1]) + .06 * math.sin(9 * a + ph[2])) for a in th]; poly(c, [(q * math.cos(a), q * math.sin(a) * .92) for q, a in zip(rad, th)]); fill(c, WHITE)
            for i in range(30):  # 外へのびるすじ＋先の玉
                a = 2 * math.pi * i / 30 + r.uniform(-.08, .08); lw_ = math.sin(a) > .62; l = R * r.uniform(1.15, 2.25 if i % 3 else 2.7); b = r.uniform(12, 34); ca, sa = math.cos(a), math.sin(a); k = l * .93; q0_ = b * r.uniform(.55, .95); d0_ = r.uniform(1.12, 1.3)
                if lw_: continue
                poly(c, [(R * .8 * ca - b * sa, R * .8 * sa + b * ca), (k * ca - 4 * sa, k * sa + 4 * ca), (k * ca + 4 * sa, k * sa - 4 * ca), (R * .8 * ca + b * sa, R * .8 * sa - b * ca)]); fill(c, WHITE); q = q0_
                c.save(); c.translate(l * ca, l * sa); c.rotate(a); c.scale(1.35, 1); c.arc(0, 0, q, 0, 7); c.restore(); fill(c, WHITE)
                if i % 2: d = l * d0_; c.arc(d * math.cos(a + .05), d * math.sin(a + .05), q * .45, 0, 7); fill(c, WHITE)
            for x, l, b in ((-.74, .75, 15), (-.46, 1.5, 21), (-.17, .95, 14), (.12, 1.95, 24), (.40, 1.1, 15), (.66, 1.65, 20)):  # したたり
                y0 = R * .55; y1 = y0 + R * (l * .46) * dr; X = x * R; c.move_to(X - b * 1.7, y0); c.curve_to(X - b, y0 + 60, X - b * .8, y0 + 60, X - b * .75, y1); c.line_to(X + b * .75, y1); c.curve_to(X + b * .8, y0 + 60, X + b, y0 + 60, X + b * 1.7, y0); c.close_path(); fill(c, WHITE); c.arc(X, y1, b, 0, 7); fill(c, WHITE)
        m = shape(('splm', w, h, dr), w, h, f)[:, :, 3].copy(); m[L['fy'] - 2:] = 0
        def g(c):  # 床のたまり
            c.translate(cx + 10, L['fy'] + (74 if h > w else 54)); c.scale(1, .26); th = np.linspace(0, 2 * math.pi, 70, endpoint=False); poly(c, [(R * 1.25 * (1 + .12 * math.sin(3 * a + 1) + .07 * math.sin(7 * a)) * math.cos(a), R * 1.0 * (1 + .12 * math.sin(3 * a + 1)) * math.sin(a)) for a in th]); fill(c, WHITE)
            for x, y, q in ((-1.75, .1, 34), (-1.5, .8, 22), (1.65, .3, 30), (1.95, -.2, 18), (.3, 1.7, 26)): c.arc(x * R, y * R, q * 1.2, 0, 7); fill(c, WHITE)
        return np.maximum(m, shape(('pud', w, h), w, h, g)[:, :, 3])
    return memo(('splat35', w, h, dr), mk)
def paint(w, h, k, dr=1.):  # 色をのせる：ふち・影・つや
    dr = round(dr * 10) / 10
    def mk():
        m = splat(w, h, dr); L = LAY(w, h); col = np.array(COLS[k][::-1], np.float32); sh = lambda q, dx, dy: cv2.warpAffine(q, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)); mf = cv2.GaussianBlur(m, (0, 0), 1.1).astype(np.float32) / 255; a = np.empty((h, w, 3), np.float32); a[:] = col
        sd = (mf * (1 - sh(mf, -13, -17)))[:, :, None]; a = a * (1 - sd) + col * (.62 if k != 'g' else .70) * sd      # 影（なめらかなふち）
        e = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))); ef = cv2.GaussianBlur(e, (0, 0), 1.2).astype(np.float32) / 255; hi = np.clip(ef * (1 - sh(ef, 11, 14)) * 1.25, 0, 1)
        yy, xx = np.mgrid[0:h, 0:w]; low = np.clip((yy - (L['cy'] + .40 * L['R'])) / 40, 0, 1) * np.clip((1.05 * L['R'] - np.abs(xx - L['cx'])) / 30, 0, 1) * (yy < L['fy'] - 2); hi = (hi * (1 - .85 * low))[:, :, None].astype(np.float32); a = a * (1 - hi) + (col * .25 + 255 * .75 if k != 'r' else col * .55 + np.array((120, 120, 255), np.float32) * .45) * hi
        if k == 'g':  # つぶつぶ（枝豆）
            r = np.random.default_rng(4); d = np.zeros((h, w), np.uint8); [cv2.circle(d, (int(x), int(y)), int(q), 255, -1, cv2.LINE_AA) for x, y, q in zip(r.uniform(0, w, 1400), r.uniform(0, h, 1400), r.uniform(4, 11, 1400))]; a[d > 100] = a[d > 100] * .80
        ol = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); al = m[:, :, None].astype(np.float32) / 255; rgb_ = a * al + np.array(INK[::-1], np.float32) * (1 - al); return np.dstack([np.clip(rgb_, 0, 255).astype(np.uint8), ol])
    return memo(('paint35', w, h, k, dr), mk)
def rmask(w, h):  # 中心からの広がる順番
    L = LAY(w, h); return memo(('rm35', w, h), lambda: (lambda y, x: np.hypot(x - L['cx'], (y - L['cy']) * .9) + 90 * np.sin(np.arctan2(y - L['cy'], x - L['cx']) * 9) + 40 * np.sin(np.arctan2(y - L['cy'], x - L['cx']) * 23))(*np.mgrid[0:h, 0:w]).astype(np.float32))
def grade(g, k):  # 色ごとの、部屋の空気
    h, w = g.shape[:2]
    if k == 'r':
        m = memo(('gr35', w, h), lambda: (lambda y, x: np.clip(1.0 - .85 * np.hypot((x - w / 2) / w * 1.25, (y - h * .4) / h * 1.2) ** 1.5, .12, 1)[:, :, None] * np.array((.50, .44, .60)))(*np.mgrid[0:h, 0:w]).astype(np.float32)); return np.clip(g * m, 0, 255).astype(np.uint8)
    if k == 'p': m = memo(('gp35', w, h), lambda: (lambda y, x: np.clip(1.0 - .8 * np.hypot((x - w / 2) / w * 1.25, (y - h * .4) / h * 1.2) ** 1.6, .1, 1)[:, :, None] * np.array((.40, .17, .30)))(*np.mgrid[0:h, 0:w]).astype(np.float32)); return np.clip(g * m, 0, 255).astype(np.uint8)
    if k == 'b': return cv2.convertScaleAbs(g, alpha=1.06, beta=8)
    return g
def scene(w, h, ks, t, props=1, ghost=0.):  # ks=[(色, 変わった時刻)…]（最後が今の色）。返り値＝画面
    cur_ = [q for q in ks if q[1] <= t]; base = room35(w, h); L = LAY(w, h)
    if not cur_: g = base.copy(); k = None
    else:
        k, a = cur_[-1]; u = t - a; RV = .26 * (1.8 if CALM else 1); q = eo(P(u, 0, .26)); pv = cur_[-2][0] if len(cur_) > 1 else None; dr = cl(.25 + .75 * eo(P(u, .1, .9)))
        if u >= RV: g = memo(('done35', w, h, k, round(dr * 10)), lambda: (lambda s: (blend(s, paint(w, h, k, dr), 0, 0), s)[1])(grade(base, k).copy())).copy()
        else:
            g0 = grade(base, pv).copy() if pv else base.copy(); pv and blend(g0, paint(w, h, pv, 1.), 0, 0); g1 = grade(base, k).copy(); blend(g1, paint(w, h, k, .3), 0, 0); m = np.clip((q * math.hypot(w, h) * .62 - rmask(w, h)) / 30, 0, 1)[:, :, None]; g = (g0 * (1 - m) + g1 * m).astype(np.uint8)
        if u < (.8 if CALM else .5):  # 飛ぶしぶき
            u = u * .62 if CALM else u
            r = np.random.default_rng(6)
            for i in range(12 if CALM else 26): th = r.uniform(0, 6.28); v = r.uniform(700, 2100); s = r.uniform(12, 40); x, y = L['cx'] + v * u * math.cos(th), L['cy'] + v * u * math.sin(th) + 900 * u * u; cv2.circle(g, (int(x), int(y)), int(s + 7), INK[::-1], -1, cv2.LINE_AA); cv2.circle(g, (int(x), int(y)), int(s), COLS[k][::-1], -1, cv2.LINE_AA)
    put(g, outline(w, h), L['ox'], L['oy'], 1, 0)
    if props:
        for n, x, y in ((1, L['ox'] - 330, L['oy'] - 20), (2, L['ox'] + 300, L['oy'] - 52)): put(g, tent(n), x, y, 1.1 if h > w else .95); put(g, txt(str(n), 'gothic', 56, INK), x, y + 2, 1.1 if h > w else .95)
    return g
def shake(g, u, amp=22):  # 当たった瞬間のゆれ
    if u > .4: return g
    amp *= .3 if CALM else 1; s = amp * math.exp(-u * 11); h, w = g.shape[:2]; return np.ascontiguousarray(cv2.warpAffine(g, np.float32([[1.03, 0, -.015 * w + s * math.sin(u * 83)], [0, 1.03, -.015 * h + s * math.cos(u * 71)]]), (w, h), borderMode=cv2.BORDER_REPLICATE))
if __name__ == '__main__':
    A = [cv2.resize(scene(1080, 1920, [(k, 0)], 2.), (270, 480), interpolation=cv2.INTER_AREA) for k in 'rbgyp']; B = [cv2.resize(scene(1920, 1080, [(k, 0)], 2.), (450, 253), interpolation=cv2.INTER_AREA) for k in 'rbp']; a = np.hstack(A); b = np.hstack(B); b = cv2.copyMakeBorder(b, 0, 0, 0, a.shape[1] - b.shape[1], cv2.BORDER_CONSTANT) if b.shape[1] < a.shape[1] else b[:, :a.shape[1]]; cv2.imwrite('/tmp/a.jpg', np.vstack([a, b]), [1, 92])
