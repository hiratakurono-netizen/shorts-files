# テイルズ オブ ジ アビス リプライズ「反対された主人公」ショート用の画面（縦）
import boards_zero as z
from hqlib import *
from boards_os import E, on
import boards_os as o
ZSPR = o.ZSPR
class C: RM = None; FR = 0
def raw(n): return memo(('r24', n), lambda: cv2.imread(f'img/abyss/k{n}.jpg'))
def cap(*a, **k): pass
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring
GOLD, R3, TEAL = (255, 214, 110), (255, 96, 100), (90, 220, 210)
VW, VH = 1080, 1920; CR = 'TALES OF THE ABYSS Reprise™& ©Bandai Namco Entertainment Inc. ©KOSUKE FUJISHIMA'
def pudding(): return shape('pud', 260, 230, lambda c: (c.save(), c.translate(130, 196), c.scale(1, .18), c.arc(0, 0, 120, 0, 7), c.restore(), fill(c, WHITE, 1, INK, 9), poly(c, [(62, 60), (198, 60), (222, 184), (38, 184)]), fill(c, (255, 222, 110), 1, INK, 9), poly(c, [(60, 34), (200, 34), (208, 92), (180, 80), (156, 104), (128, 82), (98, 106), (76, 82), (52, 92)]), fill(c, (150, 74, 20), 1, INK, 9)))
def splat(): return shape('spl', 420, 160, lambda c: ([(c.arc(x, y, r, 0, 7), fill(c, (255, 222, 110), 1, INK, 8)) for x, y, r in ((90, 96, 46), (330, 100, 44), (210, 100, 66))], [(c.arc(x, y, r, 0, 7), fill(c, (150, 74, 20), 1, INK, 7)) for x, y, r in ((160, 74, 26), (260, 80, 30))]))
def spr(w, e, dim=0): RM = C.RM; f = min(C.FR, RM.NF - 1); it = RM.its[RM.idx[f]]; m = RM.mouth[f] if it['who'] == w else 'c'; return RM.chara(w, e, m, int((RM.blinkZ if w == 'Z' else RM.blinkM)[f]))
def ctp(t, ev, arg):  # 預言の場面（自作のパロディ）
    a = raw(11); s = 1920 / 1080 * (1.04 + .01 * t); g = cv2.warpAffine(a, np.float32([[s, 0, 540 - 1010 * s], [0, s, 960 - 520 * s]]), (VW, VH), borderMode=cv2.BORDER_REPLICATE); g = cv2.addWeighted(g, .62, np.full_like(g, (60, 30, 20)), .38, 0)
    r = memo('gp', lambda: np.random.default_rng(6).uniform(0, 1, (40, 4)))
    for x, y, v, k in r: yy = ((y - t * (.05 + .08 * v)) % 1) * VH; cv2.circle(g, (int(x * VW + 20 * math.sin(t * 2 + k * 9)), int(yy)), int(3 + 6 * k), (150, 230, 255), -1, cv2.LINE_AA)
    pg = shape('scr', 940, 560, lambda c: (rrect(c, 14, 14, 912, 532, 26), fill(c, (252, 240, 206), .96, (150, 104, 30), 14), rrect(c, 40, 40, 860, 480, 14), rgb(c, (190, 150, 60)), c.set_line_width(5), c.stroke())); q = back(P(t, 0, .25)); put(g, pg, 540, 400, q)
    put(g, txt('未来の預言', 'mincho', 70, (130, 84, 20)), 540, 205, q)
    for i, (l, c, px, d) in enumerate((('ずんだもんは', INK, 104, .25), ('3秒後に', (190, 30, 40), 104, 1.2), ('プリンを落とす', INK, 118, 2.1))): put(g, txt(l, 'mincho', px, c), 540, 320 + i * 136, 1, 0, P(t, d, .3))
    fall = E(ev, 'fall'); cn = E(ev, 'cnt'); M_ = spr('M', 'secret' if fall < 0 else 'smile'); put(g, M_, 250, 900 + 4 * math.sin(t * 1.6), .92, 0, 1, 1, 1, ay=0.)
    e = 'happy' if cn < 0 else 'smug' if fall < 0 else 'panic'; y = 1010 + (0 if fall < 0 else -40 * math.sin(math.pi * P(fall, .1, .35))); put(g, spr('Z', e), 800, y + 4 * math.sin(t * 2), .92, 0, 1, 1, 1, ay=0.)
    if fall < 0: put(g, pudding(), 800, 930 + 6 * math.sin(t * 2), .95, 4 * math.sin(t * 5))
    else:
        k = P(fall, 0, .38)
        if k < 1: put(g, pudding(), 640 - 90 * k, 930 + 660 * k * k, .95, -200 * k)
        else: put(g, splat(), 540, 1600, back(P(fall, .38, .2)) * 1.1); put(g, txt('ベチャッ', 'pop', 130, GOLD, INK, 20, (0, 0, 0)), 520, 1480, back(P(fall, .4, .2)), -6)
    if cn >= 0 and fall < 0: n = 3 - int(min(cn, 2.9) / .42); n >= 1 and put(g, txt(str(n), 'gothic', 330, R3, INK, 34, (0, 0, 0)), 540, 830, back(P(cn % .42, 0, .15)))
    if fall >= 0: put(g, memo('hit', lambda: o.stamp('的中', RED, 200)), 760, 540, back(P(fall, .45, .2)), -10)
    if cn >= 0: put(g, txt('そんなわけないのだ！' if fall < 0 else 'ああーっ！？', 'gothic', 84, WHITE, (40, 110, 30), 18, (0, 0, 0)), 540, 1770, back(P(cn if fall < 0 else fall, 0, .2)), -2)
    put(g, txt(CR, 'round', 20, (236, 238, 246), INK, 5), 540, 1890); return g
def vs(t, ev, arg):  # 反対：別の人を
    g = vig(scr(5, t, .55, (.5, .4, 1.0, 1.05), blur=3), .4); put(g, panel(5, (.26, .0, .82, .98), 620, 700, R3, 14), 760, 560, back(P(t, 0, .3)), -3); x = E(ev, 'x'); a = E(ev, 'a')
    if a >= 0: put(g, person((60, 64, 90)), 1340, 560, 3.1 * back(P(a, 0, .3))); put(g, txt('？', 'gothic', 260, GOLD, INK, 26), 1340, 560, back(P(a, .15, .3)))
    if x >= 0: slam(g, o.stamp('反対', RED, 230), 760, 640, P(x, 0, .22), -12)
    if a >= 0: put(g, txt('こっちがいい', 'gothic', 84, WHITE, RED, 16, (0, 0, 0)), 1330, 170, back(P(a, .3, .3)), 4)
    return g
def shibuya(t, ev, arg):  # モデル：渋谷（自作のネオン街）
    def mk():
        s, c = surf(W, H); p = cairo.LinearGradient(0, 0, 0, H); [p.add_color_stop_rgb(a, *[v / 255 for v in q]) for a, q in ((0, (18, 12, 44)), (.7, (90, 30, 90)), (1, (30, 20, 50)))]; c.set_source(p); c.paint(); r = np.random.default_rng(3); x = 0
        while x < W:
            w = int(r.uniform(120, 230)); h = int(r.uniform(420, 860)); c.rectangle(x, H - 170 - h, w, h); fill(c, (26, 22, 52), 1, (10, 8, 24), 6)
            for yy in range(int(H - 150 - h), H - 220, 44):
                for xx in range(x + 16, x + w - 24, 34): 
                    if r.uniform() < .55: c.rectangle(xx, yy, 18, 24); fill(c, [(255, 220, 130), (140, 220, 255), (255, 150, 200)][int(r.integers(0, 3))], .85)
            if r.uniform() < .8: col = [(255, 60, 140), (60, 220, 255), (255, 210, 60), (120, 255, 150)][int(r.integers(0, 4))]; rrect(c, x + w * .3, H - 130 - h * .8, w * .34, h * .42, 10); fill(c, col, .9, INK, 5)
            x += w + 6
        c.rectangle(0, H - 170, W, 170); fill(c, (34, 32, 48)); [(poly(c, [(x_, H - 30), (x_ + 90, H - 30), (x_ + 130, H - 120), (x_ + 70, H - 120)]), fill(c, (226, 228, 236), .8)) for x_ in range(100, W, 180)]
        return arr(s)[:, :, :3].copy()
    g = memo('sby', mk).copy(); put(g, panel(5, (.26, .0, .82, .98), 560, 640, GOLD, 14), 960, 560, back(P(t, .1, .3)), 2); put(g, txt('モデルは【渋谷】', 'gothic', 130, WHITE, (170, 20, 90), 24, (0, 0, 0)), 960, 960, back(P(t, .5, .3)), -3); return g
def blank(t, ev, arg):  # 7歳より前がない年表
    g = vig(scr(6, t, .5, (.6, .4, 1.0, 1.06), blur=3), .4); x0, x1, y = 400, 1520, 420; k = eo(P(t, .1, .7)); cv2.line(g, (x0, y), (int(lerp(x0, x1, k)), y), WHITE[::-1], 14, cv2.LINE_AA)
    q = back(P(t, .4, .3)); put(g, shape('hole', 460, 260, lambda c: (rrect(c, 10, 10, 440, 240, 24), fill(c, (12, 12, 26), .95, R3, 10))), 620, y, q); put(g, txt('記憶なし', 'gothic', 96, R3, INK, 14), 620, y, q); put(g, txt('7歳', 'gothic', 110, GOLD, INK, 20, (0, 0, 0)), 880, 250, back(P(t, .7, .3))); cv2.circle(g, (880, y), 24, GOLD[::-1], -1, cv2.LINE_AA)
    put(g, txt('今', 'gothic', 110, WHITE, INK, 20, (0, 0, 0)), 1480, 250, back(P(t, .9, .3))); put(g, panel(5, (.3, .0, .78, .84), 300, 320, TEAL, 10), 1440, 640, back(P(t, .9, .3)), 3)
    a = E(ev, 'a'); a >= 0 and (put(g, person((90, 220, 210)), 760, 760, 1.7 * back(P(a, 0, .3))), put(g, txt('＝', 'gothic', 150, GOLD, INK, 20), 1090, 720, back(P(a, .15, .3))), put(g, txt('遊ぶ人', 'gothic', 72, WHITE, INK, 14), 760, 985, back(P(a, .1, .3)))); return g
def split(t, ev, arg):  # 意見が分かれる
    g = scr(3, t, .9, (.5, .5, 1.0, 1.08)); a = E(ev, 'a')
    if a >= 0: g = vig(dark(g, .6), .4); [put(g, txt(s, 'gothic', 190, c, INK, 30, (0, 0, 0)), x, 480, back(P(a, d, .3)), r) for s, c, x, d, r in (('好き', TEAL, 660, 0, -5), ('反対', R3, 1270, .2, 5))]
    return g
B = {k: globals()[k] for k in 'ctp vs shibuya blank split'.split()}
