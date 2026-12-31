# 『UNDERTALE』回（1/1）の共通部品：自作のドット絵RPG（立ち絵をドット化）。公式の画面部品・キャラ・ロゴは写さない
from hqlib import *
import hqlib, budoux
hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'
class C: RM = None; FR = 0
ZSPR = {}; TS = lambda: C.FR / FPS; _bp = budoux.load_default_japanese_parser()
PXL = 6; ZG, MG, YL, GY, RD = (150, 226, 90), (255, 140, 196), (255, 222, 60), (150, 150, 164), (255, 72, 84)
def E(ev, k): return ev.get(k, -1)
def cur(): return C.RM.its[C.RM.idx[C.FR]]
def talking(w): it = cur(); return it['who'] == w and it['vs'] <= TS() < it['vs'] + it['dur']
def mouthof(w, e): return C.RM.mouth[C.FR] if talking(w) else 'h' if w == 'Z' and e in ('panic', 'shock', 'scared', 'cry') else 'c'
# ---- ドット絵のキャラ ----
AL = {'Z': {'wow': 'happy', 'trouble': 'sad', 'smile': 'happy'}, 'M': {'hip': 'normal', 'smug': 'smile', 'happy': 'smile', 'think': 'serious', 'banzai': 'wow', 'scared': 'shock', 'cry': 'sad'}}
def low(w, e, m='c', b=0, hd=96):  # 小さいドット絵（BGRA、縁どりつき）
    e = AL[w].get(e, e)
    def mk():
        d = f"hq/{'zun' if w == 'Z' else 'met'}/{e}_"; f = next(q for q in (f'{d}{m}{b}.png', f'{d}{m}0.png', f'{d}c0.png') if os.path.exists(q)); a = cv2.imread(f, -1); ref = cv2.imread(f"hq/{'zun' if w == 'Z' else 'met'}/normal_c0.png", -1); ys = np.where(ref[:, :, 3].max(1) > 40)[0]; k = hd / (ys[-1] - ys[0]); a = a[max(0, ys[0] - 60):ys[-1] + 1]
        al = a[:, :, 3:] / 255.; pm = np.dstack([a[:, :, :3] * al, a[:, :, 3]]).astype(np.float32); s = cv2.resize(pm, (int(a.shape[1] * k), int(a.shape[0] * k)), interpolation=cv2.INTER_AREA); A = s[:, :, 3]; c = np.clip(np.round(s[:, :, :3] / np.maximum(A[:, :, None] / 255., .01) / 24) * 24, 0, 255); o = np.zeros((*A.shape, 4), np.uint8); q = A > 118; o[q] = np.dstack([c, np.full(A.shape, 255)])[q].astype(np.uint8)
        o = cv2.copyMakeBorder(o, 2, 2, 2, 2, cv2.BORDER_CONSTANT); M = (o[:, :, 3] > 0).astype(np.uint8); ring = cv2.dilate(M, np.ones((3, 3), np.uint8)) - M; o[ring > 0] = (30, 18, 26, 255); return o
    return memo(('low', w, e, m, b, hd), mk)
def up(a, z): return cv2.resize(a, None, fx=z, fy=z, interpolation=cv2.INTER_NEAREST)
def dspr(w, e, z=PXL, flip=0, hd=96, still=0):
    m = 'c' if still else mouthof(w, e); b = 0 if still else int((C.RM.blinkZ if w == 'Z' else C.RM.blinkM)[C.FR])
    return memo(('dspr', w, e, m, b, z, flip, hd), lambda: up(low(w, e, m, b, hd)[:, ::-1] if flip else low(w, e, m, b, hd), z))
def stand(g, w, e, x, y, z=PXL, flip=0, hd=96, still=0, a=1.):  # x=中心 y=足もと。しゃべると1ドットはねる
    s = dspr(w, e, z, flip, hd, still); dy = -z * (math.sin(TS() * 9) > .2) if talking(w) and not still else 0; sh = memo(('shd', z, hd), lambda: up(shape(('shl', hd), 44 * hd // 96, 8, lambda c: (c.save(), c.translate(22 * hd / 96, 4), c.scale(1, .17), c.arc(0, 0, 21 * hd / 96, 0, 7), c.restore(), rgb(c, (0, 0, 0), .45), c.fill())), z)); put(g, sh, x, y - z, 1, 0, a); put(g, s, x, y + dy, 1, 0, a, ay=1.)
# ---- 窓と文字 ----
def dtx(s, px=72, col=WHITE, bold=3, col2=YL, st=None, sw=0, al='c', lh=1.22): return txt(s, 'dot', px, col, st or col, sw or 0, None, lh, al, col2) if not bold else memo(('dtx', s, px, col, bold, col2, st, sw, al, lh), lambda: _bold(s, px, col, bold, col2, st, sw, al, lh))
def _bold(s, px, col, bold, col2, st, sw, al, lh):  # ドット文字を太くして見やすくする
    a = txt(s, 'dot', px, col, None, 0, None, lh, al, col2); k = np.ones((bold, bold), np.uint8); p = sw + bold; a = cv2.copyMakeBorder(a, p, p, p, p, cv2.BORDER_CONSTANT); m = a[:, :, 3]; md = cv2.dilate(m, k); c = a[:, :, :3].copy(); w = (m > 90).astype(np.float32)[:, :, None]; cs = cv2.blur(c * w, (bold * 2 + 1,) * 2) / np.maximum(cv2.blur(w, (bold * 2 + 1,) * 2)[:, :, None] if cv2.blur(w, (bold * 2 + 1,) * 2).ndim == 2 else cv2.blur(w, (bold * 2 + 1,) * 2), 1e-3); c = np.where(w > 0, c, np.clip(cs, 0, 255)).astype(np.uint8); o = np.dstack([c, md])
    if sw: e = cv2.dilate(md, cv2.getStructuringElement(cv2.MORPH_RECT, (2 * sw + 1, 2 * sw + 1))); f = md[:, :, None] / 255.; o = np.dstack([(c * f + np.array(st[::-1]) * (1 - f)).astype(np.uint8), e])
    return o
def win(w, h, col=WHITE, lw=10, bg=(0, 0, 0), a=1.): return shape(('win', w, h, col, lw, bg, a), w, h, lambda c: (c.rectangle(0, 0, w, h), fill(c, bg, a), c.rectangle(lw / 2 + 3, lw / 2 + 3, w - lw - 6, h - lw - 6), rgb(c, col), c.set_line_width(lw), c.stroke()))
def wrap(t, px, lim):  # 句読点を消し、2行までに分ける → [(字, 色)] の行
    def mk():
        sp = C.RM.strip_punc; ln = lambda q, p: sum(C.RM.cw(F('dot', p), c, p) for c, _ in q); p = px
        if '^' in t:
            ls = [sp(segs(x)) for x in t.split('^')]
            while max(ln(l, p) for l in ls) > lim: p -= 4
            return ls, p
        s = sp(segs(t)); raw = ''.join(c for c, _ in s)
        while True:
            if ln(s, p) <= lim: return [s], p
            best = None; n = 0
            for w in _bp.parse(raw)[:-1]:
                n += len(w)
                if raw[n - 1] in '「『（' or raw[n] in '！？」』）…ー〜': continue
                a, b = ln(s[:n], p), ln(s[n:], p)
                if max(a, b) <= lim: v = abs(a - b) + (0 if raw[n - 1] in '\u2003\u2005！？…' else 60) + (400 if s[n - 1][1] == s[n][1] != 'w' else 0); best = min(best, (v, n)) if best else (v, n)
            if best: return [s[:best[1]], s[best[1]:]], p
            p -= 4
    return memo(('wrap', t, px, lim), mk)
def talkwin(g, x, y, w, h, px=72, name=1, who=None, it=None):  # せりふの窓：声に合わせて1字ずつ出る
    it = it or cur(); blend(g, win(w, h), x, y)
    if not it['text']: return
    u = TS() - it['vs'] + .12
    if u < 0: return
    ls, p = wrap(it['text'], px, w - 90); n = int(u * 21) + 1; L_ = int(p * 1.26); y0 = y + (h - L_ * len(ls)) / 2 + (10 if name and len(ls) < 2 else 0); k = 0
    for i, l in enumerate(ls):
        l = [q for q in l]
        while l and l[-1][0] in '\u2003\u2005': l.pop()
        while l and l[0][0] in '\u2003\u2005': l.pop(0)
        tw = sum(C.RM.cw(F('dot', p), c, p) for c, _ in l); X = x + (w - tw) / 2
        for c, col in l:
            k += 1
            if k > n: break
            if c not in '\u2003\u2005': a = dtx(c, p, {'w': WHITE, 'y': YL, 'r': RD}[col], 3); blend(g, a, X - 17, y0 + i * L_ - 17)
            X += C.RM.cw(F('dot', p), c, p)
    if name and it['who'] in 'ZM': s, col = ('ずんだもん', ZG) if it['who'] == 'Z' else (who or '四国めたん', MG); a = dtx(s, 40, (20, 16, 24), 2); blend(g, win(a.shape[1] + 20, 62, col, 40, col), x + 34, y - 34); blend(g, a, x + 44, y - 34 + 31 - a.shape[0] / 2)
def mame(z=6):  # カーソル：枝豆（自作）
    P_ = ('..11111111...', '.1222222221..', '122332233221.', '1234423442321', '1233323332321', '.12222222221.', '..111111111..'); col = {'1': (34, 84, 20), '2': (110, 190, 60), '3': (150, 226, 90), '4': (214, 255, 170)}
    def mk():
        a = np.zeros((len(P_), len(P_[0]), 4), np.uint8)
        for j, r in enumerate(P_):
            for i, c in enumerate(r):
                if c in col: a[j, i] = (*col[c][::-1], 255)
        return up(a, z)
    return memo(('mame', z), mk)
def heart(z=6, col=RD):
    P_ = ('.11..11.', '11111111', '11111111', '11111111', '.111111.', '..1111..', '...11...')
    def mk(): a = np.zeros((7, 8, 4), np.uint8); [a.__setitem__((j, i), (*col[::-1], 255)) for j, r in enumerate(P_) for i, c in enumerate(r) if c == '1']; return up(a, z)
    return memo(('hrt', z, col), mk)
def over(d, s, x, y):  # 透明つきの絵どうしを重ねる
    x, y = int(round(x)), int(round(y)); h, w = s.shape[:2]; x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, d.shape[1]), min(y + h, d.shape[0]); s = s[y0 - y:y1 - y, x0 - x:x1 - x]; r = d[y0:y1, x0:x1]; a = s[:, :, 3:] / 255.; r[:, :, :3] = (s[:, :, :3] * a + r[:, :, :3] * (1 - a)).astype(np.uint8); r[:, :, 3] = np.maximum(r[:, :, 3], s[:, :, 3]); return d
def cmd(g, s, x, y, w, h, sel=0, q=1., col=WHITE, px=76):  # コマンドのボタン
    def mk():
        g_ = win(w, h, YL if sel else col, 10, (YL if sel else (0, 0, 0))).copy(); a = dtx(s, px, (24, 18, 10) if sel else col, 4); k = min(1, (w - (150 if sel else 60)) / a.shape[1]); a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else a; over(g_, a, w / 2 - a.shape[1] / 2 + (36 if sel else 0), h / 2 - a.shape[0] / 2)
        if sel: m = mame(6); over(g_, m, 26, h / 2 - m.shape[0] / 2)
        return g_
    put(g, memo(('cmd', s, w, h, sel, col, px), mk), x + w / 2, y + h / 2, q)
def hp(g, x, y, v, mx=20, w=300): a = dtx(f'HP {v:>2}/{mx}', 48, WHITE, 3, al='l'); blend(g, a, x, y - a.shape[0] / 2); X = x + a.shape[1] - 6; cv2.rectangle(g, (int(X), y - 18), (int(X + w), y + 18), (60, 30, 40), -1); cv2.rectangle(g, (int(X), y - 18), (int(X + w * v / mx), y + 18), ((ZG if v > 5 else RD)[::-1]), -1)
# ---- 部屋（自作のドット絵） ----
def room(wd, hd, floor, dx, op=0., tone=0):  # wd×hd ドット。dx=ドアの中心。op=開き具合(0..1)
    def mk():
        r = np.random.default_rng(7); a = np.zeros((hd, wd, 3), np.float32); a[:] = (104, 74, 92)
        for j in range(0, floor, 10):
            a[j] = (74, 50, 64); of = 0 if j // 10 % 2 else 12
            for i in range(of, wd, 24): a[j:j + 10, i:i + 1] = (74, 50, 64); q = r.uniform(.93, 1.07); a[j + 1:j + 10, i + 1:i + 24] *= q
        a[floor - 3:floor] = (66, 44, 56)
        for j in range(floor, hd): a[j] = (150 - (j - floor) * .3, 112, 136); 
        for i in range(-hd, wd + hd, 30):
            for j in range(floor, hd): x = i + (j - floor) * (1 if i > dx else -1) * .5; 0 <= x < wd and a.__setitem__((j, int(x)), (128, 92, 114))
        w, h = 44, 78; x0, y0 = dx - w // 2, floor - h
        a[y0 - 5:floor, x0 - 5:x0 + w + 5] = (60, 92, 140); a[y0 - 5:y0 - 4, x0 - 5:x0 + w + 5] = (90, 130, 184)
        sky = np.zeros((h, w, 3), np.float32); sky[:] = (250, 214, 150); sky[h * 2 // 3:] = (96, 200, 120); sky[h * 2 // 3:h * 2 // 3 + 2] = (70, 170, 96); yy, xx = np.mgrid[:h, :w]; sky[(yy - 16) ** 2 + (xx - 30) ** 2 < 50] = (120, 236, 255); sky[(yy - 28) ** 2 / 9 + (xx - 13) ** 2 / 60 < 1] = 255
        for fx in (6, 15, 24, 35): sky[h - 14 + fx % 5:h - 11 + fx % 5, fx:fx + 3] = (150, 120, 255) if fx % 2 else (90, 230, 255)
        a[y0:floor, x0:x0 + w] = sky if op > 0 else (22, 16, 22); dw = int(round(w * (1 - .82 * op))); a[y0:floor, x0:x0 + dw] = (58, 96, 160); a[y0:floor, x0:x0 + 1] = (84, 128, 196)
        if dw > 24: [a.__setitem__((slice(p, p + 26), slice(x0 + 7, x0 + dw - 7)), (46, 78, 134)) for p in (y0 + 8, y0 + 42)]; a[y0 + 40:y0 + 44, x0 + dw - 6:x0 + dw - 3] = (90, 220, 255)
        if op > 0:  # さしこむ光
            for j in range(floor, min(hd, floor + 34)): k = (j - floor); a[j, max(0, x0 - k):min(wd, x0 + w + k)] = a[j, max(0, x0 - k):min(wd, x0 + w + k)] * (1 - .55 * op) + np.array((190, 236, 255)) * .55 * op
        a = np.clip(a, 0, 255); sx = dx - 62
        if sx > 6: a[y0 + 6:y0 + 30, sx - 1:sx + 33] = (50, 72, 104); a[y0 + 8:y0 + 28, sx + 1:sx + 31] = (170, 214, 240); im = Image.new('L', (32, 18), 0); ImageDraw.Draw(im).text((0, -3), 'そと', font=F('dot', 16), fill=255); m_ = np.array(im) > 110; a[y0 + 10:y0 + 28, sx:sx + 32][m_] = (40, 56, 90)   # 看板
        if tone: gr = a.mean(2, keepdims=True); a = a * (1 - tone) + gr * tone * .72
        return up(a.astype(np.uint8), PXL)
    return memo(('room37', wd, hd, floor, dx, round(op, 1), round(tone, 1)), mk)
def dissolve(im, p, seed=5):  # ドットが、上へほどけて消える
    z = PXL; a = im[::z, ::z]; h, w = a.shape[:2]; r = memo(('dsr', h, w), lambda: np.random.default_rng(seed).uniform(0, .35, (h, w))); th = np.linspace(0, .65, h)[:, None] + r; u = np.clip((p * 1.45 - th) / .45, 0, 1); o = np.zeros((h + 40, w + 20, 4), np.uint8); ys, xs = np.where((a[:, :, 3] > 0) & (u < 1)); q = u[ys, xs]; Y = np.clip(ys + 40 - (q * 40 * (.5 + r[ys, xs] * 2)).astype(int), 0, h + 39); X = np.clip(xs + 10 + (q * 14 * np.sin(ys * 1.7 + xs)).astype(int), 0, w + 19); c = a[ys, xs].astype(np.float32); c[:, :3] = c[:, :3] * (1 - q[:, None]) + 255 * q[:, None]; c[:, 3] = np.where(q > .75, 0, 255); o[Y, X] = c.astype(np.uint8); return up(o, z)
def gray(im, k): a = im.copy(); g_ = a[:, :, :3].mean(2, keepdims=True); a[:, :, :3] = np.clip(a[:, :, :3] * (1 - k) + g_ * k * .8, 0, 255); return a
def mochi(z=5):  # ずんだもち（自作）
    def f(c): c.save(); c.translate(15, 13); c.scale(1, .78); c.arc(0, 0, 12, 0, 7); c.restore(); fill(c, (250, 246, 230), 1, (60, 40, 50), 2); c.save(); c.translate(15, 9); c.scale(1, .55); c.arc(0, 0, 10.5, 0, 7); c.restore(); fill(c, (140, 206, 80))
    return memo(('mochi37', z), lambda: up(shape('mochil', 30, 26, f), z))
def spark(g, x, y, u, n=10, col=YL, R=170):  # ほどける光（ゆっくり）
    if 0 <= u < 1.4: k = eo(u / 1.4); [cv2.rectangle(g, (int(x + R * k * math.cos(i * 6.283 / n) - 8), int(y + R * k * math.sin(i * 6.283 / n) - 8)), (int(x + R * k * math.cos(i * 6.283 / n) + 8 * (1 - k)), int(y + R * k * math.sin(i * 6.283 / n) + 8 * (1 - k))), col[::-1], -1) for i in range(n)]
# ---- 公式の画像 ----
def off(n):  # ドットをくっきり大きくして持つ
    def mk(): a = cv2.imread(n); k = max(1, int(math.ceil(2600 / a.shape[1]))); return cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_NEAREST) if a.shape[1] <= 700 else a
    return memo(('off', n), mk)
def view(a, w, h, cx=.5, cy=.5, z=1.):  # 画面 w×h いっぱいに。z=1で横幅ちょうど
    H_, W_ = a.shape[:2]; s = max(w / W_, h / H_) * z; vw, vh = w / s, h / s; x = cl(cx * W_ - vw / 2, 0, W_ - vw); y = cl(cy * H_ - vh / 2, 0, H_ - vh); return cv2.warpAffine(a, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (w, h), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR)
def frame_(im, col=WHITE, lw=10): b = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]); b = cv2.copyMakeBorder(b, 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(0, 0, 0, 255)); return cv2.copyMakeBorder(b, lw, lw, lw, lw, cv2.BORDER_CONSTANT, value=(*col[::-1], 255))
# ---- 戦いの画面（縦・横で共通）。ev：k=にがすが消える c1..c4=カーソル h=もち命中 d=消える n=4つ目が「にがす」に s=選ぶ o=ドアが開く q=ぜんぶ宿題
def battle(g, t, ev, L, tag=None, start=('たたかう', 'たたかう', 'たたかう', 'たたかう'), last='にがす', ez=None, em=None, alive=True):
    ts = TS(); it = cur(); RX, RY = L['room']; wd, hd, fl, dx = L['dots']; o = E(ev, 'o'); h = E(ev, 'h'); d = E(ev, 'd'); s = E(ev, 's'); n = E(ev, 'n'); q = E(ev, 'q'); k = E(ev, 'k'); hit = h - .55
    dk = eo(P(hit, .3, .8)) if h >= 0 and hit > 0 else 0; op = eo(P(o, .1, .9)) if o >= 0 else 0; rm = room(wd, hd, fl, dx, op, .9 * dk if not op else 0); rm = cv2.convertScaleAbs(rm, alpha=1 - .45 * dk) if dk else rm; g[RY:RY + rm.shape[0], RX:RX + rm.shape[1]] = rm
    fy = RY + L['foot'] * PXL; zx, mx = L['zx'], L['mx']; mx2 = lerp(mx, L['mx2'], eio(P(o, 0, .7))) if o >= 0 else mx
    ez = ez or (it['ex'] if it['who'] == 'Z' else it['ez']); em = em or (it['ex'] if it['who'] == 'M' else it['em'])
    if h < 0 or hit < 0: alive and stand(g, 'M', em, mx2, fy)
    elif d < 0:
        im = dspr('M', 'sad' if hit > .25 else 'shock', PXL, still=0); im = gray(im, .85 * dk); jx = 6 * math.sin(ts * 40) * math.exp(-hit * 4); put(g, im, mx2 + jx, fy + PXL * int(3 * dk), 1, -4 * dk, ay=1.)
    elif d < 3.2: im = gray(dspr('M', 'sad', PXL, still=1), .85); put(g, dissolve(im, d / 3.), mx2, fy + PXL * 3, 1, 0, ay=1.)
    stand(g, 'Z', ez, zx, fy, flip=0)
    if 0 <= h and hit < 0: u = h / .55; put(g, mochi(5), lerp(zx + 90, mx - 60, u), fy - 330 - 220 * math.sin(u * math.pi), 1, 0)
    if h >= 0 and hit >= 0: spark(g, mx - 30, fy - 330, hit * .8, 10, (150, 226, 90)); hit < 1.1 and put(g, mochi(5), mx - 60 - 80 * hit, fy - 330 + 290 * min(1, hit * hit * 2.2), 1, 0, 1 - P(hit, .8, .2))
    if s >= 0: [put(g, heart(7, (255, 120, 170)), lerp(zx + 80, mx - 80, .2 + .12 * i) + 14 * math.sin(ts * 3 + i), fy - 420 - 80 * eo(P(s, .1 * i, 1.)) - 12 * i % 40, back(P(s, .1 * i, .3)), 0, 1 - P(s, 1.7, .4)) for i in range(5)]
    x, y, w, h_, px = L['win']; talkwin(g, x, y, w, h_, px, who=tag if it['who'] == 'M' else None) if it['who'] != 'T' else (blend(g, win(w, h_), x, y), it['cs'] and (lambda v: v and (lambda a: put(g, a, x + w / 2, y + h_ / 2))(dtx(v, px, WHITE, 3)))(next((c[4:] for c in it['cs'] if c.startswith('msg:')), None) if h < 0 or hit > .5 else None))
    items = list(start); sel = -1
    for i in range(4):
        if E(ev, f'c{i + 1}') >= 0 and all(E(ev, f'c{j + 1}') < 0 or E(ev, f'c{i + 1}') <= E(ev, f'c{j + 1}') for j in range(4)): sel = i
    if n >= 0: items[3] = last
    if s >= 0: sel = 3
    if q >= 0: sel = -1
    fade = 1 - P(hit, .2, .5) if h >= 0 and hit > 0 and q < 0 else 1
    for i, (bx, by, bw, bh) in enumerate(L['cmd']):
        lab = items[i]; col = WHITE; z = 1
        if lab == last and last == 'にがす': col = (120, 236, 160)
        if n >= 0 and i == 3: z = .4 + .6 * back(P(n, 0, .3)) if n < .6 else 1 + .035 * math.sin(ts * 5) * (s < 0)
        if k >= 0 and i == 3:  # くだけて、消える
            if k < 1.1: shatter(g, bx, by, bw, bh, lab, k, L['cpx'])
            u = P(k, 1.0, .3)
            if u <= 0: continue
            lab = 'たたかう'; col = WHITE; z = back(u)
        if q >= 0: v = q - .16 * i; lab = 'しゅくだい' if v >= 0 else lab; col = RD if v >= 0 else col; z = back(P(v, 0, .25)) if 0 <= v < .5 else z
        if fade > .02: cmd(g, lab, bx, by, bw, bh, sel == i, z, tuple(int(c * (.35 + .65 * fade)) for c in col), L['cpx']) if fade > .99 or 1 else None
    return g
def shatter(g, bx, by, bw, bh, lab, k, px):
    im = memo(('sht', lab, bw, bh), lambda: (lambda b, a: over(b, a, bw / 2 - a.shape[1] / 2, bh / 2 - a.shape[0] / 2))(win(bw, bh, (120, 236, 160), 10, (120, 236, 160)).copy(), dtx(lab, px, (10, 40, 24), 4))); C_ = 8; R_ = 3; cw_, ch_ = bw // C_, bh // R_; r = np.random.default_rng(4)
    for j in range(R_):
        for i in range(C_): vx, vy, vr = r.uniform(-1, 1), r.uniform(-.6, .4), r.uniform(-1, 1); u = max(0, k - .12); p = im[j * ch_:(j + 1) * ch_, i * cw_:(i + 1) * cw_]; put(g, p, bx + (i + .5) * cw_ + (vx * 130 + (i - C_ / 2) * 34) * u, by + (j + .5) * ch_ + vy * 190 * u + 620 * u * u, 1, vr * 130 * u, 1 - P(u, .5, .25))
