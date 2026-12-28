# UNDERTALE「サンズの名前は、いたずらから生まれた」ショート（作り直し版）。1画面に1つだけ・明るい一色の背景・大きい字・画面いっぱい
import boards_zero as z
from hqlib import *
import hqlib
from boards_os import E, on
import boards_os as o
hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'
ZSPR = o.ZSPR
class C: RM = None; FR = 0
VW, VH = 1080, 1920; CR = 'UNDERTALE © Toby Fox 2015-2017　※個人の非公式チャンネルです'
SKY, MINT_, CRM, PNK, GRY, DRK = (150, 196, 250), (170, 226, 196), (255, 232, 170), (255, 190, 206), (214, 220, 232), (36, 38, 66)
R3, BLUE, ORG = (240, 50, 70), (40, 100, 220), (240, 110, 30)
def pic(n, w, col=WHITE, lw=16):  # 公式映像の一部を、ドットをくっきりさせて大きく
    def mk(): a = cv2.imread(f'img/ut/hi_{n}.png'); k = w // a.shape[1] + 1; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_NEAREST); h = int(a.shape[0] * w / a.shape[1]); a = cv2.resize(a, (w, h), interpolation=cv2.INTER_AREA); b = np.dstack([a, np.full((h, w), 255, np.uint8)]).copy(); cv2.rectangle(b, (0, 0), (w - 1, h - 1), (*INK[::-1], 255), lw * 2 + 10); cv2.rectangle(b, (5, 5), (w - 6, h - 6), (*col[::-1], 255), lw); return b
    return memo(('pic', n, w, col, lw), mk)
def T_(g, s, x, y, q=1., px=120, col=INK, st=WHITE, rot=0, font='gothic', sw=None): a = txt(s, font, px, col, st, (sw or max(12, px // 7)) if st else 0); put(g, a, x, y, q * min(1, 1040 / a.shape[1]), rot)
def base(bg):  # 背景と、話している2人（胸から上）
    g = memo(('bg26', bg), lambda: np.full((VH, VW, 3), bg[::-1], np.uint8)).copy(); R = C.RM; it = R.its[R.idx[C.FR]]; ts = C.FR / FPS
    for w, x, e in (('M', 235, it['em']), ('Z', 850, it['ez'])):
        me = it['who'] == w; talk = me and it['vs'] <= ts < it['vs'] + it['dur']; m = R.mouth[C.FR] if talk else 'c'; b = int((R.blinkZ if w == 'Z' else R.blinkM)[C.FR]) if e != 'panic' else 0; a = R.chara(w, e, m, b); a = a[:int(a.shape[0] * .62)]; y = (892 if me else 950) - 7 * abs(math.sin(ts * 8)) * talk + (18 if w == 'Z' else 0); k = .76 if me else .66
        if not me: a = memo(('dm26', w, e, m, b), lambda: np.dstack([cv2.convertScaleAbs(a[:, :, :3], alpha=.86), a[:, :, 3]]))
        put(g, a, x, y, k, 0, 1, ay=0.)
    cv2.rectangle(g, (0, 1290), (VW, VH), tuple(int(c * .82) for c in bg[::-1]), -1); put(g, txt(CR, 'round', 26, WHITE, INK, 6), 20, 1590, ax=0); return g
def ctop(t, ev, arg):  # つかみ
    g = np.full((VH, VW, 3), SKY[::-1], np.uint8); s = 1 + .04 * eo(P(t, 0, 3)); put(g, pic('pair', 830), VW / 2, 1210, s); cv2.rectangle(g, (0, 0), (VW, 560), (30, 24, 20), -1)
    T_(g, 'サンズの【名前】は', VW / 2, 120, back(P(t, 0, .2)), 112, WHITE, None); put(g, txt('いたずら', 'gothic', 220, (255, 96, 100)), VW / 2, 310, back(P(t, .45, .2))); T_(g, 'だった！？', VW / 2, 478, back(P(t, .9, .2)), 112, WHITE, None)
    put(g, txt(CR, 'round', 26, WHITE, INK, 6), 20, 1890, ax=0); return g
def ctsans(t, ev, arg):
    g = base(SKY); T_(g, '『アンダーテール』の', VW / 2, 150, 1, 84); T_(g, 'サンズ', VW / 2, 275, 1, 150, BLUE); put(g, pic('sans', 540), VW / 2, 630, back(P(t, 0, .25))); return g
def ico(col): return person(col)
def face(g, x, y, k, m=1):  # 人型に、にこ／むっ の顔
    cy = y - 55 * k; e = int(5.5 * k); [cv2.circle(g, (int(x + s * 11 * k), int(cy - 2 * k)), max(e // 2, 4), WHITE, -1, cv2.LINE_AA) for s in (-1, 1)]
    if m > 0: cv2.ellipse(g, (int(x), int(cy + 6 * k)), (int(10 * k), int(7 * k)), 0, 10, 170, WHITE, 9, cv2.LINE_AA)
    elif m < 0: cv2.ellipse(g, (int(x), int(cy + 17 * k)), (int(10 * k), int(7 * k)), 0, 190, 350, WHITE, 9, cv2.LINE_AA); [cv2.line(g, (int(x + s * 18 * k), int(cy - 14 * k)), (int(x + s * 5 * k), int(cy - 8 * k)), WHITE, 9, cv2.LINE_AA) for s in (-1, 1)]
    else: cv2.line(g, (int(x - 8 * k), int(cy + 11 * k)), (int(x + 8 * k), int(cy + 11 * k)), WHITE, 9, cv2.LINE_AA)
def ctfriend(t, ev, arg):  # 作者 → 友だち（ガイコツ大好き）
    a, b, x = E(ev, 'a'), E(ev, 'b'), E(ev, 'x'); g = base(MINT_ if x < 0 else PNK)
    if a < 0: put(g, ico((40, 150, 90)), VW / 2, 560, 3.0 * back(P(t, 0, .25))); t > .25 and face(g, VW / 2, 560, 3.0); T_(g, '作者の トビーさん', VW / 2, 190, back(P(t, .05, .25)), 110)
    else:
        put(g, ico((230, 120, 50)), VW / 2, 640, 2.7 * back(P(a, 0, .25)) if x < 0 else 2.7); a > .25 and face(g, VW / 2, 640, 2.7, 1 if x < 0 else -1); T_(g, '友だちの ジョーンズ', VW / 2, 160, back(P(a, .05, .25)) if x < 0 else 1, 100)
        if b >= 0 and x < 0: T_(g, 'ガイコツ 大好き！', VW / 2, 330, back(P(b, 0, .25)), 118, R3)
        if x >= 0:
            T_(g, 'ガイコツの ダジャレ', VW / 2, 330, back(P(x, 0, .25)), 108); x > 1.1 and put(g, txt('×', 'gothic', 300, R3, WHITE, 30), 850, 560, back(P(x, 1.1, .2))); x > 1.1 and T_(g, '大きらい', VW / 2, 800, back(P(x, 1.25, .2)), 150, R3)
    return g
def ctpair(t, ev, arg):
    g = base(SKY); T_(g, 'からかうために', VW / 2, 140, 1, 92); T_(g, 'ガイコツを 2人', VW / 2, 260, back(P(t, .3, .25)), 122, BLUE); a = pic('pair', 400, WHITE, 14); put(g, a, VW / 2, 640, back(P(t, .2, .25))); return g
def ctname(t, ev, arg):  # 名前のもとは、文字の種類
    a, b, n = E(ev, 'a'), E(ev, 'b'), E(ev, 'n'); g = base(CRM); T_(g, '文字の種類の 名前', VW / 2, 120, 1, 96) if n < 0 else T_(g, 'アメリカでは《ダサい》文字', VW / 2, 120, back(P(n, 0, .25)), 92)
    for v, im, y, s, w, col, f in ((a, 'sans', 345, 'コミック^サンズ', 350, BLUE, 'hand'), (b, 'pap', 700, 'パピルス', 320, ORG, 'mincho')):
        if v >= 0: put(g, pic(im, w, col, 12), 220, y + (0 if im == 'sans' else 0), back(P(v, 0, .25)) * (.92 if im == 'sans' else .93)); put(g, txt(s, f, 150 if im == 'sans' else 150, col, WHITE, 20, None, 1.1), 700, y, back(P(v, .15, .25)) * (1 if im == 'sans' else .98))
    return g
PUN = ('骨が 折れるぜ', 'コツは つかんだ', '骨休め しようぜ', '骨抜き だぜ')
def ctpun(t, ev, arg):  # ダジャレを1つずつ、大きく
    g = base(DRK); i = min(3, int(t / 1.05)); q = t - i * 1.05; put(g, pic('sans', 440), VW / 2, 610 + (8 * abs(math.sin(q * 14)) if q < .7 else 0), 1); put(g, shape('w26', 1020, 230, lambda c: (c.rectangle(10, 10, 1000, 210), fill(c, (0, 0, 0), 1, WHITE, 16))), VW / 2, 230); put(g, txt(PUN[i], 'dot', 118, WHITE), VW / 2, 226, back(P(q, 0, .15))); put(g, txt('※ダジャレは、この動画で考えた例です', 'round', 32, WHITE), VW / 2, 82); return g
def ctbut(t, ev, arg):
    g = base(GRY); put(g, ico((230, 120, 50)), VW / 2, 620, 2.9); face(g, VW / 2, 620, 2.9, 0); T_(g, 'ジョーンズは…', VW / 2, 220, 1, 130); return g
def ctlove(t, ev, arg):
    g = base(SKY); T_(g, '気に入った！', VW / 2, 170, back(P(t, 0, .25)), 160, R3); s = memo('stk', lambda: cv2.imread('img/ut/st.png', -1)); put(g, s, VW / 2 + 20, 590, .70 * back(P(t, .1, .3)), 2 * math.sin(t * 3)); ht = shape('ht', 120, 110, lambda c: (c.move_to(60, 100), c.curve_to(-10, 50, 14, 0, 60, 34), c.curve_to(106, 0, 130, 50, 60, 100), fill(c, R3, 1, WHITE, 8)))
    for x, y in ((130, 400), (960, 380), (110, 700), (980, 690)): put(g, ht, x, y + 10 * math.sin(t * 4 + x), 1.1 * back(P(t, .4, .3)))
    return g
def ctwhich(t, ev, arg):
    g = base(CRM); T_(g, 'どっち派？', VW / 2, 150, back(P(t, 0, .25)), 170, R3)
    for d, im, x, w, s, col in ((.25, 'sans', 280, 470, 'サンズ', BLUE), (.6, 'pap', 800, 440, 'パピルス', ORG)): put(g, pic(im, w, col, 14), x, 545, back(P(t, d, .25))); T_(g, s, x, 825, back(P(t, d + .1, .25)), 104, col)
    return g
def down(fn, d=75):  # 上下のまん中に来るように、少し下げる
    def f(t, ev, arg): g = fn(t, ev, arg); n = np.empty_like(g); n[:d] = g[0, 0]; n[d:] = g[:-d]; return n
    return f
B = {k: (v if k == 'ctop' else down(v)) for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
