# 狛枝凪斗の正体・ショート用の画面（縦）。ct で始まるものは画面いっぱい（1080x1920）
import boards_23 as b
from boards_23 import *
def cap(*a, **k): pass
b.cap = cap
VW, VH = 1080, 1920; CR = '画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'
def ccap(g): put(g, txt(CR, 'round', 24, (236, 238, 246), INK, 5), 14, 1890, ax=0)
def cta0(t, ev, arg):  # 目ざめ
    g = memo('skv', lambda: cv2.resize(sky()[:, 300:300 + 608], (VW, VH), interpolation=cv2.INTER_LINEAR)).copy(); r = E(ev, 'near'); q = eo(P(r, 0, .4)) if r >= 0 else 0; b.sunlight(g, 330, 470, t, 1.1); f = C.FR; RM = b.C.RM or C.RM; m = RM.mouth[f] if f < len(RM.mouth) else 'c'; bl = int(RM.blinkZ[min(f, RM.NF - 1)])
    put(g, RM.chara('Z', 'normal' if q < .5 else 'happy', m, bl), 330 - 60 * q, 880 + 8 * math.sin(t * 1.7), 1.75 + .25 * q, -90 + 3 * math.sin(t * .9), 1, 1, 1, ay=0.)
    if t < .8: k = eio(P(t, .0, .7)); bb = np.zeros((VH // 4, VW // 4), np.uint8); cv2.ellipse(bb, (VW // 8, 250), (240, int(6 + 560 * k)), 0, 0, 360, 255, -1); bb = cv2.GaussianBlur(bb, (0, 0), 8); g = cv2.multiply(g, cv2.cvtColor(cv2.resize(bb, (VW, VH)), cv2.COLOR_GRAY2BGR), scale=1 / 255.)
    for i, (s, c, px) in enumerate((('【狛枝凪斗】の', WHITE, 130), ('正体は？', R3, 170))): put(g, txt(s, 'gothic' if i == 0 else 'mincho', px, c, INK, 20, (0, 0, 0)), VW / 2, 120 + 175 * i, back(P(t, .1 + .25 * i, .25)))
    return g
def ctan(t, ev, arg):  # ならべかえ
    go, e = E(ev, 'go'), E(ev, 'end'); T0 = t - go if go >= 0 else 99; g = cv2.rotate(b.tunnel(t, 1.8 if go >= 0 and e < 0 else 1.), cv2.ROTATE_90_CLOCKWISE); g = np.ascontiguousarray(g); k = eo(P(e, 0, .25)) if e >= 0 else 0
    if k: a = raw('k/na'); s = 1.93; X0 = 1235 * s - VW / 2; im_ = cv2.warpAffine(a, np.float32([[s, 0, -X0], [0, s, 0]]), (VW, VH), borderMode=cv2.BORDER_REPLICATE); im_ = im_.copy(); blend(im_, memo('btm', lambda: shape('btm', VW, 900, lambda c: [(c.rectangle(0, y, VW, 6), rgb(c, (8, 14, 10), min(.94, y / 200)), c.fill()) for y in range(0, 900, 6)])), 0, 1130); g = cv2.addWeighted(dark(im_, .85), k, g, 1 - k, 0)
    b.anagram(g, t, 'コマエダナギト', 'ナエギマコトダ', T0, 0, 560, 1130 if e < 0 else lerp(1130, 1330, k), 148, .70, VW / 2, 420, 150)
    if e < 0: put(g, txt('狛枝 凪斗', 'mincho', 120, WHITE, INK, 18, (0, 0, 0)), VW / 2, 330, back(P(t, .05, .25)), 0, 1 - P(t, T0, .3)); go >= 0 and put(g, txt('文字を^【ならべかえろ】', 'gothic', 104, WHITE, INK, 18, (0, 0, 0)), VW / 2, 260, back(P(go, .1, .3)), -1)
    else: put(g, txt('苗木誠 だ', 'gothic', 190, YEL, INK, 28, (0, 0, 0)), VW / 2, 1560, back(P(e, .25, .3)), -2)
    if 0 <= e < .1: g = cv2.addWeighted(g, .55, np.full_like(g, 255), .45, 0)
    ccap(g); return g
def two(t, ev, arg):  # 上下に、公式の紹介ページ
    g = vig(scr('k/ko', t, .3, blur=8), .4); l, cv, ali = E(ev, 'l'), E(ev, 'cv'), E(ev, 'ali'); al = arg == 'all'
    for im, y, c, rx, d in (('k/na', 278, (110, 210, 40), .27, 0), ('k/ko', 802, MOSS, .435, .15)):
        put(g, panel(im, KO, 800, 500, c, 12), 960, y, back(P(t, d, .3)) if not al else 1); (l >= 0 or al) and ring(g, 560 + rx * 800, y - 250 + .165 * 540, 88, 9 if al else l, YEL)
        if cv >= 0 or al: ring(g, 560 + .087 * 800, y - 250 + .945 * 500, 60, 9 if al else cv, YEL, 11); put(g, panel(im, (.015, .835, .285, .905), 560, 98, YEL, 9), 1130, y + 150, back(P(cv, .2 + d, .3)) if not al else 0)
    if ali >= 0: slam(g, o.stamp('別人', WINE, 280), 960, 540, P(ali, 0, .22), -10)
    return g
def sil(t, ev, arg):
    g = o.note_bg(t, (30, 58, 52), (14, 20, 24)); put(g, memo('dspS', lambda: cv2.GaussianBlur(shape('dsp1', 800, 1000, lambda c: (c.save(), c.translate(400, 500), c.scale(1, 1.3), c.arc(0, 0, 270, 0, 7), c.restore(), fill(c, (214, 240, 226), .9))), (0, 0), 44)), 960, 560, 1.05); put(g, imp(), 960, 900, 1.2 * back(P(t, .1, .3)), 0, 1, 1, 1, ay=1.); put(g, glasses(), 934, 900 - 528, 1.2 * back(P(t, .3, .3)))
    a = E(ev, 'a')
    if a >= 0: slam(g, txt('闇に落ちた', 'mincho', 190, R3, INK, 30, (0, 0, 0)), 960, 430, P(a, 0, .22), -4); put(g, txt('？？？', 'gothic', 260, YEL, INK, 34, (0, 0, 0)), 960, 700, back(P(a, .45, .3)) * (1 + .03 * math.sin(t * 8)))
    put(g, txt('※文章をもとにしたイメージ図です', 'round', 30, WHITE, INK, 6), 960, 60); return g
B = dict(b.B, cta0=cta0, ctan=ctan, two=two, sil=sil)
