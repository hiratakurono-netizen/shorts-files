# 『デルタルーン』は、夢で見た「最後の場面」から生まれた（1/2 長尺）。動画そのものも「最後の場面」から始まる。自作の場面はドット絵、公式の画像は枠つき
from ut39 import *
import ut39 as U9
CR = 'DELTARUNE / UNDERTALE © Toby Fox. All rights reserved.　※個人の非公式チャンネルです'; NT = '※このチャンネルの 自作の場面です（ゲームの画面ではありません）'
PX, PY, PW, PH = 330, 36, 1260, 730
D = 'img/dt/'
IMG = dict(story=D + 'f_9.9.png', logo=D + 'f_34.0.png', black=D + 'w_ch5-thumb.png', key=D + 'w_key-art.png', ch5=D + 'ka5.png', sans=D + 'f_18.9.png', field=D + 'f_17.0.png', spam=D + 'f_20.2.png', music=D + 'f_25.5.png', fall=D + 'f_26.4.png', c1=D + 'f_28.8.png', c2=D + 'f_29.9.png', c3=D + 'f_31.0.png', c4=D + 'f_32.1.png', densetsu=D + 'n1.jpg', susie=D + 'n3.jpg', ral=D + 'n4.jpg', kris=D + 'n5.jpg', art=D + 'n6.jpg', pro=D + 'n7.jpg', btl=D + 's0.jpg', shop=D + 's2.jpg', eiga=D + 's6.jpg', tree=D + 's1.jpg',
           utori='img/ut2/nin_00001253_10.jpg', upap='img/ut/pair.jpg', uruin='img/ut/391540_3.jpg', ubar='img/ut/bar.jpg', umuka='img/ut/391540_0.jpg', ubtl='img/ut/391540_4.jpg')
def base(t): return np.ascontiguousarray(bg39(W, H, t))
def sm(g, s, y=1054): put(g, txt(s, 'round', 24, (206, 200, 226), (0, 0, 0), 5), W / 2, y)
def big(g, s, x, y, px, q=1., col=WHITE, st=(10, 6, 20), sw=8, rot=0, lim=1200, bold=5): q > 0 and (lambda a: put(g, a, x, y, q * min(1, lim / a.shape[1]), rot))(dtx(s, px, col, bold, YL, st, sw))
def fin(fn, note=None):  # 左右に2人、下に窓
    def f(t, ev, arg):
        g = fn(t, ev, arg); it = cur(); so = arg == 'm'
        if not so: stand(g, 'M', it['em'], 166, 1062, 4, 0, 150); stand(g, 'Z', it['ez'], 1762, 1062, 4, 1, 150)
        if it['text']: talkwin(g, PX, 814, PW, 212, 62)
        sm(g, note or CR); return g
    return f
def pane(g, im, col=WHITE): put(g, frame_(im, col), PX + PW / 2, PY + PH / 2)
def scene(c=(20, 12, 34)): s = np.zeros((PH, PW, 3), np.uint8); s[:] = c[::-1]; return s
def pan(n, t, a, b, w=PW, h=PH, d=8): k = eio(cl(t / d)); return view(off(IMG[n]), w, h, *[lerp(u, v, k) for u, v in zip(a, b)])
def ctpg(t, ev, arg):  # 公式の画面：名前|始め|終わり|見出し|枠の中の大きい字
    p = arg.split('|'); a, b = [tuple(map(float, x.split(','))) for x in p[1:3]]; g = base(t); im = pan(p[0], t, a, b); e = E(ev, 'a'); tx = p[4] if len(p) > 4 else ''
    if tx and e >= 0: im = cv2.convertScaleAbs(im, alpha=1 - .5 * P(e, 0, .25))
    pane(g, im); lab = p[3] if len(p) > 3 else ''
    if lab: lab = lab.lstrip('<'); q = back(P(t, .2, .3)); i_ = dtx(lab, 48, (20, 14, 8), 4); w = i_.shape[1] + 30; q > 0 and (put(g, U9._w37(w, 70, YL, 60, YL), PX + 40 + w / 2, PY + 4, q), put(g, i_, PX + 40 + w / 2, PY + 4, q))
    if tx and e >= 0: big(g, tx, PX + PW / 2, PY + PH * .56, 150, back(P(e, 0, .28)), WHITE, (150, 30, 90), 18, -2, 1160, 6)
    return g
# ---------- 夕日の丘（ずんだもんが夢で見た「最後の場面」）：320x180 ドット ----------
def hill():
    def mk():
        h, w = 180, 320; yy, xx = np.mgrid[:h, :w].astype(np.float32); v = np.clip(yy / 128, 0, 1)[:, :, None]; c0, c1, c2 = (np.float32(c[::-1]) for c in ((74, 44, 118), (232, 96, 112), (255, 206, 110))); a = np.where(v < .55, c0 + (c1 - c0) * v / .55, c1 + (c2 - c1) * (v - .55) / .45); a = np.floor(a / 9) * 9
        d = np.hypot(xx - 160, yy - 104); a[d < 40] = (130, 226, 255); a[(d >= 40) & (d < 47)] = a[(d >= 40) & (d < 47)] * .6 + np.array((130, 226, 255)) * .4
        for cx, cy, s in ((54, 38, 30), (88, 46, 22), (250, 30, 34), (286, 42, 20), (196, 60, 16)): m = ((yy - cy) / (s * .22)) ** 2 + ((xx - cx) / s) ** 2 < 1; a[m] = a[m] * .45 + np.array((190, 170, 255)) * .55
        for k, (amp, base_, col) in enumerate(((7, 112, (110, 60, 110)), (5, 122, (84, 52, 70)))): e = base_ + amp * np.sin(xx / (23 + 9 * k) + k * 2) + 3 * np.sin(xx / 9); a[yy > e] = col
        e = 150 - 22 * np.exp(-((xx - 160) / 96) ** 2); a[yy > e] = (44, 96, 54); a[(yy > e) & (yy < e + 2)] = (80, 176, 110); r = np.random.default_rng(3)
        for _ in range(170): x = r.integers(0, w); y = int(150 - 22 * math.exp(-((x - 160) / 96) ** 2)); dy = r.integers(0, 30); a[y - 2 + dy:y + 1 + dy, x] = (74, 150, 90) if dy else (80, 176, 110)
        return up(np.clip(a, 0, 255).astype(np.uint8), 6)
    return memo('hill39', mk)
def half(big_=1, z=6):  # 半分のもち
    def f(c): c.rectangle(0 if big_ else 15, 0, 15, 26); c.clip(); c.save(); c.translate(15, 13); c.scale(1, .78); c.arc(0, 0, 12, 0, 7); c.restore(); fill(c, (250, 246, 230), 1, (60, 40, 50), 2); c.save(); c.translate(15, 9); c.scale(1, .55); c.arc(0, 0, 10.5, 0, 7); c.restore(); fill(c, (140, 206, 80))
    return memo(('half39', big_, z), lambda: up(shape(('hl', big_), 30, 26, f), z))
def sky(s, x, y, im, q):  q > 0 and put(s, im, x, y, q)
def cthill(t, ev, arg):  # 1=はじまり（夢） 2=もう一度
    ts = TS(); it = cur(); two = arg == '2'; h_ = E(ev, 'h'); e = E(ev, 'e'); c_ = E(ev, 'c'); z_ = E(ev, 'z'); g = hill().copy(); fy = 800
    if two:  # 空に、これまでの思い出
        for i, (n, x, lb) in enumerate((('room0', 300, '0部屋'), ('dl', 960, 'のこり 20年'), ('ana', 1620, '落とし穴'))):
            q = back(P(t, .5 + .55 * i, .4)); im = memo(('omo', n), lambda n=n: frame_(cv2.resize(OMO[n](), (430, 250), interpolation=cv2.INTER_AREA), (255, 236, 190), 6)); q > 0 and (put(g, im, x, 210 + 8 * math.sin(ts * 1.4 + i), q, (-3, 0, 3)[i], .94), big(g, lb, x, 372, 50, q, WHITE, (60, 20, 60), 8))
    mx, zx = 680, 1250; stand(g, 'M', it['em'], mx, fy, 6, 0, 76); stand(g, 'Z', it['ez'], zx, fy, 6, 1, 76); px, py = 965, 690 + 4 * math.sin(ts * 2)
    if h_ < 0: put(g, mochi(6), px, py)
    else: u = eo(P(h_, .1, .5)); k = (1.15, .62) ; put(g, half(0), px + 75 * u, py, k[0] if u > .1 else 1); put(g, half(1), px - 75 * u, py, k[1] if u > .1 else 1)
    if z_ >= 0: q = back(P(z_, 0, .25)); big(g, '大', px + 130, py - 130, 96, q, RD, WHITE, 8); big(g, '小', px - 120, py - 110, 64, q, CY, WHITE, 8)
    bar = 92; g[:bar] = 0; g[H - bar:] = 0
    if it['text']: talkwin(g, 360, 836, 1200, 200, 62)
    if e >= 0:
        g = cv2.convertScaleAbs(g, alpha=1 - .45 * P(e, 0, .4)); big(g, 'おわり', W / 2, 300, 210, back(P(e, .1, .35)), WHITE, (60, 20, 60), 14)
        for i, s in enumerate(('監督　ずんだもん', '音楽　ずんだもん', 'もち　ずんだもん')): y = 1180 - (e - .3) * 330 + i * 100; 430 < y < 1100 and big(g, s, W / 2, y, 66, 1, WHITE, (60, 20, 60), 8)
    w = P(t, 0, .5) if not two else 1
    if w < 1: g = cv2.convertScaleAbs(g, alpha=w)
    sm(g, '※ずんだもんの夢です（ゲームの場面ではありません）', 1046); return g
# ---------- へや（夜＝熱／朝＝目がさめた） ----------
def heya(night):
    def mk():
        h, w = 122, 210; a = np.zeros((h, w, 3), np.float32); a[:] = (96, 60, 62) if night else (196, 222, 240); a[84:] = (70, 50, 70) if night else (150, 180, 210); a[82:84] = (50, 34, 44) if night else (110, 130, 160)
        for x in range(0, w, 18): a[:82, x] = a[:82, x] * .9
        a[14:58, 20:66] = (50, 38, 40) if night else (120, 90, 70); a[18:54, 24:62] = (84, 40, 30) if night else (250, 226, 170)
        if night: yy, xx = np.mgrid[:h, :w]; a[(yy - 28) ** 2 + (xx - 50) ** 2 < 36] = (150, 236, 250); [a.__setitem__((y, x), (230, 230, 230)) for y, x in ((24, 30), (40, 34), (46, 56), (34, 42))]
        a[18:54, 42:44] = (50, 38, 40) if night else (120, 90, 70); a[66:112, 96:196] = (60, 44, 110) if night else (90, 110, 190); a[60:112, 190:196] = (50, 60, 110); a[60:112, 92:98] = (50, 60, 110); a[70:84, 160:188] = (226, 226, 236) if night else (250, 250, 250)
        return up(a.astype(np.uint8), 6)[:PH]
    return memo(('heya39', night), mk)
def ctheya(t, ev, arg):
    ts = TS(); n = arg == 'n'; d = E(ev, 'd'); w_ = E(ev, 'w'); g = base(t); s = heya(n).copy(); it = cur(); J = lambda x: x * 6
    if n:  # 熱でねこむ（ずんだもんが代役）
        im = memo('neru', lambda: cv2.rotate(low('Z', 'sad', 'c', 1, 84)[:46], cv2.ROTATE_90_CLOCKWISE)); z = up(im, 6); put(s, z, 1000, 470 + 3 * math.sin(ts * 2.2), 1, 0); bl = memo('futon', lambda: up(shape('ftn', 72, 34, lambda c: (rrect(c, 1, 2, 70, 31, 7), fill(c, (110, 90, 190), 1, (30, 20, 50), 2), c.rectangle(58, 4, 8, 27), fill(c, (220, 214, 250)))), 6)); put(s, bl, 790, 500 + 3 * math.sin(ts * 2.2)); cv2.rectangle(s, (1012, 384), (1066, 440), (255, 236, 200), -1); cv2.rectangle(s, (1012, 384), (1066, 440), (160, 110, 60), 6)
        for i in range(3): y = 350 - ((ts * 50 + i * 50) % 150); big(s, '熱', 1000 + 60 * i, y, 40 + 8 * i, 1 - ((ts * 50 + i * 50) % 150) / 220, (255, 130, 110), sw=4)
        if d >= 0:  # 夢のふきだし
            q = eo(P(d, 0, .7)); r = 250 * q; [cv2.circle(s, (int(900 - 70 * i), int(350 - 22 * i)), int(22 + 12 * i), (255, 250, 240), -1, cv2.LINE_AA) for i in range(3) if d > .1 * i]; cv2.ellipse(s, (430, 240), (int(r * 1.55), int(r * .86)), 0, 0, 360, (255, 250, 240), -1, cv2.LINE_AA)
            if d > .6: k = .5 + .5 * math.sin(ts * 3); cv2.ellipse(s, (430, 240), (330, 176), 0, 0, 360, (60, 34, 40), -1, cv2.LINE_AA); L_ = memo('glow39', lambda: shape('glw', 560, 300, lambda c: [(c.save(), c.translate(280, 150), c.scale(1, .55), c.arc(0, 0, 250 - 20 * i, 0, 7), c.restore(), fill(c, (255, 240, 200), .05)) for i in range(12)])); put(s, L_, 430, 240, 1, 0, .5 + .4 * k); big(s, 'エンディング', 430, 205, 92, back(P(d, .8, .3)), (70, 30, 60), WHITE, 8); big(s, '？ ？ ？', 430, 310, 72, back(P(d, 1.1, .3)), (200, 60, 110), WHITE, 8)
    else:
        put(s, up(shape('ftn2', 92, 34, lambda c: (rrect(c, 1, 2, 90, 31, 7), fill(c, (110, 200, 120), 1, (30, 60, 30), 2))), 6), 850, 530); jy = 26 * abs(math.sin(ts * 7)) if talking('Z') else 0; put(s, up(low('Z', 'banzai' if talking('Z') else it['ez'], mouthof('Z', 'banzai'), 0, 64), 6), 930, 560 - jy, 1, 0, 1, ay=1.); put(s, up(low('M', it['em'], mouthof('M', it['em']), 0, 76), 6), 420, 700, 1, 0, 1, ay=1.)
        t < .6 and cv2.addWeighted(s, P(t, 0, .6), np.full_like(s, 255), 1 - P(t, 0, .6), 0, s)
    pane(g, s); n and big(g, '※ずんだもんが 代役です', PX + PW - 190, PY + 690, 32, 1, (220, 214, 240), sw=5, bold=2); return g
# ---------- へやが できない（0部屋） ----------
def room0(u=9., lab='ずんだもんの ゲーム', n='0', bad=True):
    s = scene((24, 16, 44)); [cv2.line(s, (x, 120), (x, 560), (70, 46, 60), 3) for x in range(90, 1180, 90)]; [cv2.line(s, (90, y), (1170, y), (70, 46, 60), 3) for y in range(120, 561, 88)]
    for k in range(3):  # 部屋を作ろうとして、くずれる
        v = u - k * 1.15
        if 0 <= v:
            x0 = 150 + 340 * k; q = P(v, 0, .45); c = P(v, .6, .4) if bad else 0
            for i in range(4):
                for j in range(3):
                    if (i + j * 4) / 12 < q: dx, dy = (i - 1.5) * 20 * c, 60 * c * c + 12 * j * c; a_ = 1 - .75 * c; col = (int(150 * a_ + 24), int(104 * a_ + 16), int(190 * a_ + 44)); cv2.rectangle(s, (int(x0 + i * 66 + dx), int(210 + j * 88 + dy)), (int(x0 + i * 66 + 58 + dx), int(210 + j * 88 + 80 + dy)), col, -1)
            if bad and v > .8: [cv2.line(s, p0, p1, (84, 72, 255), 22, cv2.LINE_AA) for p0, p1 in (((x0 + 40, 240), (x0 + 220, 430)), ((x0 + 220, 240), (x0 + 40, 430)))]
    big(s, lab, PW / 2, 64, 62, 1, YL); big(s, f'できた 部屋：{n}', PW / 2, 640, 100, 1, WHITE); return s
def ctroom(t, ev, arg):
    p = arg.split('|'); g = base(t); s = room0(E(ev, 'a') if E(ev, 'a') >= 0 else -1, p[0]); b = E(ev, 'b'); pane(g, s); b >= 0 and slam(g, dtx('0部屋', 230, WHITE, 8, YL, (190, 24, 54), 22), PX + PW / 2, PY + 350, P(b, 0, .22), -5); return g
# ---------- 曲の名前 ----------
def ctkyoku(t, ev, arg):  # 画像|今の名前|もとの名前|説明
    n, now, old, ds = arg.split('|'); a = E(ev, 'a'); g = base(t); im = cv2.convertScaleAbs(pan(n, t, *(((.42, .74, 1.0), (.42, .72, 1.1)) if n == 'upap' else ((.55, .32, 1.1), (.55, .30, 1.2)))), alpha=.5); pane(g, im); big(g, '『アンダーテール』の 曲', PX + PW / 2, 110, 60, 1, YL)
    big(g, f'♪「{now}」' if F('dot', 40).getlength('♪') > 5 else f'「{now}」', PX + PW / 2, 270, 130, back(P(t, .1, .3)), WHITE, (20, 10, 40), 14)
    if a >= 0: big(g, 'もとは…', PX + PW / 2, 420, 64, 1, CY); big(g, old, PX + PW / 2, 560, 128, back(P(a, .1, .3)), WHITE, (150, 30, 90), 16, -2)
    big(g, ds, PX + PW / 2, 708, 44, 1, (230, 226, 240)); return g
# ---------- 同じメロディー：戦い／お別れ ----------
def ctjik(t, ev, arg):
    ts = TS(); k = E(ev, 'k'); j = E(ev, 'j'); g = base(t); u = eo(P(k, 0, .8)) if k >= 0 else 0; h = cv2.resize(hill(), (1298, 730), interpolation=cv2.INTER_NEAREST)[:, 19:1279]; dark = cv2.convertScaleAbs(cv2.cvtColor(cv2.cvtColor(h, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), alpha=.42); dark = cv2.add(dark, np.full_like(dark, (52, 0, 34))); s = cv2.addWeighted(h, u, dark, 1 - u, 0)
    it = cur(); bt = j >= 0 and k < 0; sh = 10 * math.sin(ts * 11) if bt else 0; put(s, up(low('M', 'angry' if bt and 0 else ('serious' if k < 0 else 'sad'), 'c', 0, 64)[:, :], 6), 380 + (60 * abs(math.sin(ts * 5.5)) if bt else 0) - 40 * u, 620, 1, 0, ay=1.); put(s, up(low('Z', 'angry' if k < 0 else 'cry', 'c', 0, 64)[:, ::-1], 6), 880 - (60 * abs(math.sin(ts * 5.5)) if bt else 0) + 40 * u, 620, 1, 0, ay=1.)
    if bt:
        for i in range(7): v = (ts * .8 + i / 7) % 1; x = lerp(480, 800, v if i % 2 else 1 - v); put(s, mochi(3) if i % 2 == 0 else heart(4, (255, 140, 200)), x, 400 - 130 * math.sin(v * math.pi) + 30 * (i % 3), 1, ts * 160 + i * 50)
        abs(math.sin(ts * 5.5)) > .9 and big(s, '！', 630, 330, 120, 1, YL, (150, 30, 30), 12)
    if k >= 0:
        r = memo('hana39', lambda: np.random.default_rng(8).uniform(0, 1, (26, 3)))
        for a, b_, c in r: y = (b_ * 760 + ts * 46 * (.6 + c)) % 760 - 10; x = (a * 1300 + 40 * math.sin(ts * .9 + a * 9)) % 1260; cv2.rectangle(s, (int(x), int(y)), (int(x + 12), int(y + 8)), (214, 190, 255), -1)
    pane(g, s); big(g, '同じ メロディー', PX + PW / 2, 96, 60, 1, YL)
    if j >= 0 or k >= 0: big(g, '【戦い】の曲' if k < 0 else '【お別れ】の曲', PX + PW / 2, 196, 118, back(P(k if k >= 0 else j, 0, .3)), WHITE, (150, 20, 40) if k < 0 else (70, 50, 130), 14)
    return g
# ---------- まぜる ----------
def ctmaze(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); ts = TS(); g = base(t); s = scene((14, 10, 28)); u = eio(P(c, 0, .9)) if c >= 0 else 0
    if u < 1:
        q = back(P(a, 0, .3)) if a >= 0 else 0; x = lerp(330, 630, u); al = 1 - P(u, .55, .45)
        if q > 0: put(s, frame_(view(off(IMG['uruin']), 470, 400, .5, .35, 1.1), WHITE, 8), x, 330, q * (1 - .35 * u), 0, al); u < .2 and big(s, 'アンダーテール', x, 620, 72, q)
        q = back(P(b, 0, .3)) if b >= 0 else 0; x = lerp(930, 630, u)
        if q > 0: d = scene((40, 26, 70))[:400, :470].copy(); big(d, '？？？', 235, 200, 130, 1 + .04 * math.sin(ts * 4), (255, 240, 200), (200, 60, 110), 10); put(s, frame_(d, YL, 8), x, 330, q * (1 - .35 * u), 0, al); u < .2 and big(s, 'あの夢', x, 620, 84, q, YL)
        0 < (b >= 0) and u < .2 and big(s, '＋', 630, 330, 130, back(P(b, 0, .3)), WHITE)
    if c >= 0 and u > .5: w = P(c, .7, .9); im = view(off(IMG['logo']), PW, PH, .5, .5, 1.0); s = cv2.addWeighted(im, w, s, 1 - w, 0); fl = max(0, 1 - abs(c - .8) / .5) * .5; s = cv2.addWeighted(s, 1, np.full_like(s, (200, 230, 255)), fl, 0)
    pane(g, s); return g
# ---------- ダウンロード のこり20年 ----------
def dl(u=9., f=-1, ts=0.):
    s = scene((26, 40, 66)); cv2.rectangle(s, (130, 90), (1130, 610), (232, 226, 226), -1); cv2.rectangle(s, (130, 90), (1130, 170), (190, 96, 50), -1); big(s, 'ダウンロード', 360, 130, 52, 1, WHITE, (20, 40, 90), 4); cv2.rectangle(s, (1060, 106), (1108, 154), (90, 80, 236), -1); big(s, '×', 1084, 130, 44, 1, WHITE, sw=0); big(s, '続き.zip', 630, 236, 60, 1, (50, 40, 60), WHITE, 0, bold=3); cv2.rectangle(s, (210, 290), (1050, 360), (250, 250, 250), -1); cv2.rectangle(s, (210, 290), (1050, 360), (120, 110, 110), 6)
    cv2.rectangle(s, (218, 298), (226 + int(6 * math.sin(ts * 3) + 6), 352), (110, 190, 60), -1); big(s, '0%', 1000, 406, 56, 1, (50, 40, 60), WHITE, 0, bold=4); big(s, 'のこり', 320, 510, 72, 1, (50, 40, 60), WHITE, 0, bold=4); q = back(P(u, .2, .3)); big(s, '20年…' if u > .2 else '', 740, 505, 170, q, (220, 40, 70), WHITE, 10, 0, 560, 7)
    return s
def ctdl(t, ev, arg):
    f = E(ev, 'f'); p = E(ev, 'p'); g = base(t); ts = TS(); s = dl(p if p >= 0 else -1, f, ts)
    if f >= 0: a = mochi(8); st = memo('kaseki', lambda: (lambda b: (b.__setitem__((slice(None), slice(None), slice(0, 3)), np.clip(b[:, :, :3].mean(2, keepdims=True) * np.array((.72, .76, .80)), 0, 255).astype(np.uint8)), b)[1])(a.copy())); k = P(f, .5, .7); put(s, a, 1130, 600, 1); k > 0 and put(s, st, 1130, 600, 1, 0, k); k >= 1 and big(s, '化石', 1130, 480, 76, back(P(f, 1.2, .25)), WHITE, (90, 80, 90), 10)
    pane(g, s); return g
def ctzero(t, ev, arg):  # 進みぐあい 0%
    a = E(ev, 'a'); g = base(t); pane(g, cv2.convertScaleAbs(pan('field', t, (.5, .5, 1.05), (.5, .45, 1.15)), alpha=.42)); big(g, '続きの 進みぐあい（2019年）', PX + PW / 2, 130, 66, 1, YL); a >= 0 and slam(g, dtx('実質 0%', 250, WHITE, 8, YL, (190, 24, 54), 22), PX + PW / 2, PY + 380, P(a, 0, .22), -4); return g
# ---------- 声で動かす ----------
def koe(x, fy=0., wd='', dark=0):
    s = scene((58, 40, 96)); [cv2.rectangle(s, (i * 180 - 40, 90 + (i % 3) * 50), (i * 180 + 40, 102 + (i % 3) * 50), (150, 110, 120), -1) for i in range(8)]
    for a, b in ((0, 800), (1010, 1260)): cv2.rectangle(s, (a, 560), (b, PH), (60, 110, 60), -1); cv2.rectangle(s, (a, 560), (b, 578), (100, 200, 110), -1)
    cv2.rectangle(s, (800, 560), (1010, PH), (30, 16, 24), -1); put(s, up(mochi(5), 1), 1140, 520); z = up(low('Z', 'panic' if fy > 0 else 'happy', 'h' if fy > 0 else 'c', 0, 50), 6); put(s, z, x, 566 + fy, 1, 0, ay=1.); cv2.rectangle(s, (800, 690), (1010, PH), (30, 16, 24), -1) if fy > 0 else None
    wd and big(s, wd, min(max(x + 30, 300), 960), 190, 110, 1, WHITE, (30, 90, 160), 14); return s
def ctkoe(t, ev, arg):
    a, b, c, d = (E(ev, k) for k in 'abcd'); g = base(t); st = [(a, 'みぎ！'), (b, 'みぎ！'), (c, 'みぎ！'), (d, 'と…とまれ！')]; x = 180
    for e, _ in st[:3]: x += 236 * eio(P(e, .1, .5)) if e >= 0 else 0
    fy = 0
    if d >= .5: fy = 1100 * (d - .5) ** 2
    w = next((s for e, s in reversed(st) if 0 <= e < 1.3), ''); pane(g, koe(x, min(fy, 560), w)); return g
OMO = dict(room0=lambda: room0(), dl=lambda: dl(), ana=lambda: koe(888, 200, 'とまれ！'))
# ---------- 年表 ----------
def ctnen(t, ev, arg):
    g = base(t); s = scene((16, 12, 32)); big(s, 'デルタルーンの 道のり', PW / 2, 66, 66, 1, YL); cv2.line(s, (60, 420), (1200, 420), (150, 120, 190), 8)
    for i, (k, n, yr, lb, c) in enumerate((('a', 'c1', '2018年', '1章', (.5, .55, 1.25)), ('b', 'c2', '2021年', '2章', (.5, .55, 1.25)), ('c', 'c4', '2025年', '3章と4章', (.45, .6, 1.25)), ('d', 'ch5', '2026年', '5章', (.6, .5, 1.1)), ('e', None, '2027年', '6章 予定', None))):
        e = E(ev, k)
        if e < 0: continue
        q = back(P(e, 0, .3)); x = 140 + 245 * i; im = frame_(view(off(IMG[n]), 214, 200, *c), WHITE, 6) if n else memo('q6', lambda: frame_((lambda d: (big(d, '？', 107, 100, 150, 1, YL, (150, 30, 90), 12), d)[1])(scene((60, 30, 90))[:200, :214].copy()), YL, 6)); put(s, im, x, 268, q); cv2.circle(s, (x, 420), 16, (YL if not n else WHITE)[::-1], -1, cv2.LINE_AA); big(s, yr, x, 486, 56, q, YL if not n else WHITE, lim=236); big(s, lb, x, 566, 56 if len(lb) < 4 else 46, q, CY, lim=236)
    pane(g, s); return g
# ---------- 公式の質問コーナー ----------
def ctqa(t, ev, arg):
    a, b, c, d = (E(ev, k) for k in 'abcd'); g = base(t); s = scene((14, 10, 28)); big(s, '公式サイトの 質問コーナー', PW / 2, 60, 58, 1, YL); two = arg == '2'
    rows = (('Q', 'エンディングは 何通り？', 190, a if not two else 9), ('A', '1つです。', 330, b if not two else 9), ('Q', '何をしても むだ…？', 470, c), ('A', '', 610, d))
    for k, tx, y, e in rows:
        if e < 0 or not tx: continue
        q = back(P(e, 0, .3)); cv2.rectangle(s, (70, y - 56), (182, y + 56), ((90, 70, 200) if k == 'A' else (190, 120, 50)), -1); big(s, k, 126, y, 92, 1, WHITE, sw=0); im = dtx(tx, 104 if k == 'A' else 80, YL if k == 'A' else WHITE, 5, YL, (10, 6, 20), 8); put(s, im, 210 + im.shape[1] / 2, y, q)
    if d >= 0: s[120:] = cv2.convertScaleAbs(s[120:], alpha=1 - P(d, 0, .4)); big(s, 'ゴールに たどりつくことよりも', PW / 2, 300, 78, P(d, .3, .4) and 1, WHITE, lim=1180); d > 1.5 and big(s, '大切なことは あります', PW / 2, 440, 104, back(P(d, 1.5, .35)), YL, (90, 30, 90), 14, 0, 1180)
    pane(g, s); return g
def ctmichi(t, ev, arg):  # 道は分かれても、最後は1つ
    a, b = E(ev, 'a'), E(ev, 'b'); ts = TS(); g = base(t); s = scene((22, 16, 44)); k = eio(P(t, .2, 1.6)); P0, P1 = (130, 380), (1090, 380)
    for j, (h, col) in enumerate(((-230, CY), (-60, GN), (110, OR), (250, PU))):
        pts = [(lerp(P0[0], P1[0], u), 380 + h * math.sin(u * math.pi) + 26 * math.sin(u * 9 + j * 2) * math.sin(u * math.pi)) for u in np.linspace(0, k, max(2, int(60 * k)))]; cv2.polylines(s, [np.int32(pts)], False, col[::-1], 12, cv2.LINE_AA)
        if t > 1.8: u = (ts * .16 + j * .23) % 1; put(s, heart(4, col), lerp(P0[0], P1[0], u), 380 + h * math.sin(u * math.pi) + 26 * math.sin(u * 9 + j * 2) * math.sin(u * math.pi))
    big(s, '始まり', 130, 470, 54, 1); q = back(P(t, 1.5, .3)); q > 0 and (put(s, frame_(cv2.resize(hill(), (230, 130), interpolation=cv2.INTER_AREA), YL, 8), 1110, 380, q), big(s, '最後は 1つ', 1090, 500, 60, q, YL)); a >= 0 and big(s, '途中は いろいろ', 600, 380, 84, back(P(a, 0, .3)), WHITE, (90, 30, 90), 14); big(s, 'このチャンネルの 考察です', PW / 2, 690, 38, 1, (200, 190, 220)); pane(g, s); return g
def cthimitsu(t, ev, arg):  # 7章の台本：ここから先は…
    a, b = E(ev, 'a'), E(ev, 'b'); ts = TS(); g = base(t); s = scene((30, 22, 54)); q = back(P(t, .05, .3)); put(s, shape('daihon', 620, 560, lambda c: (poly(c, [(10, 10), (610, 10), (610, 550), (10, 550)]), fill(c, (252, 248, 236), 1, (40, 26, 36), 10), [(c.move_to(60, y), c.line_to(560, y), rgb(c, (200, 190, 200)), c.set_line_width(8), c.stroke()) for y in range(190, 520, 56)])), 420, 360, q); big(s, '7章 台本', 420, 158, 84, q, (50, 30, 60), WHITE, 0, bold=5)
    if a >= 0: v = eo(P(a, 0, .4)); cv2.rectangle(s, (130, int(330 + 300 * (1 - v))), (710, 620), (40, 24, 190), -1) if v > .05 else None; v >= 1 and big(s, 'ここから先は', 420, 410, 70, 1, WHITE, sw=4); v >= 1 and big(s, 'ひみつ！', 420, 520, 130, back(P(a, .4, .3)), YL, (90, 10, 40), 12)
    for i in range(3): x = 850 + 150 * i; cv2.circle(s, (x, 430), 44, (200, 180, 230), -1, cv2.LINE_AA); cv2.ellipse(s, (x, 570), (62, 90), 0, 180, 360, (200, 180, 230), -1, cv2.LINE_AA); a >= .6 and big(s, '？' if i % 2 else '！？', x, 330 - 10 * abs(math.sin(ts * 5 + i)), 80, back(P(a, .6 + .1 * i, .25)), YL)
    big(s, '開発チームの みんな', 1000, 620, 50, 1, WHITE); pane(g, s); return g
# ---------- 扉・題 ----------
def ctchap(t, ev, arg):
    n, s = arg.split('|'); g = np.zeros((H, W, 3), np.uint8); q = eo(P(t, .1, .5)); a = dtx(f'第{n}章', 84, (210, 200, 230), 4); put(g, a, W / 2, 400, 1, 0, q); a = dtx(s, 170, WHITE, 7); put(g, a, W / 2, 570, min(1, 1700 / a.shape[1]), 0, eo(P(t, .45, .5))); t > .7 and put(g, heart(8), W / 2, 740 + 6 * math.sin(TS() * 3), back(P(t, .7, .25))); k = P(t, 1.42, .26); return cv2.convertScaleAbs(g, alpha=1 - k) if k else g
def title39(t, ev, arg):
    g = cv2.convertScaleAbs(view(off(IMG['key']), W, H, .5, .62 - .06 * eio(cl(t / 5)), 1.0), alpha=.62); big(g, '夢で見た', W / 2, 190, 110, back(P(t, .2, .3)), WHITE, (10, 20, 70), 14, 0, 1700); big(g, '「最後の場面」から', W / 2, 370, 170, back(P(t, .6, .3)), YL, (10, 20, 70), 18, 0, 1760, 7); big(g, '生まれた ゲーム', W / 2, 570, 150, back(P(t, 1.1, .3)), WHITE, (10, 20, 70), 16, 0, 1700, 6)
    lg = cv2.imread(D + 'w_logo.png', -1); q = eo(P(t, 1.8, .5)); q > 0 and put(g, memo('lg39', lambda: cv2.resize(lg, None, fx=.72, fy=.72, interpolation=cv2.INTER_AREA)), W / 2, 760, 1, 0, q); sm(g, CR); return g
def ctend39(t, ev, arg):
    g = base(t); pane(g, pan('key', t, (.5, .6, 1.0), (.5, .7, 1.1))); big(g, '好きな章は どれ？', PX + PW / 2, 260, 130, back(P(t, .2, .3)), YL, (10, 20, 70), 16); big(g, 'コメントで 教えてね', PX + PW / 2, 430, 92, back(P(t, .6, .3)), WHITE, (10, 20, 70), 12); big(g, '高評価と チャンネル登録も うれしいのだ', PX + PW / 2, 600, 58, back(P(t, 1.1, .3)), GN, (10, 20, 70), 10); return g
B = dict(cttitle=title39, cthill=cthill, ctchap=ctchap, ctpg=fin(ctpg), ctheya=fin(lambda t, ev, arg: ctheya(t, ev, arg), None), ctroom=fin(ctroom, NT), ctkyoku=fin(ctkyoku), ctjik=fin(ctjik, '※このチャンネルの 自作の曲と場面です'), ctmaze=fin(ctmaze), ctdl=fin(ctdl, '発言は要旨／任天堂 トピックス 2019年2月　※画面は自作のイメージです'), ctzero=fin(ctzero, '発言は要旨／任天堂 トピックス 2019年2月　© Toby Fox'), ctkoe=fin(ctkoe, NT), ctnen=fin(ctnen), ctqa=fin(ctqa, '要旨／deltarune.jp の FAQ より　© Toby Fox'), ctmichi=fin(ctmichi, NT), cthimitsu=fin(cthimitsu, '要旨／公式メールマガジン 2026年秋号より　※絵は自作のイメージです'), ctend=fin(ctend39))
