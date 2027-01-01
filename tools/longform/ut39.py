# 『デルタルーン』回（1/2）の共通部品：ut37 のドット絵RPG＋暗い世界の背景・かざり窓（自作）・文字タイル。公式の画面部品やキャラは描かない
from ut37 import *
import ut37 as U
CY, PU, OR, GN = (120, 220, 255), (190, 130, 255), (255, 176, 80), (120, 236, 160)
def win(w, h, col=WHITE, lw=10, bg=(0, 0, 0), a=1.):  # かざり窓：外の太線＋内の細線＋四すみのひし形
    if lw > 12 or min(w, h) < 100: return _w37(w, h, col, lw, bg, a)
    def f(c):
        m = 14; c.rectangle(m, m, w - 2 * m, h - 2 * m); fill(c, bg, a); c.rectangle(m, m, w - 2 * m, h - 2 * m); rgb(c, col); c.set_line_width(lw * .8); c.stroke(); c.rectangle(m + 15, m + 15, w - 2 * m - 30, h - 2 * m - 30); rgb(c, col, .38); c.set_line_width(3); c.stroke()
        for x in (m, w - m):
            for y in (m, h - m): poly(c, [(x, y - 13), (x + 13, y), (x, y + 13), (x - 13, y)]); fill(c, col, 1, bg, 4)
    return shape(('win39', w, h, col, lw, bg, a), w, h, f)
_w37 = U.win; U.win = win
def bg39(w, h, t, top=(38, 20, 74), bot=(8, 6, 22), ln=(70, 40, 122)):  # ゆっくり流れる格子
    g = memo(('bg39', w, h, top, bot), lambda: np.repeat((np.linspace(0, 1, h)[:, None, None] ** .8 * (np.float32(bot) - np.float32(top)) + np.float32(top)).astype(np.uint8)[:, :, ::-1], w, 1)).copy(); o = int(t * 12) % 120; lay = memo(('grd39', w, h, ln), lambda: _grid(w, h, ln)); return cv2.add(g, lay[120 - o:120 - o + h, o:o + w])
def _grid(w, h, ln):
    a = np.zeros((h + 240, w + 240, 3), np.uint8); c = tuple(int(v * .42) for v in ln[::-1]); [cv2.line(a, (x, 0), (x, h + 240), c, 3) for x in range(0, w + 240, 120)]; [cv2.line(a, (0, y), (w + 240, y), c, 3) for y in range(0, h + 240, 120)]; return a
HUE = ((255, 120, 130), (255, 180, 90), (255, 230, 90), (150, 240, 110), (90, 240, 190), (100, 210, 255), (140, 160, 255), (210, 140, 255), (255, 140, 220))
def tile(ch, col, s=104, on=1.):
    def mk(): g = _w37(s, s, col, max(6, s // 16), (18, 12, 34)).copy(); a = dtx(ch, int(s * .74), col if on else GY, max(3, s // 24)); over(g, a, s / 2 - a.shape[1] / 2, s / 2 - a.shape[0] / 2); return g
    return memo(('tile39', ch, col, s, on), mk)
def amap(a, b):  # 並べかえの対応：a の i 番目 → b の何番目
    used = []; r = []
    for c in a: j = next(k for k, d in enumerate(b) if d == c and k not in used); used.append(j); r.append(j)
    return r
def tiles(g, a, b, u, cx, y, s, pitch, cols=None, dur=1.0, lag=.06, q=None, arc=1.):  # u=動き始めてからの時間（<0 は並べかえ前）
    m = amap(a, b); n = len(a); cols = cols or HUE; xs = [cx + (i - (n - 1) / 2) * pitch for i in range(n)]
    for i in sorted(range(n), key=lambda i: abs(m[i] - i)):
        p = eio(P(u, lag * i, dur)) if u >= 0 else 0; x = lerp(xs[i], xs[m[i]], p); sg = -1 if i % 2 else 1; dy = sg * (40 + 22 * abs(m[i] - i)) * math.sin(p * math.pi) * arc * (m[i] != i); z = 1 + .12 * math.sin(p * math.pi); qq = 1 if q is None else back(P(q, .05 * i, .25)); v = u - lag * i - dur; z += .10 * math.exp(-v * 6) * math.cos(v * 20) if 0 <= v < .8 else 0
        qq > 0 and put(g, tile(a[i], cols[i % len(cols)], s), x, y + dy, z * qq)
