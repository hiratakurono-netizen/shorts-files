# ダンガンロンパ「なぜまた『2』？」ショート用の画面（縦）
from boards_22 import *
import boards_22 as b
def cap(*a, **k): pass
b.cap = cap
def quote(t, ev, arg):
    g = vig(scr('2/s0', t, .5, (.55, .5, 1.05, 1.15)), .4)
    for i, (s, c, px) in enumerate((('あのキャラたちの', WHITE, 116), ('物語は', WHITE, 116), ('おしまい', R3, 200))): put(g, txt(s, 'mincho', px, c, INK, 20, (0, 0, 0)), W / 2, 230 + i * 160 + (40 if i == 2 else 0), back(P(t, .1 + .35 * i, .3)))
    put(g, txt('小高和剛さん（2016年3月の投稿より・要旨）', 'round', 34, WHITE, INK, 7), W / 2, 740); return g
def tw(t, ev, arg):  # 横に広い積み木の図を、縦用に少し引いて見せる
    g = b.tower(t, ev, arg); return cv2.warpAffine(g, np.float32([[.84, 0, 960 * .16], [0, .84, 90]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def seven(t, ev, arg):
    g = vig(scr('2/s0', t, .45, (.7, .55, 1.3, 1.4), blur=4), .4)
    for i in range(16): put(g, person((224, 230, 244)), 480 + (i % 8) * 92, 380 + (i // 8) * 220, .74, 0, eo(P(t, .03 * i, .2)))
    q = back(P(t, .6, .35)); put(g, person((220, 30, 60)), 1390, 480, 2. * q); put(g, txt('？', 'gothic', 190, YEL, INK, 20), 1390, 440, q * (1 + .05 * math.sin(t * 5))); put(g, txt('17人目', 'gothic', 110, WHITE, RED, 20, (0, 0, 0)), 1340, 740, q, -4); return g
def beach(t, ev, arg):
    e = E(ev, 'end'); g = scr('2/s0', t, 1, (.5, .5, 1.0, 1.06)); k = eio(P(e, -.1, .5)) if e >= 0 else 0
    if k: gr = cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); g = cv2.addWeighted(g, 1 - .85 * k, dark(gr, .62), .85 * k, 0); slam(g, o.stamp('おしまい', RED, 230), W / 2, 430, P(e, 0, .22), -9)
    return g
def oshi(t, ev, arg):
    g = scr('2/s0', t, .5, blur=6)
    for i, (im, bx, c) in enumerate(OS[:4]): put(g, panel(im, bx, 270, 430, c, 12), 960 + (i - 1.5) * 300, 440 + 8 * math.sin(t * 2 + i), back(P(t, .1 * i, .3)), 2 * math.sin(t * 1.6 + i))
    return g
C.SZ[:] = [1080, 1920]
B = dict(**b.CT.BC, quote=quote, tw=tw, seven=seven, beach=beach, oshi=oshi)
