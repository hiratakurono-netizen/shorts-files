# UNDERTALE「なぜ、誰も死ななくていい？」長尺。黒地＋白枠の窓。話す2人もドット絵（1/1）
from ut37 import *
import ut37 as U
CR = 'UNDERTALE © Toby Fox 2015-2018. All rights reserved.　※個人の非公式チャンネルです'; NT = '※このチャンネルの 自作の再現です（ゲームの画面ではありません）'
LL = dict(room=(0, 0), dots=(320, 106, 82, 236), foot=101, zx=520, mx=1330, mx2=1050, win=(60, 664, 1800, 214, 70), cmd=[(60 + 456 * i, 902, 432, 118) for i in range(4)], cpx=72)
PX, PY, PW, PH = 330, 36, 1260, 730   # 絵の枠
def blank(): return np.zeros((H, W, 3), np.uint8)
def sm(g, s, y=1050): put(g, txt(s, 'round', 24, (190, 190, 202), (0, 0, 0), 4), W / 2, y)
def big(g, s, x, y, px, q=1., col=WHITE, st=None, sw=0, rot=0, lim=1200, bold=6): a = dtx(s, px, col, bold, YL, st, sw); put(g, a, x, y, q * min(1, lim / a.shape[1]), rot)
def fin(fn, note=None, chars=1):  # 左右に2人、下に窓
    def f(t, ev, arg):
        g = fn(t, ev, arg); it = cur()
        if chars: stand(g, 'M', it['em'], 166, 1062, 4, 0, 150); stand(g, 'Z', it['ez'], 1762, 1062, 4, 1, 150)
        if it['text']: talkwin(g, PX, 814, PW, 212, 62)
        sm(g, note or CR); return g
    return f
def pane(g, im, col=WHITE): put(g, frame_(im, col), PX + PW / 2, PY + PH / 2)
def scene(): return np.zeros((PH, PW, 3), np.uint8)
IMG = dict(fall='img/ut/391540_1.jpg', ruin='img/ut/391540_3.jpg', tori='img/ut2/nin_00001253_10.jpg', nigasu='img/ut2/tr_nigasu.png', goat='img/ut2/tr_goat.png', hand='img/ut2/tr_hand.png', kouhen='img/ut2/nin_00001253_820_461.jpg', hug='img/ut2/ut_s3.png', pose='img/ut2/nin_00001244_03.jpg', snow='img/ut/n3.jpg', bar='img/ut/n6.jpg', mukashi='img/ut/391540_0.jpg', und='img/ut2/nin_00001253_07.jpg', mtt='img/ut2/nin_00001253_09.jpg', frog='img/ut/391540_2.jpg', aaron='img/ut2/ut_s5.png', pair='img/ut/pair.jpg')
def pan(n, t, a, b, w=PW, h=PH, d=9): k = eio(cl(t / d)); return view(off(IMG[n]), w, h, *[lerp(u, v, k) for u, v in zip(a, b)])
def ctpg(t, ev, arg):  # 公式の画面：名前|始め|終わり|見出し
    p = arg.split('|'); a, b = [tuple(map(float, x.split(','))) for x in p[1:3]]; g = blank(); pane(g, cv2.convertScaleAbs(pan(p[0], t, a, b), alpha=1.55, beta=4) if p[0] == 'hand' else pan(p[0], t, a, b)); lab = p[3] if len(p) > 3 else ''
    if lab[:1] == '<': im = dtx(lab[1:], 40, (20, 14, 8), 3); put(g, win(im.shape[1] + 24, 64, YL, 40, YL), PX + 26 + im.shape[1] / 2, PY - 2); put(g, im, PX + 26 + im.shape[1] / 2, PY - 2)
    elif lab: q = back(P(t, .25, .3)); im = dtx(lab, 72, (20, 14, 8), 5); w = im.shape[1] + 40; q > 0 and (put(g, win(w, 104, YL, 60, YL), PX + PW / 2, PY + 74, q), put(g, im, PX + PW / 2, PY + 74, q))
    return g
def cthug(t, ev, arg):
    g = blank(); a, b = E(ev, 'a'), E(ev, 'b')
    for e, n, c, x, s, col in ((a, 'hug', (.5, .5, 1.), 648, 'ハグする', (255, 140, 180)), (b, 'pose', (.5, .47, 1.42), 1272, 'ポーズをとる', (140, 200, 255))):
        if e >= 0: q = back(P(e, 0, .3)); put(g, frame_(view(off(IMG[n]), 590, 442, *c)), x, 360, q); big(g, s, x, 672, 84, q, col, lim=590)
    return g
def ctuta(t, ev, arg):
    g = blank(); im = memo('uta37', lambda: (lambda a: cv2.resize(a, None, fx=1120 / a.shape[1], fy=1120 / a.shape[1], interpolation=cv2.INTER_CUBIC))(cv2.imread('img/ut2/tr_tag.png'))); s = scene(); y = PH // 2 - im.shape[0] // 2; s[y:y + im.shape[0], 70:1190] = im; pane(g, s); return g
def ctsay(t, ev, arg):  # 発言：窓に大きく。ev a,b=行
    p = arg.split('|'); g = blank(); s = cv2.convertScaleAbs(pan(p[0], t, (.5, .3, 1.1), (.5, .3, 1.2)), alpha=.30); pane(g, s); big(g, 'トビー・フォックスさん', PX + PW / 2, 118, 64, 1, YL, bold=5)
    rows = p[2:]; ys = {1: (400,), 2: (320, 520), 3: (270, 430, 590)}[len(rows)]
    for r, y, k in zip(rows, ys, 'abc'):
        e = E(ev, k)
        if e >= 0: em = r[0] == '!'; big(g, r.lstrip('!'), PX + PW / 2, y, 128 if em else 88, back(P(e, 0, .28)) if em else 1, WHITE, (190, 24, 54) if em else (0, 0, 0), 14 if em else 6, -2 if em else 0, 1180) if em or e > 0 else None
    put(g, txt(p[1], 'round', 28, (220, 220, 230), (0, 0, 0), 5), PX + PW / 2, 728); return g
def title37(t, ev, arg):
    g = blank(); im = pan('tori', t, (.62, .30, 1.2), (.62, .28, 1.3), W, H); g[:] = cv2.convertScaleAbs(im, alpha=.36); a = frame_(view(off(IMG['tori']), 560, 700, .47, .30, 1.62)); put(g, a, 1560, 500, back(P(t, .1, .35)))
    big(g, 'なぜ 『アンダーテール』は', 640, 200, 84, back(P(t, .25, .3)), WHITE, (0, 0, 0), 10, 0, 1180); big(g, '誰も 死ななくて', 640, 440, 150, back(P(t, .75, .3)), YL, (0, 0, 0), 14, 0, 1180); big(g, 'いいのか？', 640, 650, 190, back(P(t, 1.1, .3)), WHITE, (0, 0, 0), 14, 0, 1180)
    big(g, 'はじまりは トリエルだった', 640, 880, 72, back(P(t, 1.7, .3)), (150, 236, 170), (0, 0, 0), 8, 0, 1180); sm(g, CR); return g
# ---- 自作の小さな場面（6倍のドット） ----
def mini(kind, w=210, h=126):  # 外の景色
    def mk():
        a = np.zeros((h, w, 3), np.float32); r = np.random.default_rng(11)
        if kind == 'day':
            a[:] = (244, 206, 140); a[86:] = (110, 200, 130); a[86:88] = (80, 170, 100); a[100:116] = (150, 190, 214)
            for x, y, s in ((30, 20, 12), (120, 12, 15), (176, 28, 10)): yy, xx = np.mgrid[:h, :w]; a[((yy - y) / (s * .4)) ** 2 + ((xx - x) / s) ** 2 < 1] = 250
            for _ in range(26): x, y = r.integers(4, w - 6), r.integers(118, 125) if r.random() < .5 else r.integers(90, 98); a[y:y + 2, x:x + 2] = ((120, 120, 255), (90, 230, 255), (255, 200, 255))[r.integers(3)]
            a[40:88, 8:62] = (150, 190, 226); a[30:42, 2:68] = (70, 80, 190); a[24:32, 10:60] = (86, 96, 210); a[56:88, 28:46] = (60, 96, 150); a[52:66, 50:59] = (250, 230, 170); a[50:51, 49:60] = (90, 90, 110)
        else:
            a[:] = (120, 74, 56); a[:60] = np.linspace(.65, 1, 60)[:, None, None] * np.array((120, 74, 56)); a[78:] = (250, 240, 226); a[78:81] = (226, 206, 186)
            for i in range(9): x = 12 + i * 25; hh = 30 + (i * 7) % 13; [a.__setitem__((slice(78 - hh + k, 78 - hh + k + 1), slice(max(0, x - k * 9 // hh - 1), x + k * 9 // hh + 1)), (92, 108, 60) if k % 9 > 2 else (236, 226, 214)) for k in range(hh)]
            for x0, c in ((14, (92, 110, 176)), (92, (150, 120, 92)), (158, (100, 140, 120))):
                a[50:86, x0:x0 + 40] = c; a[40:52, x0 - 4:x0 + 44] = (246, 236, 224); a[36:41, x0 + 2:x0 + 38] = (246, 236, 224); a[66:86, x0 + 15:x0 + 25] = (50, 60, 90)
                for wx in (x0 + 4, x0 + 28): a[58:67, wx:wx + 8] = (120, 224, 255); a[62:63, wx:wx + 8] = (60, 90, 110)
        return a.astype(np.uint8)
    return memo(('mini', kind), mk)
def small(w, e, z=PXL, flip=0, hd=44): return up(low(w, e, 'c', 0, hd)[:, ::-1] if flip else low(w, e, 'c', 0, hd), z)
def ctmom(t, ev, arg):  # RPGのお母さん：見送ったら出番おわり
    ts = TS(); a = E(ev, 'a'); g = blank(); s = up(mini('day'), PXL)[:PH].copy(); dn = max(0, a); m = small('M', 'smile'); z = small('Z', 'normal' if a < 0 else 'normal', PXL, 0); k = min(1, max(0, (t - 1.2) / 5.)); zx = 610 + 470 * k; bob = PXL * (math.sin(ts * 9) > 0) * (0 < k < 1)
    put(s, m if a < 0 else gray(m, .9), 440, 680 - PXL * (math.sin(ts * 6) > .3) * (a < 0), 1, 0, ay=1.); put(s, z, zx, 690 - bob, 1, 0, ay=1.); put(s, up(shape('bag', 12, 13, lambda c: (c.rectangle(1, 1, 10, 11), fill(c, (170, 90, 50), 1, (60, 30, 20), 2))), PXL), zx - 46, 610 - bob)
    if a < 0: q = back(P(t, .5, .3)); q > 0 and (put(s, win(600, 130, (30, 24, 40), 8, WHITE), 480, 250, q), big(s, 'いってらっしゃい', 480, 250, 72, q, (30, 24, 40), bold=4))
    pane(g, s)
    if a >= 0: big(g, 'お母さんの 出番 おわり', PX + PW / 2, 250, 110, back(P(a, 0, .3)), WHITE, (190, 24, 54), 14, -2, 1180)
    big(g, 'よくある RPG', PX + PW / 2, 100, 64, 1, YL, (0, 0, 0), 8); return g
def ctoya(t, ev, arg):  # 代わりに、ぜんぶやる
    g = blank(); s = scene(); s[:] = (52, 34, 44)
    for i, (k, lab, em) in enumerate((('a', 'トゲの道', 'point'), ('b', 'なぞとき', 'secret'), ('c', 'ラスボス', 'angry'))):
        e = E(ev, k); x = 216 + 414 * i; q = back(P(e, 0, .3)) if e >= 0 else 0
        if q <= 0: continue
        put(s, win(390, 560, WHITE, 8, (92, 62, 78)), x, 400, q); big(s, lab, x, 80, 70, q, YL, (0, 0, 0), 6, 0, 390); mj = PXL * (math.sin(TS() * 8 + i) > 0); put(s, small('M', em, 5, 0, 58), x + 44, 610 - mj, q, 0, ay=1.); put(s, small('Z', 'normal', 5, 0, 44), x - 100, 620, q, 0, ay=1.)
        if i == 0: [put(s, up(shape('toge', 9, 9, lambda c: (poly(c, [(1, 8), (4.5, 1), (8, 8)]), fill(c, (214, 214, 226), 1, (40, 40, 50), 1))), 5), x - 160 + 46 * j, 650, q) for j in range(8)]
        if i == 1: put(s, win(120, 120, (30, 24, 40), 6, WHITE), x + 110, 240, q); big(s, '？' if e < .9 else '◯', x + 110, 240, 84, q, (30, 24, 40) if e < .9 else (220, 40, 60))
        if i == 2: put(s, up(shape('dgn', 26, 22, lambda c: (poly(c, [(2, 20), (2, 8), (7, 2), (10, 7), (16, 7), (19, 2), (24, 8), (24, 20)]), fill(c, (120, 60, 160), 1, (30, 16, 40), 1.6), c.rectangle(7, 11, 3, 3), fill(c, (255, 230, 80)), c.rectangle(16, 11, 3, 3), fill(c, (255, 230, 80)), c.rectangle(9, 17, 8, 2), fill(c, WHITE))), 6), x + 100, 230 + (0 if e < .9 else 0), q, 0 if e < 1. else 180 * eo(P(e, 1., .3)))
        if e > .9: big(s, 'おかあさんが やった', x, 330 if i else 330, 44, back(P(e, .9, .25)), WHITE, (200, 40, 90), 8, -4, 380)
    pane(g, s); d = E(ev, 'd')
    if d >= 0: put(g, win(1160, 300, YL, 12, (0, 0, 0)), PX + PW / 2, 420, back(P(d, 0, .3))); big(g, 'ゲームクリア！', PX + PW / 2, 350, 120, back(P(d, .05, .3)), YL); big(g, 'ずんだもんが おした ボタン　0回', PX + PW / 2, 494, 68, back(P(d, .35, .3)), WHITE, lim=1080, bold=4)
    return g
def flame(z=6, f=0):
    P_ = (('...1....', '...11...', '..121...', '.12221..', '.122321.', '12233221', '12333321', '12333321', '.123321.', '..1111..'), ('....1...', '...11...', '...121..', '..12221.', '.123221.', '12233221', '12333321', '12333321', '.123321.', '..1111..'))[f]; col = {'1': (226, 72, 20), '2': (255, 160, 40), '3': (255, 236, 130)}
    def mk(): a = np.zeros((10, 8, 4), np.uint8); [a.__setitem__((j, i), (*col[c][::-1], 255)) for j, r in enumerate(P_) for i, c in enumerate(r) if c in col]; return up(a, z)
    return memo(('flm', z, f), mk)
def ctflame(t, ev, arg):  # 炎が、よけていく
    ts = TS(); y_ = E(ev, 'y'); g = blank(); s = scene(); x0, y0, w, h = 330, 96, 600, 560; blend(s, win(w, h, WHITE, 12), x0, y0); mx, my = x0 + w / 2, y0 + 400; cols = (-230, -150, -70, 10, 60, 130, 210)
    for i in range(48):  # 落ちてくる炎
        t0 = .3 + i * .42; u = t - t0
        if u < 0: continue
        y = y0 + 40 + 170 * u; bx = cols[(i * 3) % 7]; k = math.exp(-((y - my) / 190) ** 2) if y < my else 1.
        sg = 1 if bx >= 0 else -1; x = mx + bx + sg * k * max(0, 190 - abs(bx)); 
        if y < y0 + h - 40: put(s, flame(6, int(ts * 5 + i) % 2), x, y)
    put(s, mame(6), mx, my + 3 * math.sin(ts * 5)); put(s, win(250, 74, (0, 0, 0), 4, (0, 0, 0)), 160, 690); hp(s, 330, 690, 2, 20, 330); 
    if y_ >= 0: [put(s, txt('→' if d > 0 else '←', 'gothic', 90, YL, (0, 0, 0), 12), mx + d * (128 + 14 * math.sin(ts * 4)), my - 20, back(P(y_, 0, .3))) for d in (-1, 1)]
    pane(g, s); big(g, 'たいりょくが あと少し' if y_ < 0 else '炎が よけていく', PX + PW / 2, 86, 60, 1, YL if y_ < 0 else (150, 236, 170), (0, 0, 0), 10); return g
FACE = (('tori', (.47, .17, 3.0), 'トリエル'), ('frog', (.42, .36, 2.7), 'フロギット'), ('pair', (.6, .5, 1.), 'サンズたち'), ('aaron', (.35, .22, 2.2), 'アーロン'), ('und', (.485, .47, 3.2), 'アンダイン'), ('mtt', (.49, .27, 1.8), 'メタトン'))
def ctdom(t, ev, arg):  # 1人を助けたら、みんな
    a, b = E(ev, 'a'), E(ev, 'b'); g = blank(); s = scene(); s[:] = (30, 20, 26)
    for i, (n, c, nm) in enumerate(FACE):
        x, y = 220 + 410 * (i % 3), 170 + 356 * (i // 3); im = view(off(IMG[n]), 250, 250, *c); e = a if i == 0 else (b - .42 * (i - 1) if b >= 0 else -1); on = e >= 0; im = im if on else cv2.convertScaleAbs(cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), alpha=.42); z = 1 + .10 * math.sin(math.pi * min(1, e / .5)) if on else 1
        put(s, frame_(im, (150, 236, 170) if on else (110, 104, 120), 9), x, y, z); big(s, nm, x, y + 164, 44, 1, WHITE if on else (140, 134, 150), (0, 0, 0), 6, 0, 330, 3); on and put(s, heart(10), x + 128, y - 124, back(P(e, .05, .3)))
        if not on: put(s, txt('？', 'gothic', 120, (230, 230, 240), (0, 0, 0), 12), x, y) if i else None
    pane(g, s); return g
def ctmachi(t, ev, arg):  # 雪の町：曲がおそくなると、色も人も消える
    ts = TS(); s_ = E(ev, 's'); k = eo(P(s_, .1, 1.4)) if s_ >= 0 else 0; m = E(ev, 'm'); g = blank(); a = up(mini('snow'), PXL)[:PH].copy()
    r = memo('yuki', lambda: np.random.default_rng(2).uniform(0, 1, (46, 3)))
    if k > 0: gr = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); a = cv2.convertScaleAbs(cv2.addWeighted(a, 1 - .9 * k, gr, .9 * k, 0), alpha=1 - .5 * k)
    for i, (w, e, x, y, z, fl) in enumerate((('M', 'smile', 250, 640, 6, 0), ('Z', 'happy', 470, 690, 6, 1), ('Z', 'normal', 760, 640, 6, 0), ('M', 'normal', 960, 700, 6, 1), ('Z', 'banzai', 1120, 650, 6, 1))):  # 町の人（自作）
        al = 1 - P(s_, .8 + .7 * i, .5) if s_ >= 0 else 1; hop = PXL * (math.sin(ts * 6.5 + i * 1.7) > .1) * (s_ < 0); al > .02 and put(a, small(w, e, z, fl), x, y - hop, 1, 0, al, ay=1.)
    sp = 1 - .72 * k
    for i, (x, y, v) in enumerate(r): Y = ((y + ts * (.05 + .05 * v) * sp) % 1.) * PH; X = (x * PW + 24 * math.sin(ts * sp + i)) % PW; cv2.rectangle(a, (int(X), int(Y)), (int(X) + 6, int(Y) + 6), (255, 250, 246) if k < .5 else (190, 186, 184), -1)
    pane(g, a, WHITE if k < .5 else GY); on = m >= 0 or s_ >= 0
    if on:  # 曲の速さのメーター
        v = lerp(1., .42, k); X, Y, w = PX + 180, PY + 62, 900; put(g, win(w + 300, 108, (0, 0, 0), 4, (0, 0, 0), .82), PX + PW / 2, Y + 4); big(g, '曲の速さ', X + 40, Y + 2, 56, 1, YL, lim=300, bold=4); cv2.rectangle(g, (X + 190, Y - 20), (X + 190 + 560, Y + 24), (70, 60, 66), -1); cv2.rectangle(g, (X + 190, Y - 20), (int(X + 190 + 560 * v), Y + 24), (ZG if k < .5 else RD)[::-1], -1); big(g, 'ふつう' if k < .5 else '0.4倍', X + 870, Y + 2, 56, 1, ZG if k < .5 else RD, lim=300, bold=4)
    return g
def ctdare(t, ev, arg):
    g = blank(); a = eo(P(t, .7, 1.)); blend(g, win(1500, 330, tuple(int(255 * min(1, t * 1.5)) for _ in 'abc')), 210, 560); im = dtx('しかし だれも こなかった', 46, WHITE, 2); put(g, im, 960, 725, 1, 0, a); sm(g, '※自作の再現です'); return g
def ctq37(t, ev, arg):
    g = blank(); pane(g, pan('tori', t, (.62, .28, 1.2), (.62, .25, 1.32)))
    for j, (s, x, c) in enumerate((('にがした', 640, (120, 236, 160)), ('たおした', 1280, (255, 130, 130)))): q = back(P(t, .6 + .4 * j, .28)); q > 0 and cmd(g, s, x - 250, 610, 500, 150, 0, q * (1 + .015 * math.sin(TS() * 4 + j * 3)), c, 96)
    return g
def ctb(t, ev, arg):  # 親子げんか
    g = blank(); it = cur(); h = E(ev, 'h'); n = E(ev, 'n'); battle(g, t, ev, LL, 'おかあさん役の めたん' if not (arg == 're' and it['i'] == RE0) else None); s = None
    if arg == 'open' and t < 3.2 and h < 0: s, c = '自作RPG：親子げんか', YL
    if arg == 're' and n >= 0 and E(ev, 'q') < 0: s, c = '「にがす」が 出た！', (150, 236, 170)
    if s and (E(ev, 's') < 0 or E(ev, 'q') >= 0): im = dtx(s, 66, c, 5, YL, (0, 0, 0), 10); put(g, im, W / 2 - 60, 62)
    sm(g, NT); return g
RE0 = -1
def ctend37(t, ev, arg):
    g = blank(); a = up(mini('day', ), 10)[90:1170, :1920]; b = np.zeros((H, W, 3), np.uint8); a = cv2.resize(mini('day'), (W, int(126 * W / 210)), interpolation=cv2.INTER_NEAREST); b[:] = a[a.shape[0] - H:]; g = cv2.convertScaleAbs(b, alpha=.72); stand(g, 'M', 'smile', 200, 1000, 5, 0, 110); stand(g, 'Z', 'happy', 1720, 1000, 5, 1, 110)
    big(g, 'ご視聴 ありがとう ございました', W / 2, 110, 84, back(P(t, .1, .4)), WHITE, (0, 0, 0), 12, 0, 1500); q = back(P(t, .3, .4)); put(g, win(1120, 560, WHITE, 12, (0, 0, 0), .9), W / 2, 500, q); put(g, dtx('高評価と チャンネル登録で^次の動画も とどきます', 58, YL, 4), W / 2, 330, back(P(t, .45, .3)))
    put(g, txt('※発言は要旨です。出典は概要欄にのせています^※曲の速さの数字は 有志の調べによるものです^^UNDERTALE © Toby Fox 2015-2018^VOICEVOX：ずんだもん／四国めたん　立ち絵：坂本アヒル^音楽：魔王魂・自作　効果音：効果音ラボ・自作', 'round', 28, (214, 214, 224), None, 0, None, 1.4), W / 2, 580, 1, 0, P(t, .6, .3)); return g
B = {k: fin(globals()[k]) for k in ('ctpg', 'cthug', 'ctuta', 'ctsay', 'ctdom', 'ctq37')}; B.update({k: fin(globals()[k], NT) for k in ('ctmom', 'ctoya', 'ctflame', 'ctmachi')}); B.update(ctb=ctb, ctdare=ctdare, cttitle=title37, ctend37=ctend37)
