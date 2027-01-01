# UNDERTALE「曲をおそくするだけで、怖くなる？」ショート（縦・1/1）。自作の雪の町＋速さのレバー
from boards_37s import *
from boards_37 import mini, small
NT2 = '※自作の曲と町で 再現しています（ゲームの曲・画面ではありません）'
V = {'f': 2., 'n': 1., 's1': .4, 's2': .13}; NX = (132, 404, 676, 948); LAB = ('？', '1倍', '0.4倍', '0.13倍')
def speed(ev):  # いまの速さ（なめらかに変わる）
    ks = sorted([(e, k) for k, e in ev.items() if k in V and e >= 0]); v0 = V[ks[1][1]] if len(ks) > 1 else 1.; e, k = ks[0] if ks else (9, 'n'); return lerp(v0, V[k], eo(P(e, 0, .7))), k, e
def phase(ev, v):  # 速さに合わせた位相（急に飛ばない）
    ks = sorted([(e, k) for k, e in ev.items() if k in V and e >= 0], reverse=True); p = 0; cur_ = 1.; last = None
    for i, (e, k) in enumerate(ks): nxt = ks[i + 1][0] if i + 1 < len(ks) else 0; p += V[k] * (e - nxt)
    return p
def ctm(t, ev, arg):
    ts = TS(); g = blank(); it = cur(); v, k, e = speed(ev); ph = phase(ev, v) if ev else ts; c = cl((1 - v) / .6) if v > .4 else 1; d = cl((.4 - v) / .27) if v < .4 else 0; a = up(mini('snow')[8:126, 12:192], PXL).copy()
    if c > 0 or d > 0: gr = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); q = .66 * c + .3 * d; a = cv2.convertScaleAbs(cv2.addWeighted(a, 1 - q, gr, q, 0), alpha=1 - .34 * c - .36 * d)
    r = memo('yuki_u', lambda: np.random.default_rng(3).uniform(0, 1, (40, 3))); run = v > 1.2
    for i, (w, x, y, fl, em) in enumerate((('M', 412, 560, 0, 'smile'), ('Z', 682, 570, 1, 'happy'), ('Z', 546, 530, 0, 'normal'))):  # 町の人
        al = 1.
        if k in ('s1', 's2'): z_ = e - (1.3 + .9 * i) if k == 's1' else 9; al = 1 - P(z_, 0, .6) if i < 2 or k == 's2' else 1
        hop = PXL * (1 + run) * (math.sin(ph * 6.5 + i * 1.9) > .1) * (v > .6); X = x + (150 * math.sin(ph * 2.2 + i * 2.1) if run else 0); al > .02 and put(a, small(w, em if v > .6 else 'sad', PXL, fl, 42), X, y - hop, 1, 0, al, ay=1.)
    hz = PXL * (1 + run) * (math.sin(ph * 6.5) > .1) * (v > .6) * (it['who'] != 'Z'); zx = 232 + (90 * math.sin(ph * 2.6) if run else 0); ez = it['ez'] if it['who'] != 'Z' else it['ex']; em = it['em'] if it['who'] != 'M' else it['ex']
    zs = dspr('Z', ez, PXL, 0, 78); ms = dspr('M', em, PXL, 1, 78)
    if d > 0: zs, ms = gray(zs, .5 * d), gray(ms, .5 * d)
    put(a, zs, zx, 696 - hz, 1, 0, ay=1.); put(a, ms, 868, 696 - PXL * (math.sin(ts * 9) > .2) * talking('M'), 1, 0, ay=1.)
    for i, (x, y, u) in enumerate(r): Y = ((y + ph * (.07 + .05 * u)) % 1.) * 708; X = (x * VW + 24 * math.sin(ph * .8 + i)) % VW; cv2.rectangle(a, (int(X), int(Y)), (int(X) + 6, int(Y) + 6), tuple(int(q * (1 - .3 * c - .25 * d)) for q in (255, 250, 246)), -1)
    g[200:908] = a; hdr(g, *{'n': ('「【雪の町】」の 曲', 1), 's1': ('速さを【0.4倍】に', 1), 's2': ('速さを【0.13倍】に', 1), 'f': ('速さを【2倍】に', 1)}[k]) if arg != 'hook' or it['i'] > 0 else hdr(g, '曲を【おそくする】だけで…')
    swin(g, 946, 284, 78)
    if it['who'] == 'T': put(g, dtx('♪ 聞いてみて' if k != 'f' else '♪ …！？', 66, (190, 186, 200), 3), VW / 2, 1088, 1, 0, P(TS() - it['vs'], .3, .4) if k != 'f' else 1)
    i0 = {'f': 0, 'n': 1, 's1': 2, 's2': 3}; ks = sorted([(q, n) for n, q in ev.items() if n in V and q >= 0]); p0 = NX[i0[ks[1][1]]] if len(ks) > 1 else NX[1]; kx = lerp(p0, NX[i0[k]], eio(P(e, 0, .6))) if ks else NX[1]; y0 = 1372   # レバー
    cv2.rectangle(g, (NX[0], y0 - 9), (NX[3], y0 + 9), (92, 84, 96), -1); col = ((120, 210, 255), ZG, (255, 190, 70), RD)[i0[k]]
    for j, x in enumerate(NX): on = j == i0[k]; cv2.rectangle(g, (x - 8, y0 - 30), (x + 8, y0 + 30), (200, 196, 206), -1); big_ = dtx(LAB[j] if j or k != 'f' else '2倍', 74 if on else 54, col if on else (168, 162, 176), 5 if on else 3); put(g, big_, x, y0 + 106)
    put(g, mame(12), kx, y0, 1); big2 = dtx('曲の速さ', 50, YL, 4); put(g, big2, 132, y0 - 84) if 0 else put(g, big2, VW / 2, y0 - 84); crs(g, NT2); return g
def ctfact(t, ev, arg):  # 公式の画面と、ゲームの速さ
    a, b = E(ev, 'a'), E(ev, 'b'); g = blank(); pan(g, 'img/ut/n3.jpg', 230, 560, t, (.5, .5, 1.02), (.5, .5, 1.12)); hdr(g, '『アンダーテール』では', 1, YL); swin(g, 826, 284, 76)
    for e, y, s, v, n, c in ((a, 1190, '雪の森', .4, '約0.4倍', (255, 190, 70)), (b, 1340, '滝', .13, '約0.13倍', RD)):
        if e < 0: continue
        q = eo(P(e, .2, 1.1)); im = dtx(s, 66, WHITE, 4); put(g, im, 150, y); cv2.rectangle(g, (290, y - 28), (290 + 430, y + 28), (70, 62, 72), -1); cv2.rectangle(g, (290, y - 28), (int(290 + 430 * lerp(1, v, q)), y + 28), c[::-1], -1); im = dtx(n, 60, c, 4); put(g, im, 890, y, back(P(e, .7, .25)))
    if a >= 0: put(g, dtx('モンスターを 倒しつづけた時', 44, (210, 206, 216), 2), VW / 2, 1470)
    crs(g, '速さは有志の調べ　' + 'UNDERTALE © Toby Fox 2015-2018　※非公式'); return g
def ctq3(t, ev, arg):
    g = blank(); pan(g, 'img/ut/n3.jpg', 230, 560, t, (.5, .5, 1.12), (.5, .5, 1.2)); hdr(g, 'ゾッとしたのは どこ？', 1, YL); swin(g, 826, 284, 80)
    for j, (s, c) in enumerate((('1倍', ZG), ('0.4倍', (255, 190, 70)), ('0.13倍', RD))): q = back(P(t, .4 + .3 * j, .25)); q > 0 and cmd(g, s, 36 + 344 * j, 1190, 320, 170, 0, q * (1 + .015 * math.sin(TS() * 4 + j * 2)), c, 92)
    crs(g, CR); return g
B = {k: v for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
