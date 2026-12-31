# UNDERTALE「にがすを消したら」ショート。1画面1つ、黒地に白枠の窓、大きいドットの字（1/1）
from ut37 import *
import ut37 as U
VW, VH = 1080, 1920; CR = 'UNDERTALE © Toby Fox 2015-2018　※個人の非公式チャンネルです'
LS = dict(room=(0, 200), dots=(180, 118, 92, 139), foot=113, zx=262, mx=770, mx2=560, win=(36, 940, 1008, 290, 78), cmd=[(36 + 516 * (i % 2), 1262 + 148 * (i // 2), 492, 130) for i in range(4)], cpx=82)
def blank(): return np.zeros((VH, VW, 3), np.uint8)
def crs(g, s): put(g, txt(s, 'round', 26, (200, 200, 210), (0, 0, 0), 5), VW / 2, 1590)
def hdr(g, s, q=1, col=WHITE, px=104, y=108): a = dtx(s, px, col, 5); put(g, a, VW / 2, y, q * min(1, 1030 / a.shape[1]))
def swin(g, y=1010, h=300, px=80): talkwin(g, 36, y, 1008, h, px)
def ctbtl(t, ev, arg):
    g = blank(); it = cur(); i = it['i']; k = E(ev, 'k'); n = E(ev, 'n'); q = E(ev, 'q'); h = E(ev, 'h'); role = 'おかあさん役の めたん' if arg == 'b' or i >= 1 else None
    battle(g, t, ev, LS, role, ('たたかう', 'こうどう', 'アイテム', 'にがす') if arg == 'a' and k < 1.4 else ('たたかう',) * 4)
    if arg == 'a' and k >= 0 and k < 1.4:  # ほかの3つも「たたかう」に変わる
        for j in range(3):
            v = k - 1.0 - .13 * j
            if v >= 0: bx, by, bw, bh = LS['cmd'][j]; cv2.rectangle(g, (bx, by), (bx + bw, by + bh), (0, 0, 0), -1); cmd(g, 'たたかう', bx, by, bw, bh, 0, back(P(v, 0, .2)), WHITE, 82)
    if arg == 'a': hdr(g, 'もし「【にがす】」が なかったら？' if k < 0 or i == 0 else '「【にがす】」が ない世界' if h < 0 else '　')
    else: hdr(g, '「【にがす】」が ある世界' if q < 0 else '「【にげる】」が ない！' if it['who'] == 'Z' else '「【にがす】」が ある世界')
    crs(g, '※このチャンネルの 自作の再現です（ゲームの画面ではありません）'); return g
def pan(g, n, y, h, t, a=(.5, .5, 1.), b=(.5, .5, 1.06), col=WHITE, w=1008):  # 公式の画面を大きく
    k = eio(cl(t / 6)); cx, cy, z = [lerp(u, v, k) for u, v in zip(a, b)]; im = view(off(n), w - 36, h - 36, cx, cy, z); put(g, frame_(im), VW / 2, y + h / 2)
def ctreal(t, ev, arg):  # 本物のトリエル
    a = E(ev, 'a'); g = blank(); pan(g, 'img/ut2/nin_00001253_10.jpg', 230, 700, t, (.62, .30, 1.22), (.62, .27, 1.34)); hdr(g, '本当の 話' if a < 0 else 'トリエルの 最初の案', back(P(t + .1, 0, .2)), YL); swin(g, 970, 290)
    for j, (s, x) in enumerate((('たたかう', 36), ('にがす', 552))):
        if a < 0: continue
        q = back(P(a, .1 + .5 * j, .25)); q > 0 and cmd(g, s, x, 1292, 492, 140, 0, q, WHITE if not j else GY, 86)
        if j and a > 1.0: u = eo(P(a, 1.0, .25)); [cv2.line(g, (x + 40, 1362), (int(x + 40 + 412 * u), 1362), c, w_, cv2.LINE_AA) for c, w_ in (((0, 0, 0), 30), (RD[::-1], 16))]
    crs(g, CR); return g
def ctsad(t, ev, arg):  # 作者の声
    a = E(ev, 'a'); g = blank(); pan(g, 'img/ut/391540_3.jpg', 230, 700, t, (.58, .16, 1.5), (.60, .14, 1.62)); hdr(g, '作者 トビー・フォックスさん', 1, YL, 84); swin(g, 970, 290)
    if a >= 0: im = dtx('かなしすぎる！', 128, WHITE, 6, YL, (200, 30, 60), 16); put(g, im, VW / 2, 1395, back(P(a, 0, .3)) * min(1, 1020 / im.shape[1]), -3)
    crs(g, '発言は要旨／任天堂「Hello! インディー」2018年　UNDERTALE © Toby Fox'); return g
def cttag(t, ev, arg):  # 公式のうたい文句
    g = blank(); im = memo('tag37', lambda: (lambda a: cv2.resize(a, None, fx=900 / a.shape[1], fy=900 / a.shape[1], interpolation=cv2.INTER_CUBIC))(cv2.imread('img/ut2/tr_tag.png'))); f_ = np.zeros((664, 972, 3), np.uint8); f_[332 - im.shape[0] // 2:332 - im.shape[0] // 2 + im.shape[0], 36:936] = im; put(g, frame_(f_), VW / 2, 580); hdr(g, 'トリエルの おかげで', back(P(t + .1, 0, .2)), YL); swin(g, 970, 290)
    for j, (n, c) in enumerate((('img/ut2/nin_00001253_10.jpg', (.47, .17, 3.4)), ('img/ut/391540_2.jpg', (.42, .36, 3.0)), ('img/ut/pair.jpg', (.6, .5, 1.)), ('img/ut2/nin_00001253_09.jpg', (.49, .27, 1.9)))):  # 助かったみんな
        q = back(P(t, .5 + .28 * j, .3)); im = frame_(view(off(n), 212, 212, *c), WHITE, 6); x = 162 + 252 * j; put(g, im, x, 1405, q); q > .9 and put(g, heart(7), x + 84, 1312, back(P(t, .75 + .28 * j, .25)))
    crs(g, CR); return g
def ctq(t, ev, arg):
    g = blank(); pan(g, 'img/ut2/nin_00001253_10.jpg', 230, 700, t, (.62, .28, 1.25), (.62, .25, 1.4)); hdr(g, 'はじめて 遊んだ時…', back(P(t + .1, 0, .2)), YL); swin(g, 970, 290)
    for j, (s, x, c) in enumerate((('にがした', 36, (120, 236, 160)), ('たおした', 552, (255, 130, 130)))): q = back(P(t, .5 + .35 * j, .25)); q > 0 and cmd(g, s, x, 1292, 492, 150, 0, q * (1 + .02 * math.sin(TS() * 4 + j * 3)), c, 88)
    crs(g, CR); return g
def ctend(t, ev, arg):
    g = blank(); rm = room(180, 118, 92, 139, 1.); g[200:200 + rm.shape[0], :rm.shape[1]] = rm; hdr(g, 'くわしくは 長い動画で', 1, YL); stand(g, 'Z', 'happy', 300, 878); stand(g, 'M', 'smile', 620, 878); swin(g, 970, 290); a = dtx('高評価で 応援してね', 78, (120, 236, 160), 5); put(g, a, VW / 2, 1370, back(P(t, .3, .3))); crs(g, CR); return g
B = {k: v for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
