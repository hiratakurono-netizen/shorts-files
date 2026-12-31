# 初代ダンガンロンパ「ツッコミどころ多すぎ裁判」の画面。法廷は自作（court.py）、画像は公式のもの
import boards_zero as z, boards_ct as ct
from court import *
import boards_os as o
from boards_os import E, on
import court as C
ZSPR = o.ZSPR
C.SZ[:] = [1920, 1080]
CAPT = '『ダンガンロンパ 希望の学園と絶望の高校生』公式の画像・映像より　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
def raw(n): return memo(('r27', n), lambda: cv2.imread(f'img/dr1/{n}.jpg'))
def cap(g, s=None): put(g, txt(s or CAPT, 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0)
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring, words, say, mosaic
R3, PK = (255, 96, 100), (255, 70, 160)
TS = lambda: C.FR / FPS
def big(g, s, x, y, q, px=120, col=WHITE, rot=-2, font='gothic', st=INK): put(g, txt(s, font, px, col, st, max(14, px // 6), (0, 0, 0)), x, y, q, rot)
def bul(s):  # 証拠の弾（字を変えられる）
    def mk():
        a = bullet().copy(); q = a[:, :, :3].copy(); cv2.rectangle(q, (268, 80), (876, 220), (12, 40, 18), -1); put(q, txt(s, 'gothic', 92 if len(s) < 6 else 78, WHITE), 572, 146); a[:, :, :3] = q; return a
    return memo(('b27', s), mk)
inn = lambda v, d=.22: (1.25 - .25 * eo(P(v, 0, d))) if CALM else 2.2 - 1.2 * back(P(v, 0, d), 1.4)
HUD = {'v': '被告：初代『ダンガンロンパ』'}
def ctop(t, ev, arg):  # つかみ：言葉が飛ぶ → 弾 → それは違うわ！
    ts = TS(); w, h = SZ; w1, w2, w3, w4, lock, fire, hit, cut = (E(ev, k) for k in ('w1', 'w2', 'w3', 'w4', 'lock', 'fire', 'hit', 'cut'))
    if cut >= 0: g = cutin(cut, ts, 'M', [('それは', 220, .20, .60, .05), ('違うわ！', 340, .60, .765, .48)], (255, 70, 160), (110, 10, 80), (255, 40, 140)); return white(g, .6 * (1 - P(cut, 0, .12)))
    fz = lock if lock >= 0 else 0; tm = t - fz * .85
    if w3 >= 0: q = eo(P(w3, 0, .25)); cam = ct.look('Z', t, lerp(2.4, 1.95, q) - .10 * min(w3, 3), lerp(1.42, .92, q), lerp(1.18, 1.42, q), 0, lerp(-4, 7, q) + 1.2 * math.sin(tm * 1.3), 1, lerp(0, -24, q) + 3 * (tm - (t - w3)) * (lock < 0))
    else: cam = ct.fly(t, 0)
    ez = 'smug' if lock >= 0 else 'point' if w3 >= 0 else 'angry'
    g = mblur(lambda u: C.court(ct.fly(t + (u - ts), 0) if w3 < 0 else cam, u, ez, 'normal', 'Z'), ts, 1 if t < .95 else 0); out = eo(P(w3, 0, .25)) if w3 >= 0 else 0
    if w1 >= 0 and out < 1: ptxt(g, word('血が【ピンク】！', 170, WHITE), 600 + 20 * w1 - 1700 * out, 270, inn(w1), 22, 0, -4, cl(w1 * 8))
    if w2 >= 0 and out < 1: ptxt(g, word('学園長が【クマ】！', 180), 1180 - 22 * w2 + 1900 * out, 800, inn(w2), -18, 0, 3, cl(w2 * 8))
    k = 1 - .45 * P(lock, 0, .2) if lock >= 0 else 1
    if w3 >= 0 and hit < 0: ptxt(g, word('こんなゲーム', 160), 620 + 22 * w3, 250, inn(w3), 20, 0, 4, cl(w3 * 8) * k)
    ux, uy, bx, by = 1010, 800, 640, 430; us = word('変', 420, (255, 214, 50), (120, 10, 20), (255, 90, 20))
    if w4 >= 0:
        if hit < 0: ptxt(g, us, ux, uy, inn(w4) * (1 + .035 * math.sin(ts * 9)), -8, 0, -4, cl(w4 * 8))
        ptxt(g, word('なのだ！', 190), ux + 545 + (900 * eo(P(hit, 0, .4)) if hit >= 0 else 0), uy + 30, inn(w4 - .28) if w4 > .28 else 0, -14, 0, -2, k)
    hud(g, ts, HUD['v']); ct.note(g, '※学級裁判のパロディです（絵・法廷は自作）')
    return shoot(g, ts, lock, fire, hit, ux, uy, bx, by, us, '作者の言葉', 'hen')
def shoot(g, ts, lock, fire, hit, ux, uy, bx, by, us, bl, key):  # ねらう → 撃つ → くだける
    ang = math.degrees(math.atan2(uy - by, ux - bx))
    if lock >= 0:
        q = eo(P(lock, 0, .25)); g = cv2.addWeighted(g, 1 - .28 * q, np.full_like(g, (60, 10, 30)), .28 * q, 0)
        if hit < 0: ptxt(g, us, ux, uy, 1, -8, 0, -4); reticle(g, ux, uy, 1.15, ts, P(lock, 0, .3))
        b = lock - .30
        if 0 <= b and fire < 0: put(g, bul(bl), lerp(-900, bx, eo(P(b, 0, .28))) + 24 * b, by, .92 * (1 + .02 * math.sin(ts * 20)), lerp(-5, ang, eio(P(lock, .92, .18))))
    if fire >= 0 and hit < 0:
        q = P(fire, 0, .20) ** 2
        for j in range(4, -1, -1): u = max(q - j * .06, 0); put(g, bul(bl), lerp(bx, ux, u), lerp(by, uy, u), .92 * lerp(1, .2, u), ang, .25 if j else 1)
        speed(g, ts, WHITE, .6)
    if hit >= 0: C.burst(g, shards(key, us), ux, uy, 1.15, hit * 1.1, -4); speed(g, ts, WHITE, .55 * (1 - P(hit, .1, .3)), ux / 1920, uy / 1080); g = white(g, .6 * (1 - P(hit, 0, .10)))
    return g
def ctm(t, ev, arg):  # めたん：変な所には、わけがある
    ts = TS(); a = E(ev, 'a'); pan = eio(P(t, 0, .45)); cam = around(lerp(1.2, math.pi, pan), 2.15, 1.25, 1.26, .62 * pan, lerp(-9, 3, pan), 1 + .02 * t, 6 * pan); g = mblur(lambda u: C.court(cam, u, 'shock', 'point', 'M'), ts, 0); hud(g, ts, HUD['v'])
    put(g, panel('s0', (0, 0, 1, 1), 800, 450, GOLD, 14), 1370 + (1 - eo(P(t, .2, .3))) * 900, 400, 1, 3); 
    if a >= 0: ptxt(g, word('ぜんぶ【わけ】がある', 112), 1270, 770, inn(a), -10, 0, -3, cl(a * 8))
    cap(g, '画像：公式ストアより　©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです') if 0 else ct.note(g, '画像：公式ストアより　©Spike Chunsoft Co., Ltd.'); return g
def ctz(t, ev, arg):  # ずんだもんのカットイン
    ts = TS(); a, b = arg.split('|')[:2]; n, m = len(a), len(b); g = cutin(t, ts, 'Z', [(a, 330 if n < 3 else 250, .27, .73, .04), (b, 225 if m < 5 else 190, .73, .83, .52)], (120, 220, 60), (16, 84, 40), (60, 200, 60)); return white(g, .5 * (1 - P(t, 0, .1)))
def cto(t, ev, arg):  # めたんのこわいカットイン
    g = cutin(t, TS(), 'M', [('おしおきの', 230, .30, .60, .05), ('時間よ', 330, .66, .79, .6)], (190, 20, 60), (30, 4, 24), (255, 30, 60)); return g
# ---------- 題 ----------
def title(t, ev, arg):
    g = scr('s0', t, .34, (.5, .4, 1.0, 1.1), blur=7); k = eio(P(t, .0, .35)); put(g, panel('mk1', (.33, .10, .67, .82), 620, 740, R3, 16), 1520 + 700 * (1 - k), 500, 1, 3)
    for s, fn, px, c, x, y, d in (('初代ダンガンロンパ', 'gothic', 104, YEL, 620, 190, .15), ('ツッコミどころ', 'gothic', 160, WHITE, 640, 385, .5), ('多すぎ裁判', 'mincho', 230, R3, 640, 640, .95)): slam(g, txt(s, fn, px, c, INK, 26, (0, 0, 0)), x, y, P(t, d, .2), -3)
    put(g, txt('検察：ずんだもん　　弁護：四国めたん', 'round', 52, WHITE, INK, 11), 640, 850, 1, 0, P(t, 1.5, .3)); cap(g); return g
# ---------- 罪状と判決 ----------
CH = {'1': ('血が^ピンクすぎる', 'mk2', (.12, .15, .75, 1.)), '2': ('学園長が^クマ', 'c16', (.52, .0, .94, .63)), '3': ('肩書きが^おかしい', 'c06', (.0, .0, .62, .62)), '4': ('ジャンルが^意味不明', 'tri', (.2, .1, .85, .8)), '5': ('ヒロインが^すぐ いなくなる', 'c02', (.55, .0, .99, .64)), '6': ('会社が^よく許した', 's0', (0, 0, 1, 1))}
def ctc(t, ev, arg):  # 罪状の札がドン
    ts = TS(); n = arg.split('|')[0]; s, im, bx = CH[n]; sg = 1; e = {'1': 'angry', '2': 'point', '3': 'angry', '4': 'jito', '5': 'cry', '6': 'point'}[n]
    p = E(ev, 'p'); cam = ct.look('Z', t, 2.2 - .06 * t, 1.12, 1.24, .66, -5 + 1.4 * t, 1, [14, -10, 8, -14, 4, 12][int(n) - 1] - 3 * t); g = C.court(cam, ts, e, 'normal', 'Z'); hud(g, ts, HUD['v'])
    put(g, txt(f'罪状 その{n}' if n != '6' else '最後の罪状', 'mincho', 110, WHITE, RED, 20, (0, 0, 0)), 1330, 210, back(P(t, .05, .25)), -3)
    if p >= 0:
        put(g, panel(im, bx, 640, 330, YEL, 12), 1330, 790, back(P(p, .12, .3)), 2); ls = s.split('^')
        for i, l in enumerate(ls): slam(g, word(l, 150 if len(l) < 6 else 122, R3 if i == len(ls) - 1 and n in '12' else WHITE if i == 0 else YEL, (24, 6, 34), (255, 60, 60)), 1330, 360 + i * 160, P(p, .02 + .2 * i, .2), -3)
    ct.note(g, '画像：公式ストア・公式サイト・公式映像より　©Spike Chunsoft Co., Ltd.'); return g
def ctv(t, ev, arg):  # 判決
    ts = TS(); v, s = arg.split('|')[:2]; ok = v == '無罪'; a = math.pi * .5 + .25 * t; cam = Cam((math.sin(a) * 4.6, 4.2, math.cos(a) * 4.6), (0, .5, 0), 4 - 2 * t, .9); g = dark(C.court(cam, ts, 'normal', 'normal', ''), .62); q = P(t, .25, .16)
    if t > .25: speed(g, ts, (120, 255, 150) if ok else (255, 70, 90), .5 * (1 - P(t, .5, .4)))
    slam(g, o.stamp(v, (30, 170, 90) if ok else RED, 400) if 0 else txt(v, 'mincho', 430, WHITE, (20, 120, 64) if ok else (170, 10, 40), 46, (0, 0, 0)), 960, 430, q, -6); put(g, txt(s, 'gothic', 84, YEL, INK, 17, (0, 0, 0)), 960, 800, back(P(t, .6, .25)), -2); return g
# ---------- ルール ----------
def rule(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = scr('mk1', t, .75, (.5, .45, 1.1, 1.3)) if a < 0 else scr('mk1', t, .35, (.5, .45, 1.2, 1.3), blur=4)
    if a >= 0: big(g, '出る方法は 1つ', 960, 200, back(P(a, 0, .3)), 110, YEL); big(g, '事件を起こして', 960, 400, back(P(a, .7, .3)), 130); 
    if b >= 0: big(g, '裁判で《バレない》こと', 960, 610, back(P(b, 0, .3)), 150)
    cap(g); return g
def taigaku(t, ev, arg):  # 退学届
    x = E(ev, 'x'); g = vig(scr('mk2', t, .5, (.5, .5, 1.0, 1.06), blur=3), .4); f = shape('tk', 560, 760, lambda c: (c.rectangle(10, 10, 540, 740), fill(c, (252, 248, 238), 1, INK, 10), [(c.rectangle(80, 330 + i * 70, 400, 5), fill(c, (180, 176, 190))) for i in range(5)])); put(g, f, 960, 420, 1.0 * back(P(t, 0, .3)), -5); put(g, txt('退学届', 'mincho', 130, INK), 945, 190, back(P(t, .05, .3)), -5); put(g, txt('ずんだもん', 'round', 56, INK), 985, 690, back(P(t, .1, .3)), -5)
    if x >= 0: slam(g, o.stamp('不可', RED, 260), 960, 430, P(x, 0, .22), -14)
    cap(g); return g
# ---------- 1 血の色 ----------
def splat(col, k=0):
    def f(c):
        c.translate(300, 300); r = np.random.default_rng(5 + k)
        def blob(cx, cy, R, n=11, j=.28):
            p = [(cx + R * (1 + r.uniform(-j, j)) * math.cos(i * 2 * math.pi / n), cy + R * (1 + r.uniform(-j, j)) * math.sin(i * 2 * math.pi / n)) for i in range(n)]; m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); s = m(p[-1], p[0]); c.move_to(*s)
            for i in range(n): a, b = p[i], m(p[i], p[(i + 1) % n]); q = c.get_current_point(); c.curve_to(q[0] + (a[0] - q[0]) * .67, q[1] + (a[1] - q[1]) * .67, b[0] + (a[0] - b[0]) * .67, b[1] + (a[1] - b[1]) * .67, *b)
            c.close_path(); fill(c, col, 1, INK, 10)
        for i in range(9): a = i * .7 + r.uniform(-.2, .2); d = r.uniform(200, 262); blob(d * math.cos(a), d * math.sin(a), r.uniform(12, 30), 8, .15)
        blob(0, 0, 165); c.save(); c.scale(1, .55); c.arc(-60, -140, 44, 0, 7); c.restore(); fill(c, WHITE, .45)
    return shape(('spl', col, k), 600, 600, f)
def lab1(t, ev, arg):
    p = E(ev, 'p'); g = grad((250, 246, 252), (214, 208, 230)).copy(); d = shape('lbd', W, H, lambda c: [(c.rectangle(x, 0, 3, H), fill(c, (180, 170, 206), .5)) for x in range(0, W, 80)] + [(c.rectangle(0, y, W, 3), fill(c, (180, 170, 206), .5)) for y in range(0, H, 80)]); blend(g, d, 0, 0)
    if p < 0:
        big(g, '血の色 会議', 960, 110, back(P(t, .05, .3)), 100, R3, 0); [put(g, txt('？', 'gothic', 200, (150, 140, 180), WHITE, 16), x, 420, back(P(t, .2, .3))) for k, x in (('r', 520), ('b', 960)) if E(ev, k) < 0]
        for k, c, x, s, i in (('r', (200, 20, 40), 520, '暗くて重い', 0), ('b', (50, 110, 230), 960, 'ペンキ？', 1), ('g', (120, 190, 60), 1400, 'ずんだ', 2)):
            v = E(ev, k)
            if v >= 0: put(g, splat(c, i), x, 400, .82 * back(P(v, 0, .25), 2.6), i * 40); big(g, s, x, 690, back(P(v, .35, .3)), 78, WHITE); v > .8 and k != 'x' and put(g, txt('×', 'gothic', 190, R3, WHITE, 20, (0, 0, 0)), x, 400, back(P(v, .8, .25)))
    else: put(g, splat((255, 70, 170), 3), 960, 400, 1.35 * back(P(p, 0, .3), 2.4), 8 * p); big(g, 'ピンク！', 960, 400, back(P(p, .25, .3)), 190, WHITE); big(g, '怖いのに 明るい', 960, 720, back(P(p, .7, .3)), 100, YEL)
    put(g, txt('※色の絵は、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 22, ax=0); return g
def bowl(t, ev, arg):  # サイコ と ポップ の まぜごはん
    a, b = E(ev, 'a'), E(ev, 'b'); g = spin(memo('bwb', lambda: burst_((255, 206, 226), (255, 226, 238))), t * 6)
    def rice(col, l): return shape(('rice', col), 700, 380, lambda c: (c.arc(350, 360, 300, math.pi, 0), c.close_path(), c.clip(), c.rectangle(0 if l else 350, 0, 350, 380), fill(c, col), [(c.save(), c.translate(*q), c.rotate(q[0]), c.scale(1.7, 1), c.arc(0, 0, 11, 0, 7), c.restore(), fill(c, WHITE, .5)) for q in [(x + (y % 3) * 17, y) for x in range(20 if l else 366, 340 if l else 690, 52) for y in range(80, 370, 38)]]))
    y = 470
    for v, c, l, x in ((a, (92, 30, 90), 1, -500), (b, (255, 120, 190), 0, 500)):
        if v >= 0: q = eo(P(v, 0, .35)); put(g, rice(c, l), 960 + x * (1 - q), y - 300 * (1 - q), 1)
    put(g, shape('bowl', 820, 380, lambda c: (c.move_to(30, 20), c.curve_to(60, 330, 260, 340, 300, 350), c.line_to(520, 350), c.curve_to(560, 340, 760, 330, 790, 20), c.close_path(), fill(c, (40, 60, 120), 1, INK, 14), c.rectangle(24, 8, 772, 34), fill(c, (240, 240, 250), 1, INK, 10))), 960, 800)
    a >= 0 and big(g, 'サイコ', 610, 230, back(P(a, .2, .3)), 150, (190, 120, 255), -6, 'mincho'); b >= 0 and big(g, 'ポップ', 1330, 230, back(P(b, .2, .3)), 150, PK, 5, 'pop', WHITE); return g
def burst_(a, b):
    import hqlib; return hqlib.burst(a, b)
# ---------- 2 モノクマ ----------
def menkyo(t, ev, arg):
    n = E(ev, 'n'); g = scr('c16', t, .5, (.3, .3, 1.0, 1.08), blur=3); q = back(P(t, .1, .3)); put(g, shape('mk', 1060, 620, lambda c: (rrect(c, 10, 10, 1040, 600, 40), fill(c, (238, 246, 250), 1, INK, 12), rrect(c, 10, 10, 1040, 120, 40), fill(c, (60, 110, 190), 1, INK, 12))), 960, 420, q, -2)
    put(g, txt('教員免許証', 'gothic', 76, WHITE), 950, 178, q, -2); put(g, panel('c16', (.54, .0, .92, .62), 330, 360, INK, 8), 680, 470, q, -2)
    for i, s in enumerate(('名前：モノクマ', '担当：コロシアイ', '免許：')): put(g, txt(s, 'gothic', 62, INK), 880, 360 + i * 105, q, -2, ax=0)
    if n >= 0: slam(g, o.stamp('ない', RED, 170), 1210, 565, P(n, 0, .22), -10)
    put(g, txt('※この免許証はネタです', 'round', 28, WHITE, INK, 6), 1900, 62, ax=1); cap(g); return g
def model(t, ev, arg):
    m = E(ev, 'm'); g = grad((44, 66, 70), (18, 26, 32)).copy(); g = vig(g, .5); k = eio(P(m, 0, .6)) if m >= 0 else 0
    put(g, o.torso(0), 960 - 360 * k, 440, (.98 - .16 * k) * back(P(t, 0, .3))); big(g, '人体模型', 960 - 360 * k + (430 if not k else 0) * (1 - k), 200 if not k else lerp(200, 770, k), back(P(t, .3, .3)), 110, R3, -3, 'mincho')
    if m >= 0: put(g, panel('mk1', (.36, .14, .64, .80), 540, 640, WHITE, 12), 1340, 400, back(P(m, .5, .35)), 3); big(g, 'モノクマ', 1340, 770, back(P(m, .8, .3)), 100, WHITE); big(g, '→', 975, 400, back(P(m, .4, .3)), 150, YEL, 0)
    put(g, txt('※模型の絵は、自作のイメージです', 'round', 28, WHITE, INK, 6), 1900, 62, ax=1); cap(g); return g
def order(t, ev, arg):  # 注文：半分かわいく、半分残酷に
    a, b = E(ev, 'a'), E(ev, 'b'); g = vig(scr('mk1', t, .3, blur=7), .4); big(g, '小高さんの注文', 960, 110, back(P(t, 0, .3)), 90, YEL)
    if a >= 0: put(g, panel('c16', (.575, .04, .735, .60), 470, 560, WHITE, 0), 725 - 60 * (1 - eo(P(a, 0, .3))) , 460, back(P(a, 0, .3))); big(g, 'かわいく', 640, 740, back(P(a, .3, .3)), 120, (255, 170, 210), -4, 'pop')
    if b >= 0: put(g, panel('c16', (.735, .04, .895, .60), 470, 560, WHITE, 0), 1195, 460, back(P(b, 0, .3))); big(g, '残酷に', 1390, 740, back(P(b, .3, .3)), 140, R3, 4, 'mincho')
    cap(g); return g
def five(t, ev, arg):
    d, u = E(ev, 'd'), E(ev, 'u'); g = grad((60, 26, 50), (16, 10, 20)).copy(); s = int(max(0, 300 * (1 - P(t, .3, 1.5)))); X = 960 if d < 0 else 560
    put(g, shape('clk', 640, 640, lambda c: (c.arc(320, 320, 300, 0, 7), fill(c, (250, 248, 244), 1, INK, 18), [(c.arc(320 + 255 * math.sin(i * math.pi / 6), 320 - 255 * math.cos(i * math.pi / 6), 10, 0, 7), fill(c, INK)) for i in range(12)])), X, 430, back(P(t, 0, .3))); put(g, txt(f'{s // 60}:{s % 60:02d}', 'gothic', 140, R3 if s < 60 else INK), X, 430, back(P(t, 0, .3))); a = 6.283 * 5 * P(t, .3, 1.5); 
    cv2.line(g, (X, 430), (int(X + 230 * math.sin(a)), int(430 - 230 * math.cos(a))), RED[::-1], 9, cv2.LINE_AA) if t > .3 else None
    if d >= 0 and u < 0: put(g, panel('mk3', (.18, .0, .82, 1.), 720, 640, WHITE, 14), 1330, 420, back(P(d, 0, .3)), 3); slam(g, o.stamp('完成', RED, 150), 1480, 610, P(d, .35, .2), -10)
    if u >= 0: put(g, shape('udon', 620, 640, lambda c: (c.move_to(70, 120), c.line_to(550, 120), c.line_to(480, 610), c.line_to(140, 610), c.close_path(), fill(c, (220, 50, 50), 1, INK, 14), c.rectangle(50, 84, 520, 48), fill(c, (250, 250, 246), 1, INK, 12), c.arc(310, 370, 130, 0, 7), fill(c, (255, 246, 224), 1, INK, 8))), 1330, 430, back(P(u, 0, .3)), 3); put(g, txt('うどん', 'pop', 92, INK), 1330, 470, back(P(u, 0, .3)), 3); put(g, txt('5分', 'gothic', 90, WHITE, INK, 16), 1330, 720, back(P(u, .2, .3)))
    cap(g); return g
def halfz(t, ev, arg):  # モノずんだ
    k = E(ev, 'k'); g = spin(memo('hzb', lambda: burst_((226, 226, 232), (246, 246, 250))), t * 7); a = C.RM.chara('Z', 'smug' if k < 0 or k > .5 else 'shock', C.RM.mouth[C.FR], 0); p = P(k, 0, .6) if k >= 0 else 0
    if p > 0: a = a.copy(); w = a.shape[1]; x = w // 2 + 4; h = int(a.shape[0] * p); b = a[:h, x:, :3]; b[:] = cv2.convertScaleAbs(cv2.cvtColor(cv2.cvtColor(b, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), alpha=.26)
    put(g, a, 960, 90, 1.0, 0, 1, ay=0.); 
    if k >= 0: big(g, 'モノずんだ', 960, 760, back(P(k, .6, .3)), 170, WHITE, -4)
    return g
# ---------- 3 肩書き ----------
def kata(t, ev, arg):  # 肩書きの連打
    L = [('c06', (.40, .22)), ('c07', (.42, .22)), ('c09', (.40, .22))]; v = [E(ev, k) for k in ('a', 'b', 'c')]; i = max([j for j, q in enumerate(v) if q >= 0], default=0); q = max(v[i], 0); n, (x, y) = L[i]; a = raw(n); h, w = a.shape[:2]; s = 1.28 * (1 + .25 * (1 - eo(P(q, 0, .2)))) + .03 * q; g = cv2.warpAffine(a, np.float32([[s, 0, W / 2 - (x + .06) * w * s], [0, s, 400 - (y + .02) * h * s]]), (W, H), borderMode=cv2.BORDER_REPLICATE); g = white(np.ascontiguousarray(g), .35 * (1 - P(q, 0, .12))); cap(g); return g
def botsu(t, ev, arg):
    k = arg.split('|')[0]; n, m = E(ev, 'n'), E(ev, 'm'); q_ = k == 'q'; g = grad((70, 20, 60) if q_ else (30, 56, 70), (16, 8, 20)).copy(); speed(g, TS(), (255, 200, 230) if q_ else (150, 220, 240), .10); put(g, person((104, 84, 140) if q_ else (84, 120, 150)), 560, 470, 3.4 * back(P(t, 0, .3)))
    if q_: put(g, shape('crn', 300, 200, lambda c: (poly(c, [(20, 180), (10, 40), (85, 110), (150, 16), (215, 110), (290, 40), (280, 180)]), fill(c, GOLD, 1, INK, 12))), 560, 150 + 6 * math.sin(t * 3), .8 * back(P(t, .25, .3)))
    else: put(g, txt('？', 'gothic', 200, YEL, INK, 20), 560, 400, back(P(t, .2, .3)))
    big(g, '超高校級の', 1240, 210, back(P(t, .1, .3)), 104, R3); big(g, '女王' if q_ else 'ドッグ^トレーナー', 1240, 420, back(P(t, .3, .3)), 250 if q_ else 150, WHITE)
    if n >= 0: slam(g, o.stamp('ボツ', RED, 220), 700, 600, P(n, 0, .22), -12)
    if m >= 0: put(g, shape('memo', 760, 230, lambda c: (c.rectangle(8, 8, 744, 214), fill(c, (255, 246, 190), 1, INK, 10))), 1240 + 900 * (1 - eo(P(m, 0, .25))), 690, 1, 4); put(g, txt('（実は 尼）', 'mincho', 140, INK), 1240 + 900 * (1 - eo(P(m, 0, .25))), 690, 1, 4)
    put(g, txt('※シルエットは、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 22, ax=0); return g
# ---------- 4 ジャンル ----------
def genre(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = vig(scr('tri', t, .55, (.5, .5, 1.0, 1.1), blur=2), .4)
    for i, s in enumerate(('ハイスピード', '推理', 'アクション')): slam(g, txt(s, 'gothic', (170, 210, 180)[i], (YEL, WHITE, R3)[i], INK, 30, (0, 0, 0)), (700, 1260, 960)[i], (190, 400, 640)[i], P(t, .1 + .22 * i, .2), (-5, 4, -3)[i], 1) if a < 0 else None
    if a >= 0: big(g, '先に 名前', 960, 270, back(P(a, 0, .3)), 190, YEL)
    if b >= 0: big(g, '次に 中身', 960, 560, back(P(b, 0, .3)), 190, WHITE); put(g, txt('あとから考えた', 'gothic', 74, WHITE, INK, 15), 960, 735, back(P(b, .3, .3)))
    cap(g); return g
def note_(t, ev, arg):  # 宿題の表紙
    o_ = E(ev, 'o'); g = o.note_bg(t, (70, 96, 60), (28, 40, 26)); k = eio(P(o_, 0, .45)) if o_ >= 0 else 0
    put(g, shape('nb2', 640, 760, lambda c: (rrect(c, 8, 8, 624, 744, 16), fill(c, (255, 255, 250), 1, INK, 12), [(c.rectangle(60, 120 + i * 64, 520, 4), fill(c, (190, 200, 224))) for i in range(10)])), 960, 420, back(P(t, 0, .3))); 
    if k > .5: big(g, 'まっしろ', 960, 420, back(P(o_, .45, .3)), 130, R3)
    if k < 1: put(g, shape('nb1', 640, 760, lambda c: (rrect(c, 8, 8, 624, 744, 16), fill(c, (120, 190, 80), 1, INK, 12), rrect(c, 90, 90, 460, 300, 14), fill(c, WHITE, 1, INK, 8))), 640, 420, back(P(t, 0, .3)), 0, 1, 1 - k, 1, ax=0.); k < .1 and (put(g, txt('夏休みの^宿題', 'pop', 104, INK), 960, 270, back(P(t, .05, .3))), put(g, txt('ずんだもん', 'round', 62, WHITE, INK, 10), 960, 620, back(P(t, .05, .3))))
    return g
def erase(t, ev, arg):  # 企画書から「アドベンチャー」を消す
    e = E(ev, 'e'); g = o.note_bg(t, (60, 50, 74), (22, 18, 30)); put(g, shape('kk', 1180, 800, lambda c: (c.rectangle(8, 8, 1164, 784), fill(c, (252, 248, 238), 1, INK, 12))), 960, 420, back(P(t, 0, .3))); put(g, txt('企画書', 'mincho', 84, INK), 960, 90, back(P(t, 0, .3)))
    R = ('新しい|アドベンチャー', '学園|アドベンチャー', '推理|アドベンチャー', '最高の|アドベンチャー')
    for i, r in enumerate(R):
        a, b = r.split('|'); y = 220 + i * 150; q = P(e, .15 + .5 * i, .4) if e >= 0 else 0; put(g, txt(a, 'gothic', 80, INK), 420, y, back(P(t, .05 * i, .3)), 0, 1, ax=0); s = txt(b, 'gothic', 96, (200, 30, 60)); x0 = 1500 - s.shape[1]
        if q < 1: c = int(s.shape[1] * q); s2 = s.copy(); s2[:, :c, 3] = (s2[:, :c, 3] * .06).astype(np.uint8); blend(g, s2, x0, y - s.shape[0] / 2)
        else: s2 = s.copy(); s2[:, :, 3] = (s2[:, :, 3] * .06).astype(np.uint8); blend(g, s2, x0, y - s.shape[0] / 2)
        if 0 < q < 1: put(g, shape('ers', 170, 120, lambda c: (rrect(c, 8, 8, 154, 104, 18), fill(c, WHITE, 1, INK, 10), c.rectangle(70, 12, 88, 96), fill(c, (60, 110, 220)))), x0 + s.shape[1] * q, y + 10 * math.sin(e * 60), 1.1, -14)
    put(g, txt('※企画書は、自作のイメージです', 'round', 28, WHITE, INK, 6), 14, 22, ax=0); return g
# ---------- 5 体験版 ----------
def maiz(t, ev, arg):
    w_ = E(ev, 'w'); g = scr('s5', t, .62 if w_ >= 0 else 1, (.5, .35, 1.05, 1.2)); 
    if w_ >= 0: slam(g, txt('わざと', 'mincho', 330, R3, INK, 40, (0, 0, 0)), 960, 420, P(w_, 0, .22), -5)
    cap(g); return g
def hag(t, ev, arg):
    v = [E(ev, k) for k in 'abc']; g = vig(scr('c13', t, .3, blur=7), .4); big(g, '体験版の 被害者', 960, 110, back(P(t, 0, .3)), 100, YEL)
    for i, (q, s) in enumerate(zip(v, ('初代', '『V3』', '『2×2』'))):
        x = 510 + i * 450
        if q < 0 and (i == 0 or v[0] >= 0): put(g, shape('hgq', 400, 440, lambda c: (c.rectangle(6, 6, 388, 428), fill(c, (30, 34, 40), 1, (150, 210, 80), 12))), x if v[0] >= 0 else 960, 430, back(P(t, .3, .3)) if i == 0 else 1); put(g, txt('？', 'gothic', 260, YEL, INK, 26), x if v[0] >= 0 else 960, 430, back(P(t, .4, .3)) if i == 0 else 1)
        if i == 0 and q < 0: big(g, '製品版と ちがう人', 960, 740, back(P(t, .9, .3)), 90, WHITE)
        if q >= 0: put(g, panel('c13', (.55, .02, .985, .62), 400, 440, (150, 210, 80), 12), x, 450, back(P(q, 0, .3)), (-2, 1, -1)[i]); big(g, s, x, 720, back(P(q, .1, .3)), 92, WHITE); slam(g, txt('葉隠', 'gothic', 120, WHITE, RED, 24, (0, 0, 0)), x, 600, P(q, .35, .2), -8)
    cap(g, '画像は『1』の公式サイトのもの　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'); return g
# ---------- 6 会議 ----------
def ctk(t, ev, arg):  # 会社の人たちの言葉が飛ぶ
    ts = TS(); n, *ls = arg.split('|'); n = int(n); yaw = (1.2, 2.0, 4.5)[n]; k = eio(P(t, 0, .35)); cam = around(yaw + .7 * (1 - k), 2.3 - .08 * t, (1.0, 1.5, .85)[n], (1.35, 1.15, 1.4)[n], 0, (-7, 5, -4)[n], 1, (12, -14, 8)[n] - 4 * t); g = C.court(cam, ts, 'normal', 'normal', ''); hud(g, ts, '会社の会議（パロディ）')
    for i, s in enumerate(ls):
        q = E(ev, 'ab'[i])
        if q >= 0: ptxt(g, word(s, 190 if len(s.strip('《》【】')) < 7 else 150 if len(s) < 11 else 130, WHITE, (24, 6, 34), (255, 60, 80)), (820, 1090)[i] + (22, -22)[i] * q, (330, 700)[i], inn(q), (18, -16)[i], 0, (-4, 3)[i], cl(q * 8))
    ct.note(g, '※言葉は、社内の会議で出た意見の要旨です。人影はイメージです'); return g
def ctl(t, ev, arg):  # 熱意の弾で「ダメだね」をくだく
    ts = TS(); lock, fire, hit, ok = (E(ev, k) for k in ('lock', 'fire', 'hit', 'ok')); cam = around(1.2, 2.5, 1.0, 1.3, 0, -5, 1, 8 - 2 * t); g = C.court(cam, ts, 'normal', 'normal', ''); hud(g, ts, '会社の会議（パロディ）'); us = word('ダメだね', 300, (255, 214, 50), (120, 10, 20), (255, 60, 40))
    if hit < 0 and lock < 0: ptxt(g, us, 1060, 760, inn(t), -8, 0, -4)
    g = shoot(g, ts, lock, fire, hit, 1060, 760, 640, 400, us, '熱意', 'dame')
    if ok >= 0: speed(g, ts, GOLD, .4 * (1 - P(ok, .5, .5))); slam(g, txt('承認', 'mincho', 470, WHITE, (190, 20, 40), 50, (0, 0, 0)), 960, 470, P(ok, 0, .2), -7)
    ct.note(g, '※パロディの演出です'); return g
def count(t, ev, arg):
    a, b, c_ = E(ev, 'a'), E(ev, 'b'), E(ev, 'c'); g = vig(scr('s4' if c_ < 0 else 'grid', t, .4, blur=4), .4)
    if c_ < 0:
        big(g, '発売した週', 560, 200, back(P(a, 0, .3)), 84, WHITE) if a >= 0 else None; a >= 0 and big(g, '約2万本', 560, 380, back(P(a, .15, .3)), 170, YEL)
        if b >= 0: big(g, '次の年', 1340, 200, back(P(b, 0, .3)), 84, WHITE); big(g, 'もう少しで^10万本', 1340, 440, back(P(b, .15, .3)), 150, YEL); put(g, txt('→', 'gothic', 150, R3, INK, 20), 940, 400, back(P(b, 0, .3)))
    else:
        n = int(1200 * eo(P(c_, .1, 1.5))); big(g, 'いまや シリーズ合計', 960, 170, back(P(c_, 0, .3)), 100, WHITE); big(g, f'{n:,}万本 以上', 960, 430, 1 + .06 * math.sin(min(c_, 1.6) * 20) * (c_ < 1.6), 230, YEL, 0); put(g, txt('（全世界の累計出荷数・2026年11月時点）', 'round', 44, WHITE, INK, 9), 960, 640, 1, 0, P(c_, .6, .3)); c_ > 1.5 and confetti(g, c_, 50)
    cap(g); return g
# ---------- おしおき ----------
def osio(t, ev, arg):  # ずんだもちになる
    d, f_ = E(ev, 'd'), E(ev, 'f'); g = vig(memo('osb', lambda: cv2.GaussianBlur(cv2.resize(raw('mk1'), (W, H)), (0, 0), 12)).copy(), .5); g = tint(dark(g, .7), (120, 190, 60), .16); mc = lambda w, h: shape(('mochi', w, h), w + 40, h + 40, lambda c: (c.save(), c.translate(w / 2 + 20, h / 2 + 20), c.scale(w / 2, h / 2), c.arc(0, 0, 1, 0, 7), c.restore(), fill(c, (150, 206, 90), 1, INK, 14), c.save(), c.translate(w * .32, h * .28), c.scale(1.6, .7), c.arc(0, 0, h * .09, 0, 7), c.restore(), fill(c, WHITE, .5)))
    m = C.RM.mouth[C.FR]
    if d < 0: put(g, C.RM.chara('Z', 'scared', m if m != 'c' else 'h', 0), 960 + 5 * math.sin(t * 50), 250, 1.0, 0, 1, ay=0.); big(g, '超高校級の^ずんだもち', 960, 150, back(P(t, .1, .3)), 100, R3, -3, 'mincho')
    else:
        q = P(d, 0, .22) ** 2; y = lerp(-500, 640, q); sq = 1 + .16 * math.exp(-5 * max(d - .22, 0)) * math.cos(max(d - .22, 0) * 22) if d > .22 else 1
        if d < .22: put(g, C.RM.chara('Z', 'scared', 'h', 0), 960, 250, 1.0, 0, 1, ay=0.); put(g, mc(900, 620), 960, y)
        else:
            put(g, mc(900, 620), 960, 640, 1, 0, 1, sq, 2 - sq); a = C.RM.chara('Z', 'jito' if f_ < 0 else 'happy', m, 0); hd = memo(('hd', id(a)), lambda: a[:int(a.shape[0] * .40)]); put(g, hd, 960, 250 + 40 * (sq - 1), 1.35, 0, 1, sq, 2 - sq, ay=0.); f = shape('mst', 900, 300, lambda c: (c.arc(450, 760, 640, 1.18 * math.pi, 1.82 * math.pi), fill(c, (150, 206, 90)), c.arc(450, 760, 640, 1.30 * math.pi, 1.70 * math.pi), rgb(c, (110, 160, 60)), c.set_line_width(10), c.stroke())); 
            [cv2.circle(g, (int(960 + s * 330), 560), 46, (150, 160, 255), -1, cv2.LINE_AA) for s in (-1, 1)]; d < 1 and speed(g, TS(), WHITE, .5 * (1 - P(d, .22, .4)), .5, .6)
            put(g, txt('できあがり', 'pop', 120, YEL, INK, 20, (0, 0, 0)), 1450, 200, back(P(d, .6, .3)), 8)
    put(g, txt('※パロディです。ずんだもんは、このあと、もとにもどりました', 'round', 28, WHITE, INK, 6), 14, 22, ax=0); return g
def ask(t, ev, arg):
    g = vig(scr('tri', t, .5, blur=3), .4); big(g, 'いちばん', 960, 170, back(P(t, .1, .3)), 110); big(g, 'ツッコみたい所は？', 960, 360, back(P(t, .4, .3)), 170, YEL); put(g, bubble(980, 190, WHITE, INK, 40, .3), 960, 620, back(P(t, .9, .3))); put(g, txt('コメントで うったえてね', 'gothic', 76, INK), 960, 598, back(P(t, .95, .3))); cap(g); return g
def end(t, ev, arg):
    g = scr('s0', t, .55, (.5, .5, 1.0, 1.06), blur=2); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (170, 30, 60), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 560, WHITE, INK, 40), W / 2, 470, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で^次の裁判も とどきます', 'gothic', 44, INK), W / 2, 295, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^画像・映像：©Spike Chunsoft Co., Ltd.^VOICEVOX：ずんだもん／四国めたん^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 540, 1, 0, P(t, .6, .3)); return g
B = {k: v for k, v in list(globals().items()) if callable(v) and k in 'ctop ctm ctz cto ctc ctv ctk ctl title rule taigaku lab1 bowl menkyo model order five halfz kata botsu genre erase maiz hag count osio ask end say'.split()}; B['note'] = note_
