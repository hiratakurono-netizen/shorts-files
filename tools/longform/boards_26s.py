# UNDERTALE「サンズの名前は、いやがらせから生まれた」ショート用の画面（縦）
import boards_zero as z
from hqlib import *
import hqlib
from boards_os import E, on
import boards_os as o
hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'
ZSPR = o.ZSPR
class C: RM = None; FR = 0
def raw(n): return memo(('r26', n), lambda: cv2.imread(f'img/ut/{n}.jpg'))
def cap(*a, **k): pass
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring
R3, BLUE, ORG = (255, 96, 100), (120, 200, 255), (255, 150, 60)
VW, VH = 1080, 1920; CR = 'UNDERTALE © Toby Fox 2015-2017　※個人の非公式チャンネルです'
def dt(s, px=60, col=WHITE, al='l'): return txt(s, 'dot', px, col, None, 0, None, 1.4, al)
def win(w, h): return shape(('win', w, h), w, h, lambda c: (rrect(c, 6, 6, w - 12, h - 12, 14), fill(c, (12, 12, 26), .97, WHITE, 9)))
SA, PA = (.30, .10, .72, .52), (.28, .42, .80, .98)   # サンズ／パピルス（公式映像の一部）
def ctop(t, ev, arg):  # つかみ：画面いっぱい
    a = raw('pairt'); s = 1.36 + .05 * eo(P(t, 0, 4)); g = cv2.warpAffine(a, np.float32([[s, 0, 540 - 665 * s], [0, s, 1330 - 1140 * s]]), (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    blend(g, memo('tpb', lambda: shape('tpb', VW, 620, lambda c: [(c.rectangle(0, y, VW, 6), rgb(c, (8, 8, 20), .92 * (1 - y / 620) ** .5), c.fill()) for y in range(0, 620, 6)])), 0, 0)
    put(g, txt('サンズの【名前】は', 'gothic', 112, WHITE, INK, 20, (0, 0, 0)), 540, 150, back(P(t, 0, .2)), -2); slam(g, txt('いたずら', 'gothic', 200, R3, INK, 28, (0, 0, 0)), 540, 340, P(t, .5, .2), -3); put(g, txt('だった！？', 'gothic', 120, WHITE, INK, 20, (0, 0, 0)), 540, 510, back(P(t, .95, .2)), -2)
    put(g, txt(CR, 'round', 24, (236, 238, 246), INK, 5), 14, 1890, ax=0); return g
def bone(k=1.): return shape('bone', 260, 110, lambda c: ([(c.arc(x, y, 26, 0, 7), fill(c, WHITE, 1, INK, 8)) for x, y in ((36, 34), (36, 76), (224, 34), (224, 76))], c.rectangle(36, 38, 188, 34), fill(c, WHITE, 1, INK, 8), [(c.arc(x, y, 21, 0, 7), fill(c, WHITE)) for x, y in ((36, 34), (36, 76), (224, 34), (224, 76))]))
def friend(t, ev, arg):  # 作者と、友だちのジョーンズ
    g = vig(scr('town', t, .5, blur=4), .4); a, b, x = E(ev, 'a'), E(ev, 'b'), E(ev, 'x'); put(g, person((90, 200, 120)), 640, 640, 2.4 * back(P(t, 0, .3))); put(g, txt('作者^トビー', 'gothic', 66, WHITE, INK, 14, (0, 0, 0)), 640, 930, back(P(t, .1, .3)))
    if a >= 0: put(g, person((255, 150, 90)), 1280, 640, 2.4 * back(P(a, 0, .3))); put(g, txt('友だち^ジョーンズ', 'gothic', 66, WHITE, INK, 14, (0, 0, 0)), 1280, 930, back(P(a, .1, .3)))
    if b >= 0 and x < 0: put(g, bone(), 1180, 210, back(P(b, 0, .3)) * 1.1, -14 + 6 * math.sin(t * 4)); put(g, txt('大好き', 'gothic', 120, R3, WHITE, 18, (0, 0, 0)), 1310, 330, back(P(b, .3, .3)), -4)
    if x >= 0: put(g, bubble(760, 260, WHITE, INK, 40, .7), 1160, 190, back(P(x, 0, .3))); put(g, txt('ガイコツの^ダジャレ', 'gothic', 84, INK, None, 0, None, 1.15), 1160, 158, back(P(x, .05, .3))); x > .9 and slam(g, o.stamp('大きらい', RED, 130), 1160, 385, P(x, .9, .22), -8)
    return g
def names(t, ev, arg):  # 2つの文字の名前
    g = vig(scr('bar', t, .32, blur=6), .4); a, b, n = E(ev, 'a'), E(ev, 'b'), E(ev, 'n')
    for v, im, bx, y, s, col in ((a, 'pair', SA, 285, 'コミック^【サンズ】', BLUE), (b, 'pair', PA, 800, '【パピルス】', ORG)):
        if v >= 0: put(g, panel(im, bx, 470, 460, col, 12), 570, y, back(P(v, 0, .3)), -2); put(g, txt(s, 'hand' if y < 400 else 'mincho', 128, WHITE, INK, 22, (0, 0, 0), 1.15), 1190, y - 30, back(P(v, .2, .3)), 2); put(g, txt('という文字', 'gothic', 52, WHITE, INK, 11), 1190, y + 165, back(P(v, .4, .3)))
    if n >= 0: slam(g, o.stamp('ダサい', RED, 220), 1000, 540, P(n, 0, .22), -12)
    return g
def puns(t, ev, arg):  # ダジャレの連発（自作の例）
    g = vig(scr('snow', t, .55, blur=2), .4); ls = ('骨が 折れる', 'コツコツ がんばる', '骨休め するか', 'ほね〜っと する', 'コツを つかむ', '骨抜き だぜ'); ps = ((760, 150), (1180, 320), (720, 480), (1200, 640), (760, 800), (1160, 950))
    for i, (s, (x, y)) in enumerate(zip(ls, ps)):
        q = back(P(t, .25 + .32 * i, .22)); q > 0 and (put(g, win(620, 140), x, y, q, (-1) ** i * 2), put(g, dt('* ' + s, 54), x, y, q, (-1) ** i * 2))
    put(g, txt('※ダジャレは、この動画で考えた例です', 'round', 28, WHITE, INK, 6), 960, 42); return g
def love(t, ev, arg):
    g = spin(burst((90, 150, 240), (120, 180, 255)), t * 7); s = memo('stk', lambda: cv2.imread('img/ut/st.png', -1)); put(g, s, 960, 560, back(P(t, 0, .3)) * (1.02 + .015 * math.sin(t * 5)), 2 * math.sin(t * 3)); r = memo('hr', lambda: np.random.default_rng(4).uniform(0, 1, (14, 3)))
    ht = shape('ht', 120, 110, lambda c: (c.move_to(60, 100), c.curve_to(-10, 50, 14, 0, 60, 34), c.curve_to(106, 0, 130, 50, 60, 100), fill(c, R3, 1, WHITE, 7)))
    for x, y, v in r: yy = (y - t * (.12 + .15 * v)) % 1.1; put(g, ht, 330 + 1260 * x, yy * H, .5 + .5 * v, 14 * math.sin(t * 3 + v * 9))
    return g
def which(t, ev, arg):
    g = vig(scr('town', t, .42, blur=4), .4)
    for d, bx, x, s, col in ((0, SA, 635, 'サンズ', BLUE), (.5, PA, 1285, 'パピルス', ORG)): put(g, panel('pair', bx, 600, 640, col, 14), x, 480, back(P(t, d, .3)), -2 if x < 900 else 2); put(g, txt(s, 'gothic', 110, WHITE, INK, 20, (0, 0, 0)), x, 880, back(P(t, d + .1, .3)))
    put(g, txt('どっち派？', 'gothic', 120, YEL, INK, 20, (0, 0, 0)), 960, 110, back(P(t, .9, .3))); return g
B = {k: globals()[k] for k in 'ctop friend names puns love which'.split()}
