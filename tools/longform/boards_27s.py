# 葉隠康比呂「体験版で毎回やられる男」ショート。1画面に1つだけ・明るい一色・大きい字（boards_26s と同じ考え方）
import boards_26s as b
from boards_26s import *
b.CR = '画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'
def raw(n): return memo(('r27', n), lambda: cv2.imread(f'img/dr1/{n}.jpg'))
z.raw = raw
from boards_zero import panel
GRN, YL = (176, 220, 130), (255, 226, 120)
FACE, BODY = (.55, .0, .99, .62), (.02, .06, .50, .76)
def ph(g, bx, w, h, x, y, q=1., rot=0, col=WHITE, im='c13'): put(g, panel(im, bx, w, h, col, 16), x, y, q, rot)
def st_(g, s, x, y, p, px=130, rot=-8): slam(g, txt(s, 'gothic', px, WHITE, R3, 26, (0, 0, 0)), x, y, p, rot)
def ctop(t, ev, arg):
    g = np.full((VH, VW, 3), (40, 26, 30), np.uint8); s = 1.0 + .05 * eo(P(t, 0, 3)); ph(g, FACE, 1080, 1230, 540, 1240, s); cv2.rectangle(g, (0, 0), (VW, 560), (30, 24, 20), -1)
    T_(g, '【体験版】だけ', VW / 2, 125, back(P(t, 0, .2)), 130, WHITE, None); put(g, txt('毎回やられる', 'gothic', 170, (255, 96, 100)), VW / 2, 310, back(P(t, .4, .2)) * .98); T_(g, '男がいる', VW / 2, 480, back(P(t, .8, .2)), 130, WHITE, None)
    put(g, txt(b.CR, 'round', 26, WHITE, INK, 6), 20, 1890, ax=0); return g
def ctwho(t, ev, arg):
    g = base(GRN); T_(g, '超高校級の 占い師', VW / 2, 140, 1, 100); T_(g, '葉隠 康比呂', VW / 2, 265, back(P(t, .1, .25)), 140, (30, 110, 40)); ph(g, BODY, 620, 520, VW / 2, 620, back(P(t, 0, .25))); return g
def ctn(t, ev, arg):  # 1作目・V3・2×2
    n, s, sub = arg.split('|')[:3]; v = E(ev, 'v'); g = base((YL, PNK, SKY)[int(n) - 1]); T_(g, s, VW / 2, 130, back(P(t, 0, .2)), 130); T_(g, sub, VW / 2, 255, back(P(t, .1, .2)), 84, BLUE)
    if v < 0: put(g, person((60, 60, 76)), VW / 2, 600, 2.9); put(g, txt('？', 'gothic', 260, YEL, INK, 26), VW / 2, 560)
    else: ph(g, FACE, 560, 540, VW / 2, 610, back(P(v, 0, .2))); st_(g, '被害者', VW / 2, 800, P(v, .15, .2), 170)
    return g
def ct15(t, ev, arg):  # 15秒
    v = E(ev, 'v'); g = base(SKY); T_(g, '『2×2』の 試遊版', VW / 2, 130, 1, 104); s = int(cl(t / 1.6) * 15)
    if v < 0: put(g, shape('sw', 560, 560, lambda c: (c.rectangle(250, 6, 60, 60), fill(c, INK), c.arc(280, 300, 240, 0, 7), fill(c, WHITE, 1, INK, 22))), VW / 2, 540); put(g, txt(f'{s}秒', 'gothic', 134, R3 if s >= 15 else INK), VW / 2, 560, 1 + .12 * (s >= 15))
    else: T_(g, '開始 15秒', VW / 2, 255, 1, 110, R3); ph(g, FACE, 560, 540, VW / 2, 610, back(P(v, 0, .2))); st_(g, '被害者', VW / 2, 800, P(v, .15, .2), 170)
    return g
def ctwhy(t, ev, arg):  # 理由：本当の犯人を先に見せないため
    a, c_ = E(ev, 'a'), E(ev, 'c'); g = base(CRM); T_(g, 'ちゃんと【わけ】がある' if 0 else 'ちゃんと わけがある', VW / 2, 130, 1, 100)
    for v, y, s1, s2, col in ((a, 360, '製品版', '本当の事件', R3), (c_, 690, '体験版', '別の事件', BLUE)):
        if v >= 0: put(g, shape(('bx', col), 960, 270, lambda c, col=col: (rrect(c, 10, 10, 940, 250, 34), fill(c, WHITE, 1, col, 16))), VW / 2, y, back(P(v, 0, .2))); put(g, txt(s1, 'gothic', 84, WHITE, col, 18), 260, y, back(P(v, .05, .2))); put(g, txt(s2, 'gothic', 110, INK), 700, y, back(P(v, .1, .2)) * .95)
    if c_ > .8: T_(g, '↑ まだ ヒミツ', VW / 2 + 160, 525, back(P(c_, .8, .2)), 66, R3)
    return g
def cthero(t, ev, arg):
    g = base(YL); T_(g, 'ネタバレを 守った', VW / 2, 135, back(P(t, 0, .2)), 104); T_(g, 'ヒーロー！', VW / 2, 275, back(P(t, .3, .2)), 160, R3); ph(g, FACE, 540, 520, VW / 2, 620, back(P(t, .1, .2)), 0, YEL); return g
def ctura(t, ev, arg):  # 公式の紹介：必ず30%の確率
    g = base(GRN); T_(g, '占いが 当たるのは', VW / 2, 140, 1, 104); T_(g, '30％', VW / 2, 330, back(P(t, .3, .25)), 260, R3); ph(g, BODY, 480, 400, VW / 2, 680, 1); return g
def ctnext(t, ev, arg):
    v = E(ev, 'v'); g = base(PNK); T_(g, '次の 体験版も…', VW / 2, 140, 1, 118)
    if v >= 0: ph(g, FACE, 600, 560, VW / 2, 560, back(P(v, 0, .2))); st_(g, 'たぶん葉隠', VW / 2, 790, P(v, .12, .2), 150)
    else: put(g, person((60, 60, 76)), VW / 2, 580, 2.8); put(g, txt('？', 'gothic', 260, YEL, INK, 26), VW / 2, 540)
    return g
def ctq(t, ev, arg):
    g = base(YL); T_(g, 'ほかに', VW / 2, 150, 1, 120); T_(g, 'ツッコみたい所は？', VW / 2, 300, back(P(t, .15, .2)), 116, R3); ph(g, (0, 0, 1, 1), 860, 484, VW / 2, 640, back(P(t, .1, .2)), 0, WHITE, 's0'); return g
B = {k: (v if k == 'ctop' else down(v)) for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
