# ダンガンロンパ「なぜまた『2』？」回の画面。公式のゲーム画面を下に敷く。しるしは「積み木」。関数(t, ev, arg) -> BGR画面
import boards_zero as z
from hqlib import *
from boards_os import E, on
import boards_os as o
ZSPR = o.ZSPR; SHORT = 0
import boards_ct as CT; C = CT.C
DIR = {'1': 'img/413410/', '2': 'img/413420/', '3': 'img/567640/'}
CAPT = '『ダンガンロンパ』シリーズ公式ストアの画像より　©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
def raw(n): return memo(('r22', n), lambda: cv2.imread(DIR[n[0]] + n[2:] + '.jpg'))
def cap(g, s=None): put(g, txt(s or CAPT, 'round', 22, (236, 238, 246), INK, 5), 14, 18, ax=0)
z.raw = raw; z.cap = cap
from boards_zero import scr, panel, lab, ring, words, SIDE, say
PK, CY, R3, SEA = (255, 60, 150), (60, 200, 235), (255, 96, 100), (30, 110, 190)
def beach(t, ev, arg):  # みんなの絵 → 夕ぐれ色に沈んで「おしまい」
    e = E(ev, 'end'); g = scr('2/s0', t, 1, (.5, .5, 1.0, 1.08)); k = eio(P(e, -.1, .6)) if e >= 0 else 0
    if k: gr = cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); g = cv2.addWeighted(g, 1 - .85 * k, dark(gr, .62), .85 * k, 0); slam(g, o.stamp('おしまい', RED, 210), W / 2, 420, P(e, 0, .22), -9)
    cap(g); return g
T3 = (('a', '1', '1/s0', (.0, .0, 1, 1), 450, SEA), ('b', '2', '2/s0', (.22, .15, .82, .95), 960, PK), ('c', 'V3', '3/s1', (.0, .0, 1., 1.), 1470, SEA))
def three(t, ev, arg):
    g = scr('2/s1', t, .5, blur=6); b = E(ev, 'b')
    for k, n, im, bx, x, col in T3:
        v = E(ev, k)
        if k == 'b' and v < 0: put(g, txt('？', 'gothic', 260, YEL, INK, 24), x, 430, 1 + .04 * math.sin(t * 6)); continue
        if v < 0: continue
        q = back(P(v, 0, .3)); al = .4 if b >= 0 and k != 'b' else 1; s = 1.16 if k == 'b' else .94; put(g, panel(im, bx, 440, 420, col, 12), x, 440, q * s, 0, al); put(g, txt(n, 'gothic', 120, WHITE, col, 20, (0, 0, 0)), x - 150 * s, 440 - 200 * s, q, -5, al)
    cap(g); return g
def title(t, ev, arg):
    g = scr('2/s0', t, .36, (.6, .5, 1.0, 1.06), blur=5); p = eo(P(t, 0, .35)); put(g, panel('2/s0', (.33, .18, .80, .98), 860, 760, PK, 14), 1440 + 500 * (1 - p), 520, 1 + .012 * t, 3)
    for s, fn, px, col, y, x, d in (('おしまいのはずの', 'gothic', 112, WHITE, 240, 540, .15), ('『2』を', 'gothic', 230, YEL, 470, 520, .5), ('なぜまた作る？', 'mincho', 118, R3, 740, 480, .9)): put(g, txt(s, fn, px, col, INK, 24, (0, 0, 0)), x, y, back(P(t, d, .3)), -2)
    cap(g); return g
def book(): return shape('book22', 420, 520, lambda c: (rrect(c, 12, 12, 396, 496, 18), fill(c, (36, 26, 52), 1, INK, 12), c.rectangle(12, 12, 52, 496), fill(c, PK), rrect(c, 96, 60, 280, 210, 12), fill(c, (250, 246, 236)), [(c.rectangle(110, 330 + i * 44, 250 - 60 * (i % 2), 14), fill(c, (200, 190, 220), .7)) for i in range(4)]))
def novel(t, ev, arg):
    g = scr('1/s0', t, .55, blur=6); b, r = E(ev, 'book'), E(ev, 'run'); q = back(P(b, 0, .35)) if b >= 0 else 0
    if b >= 0: x = 620 if r >= 0 else lerp(W / 2, W / 2, 1); put(g, book(), x, 440, q, -4 + 2 * math.sin(t * 2)); put(g, txt('小説', 'mincho', 96, INK), x + 24, 330, q, -4)
    if r >= 0: q = back(P(r, 0, .3)); put(g, bubble(860, 420, WHITE, INK, 50, .2), 1180, 420, q); put(g, txt('続けさせて^ほしい！', 'gothic', 112, (200, 20, 60)), 1180, 385, q, -2); put(g, txt('小高和剛さん → 上司（2026年7月の発言より・要旨）', 'round', 30, WHITE, INK, 6), 1180, 690, 1, 0, P(r, .3, .3))
    cap(g); return g
def sell(t, ev, arg):  # じわじわ売れる
    g = vig(scr('1/s0', t, .42, blur=5), .4); v, ok = E(ev, 'go'), E(ev, 'ok'); n = 6
    for i in range(n):
        p = eo(P(v, .28 * i, .5)) if v >= 0 else 0; h = [90, 120, 170, 240, 330, 440][i] * p; x = 500 + i * 184
        if h > 6: cv2.rectangle(g, (x - 60, int(780 - h)), (x + 60, 780), INK[::-1], 14); cv2.rectangle(g, (x - 60, int(780 - h)), (x + 60, 780), (PK if i == n - 1 else CY)[::-1], -1)
    cv2.line(g, (380, 784), (1540, 784), WHITE[::-1], 8); put(g, txt('発売', 'round', 40, WHITE, INK, 8), 420, 822); put(g, txt('半年後', 'round', 40, WHITE, INK, 8), 1420, 822); put(g, txt('※売れ方のイメージ図です', 'round', 26, WHITE, INK, 5), 1530, 60)
    if v > 1.6: put(g, txt('【10万本】近く', 'gothic', 120, WHITE, INK, 22, (0, 0, 0)), 800, 190, back(P(v, 1.6, .35)), -3)
    if ok >= 0: slam(g, o.stamp('『2』OK！', (40, 210, 100), 190), 1000, 470, P(ok, 0, .22), -10)
    cap(g); return g
BL = (('1', '1/s0', (.0, .28, 1, .62), SEA), ('2', '2/s0', (.05, .42, .95, .82), PK), ('アニメ『3』', None, None, (120, 80, 190)), ('V3', '3/s1', (.0, .12, 1., .52), (20, 130, 130)))
BW, BH, BASE = 700, 138, 806
def block(i, new=0):
    nm, im, bx, col = BL[i] if i < 4 else ('続き？', None, None, (90, 90, 100)); nm = 'もう1つの『2』' if new else nm
    def mk():
        s = shape(('bk', i, new), BW, BH, lambda c: (rrect(c, 6, 6, BW - 12, BH - 12, 22), fill(c, col if not new else (240, 120, 30), 1, INK, 12))).copy()
        if im: a = panel(im, bx, BW - 60, BH - 42, WHITE, 4)[:, :, :3]; s[21:21 + BH - 42, 30:30 + BW - 60, :3] = dark(a, .62)
        blend(s[:, :, :3], txt(nm, 'gothic', 74 if len(nm) < 5 else 60, YEL if new else WHITE, INK, 12), 0, 0, 0); q = txt(nm, 'gothic', 80 if len(nm) < 5 else 62, YEL if new else WHITE, INK, 12); f = s[:, :, :3].copy(); put(f, q, BW / 2, BH / 2 - 2); s[:, :, :3] = f; return s
    return memo(('blk', i, new), mk)
def fallpos(i, x, y, f, seed):  # くずれ方
    r = memo(('fr', seed), lambda: np.random.default_rng(seed).uniform(-1, 1, (6, 3))); d = max(0, f - .03 * (3 - i)); vx = (r[i, 0] * .5 + (1 if i % 2 else -1)) * 420; yy = y + 1500 * d * d; fl = BASE - 60 - 30 * (i % 3)
    dd = math.sqrt(max(fl - y, 0) / 1500); d2 = min(d, dd + .12); return x + vx * d2, min(yy, fl), (r[i, 1] * 40 + (24 if i % 2 else -24)) * min(d2 / max(dd, .2), 1)
def tower(t, ev, arg):
    g = scr('2/s0', t, .5, (.5, .4, 1.0, 1.05), blur=9); cv2.rectangle(g, (200, BASE), (W - 200, BASE + 26), (60, 96, 150), -1); cv2.rectangle(g, (200, BASE), (W - 200, BASE + 26), INK[::-1], 6)
    go, pull, fall, add, wob, sd = (E(ev, k) for k in ('go', 'pull', 'fall', 'add', 'wob', 'side')); X = 960
    if arg in ('side', 'last'): X = lerp(960, 560, eio(P(sd, -.1, .5))) if sd >= 0 else 960
    n = 5 if arg == 'add' and add >= 0 else 4
    for i in range(n):
        x, y, rot = X, BASE - BH * (i + .5), 0
        if arg == 'build':
            p = P(go, .16 * i, .3) if go >= 0 else 0
            if p <= 0: continue
            y -= 700 * (1 - p * p)
        if arg == 'pull' and i == 0 and pull >= 0 and fall < 0: x -= 210 * eio(P(pull, 0, 1.3)); rot = 0
        if arg == 'pull' and i and pull >= 0 and fall < 0: q = P(pull, .3, 1.); x += 16 * math.sin(pull * 11) * q * i / 2; rot = 2.2 * math.sin(pull * 11 + i) * q
        if i == 4: p = P(add, 0, .3); y -= 420 * (1 - p * p)
        if arg == 'add' and wob >= 0 and fall < 0: q = P(wob, 0, .6); x += 15 * math.sin(wob * 7) * q * i; rot = 1.5 * math.sin(wob * 7) * q * i / 2
        if fall >= 0: x, y, rot = fallpos(i, x, y, fall, 4 if arg == 'pull' else 9)
        put(g, block(i), x, y, 1, rot)
    if on(ev, 'mark') and pull < 0: ringbox(g, X, BASE - BH / 2, E(ev, 'mark')); put(g, txt('いちばん下', 'gothic', 66, YEL, INK, 14), X + 530, BASE - BH / 2, back(P(E(ev, 'mark'), .1, .3)), 4)
    if sd >= 0:
        p = P(sd, 0, .32); y = BASE - BH * .5 - 700 * (1 - p * p); put(g, block(1, 1), 1280, y, 1 + .03 * math.sin(t * 5) * (p >= 1))
        if sd > .5: put(g, txt('こわさずに' if arg == 'side' else 'あの終わりは^【きれいなまま】', 'gothic', 92 if arg == 'side' else 84, WHITE, INK, 18, (0, 0, 0)), 1280, 420, back(P(sd, .5, .3)), -3)
    if arg == 'add' and fall > .5: put(g, txt('乱暴', 'mincho', 210, R3, INK, 26, (0, 0, 0)), W / 2, 330, back(P(fall, .5, .3)), -5)
    if arg == 'pull' and fall > .6: put(g, txt('全部くずれる', 'mincho', 150, R3, INK, 24, (0, 0, 0)), W / 2, 330, back(P(fall, .6, .3)), -4)
    cap(g); return g
def ringbox(g, x, y, t):
    a = .5 + .5 * math.sin(t * 6); cv2.rectangle(g, (int(x - BW / 2 - 8 - 8 * a), int(y - BH / 2 - 4 - 6 * a)), (int(x + BW / 2 + 8 + 8 * a), int(y + BH / 2 + 4 + 6 * a)), YEL[::-1], 12, cv2.LINE_AA)
def quiz(t, ev, arg):
    g = vig(scr('2/s1', t, .46, blur=3), .35); put(g, txt('新作を作るならどれ？', 'gothic', 92, WHITE, INK, 20, (0, 0, 0)), W / 2, 110, back(P(t, .1, .3))); nr = E(ev, 'near')
    for i, (n, im, bx, s) in enumerate((('a', '3/s1', (0, 0, 1, 1), '『V3』の続き'), ('b', '1/s0', (0, 0, 1, 1), '『1』の作り直し'), ('c', '2/s0', (.2, .15, .84, .95), '『2』の作り直し'))):
        v = E(ev, n); x = 460 + i * 500
        if v < 0: continue
        hit = nr >= 0 and n == 'b'; q = back(P(v, 0, .3)) * (1 + (.03 * math.sin(t * 8) if hit else 0)); al = .4 if nr >= 0 and not hit else 1
        put(g, panel(im, bx, 450, 330, YEL if hit else CY, 12), x, 430, q, 0, al); put(g, txt('ABC'[i], 'gothic', 130, YEL, INK, 20, (0, 0, 0)), x - 180, 270, q, -5, al); put(g, txt(s, 'gothic', 56, WHITE, INK, 14, (0, 0, 0)), x, 660, q, 0, al)
        if hit: put(g, txt('最初の案', 'gothic', 72, WHITE, RED, 16, (0, 0, 0)), x + 60, 300, back(P(nr, 0, .3)), -8)
    c_ = E(ev, 'count')
    if 0 <= c_ < 3: put(g, txt(str(3 - int(c_)), 'gothic', 230, WHITE, RED, 24, (0, 0, 0)), W / 2, 890, 1.25 - .25 * eo((c_ % 1) / .25))
    cap(g); return g
ROLE = {'犯人': (200, 24, 50), '被害者': (70, 90, 170), '味方': (30, 140, 90), '？': (90, 90, 104)}
O1, O2, O3 = ['犯人', '？', '被害者', '？', '味方', '？'], [4, 2, 0, 5, 1, 3], [2, 5, 4, 1, 3, 0]
def jinro(t, ev, arg):  # 役だけ配り直し
    g = vig(scr('2/s8', t, .34, blur=8), .4); s, s2 = E(ev, 's'), E(ev, 's2'); k, k2 = eio(P(s, 0, .7)) if s >= 0 else 0, eio(P(s2, 0, .7)) if s2 >= 0 else 0; X = lambda i: 440 + i * 208
    for i in range(6): put(g, person((214, 220, 236)), X(i), 640, 1.35, 0, 1); 
    for i, r in enumerate(O1):
        x = lerp(lerp(X(i), X(O2[i]), k), X(O3[i]), k2); y = 380 - 110 * (math.sin(math.pi * k) + math.sin(math.pi * k2)) * (1 if i % 2 else -.5)
        put(g, shape(('rl', r), 190, 130, lambda c: (rrect(c, 6, 6, 178, 118, 18), fill(c, ROLE[r], 1, WHITE, 8))), x, y, back(P(t, .1 + .05 * i, .3))); put(g, txt(r, 'gothic', 52, WHITE, INK, 6), x, y - 3, back(P(t, .1 + .05 * i, .3)))
    h = 2 if s >= .35 else 1; put(g, txt(f'【{h}回戦】　同じメンバー', 'gothic', 92, WHITE, INK, 20, (0, 0, 0)), W / 2, 130, back(P(t, .05, .3)) if h == 1 else back(P(s, .35, .3)), -2)
    put(g, txt('※役の配り直しのイメージ図です（本編の内容ではありません）', 'round', 26, WHITE, INK, 5), W / 2, 806); cap(g); return g
def two(t, ev, arg):
    g = scr('2/s0', t, .5, blur=9); a, b, gr = E(ev, 'a'), E(ev, 'b'), E(ev, 'grow'); w0 = 460; w1 = w0 * (1 + .2 * eo(P(gr, 0, .6))) if gr >= 0 else w0
    for v, x, im, bx, s, col, w in ((a, 590, '2/s0', (.05, .15, .72, .95), 'もとの物語', SEA, w0), (b, 1330, '2/s2', (.1, .0, .9, .72), '新しい物語', PK, w1)):
        if v < 0: continue
        q = back(P(v, 0, .32)); put(g, panel(im, bx, 600, 420, col, 12), x, 380, q); lab(g, s, x, 140, col, q, 82, -2); put(g, txt('1本目' if x < 900 else '2本目', 'gothic', 64, YEL, INK, 14), x - 230, 235, q, -4)
        x0 = x - 280; ww = int(w * eo(P(v, .2, .5))); cv2.rectangle(g, (x0, 660), (x0 + ww, 730), col[::-1], -1); cv2.rectangle(g, (x0, 660), (x0 + ww, 730), INK[::-1], 8)
    if gr >= 0: put(g, txt('およそ【1.2倍】', 'gothic', 104, WHITE, INK, 20, (0, 0, 0)), 1330, 590, back(P(gr, .3, .3)), -4)
    cap(g); return g
def kcard(s, sub, col): return memo(('kc', s), lambda: _kc(s, sub, col))
def _kc(s, sub, col):
    a = shape(('kc', col), 520, 380, lambda c: (rrect(c, 8, 8, 504, 364, 34), fill(c, (18, 12, 24), .95, col, 14))).copy(); f = a[:, :, :3].copy(); put(f, txt(s, 'mincho', 170 if len(s) < 3 else 140, WHITE, INK, 6), 260, 160); put(f, txt(sub, 'gothic', 44, col), 260, 300); a[:, :, :3] = f; return a
def kyoki(t, ev, arg):
    g = vig(scr('2/s6', t, .5, (.5, .34, 1.1, 1.25), blur=2), .5); n, a, b, c_, ng = (E(ev, k) for k in ('name', 'a', 'b', 'c', 'ng')); up = 1 if max(a, c_) >= 0 else 0
    if n >= 0 or up: p = eo(P(max(a, c_), -.1, .3)) if up else 0; put(g, txt('キョウキモード' if not up else 'キョウキ', 'mincho', 220, R3, INK, 28, (0, 0, 0)), W / 2, lerp(430, 170, p), back(P(n, 0, .3)) * lerp(1, .8, p), -3)
    if a >= 0: put(g, kcard('凶器？', '人をおそう道具', (90, 170, 255)), 620, 510, back(P(a, 0, .3)), -3)
    if b >= 0: put(g, kcard('狂気？', 'おかしくなること', (255, 90, 170)), 1300, 510, back(P(b, 0, .3)), 3)
    if c_ >= 0:
        slam(g, kcard('今日気', '今日、気になる', YEL), W / 2, 520, P(c_, 0, .25), -3, 1.15)
        if ng >= 0: slam(g, txt('✕', 'gothic', 420, RED, WHITE, 16) if False else xmark(), W / 2, 520, P(ng, 0, .2), 0)
    cap(g); return g
def xmark(): return shape('xm', 460, 460, lambda c: [(c.move_to(*p), c.line_to(*q), c.set_line_cap(1), rgb(c, WHITE), c.set_line_width(96), c.stroke_preserve(), rgb(c, RED), c.set_line_width(66), c.stroke()) for p, q in (((80, 80), (380, 380)), ((380, 80), (80, 380)))])
def p17(t, ev, arg):
    g = vig(scr('2/s0', t, .42, blur=8), .3); x_, n = E(ev, 'x'), E(ev, 'n')
    for i in range(16): put(g, person((224, 230, 244)), 420 + (i % 8) * 128 - (0 if x_ < 0 else 60 * eo(P(x_, 0, .3))), 330 + (i // 8) * 260, .95, 0, eo(P(t, .05 * i, .25)))
    put(g, txt('島のメンバー【16人】' if x_ < 0 else '16人と《1人》', 'gothic', 88, WHITE, INK, 20, (0, 0, 0)), W / 2, 110, 1)
    if x_ >= 0: q = back(P(x_, 0, .35)); put(g, person((220, 30, 60)), 1500, 470, 2.1 * q); put(g, txt('？', 'gothic', 190, YEL, INK, 20), 1500, 440, q * (1 + .05 * math.sin(t * 5)))
    if n >= 0: put(g, txt('東 才空太郎', 'gothic', 92, WHITE, RED, 20, (0, 0, 0)), 1360, 740, back(P(n, 0, .3)), -3)
    cap(g); return g
def mix_tint(g, c1, a): return cv2.addWeighted(g, 1 - a, solidc(c1), a, 0)
def card(t, ev, arg):  # しゃべらない見出し
    if arg == '1':  # 日がしずむ
        k = eio(P(t, .1, 2.2)); g = scr('2/s0', t, 1 - .45 * k, (.5, .55, 1.0, 1.08)); g = mix_tint(g, (255, 110, 40), .34 * math.sin(math.pi * min(k * .75, 1))); g = mix_tint(g, (30, 16, 70), .5 * k * k); blend(g, SIDE(True), 0, 0, .8)
        words(g, t, (('みんなの物語は', 'gothic', 118, WHITE, 270), ('きれいに', 'gothic', 190, YEL, 490), ('終わった', 'mincho', 210, (255, 170, 120), 740)), 540, -2, 'fade', .3, .5)
    elif arg == '2':  # リール
        g = scr('2/s1', t, .4, blur=6); ims = [panel(a, b, 720, 460, c, 14) for a, b, c in (('1/s0', (0, 0, 1, 1), SEA), ('2/s0', (.2, .15, .84, .95), PK), ('3/s1', (0, 0, 1, 1), (20, 130, 130)))]; pos = 13 * eo(P(t, 0, 1.75)); sub = g[90:990, 1080:1860].copy()
        for j in range(-1, 3): i = int(pos) + j; put(sub, ims[i % 3], 390, 450 + (i - pos + 0) * 490)
        g[90:990, 1080:1860] = sub; cv2.rectangle(g, (1080, 90), (1860, 990), YEL[::-1], 14); t > 1.75 and slam(g, txt('？', 'gothic', 520, YEL, INK, 40, (0, 0, 0)), 1470, 540, P(t, 1.75, .22), 6)
        words(g, t, (('作り直すなら', 'gothic', 136, WHITE, 300), ('どの', 'gothic', 200, YEL, 520), ('ダンガンロンパ？', 'mincho', 108, R3, 760)), 540, -2, 'pop', .2, .45)
    elif arg == '3':  # 巻きもどし
        seq = ['2/s6', '2/s1', '2/s5', '2/s12', '2/s7', '2/s3', '2/s10', '2/s0']; k = min(int(t / .2), 7); g = scr(seq[k], .5, .85 if k < 7 else .55, (.5, .5, 1.02, 1.02))
        if k < 7: g = np.roll(g, int(-140 * math.sin(t * 31)), 1); g[::6] = g[::6] // 2; y = int((t * 900) % H); g[y:y + 60] = np.roll(g[y:y + 60], 90, 1); put(g, shape('rew', 330, 200, lambda c: [(poly(c, [(150 + d, 20), (20 + d, 100), (150 + d, 180)]), fill(c, WHITE, 1, INK, 12)) for d in (0, 140)]), W / 2, 420, 1.3)
        else: blend(g, SIDE(True), 0, 0, .9); words(g, t, (('続きじゃない', 'gothic', 140, WHITE, 270), ('もう一回', 'gothic', 204, YEL, 490), ('最初から', 'mincho', 206, R3, 750)), 560, -2, 'pop', 1.5, .32)
    elif arg == '4':  # 絵が1枚ずつ裏がえる：海 → モノクマ
        a = scr('2/s0', t, .75); b = scr('2/s6', t, .72, (.5, .36, 1.15, 1.25)); g = b.copy(); nx, ny = 8, 4; w, h = W // nx, H // ny + 1
        for i in range(nx * ny):
            x, y = i % nx * w, i // nx * h; p = P(t, .15 + .06 * (i % nx + i // nx), .4)
            if p >= 1: continue
            s = (a if p < .5 else b)[y:y + h, x:x + w]; ww = max(2, int(s.shape[1] * abs(1 - 2 * p))); g[y:y + h, x:x + w] = (24, 8, 16); q = cv2.resize(s, (ww, s.shape[0])); o_ = (s.shape[1] - ww) // 2; g[y:y + s.shape[0], x + o_:x + o_ + ww] = q
        blend(g, SIDE(True), 0, 0, .85 * P(t, 1., .3)); words(g, t, (('ただし', 'gothic', 130, WHITE, 260), ('今度の島は', 'gothic', 158, YEL, 480), ('もっとこわい', 'mincho', 160, R3, 740)), 540, -2, 'slam', 1.1, .35)
    elif arg == '5':  # ライトが、ひとりずつ照らす
        a = scr('2/s0', t, 1, (.5, .55, 1.0, 1.0)); p = eio(P(t, .3, 1.4)); cx = lerp(260, 1660, p) if t < 1.7 else lerp(1660, 1240, eio(P(t, 1.7, .4))); m = cv2.merge([cv2.GaussianBlur(cv2.ellipse(np.full((H // 4, W // 4), 34, np.uint8), (int(cx / 4), 170), (44, 104), 0, 0, 360, 255, -1), (0, 0), 4)] * 3); g = cv2.multiply(a, cv2.resize(m, (W, H)), scale=1 / 255.)
        words(g, t, (('今度は', 'gothic', 140, WHITE, 230), ('だれが', 'gothic', 210, YEL, 440)), 520, -2, 'pop', .4, .5); slam(g, txt('生き残る？', 'mincho', 230, R3, INK, 30, (0, 0, 0)), W / 2, 780, P(t, 1.7, .25), -3)
    elif arg == '6': g = title(t + 1.6, {}, ''); slam(g, txt('答え合わせ', 'gothic', 170, YEL, INK, 36, (0, 0, 0)), 1420, 800, P(t, .9, .22), -7); return g
    cap(g); return g
def matome(t, ev, arg):
    a = E(ev, 'a'); g = scr('2/s0', t, .5, (.5, .5, 1.0, 1.06), blur=5); put(g, panel('2/s0', (.33, .18, .80, .98), 640, 560, PK), 1440, 440, back(P(t, 0, .3)) * (1 + .01 * t), 3)
    if a < 0: put(g, txt('おしまいの『2』を^なぜ^また作った？', 'gothic', 110, YEL, INK, 22, (0, 0, 0)), 620, 430, back(P(t, .2, .3)), -2)
    else: put(g, txt('《続き》じゃなくて^【もう1つ】だから', 'gothic', 104, WHITE, INK, 22, (0, 0, 0)), 620, 430, back(P(a, 0, .3)), -2)
    cap(g); return g
OS = (('2/s3', (.16, .0, .58, .74), PK), ('2/s5', (.28, .02, .70, .74), CY), ('2/s7', (.36, .02, .78, .74), YEL), ('2/s4', (.22, .02, .72, .74), (120, 220, 120)), ('2/s8', (.24, .06, .68, .86), R3))
def comment(t, ev, arg):
    g = scr('2/s0', t, .5, blur=6); put(g, txt('【生き残ってほしい推し】は？', 'gothic', 96, WHITE, INK, 20, (0, 0, 0)), W / 2, 120, back(P(t, .05, .3)))
    for i, (im, bx, c) in enumerate(OS): put(g, panel(im, bx, 290, 440, c, 12), 330 + i * 315, 460 + 8 * math.sin(t * 2 + i), back(P(t, .2 + .1 * i, .3)), 2 * math.sin(t * 1.6 + i))
    put(g, txt('コメントで教えてね', 'gothic', 74, WHITE, RED, 18, (0, 0, 0)), W / 2, 745, back(P(t, 1.0, .3)), -2); cap(g); return g
def end(t, ev, arg):
    g = scr('2/s0', t, .55, (.5, .5, 1.0, 1.06)); put(g, txt('ご視聴ありがとうございました', 'pop', 92, WHITE, (30, 60, 130), 18, (0, 0, 0)), W / 2, 110, back(P(t, .1, .4))); put(g, bubble(980, 600, WHITE, INK, 40), W / 2, 500, back(P(t, .3, .4)), 0, .95)
    put(g, txt('チャンネル登録で、次の「なぜ？」も届きます', 'gothic', 38, INK), W / 2, 290, back(P(t, .45, .3))); put(g, txt('※発言は要旨です。出典は概要欄にのせています^^ゲーム画像：©Spike Chunsoft Co., Ltd.（公式ストアの画像より）^VOICEVOX：ずんだもん／四国めたん／青山龍星^立ち絵：坂本アヒル　音楽：魔王魂^効果音：効果音ラボ', 'round', 27, (84, 80, 92), None, 0, None, 1.4), W / 2, 520, 1, 0, P(t, .6, .3)); return g
B = {k: globals()[k] for k in 'beach say three title novel sell tower quiz jinro two kyoki p17 card matome comment end'.split()}
B.update(CT.BC)
