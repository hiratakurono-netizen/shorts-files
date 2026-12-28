# 七海千秋の正体・ショート用の画面（縦）。ct で始まるものは画面いっぱい（1080x1920）
import boards_25 as b
from boards_25 import *
def cap(*a, **k): pass
b.cap = cap
VW, VH = 1080, 1920; CR = '画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'
def cc(i): return 150 + (i % 4) * 260, 640 + (i // 4) * 316
def ctr(t, ev, arg):  # 出席（スキャン）
    sc_, er = E(ev, 'scan'), E(ev, 'err'); g = memo('ctb', lambda: dark(cv2.GaussianBlur(cv2.resize(raw('n/beach')[:, 400:1080], (VW, VH)), (0, 0), 9), .38)).copy()
    if sc_ >= 0: g[::4] = cv2.convertScaleAbs(g[::4], alpha=.68)
    for i in range(16):
        k = ORD.index(i + 1); x, y = cc(i); hot = er >= 0 and i == 9; ts = .15 + k * .13 + (.45 if k == 15 else 0); done = sc_ >= ts and sc_ >= 0; q = back(P(t, .025 * i, .2)) if arg != 'on' else 1
        put(g, panel(f'n/c2_{i + 1:02d}', FACE[i + 1], 236, 262, (255, 60, 70) if hot else ((90, 230, 120) if done else WHITE), 8), x, y, q * (1.1 if hot else 1), 0, .22 if er >= 0 and not hot else 1)
        if done and k < 15 and er < 0: put(g, dt('人間', 44, (120, 255, 150)), x, y + 150, back(P(sc_, ts, .12)))
    if sc_ >= 0 and er < 0:
        k = min(15, max(0, int((sc_ - .15) / .13))) if sc_ < 2.15 else 15; x, y = cc(ORD[k] - 1)
        for a in range(4): sx, sy = (-1, 1)[a % 2], (-1, 1)[a // 2]; X, Y = int(x + sx * 128), int(y + sy * 142); cv2.line(g, (X, Y), (X - sx * 54, Y), (90, 220, 255), 11); cv2.line(g, (X, Y), (X, Y - sy * 54), (90, 220, 255), 11)
    if er < 0: put(g, txt('人間じゃないのは', 'gothic', 112, WHITE, INK, 20, (0, 0, 0)), 540, 180, 1 if arg == 'on' else back(P(t, 0, .15)), -1); put(g, txt('だれ？', 'mincho', 230, R3, INK, 30, (0, 0, 0)), 540, 380, 1 if arg == 'on' else back(P(t, .25, .2)), -2)
    else:
        put(g, win(960, 300, 'er'), 540, 300, back(P(er, .1, .2))); 
        if er > .25: put(g, dt('エラー', 110, (255, 90, 100)), 540, 235); put(g, dt('人間の データが ありません', 58), 540, 375)
        if er < .35: g = np.ascontiguousarray(glv(g, er))
    put(g, txt(CR, 'round', 24, (236, 238, 246), INK, 5), 14, 1890, ax=0); return g
def glv(g, t):
    r = np.random.default_rng(int(t * 14)); g = g.copy()
    for _ in range(14): y = int(r.integers(0, VH - 60)); h = int(r.integers(8, 54)); g[y:y + h] = np.roll(g[y:y + h], int(r.integers(-70, 70)), 1)
    return g
def sen1(t, ev, arg):  # 七海の名札（縦向けに大きく）
    g = vig(scr('n/c2_10', t, .3, (.3, .4, 1.0, 1.06), blur=6), .4); k = E(ev, 'k'); put(g, panel('n/c2_10', (.005, .78, .325, .965), 1000, 356, ROSE_, 12), 960, 270, back(P(t, 0, .3)), -1); ring(g, 960 + 105, 300, 118, t - .7, YEL)
    put(g, txt('千', 'mincho', 420, YEL, INK, 36, (0, 0, 0)), 960, 720, back(P(t, 1.1, .3))); return g
def pro(t, ev, arg):  # もう1人の千
    n = E(ev, 'n'); g = vig(scr('n/c1_15', t, .3, blur=6), .4); put(g, panel('n/c1_15', (.50, .0, 1., .70), 720, 640, LIME, 14), 960, 360, back(P(t, 0, .3)), 2); put(g, panel('n/c1_15', (.005, .78, .39, .965), 940, 290, LIME, 10), 960, 830, back(P(t, .4, .3)))
    if n >= 0: put(g, txt('プログラマー', 'gothic', 130, CYAN, INK, 22, (0, 0, 0)), 960, 600, back(P(n, 0, .3)), -3)
    return g
def sisv(t, ev, arg):
    a, x = E(ev, 'a'), E(ev, 'x'); g = vig(scr('n/cast1', t, .34, blur=5), .4)
    for im, X, col, s, d in (('n/c1_15', 610, LIME, '不二咲千尋', 0), ('n/c2_10', 1310, ROSE_, '七海千秋', .12)): put(g, panel(im, (.50, .0, 1., .70), 520, 520, col, 12), X, 330, back(P(t, d, .3)), -2 if X < 900 else 2); put(g, txt(s, 'gothic', 76, WHITE, INK, 14, (0, 0, 0)), X, 650, back(P(t, d, .3)))
    if a >= 0: put(g, txt('妹', 'mincho', 330, YEL if x < 0 else (170, 170, 180), INK, 34, (0, 0, 0)), 960, 850 if 0 else 830, back(P(a, 0, .3)))
    if x >= 0: k = P(x, 0, .25); [cv2.line(g, (800, 830 + s * -160), (int(800 + 320 * k), int(830 + s * (-160 + 320 * k))), R3[::-1], 28, cv2.LINE_AA) for s in (1, -1)]
    return g
def stopb(t, ev, arg):  # 点になっていき、読みこみ中で止まる
    e = E(ev, 'end'); g = b.bits(min(t, 1.25) if e < 0 else 1.25, {}, ''); g = np.ascontiguousarray(scan(g.copy(), .1))
    if t > .9: put(g, win(900, 280), 960, 560, back(P(t, .9, .2))); put(g, dt('読みこみ中' + '・' * (1 + int(t * 3) % 3 if e < 0 else 3), 78), 960, 505); n = 9; [cv2.rectangle(g, (585 + i * 76, 600), (585 + i * 76 + 60, 652), ((120, 255, 150) if i < min(n, int((t - .9) * 9)) else (70, 70, 100))[::-1], -1) for i in range(10)]
    return g
B = dict(b.B, ctr=ctr, sen1=sen1, pro=pro, sisv=sisv, stopb=stopb)
