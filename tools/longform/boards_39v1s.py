# 「アンダーテールを並べかえると…」ショート（1/2）。文字タイルを動かす。公式の画像は公式サイト・予告映像・任天堂の記事から
from ut39 import *
import ut39 as U9
VW, VH = 1080, 1920; CR = 'DELTARUNE / UNDERTALE © Toby Fox　※個人の非公式チャンネルです'
UT, DR = 'UNDERTALE', 'DELTARUNE'
def base(t): return np.ascontiguousarray(bg39(VW, VH, t))
def crs(g, s=CR): put(g, txt(s, 'round', 26, (210, 206, 226), (0, 0, 0), 5), VW / 2, 1500)
def hdr(g, s, q=1, col=WHITE, px=104, y=128): a = dtx(s, px, col, 5, YL, (10, 6, 20), 8); put(g, a, VW / 2, y, q * min(1, 1030 / a.shape[1]))
def lab(g, s, x, y, q, col=WHITE, px=92, sw=12, st=(10, 6, 20), lim=1020): q > 0 and (lambda a: put(g, a, x, y, q * min(1, lim / a.shape[1])))(dtx(s, px, col, 5, YL, st, sw))
def swin(g, y=1090, h=320, px=88):
    it = cur(); nm = it['who']; talkwin(g, 36, y, 1008, h, px, name=0 if steal() and nm == 'Z' else 1)
    if steal() and nm == 'Z' and it['text']: a = dtx('ずんだも', 40, (20, 16, 24), 2); blend(g, _w(a.shape[1] + 20, 62), 70, y - 34); blend(g, a, 80, y - 34 + 31 - a.shape[0] / 2)
def _w(w, h): return U9._w37(w, h, ZG, 40, ZG)
def steal(): return STEAL >= 0 and cur()['i'] >= STEAL
STEAL = 12
def duo(g, y=1040, z=5, hd=84, xs=(290, 790), a=1.): it = cur(); stand(g, 'M', it['em'], xs[0], y, z, 0, hd); stand(g, 'Z', it['ez'], xs[1], y, z, 1, hd)
def pan(g, n, y, h, t, a=(.5, .5, 1.), b=(.5, .5, 1.06), col=WHITE, w=1008, k0=1.): k = eio(cl(t / 5)); im = view(off(n), w - 36, h - 36, *[lerp(u, v, k) for u, v in zip(a, b)]); im = cv2.convertScaleAbs(im, alpha=k0) if k0 != 1 else im; put(g, frame_(im, col), VW / 2, y + h / 2)
def ctut(t, ev, arg):  # UNDERTALE → DELTARUNE
    m = E(ev, 'm'); n = E(ev, 'n'); g = base(t); hdr(g, '文字を 【並べかえる】と…？' if m < 1.4 else '同じ 【9文字】だった！'); tiles(g, UT, DR, m, VW / 2, 412, 108, 117, dur=.95)
    if m < .3: lab(g, 'アンダーテール', VW / 2, 262, 1, WHITE, 78, 8)
    if m >= 1.4: lab(g, 'デルタルーン', VW / 2, 545, back(P(m, 1.4, .25)), YL, 104)
    duo(g); swin(g); crs(g); return g
def ctlogo(t, ev, arg):  # 公式のことば
    g = base(t); hdr(g, '作者は 同じ人', back(P(t + .1, 0, .2)), YL); pan(g, 'img/dt/f_9.9.png', 216, 640, t, (.5, .5, 1.2), (.5, .5, 1.27)); lab(g, '【もうひとつの】 物語', VW / 2, 958, back(P(t, .9, .25)), WHITE, 96); swin(g); crs(g); return g
def ctral(t, ev, arg):  # RALSEI → ASRIEL
    m = E(ev, 'm'); n = E(ev, 'n'); g = base(t); hdr(g, '新しい仲間 【ラルセイ】' if m < 1.3 else '前のゲームの 【あの子】！'); pan(g, 'img/dt/s0.jpg', 206, 540, t, (.14, .36, 2.9), (.14, .36, 3.2)); tiles(g, 'RALSEI', 'ASRIEL', m, VW / 2, 838, 140, 160, HUE[1:], dur=1.0, lag=.07, q=E(ev, 'q') if E(ev, 'q') >= 0 else -1)
    if m >= 1.3: lab(g, 'アズリエル', VW / 2, 984, back(P(m, 1.3, .25)), YL, 104)
    swin(g); crs(g); return g
def ctint(t, ev, arg):  # インタビュー
    a = E(ev, 'a'); g = base(t); hdr(g, 'どうやって 生まれた？', 1, WHITE); pan(g, 'img/dt/n4.jpg', 210, 690, t, (.5, .4, 1.15), (.5, .42, 1.28))
    if a >= 0: im = dtx('説明は いらない', 124, WHITE, 6, YL, (150, 30, 90), 18); put(g, im, VW / 2, 940, back(P(a, 0, .3)) * min(1, 1010 / im.shape[1]), -3)
    swin(g); crs(g, '発言は要旨／任天堂 トピックス 2019年2月「開発資料：ラルセイ」　© Toby Fox'); return g
ZN, DN = 'ずんだもん', 'だんもんず'
def ctzun(t, ev, arg):
    m = E(ev, 'm'); g = base(t); hdr(g, '【ずんだもん】を 並べかえると？'); tiles(g, ZN, DN, m, VW / 2, 420, 180, 204, (ZG, HUE[5], HUE[2], HUE[8], HUE[7]), dur=1.0, lag=.08); duo(g); swin(g); crs(g, '※文字の順番だけを 変えています'); return g
def mon(k, z=7):  # もちのモンスター（自作）
    cols = ((140, 206, 80), (255, 170, 200), (255, 214, 110)); c0 = cols[k]
    def f(c):
        c.save(); c.translate(17, 17); c.scale(1, .8); c.arc(0, 0, 13, 0, 7); c.restore(); fill(c, (250, 246, 230), 1, (50, 34, 46), 2); c.save(); c.translate(17, 12); c.scale(1, .55); c.arc(0, 0, 11.5, 0, 7); c.restore(); fill(c, c0)
        for x in (12, 22): c.rectangle(x - 1, 17, 2.4, 4); fill(c, (40, 26, 36))
        c.rectangle(15, 22, 4, 1.6); fill(c, (220, 90, 110))
        if k == 1: [(poly(c, [(x, 8), (x + 4 * s, 0), (x + 7 * s, 8)]), fill(c, c0, 1, (50, 34, 46), 1.4)) for x, s in ((8, 1), (26, -1))]
        if k == 2: poly(c, [(11, 6), (13, 0), (16, 4), (18, -1 + 1), (21, 4), (24, 0), (25, 6)]); fill(c, (255, 200, 40), 1, (50, 34, 46), 1.4)
    return memo(('mon39', k, z), lambda: up(shape(('monl', k), 34, 30, f), z))
def ctdan(t, ev, arg):  # なぞの新作「だんもんず」
    ts = TS(); g = np.ascontiguousarray(bg39(VW, VH, t * 3, (20, 70, 60), (6, 20, 30), (40, 120, 90))); q = back(P(t, .05, .3)); lab(g, 'だんもんず', VW / 2, 330, q, (255, 226, 70), 210, 26, (180, 40, 60), 1030); lab(g, 'もちを 集めて 戦わせる', VW / 2, 520, back(P(t, .5, .25)), WHITE, 72, 8)
    for i in range(3): v = P(t, .35 + .15 * i, .3); v > 0 and put(g, mon(i, 9), 200 + 340 * i, 760 - (26 * abs(math.sin(ts * 5 + i)) if v >= 1 else 0), back(v), 0, ay=.5)
    put(g, mame(7), 330, 980, back(P(t, .9, .25))); lab(g, 'はじめから', VW / 2 + 40, 980, back(P(t, .9, .25)), YL if ts * 1.6 % 1 < .7 else WHITE, 70, 8); swin(g); crs(g, '※そんなゲームは ありません（このチャンネルの自作です）'); return g
def bowl(z=7):
    def f(c):
        c.save(); c.translate(36, 18); c.scale(1, .36); c.arc(0, 0, 33, 0, 7); c.restore(); fill(c, (250, 250, 250), 1, (40, 26, 36), 2.4); c.save(); c.translate(36, 18); c.scale(1, .32); c.arc(0, 0, 28, 0, 7); c.restore(); fill(c, (250, 226, 150))
        [(c.move_to(14 + i * 7, 16 + i % 2 * 3), c.curve_to(18 + i * 7, 11, 20 + i * 6, 24, 24 + i * 7, 17), rgb(c, (255, 244, 190)), c.set_line_width(2), c.stroke()) for i in range(6)]
        for x, y, w, col in ((20, 15, 9, (150, 216, 96)), (33, 12, 11, (196, 236, 130)), (48, 15, 9, (150, 216, 96)), (28, 20, 6, (255, 150, 70)), (42, 20, 6, (255, 150, 70)), (36, 17, 7, (240, 170, 160))): c.save(); c.translate(x, y); c.scale(1, .5); c.arc(0, 0, w / 1.6, 0, 7); c.restore(); fill(c, col, 1, (60, 60, 40), 1)
        poly(c, [(4, 20), (68, 20), (54, 44), (18, 44)]); c.save(); c.restore(); fill(c, (214, 50, 50), 1, (40, 26, 36), 2.4); c.rectangle(18, 29, 36, 3); fill(c, (255, 220, 120))
    return memo(('bowl39', z), lambda: up(shape('bowll', 72, 48, f), z))
def ctmet(t, ev, arg):  # めたん → たんめ□ → ずんだもんの「ん」をもらう
    ts = TS(); m, q, s = E(ev, 'm'), E(ev, 'q'), E(ev, 's'); g = base(t); hdr(g, '【めたん】を 並べかえると？' if m < 1.2 else '【たんめ】…？' if q < 0 else '「ん」が 1つ 足りない' if s < .9 else '【タンメン】 完成！'); S_, pt = 164, 184; Y1, Y2 = 330, 552; k = eio(P(q, 0, .5)) if q >= 0 else 0; cz = (ZG, HUE[5], HUE[2], HUE[8], HUE[7])
    cx = VW / 2 - pt / 2 * k; yy = lerp(430, Y2, k); tiles(g, 'めたん', 'たんめ', m, cx, yy, S_, pt, (MG, HUE[6], HUE[1]), dur=.9, lag=.08); xe = VW / 2 + 1.5 * pt
    if q >= 0:
        if s < .9: put(g, memo('emp39', lambda: shape('emp', S_, S_, lambda c: (c.rectangle(8, 8, S_ - 16, S_ - 16), rgb(c, WHITE), c.set_line_width(7), c.set_dash([18, 14]), c.stroke()))), xe, yy, k * (1 + .05 * math.sin(ts * 7)))
        for i, ch in enumerate(ZN):
            x = VW / 2 + (i - 2) * pt
            if i == 4 and s >= 0: u = eio(P(s, 0, .9)); put(g, tile('ん', cz[4], S_), lerp(x, xe, u) + 60 * math.sin(u * math.pi), lerp(Y1, Y2, u), 1 + .25 * math.sin(u * math.pi), 360 * u); cv2.rectangle(g, (int(x - 68), Y1 - 68), (int(x + 68), Y1 + 68), (90, 70, 110), 4)
            else: put(g, tile(ch, cz[i], S_), x, Y1, back(P(q, .1 + .05 * i, .25)))
    if s >= 1.0: put(g, bowl(7), VW / 2, 862, back(P(s, 1.0, .3)) * (1 + .02 * math.sin(ts * 4)))
    stand(g, 'M', cur()['em'], 160 + 130 * (1 - k), 1040, 4, 0, 84); stand(g, 'Z', cur()['ez'], 920 - 130 * (1 - k), 1040, 4, 1, 84)
    swin(g); crs(g, '※文字の順番だけを 変えています'); return g
def ctlast(t, ev, arg):
    g = base(t); u = (t - .5) % 2.6; hdr(g, 'コメントで 教えてね', back(P(t + .1, 0, .2)), YL); k = int((t - .5) // 2.6) % 2 if t > .5 else 0; S_ = ('あなたのなまえ', 'なまえのあなた'); a, b = S_[k], S_[1 - k]; cols = HUE
    m = amap(S_[0], S_[1]); c2 = [None] * 7
    for i, j in enumerate(m): c2[j] = cols[i]
    tiles(g, a, b, u if t > .5 else -1, VW / 2, 390, 130, 146, cols if k == 0 else c2, dur=1.0, lag=.05, arc=.55); duo(g, 950); lab(g, 'デルタルーン誕生の話は 長い動画で', VW / 2, 1012, back(P(t, 1.0, .25)), (200, 190, 230), 54, 8); swin(g); crs(g); return g
B = {k: v for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v)}
