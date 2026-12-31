# 高品質版レンダラ：画面いっぱいの映像＋生きたキャラ＋図解（boards_*.py）。SCRIPT= WORK= BOARDS= [SHOTS=秒,..] [RANGE=a-b] [AUDIO=1]
import budoux
BP = budoux.load_default_japanese_parser()
import os, re, sys, json, wave, subprocess, importlib
from hqlib import *
SCRIPT, WK = os.environ['SCRIPT'][:-3], os.environ['WORK']; sys.path.insert(0, '.')
sc = importlib.import_module(SCRIPT); bd = importlib.import_module(os.environ.get('BOARDS', 'boards_os')); cv2.setNumThreads(1 if os.environ.get('RANGE') else 2)
D = json.load(open(f'{WK}/durs.json')); L = sc.L; GAP = getattr(sc, 'GAP', .2); SR = 48000
COL = {'Z': (120, 200, 60), 'M': (235, 90, 150), 'A': (150, 20, 36), 'B': (240, 110, 160), 'Q': (196, 150, 50), 'S': (196, 150, 50), 'N': (110, 120, 150), 'E': (120, 130, 190)}
NAME = {'Z': 'ずんだもん', 'M': '四国めたん', 'A': '声 A', 'B': '声 B', 'Q': '発言の要旨', 'S': '発言の要旨', 'N': 'ナレーション', 'E': '作中の言葉（要旨）'}
# ---- 時間割 ----
def g1(cs, k, d=None): return next((c[len(k) + 1:] for c in cs if c.startswith(k + ':')), d)
its = []; t = .12
for i, r in enumerate(L):
    cs = r[3:]; pre = float(g1(cs, 'pre', 0)); it = dict(i=i, who=r[0], ex=r[1], text=r[2], cs=cs, t0=t, vs=t + pre, dur=D[i]['dur'], mora=D[i]['mora']); its.append(it)
    t = it['vs'] + it['dur'] + (GAP if r[0] != 'T' else 0) + float(g1(cs, 'hold', 0)); it['t1'] = t
TOTAL = t + .3; NF = int(TOTAL * FPS); print('total', round(TOTAL, 1), 'frames', NF, flush=True)
def at(it, v): return it['vs'] + (it['dur'] + float(v[1:] or 0) if v[:1] == 'e' else float(v or 0))
# ---- 状態 ----
ex = {'Z': 'normal', 'M': 'normal'}; pos = 'normal'; bgs = []; poss = []; tele = []; fxs = []; mot = {'Z': [], 'M': []}
for it in its:
    cs = it['cs']; o = g1(cs, 'o')
    if it['who'] in 'ZM': ex[it['who']] = it['ex']
    if o: ex['M' if it['who'] == 'Z' else 'Z'] = o
    ex['Z'] = g1(cs, 'zx', ex['Z']); ex['M'] = g1(cs, 'mx', ex['M']); it['ez'], it['em'] = ex['Z'], ex['M']
    b = g1(cs, 'bg')
    if b: bgs.append(dict(t=it['t0'], a=b.split('|'), ev={}))
    for c in cs:
        k, _, v = c.partition(':')
        if k == 'ev': n, _, a = v.partition('@'); bgs[-1]['ev'][n] = at(it, a)
        elif k == 'pos': poss.append((it['t0'], v))
        elif k == 'telop': tele.append((it['t0'] + .2, it['t1'], v))
        elif k == 'fx': n, _, a = v.partition('@'); fxs.append((at(it, a), it['t1'], n))
        elif k in 'zm' and len(k) == 1: n, _, a = v.partition('@'); mot[k.upper()].append((at(it, a), n))
for a, b in zip(bgs, bgs[1:] + [dict(t=TOTAL + 1)]): a['e'] = b['t']
idx = np.zeros(NF, int)
for k, it in enumerate(its): idx[int(it['t0'] * FPS):] = k
bix = np.zeros(NF, int)
for k, b in enumerate(bgs): bix[int(round(b['t'] * FPS)):] = k
# ---- 口パク（母音の時刻から） ----
VM = {'a': 'o', 'o': 'o', 'e': 'h', 'i': 'h', 'u': 'h', 'A': 'h', 'I': 'c', 'U': 'c', 'E': 'h', 'O': 'h', 'N': 'c', 'cl': 'c', 'pau': 'c'}
mouth = np.full(NF, 'c')
for it in its:
    m = it['mora']
    for j, (ts, v, _) in enumerate(m):
        a = it['vs'] + ts; b = it['vs'] + (m[j + 1][0] if j + 1 < len(m) else it['dur'] - .1); f0, f1 = int(a * FPS), max(int(b * FPS), int(a * FPS) + 1); mouth[f0:f1] = VM.get(v, 'h')
        if f1 - f0 >= 5 and VM.get(v) == 'o': mouth[f1 - 2:f1] = 'h'
rng = np.random.default_rng(7); blinkZ = np.zeros(NF, bool); blinkM = np.zeros(NF, bool)
for bl in (blinkZ, blinkM):
    f = 40
    while f < NF: bl[f:f + 4] = True; f += int(rng.uniform(70, 150)); 
# ---- キャラ ----
SCH = {'Z': .66, 'M': .70}
ALIAS = {'Z': {'wow': 'happy', 'trouble': 'sad', 'smile': 'happy'}, 'M': {'hip': 'normal', 'smug': 'smile', 'happy': 'smile', 'think': 'serious', 'banzai': 'wow', 'scared': 'shock', 'cry': 'sad'}}
def chara(w, e, m, b):
    e = ALIAS[w].get(e, e)
    def mk():
        n = f"hq/{'zun' if w == 'Z' else 'met'}/{e}_{m}{b}.png"
        if not os.path.exists(n): n = f"hq/{'zun' if w == 'Z' else 'met'}/{e}_{m}0.png"
        a = cv2.imread(n, cv2.IMREAD_UNCHANGED)
        if w == 'M': a = a[:, ::-1].copy()
        return cv2.resize(a, None, fx=.95, fy=.95, interpolation=cv2.INTER_AREA)
    return memo(('ch', w, e, m, b), mk)
if hasattr(bd, 'C'): bd.C.RM = sys.modules[__name__]
bd.ZSPR['panic'] = chara('Z', 'panic', 'h', 0); bd.ZSPR['scared'] = chara('Z', 'scared', 'h', 0)
# 位置: (x, 頭の上のy, 倍率, 不透明)
PS = {'normal': dict(Z=(1712, 505, 1, 1), M=(214, 480, 1, 1)), 'hide': dict(Z=(1712, 1120, 1, 0), M=(214, 1120, 1, 0)), 'monly': dict(Z=(1712, 1120, 1, 0), M=(214, 480, 1, 1)), 'peek': dict(Z=(1740, 690, .86, 1), M=(186, 670, .86, 1)),
      'mclose': dict(Z=(1720, 560, .96, 1), M=(640, 130, 1.72, 1)), 'mstep': dict(Z=(1712, 520, 1, 1), M=(470, 330, 1.3, 1)), 'zrun': dict(Z=(1500, 505, 1, 1), M=(470, 330, 1.3, 1)), 'end': dict(Z=(1690, 470, 1.05, 1), M=(236, 440, 1.05, 1))}
PS.update(getattr(sc, 'PS', {})); poss.insert(0, (-1, 'hide'))
def place(w, ts):
    k = [i for i, (a, _) in enumerate(poss) if a <= ts]; j = k[-1]; a, n = poss[j]; q = PS[n][w]; p0 = PS[poss[j - 1][1]][w] if j else PS['hide'][w]
    e = eo((ts - a) / (.45 if n != 'mclose' else .3)); return [lerp(u, v, e) for u, v in zip(p0, q)], n, ts - a
def draw_char(g, w, f, it):
    ts = f / FPS; (x, y, s, al), pn, pt = place(w, ts)
    if al < .02: return
    talk = it['who'] == w and it['vs'] <= ts < it['vs'] + it['dur']; e = it['ez'] if w == 'Z' else it['em']; m = mouth[f] if talk else 'c'
    if w == 'Z' and e in ('panic', 'cry', 'shock', 'scared') and not talk: m = 'h'
    b = int((blinkZ if w == 'Z' else blinkM)[f]) if e not in ('scary', 'scary2', 'panic') else 0
    sp = chara(w, e, m, b); sx = sy = 1.; rot = 0.; ph = 0 if w == 'Z' else 1.7
    sy *= 1 + .008 * math.sin(ts * 2.3 + ph); y += 3 * math.sin(ts * 1.6 + ph)
    if talk and e not in ('scary', 'scary2'): y -= (3 if CALM else 5) * abs(math.sin(ts * (5 if CALM else 8.2))); rot += .7 * math.sin(ts * (2.5 if CALM else 4.1))
    since = ts - it['t0'];  # 表情が変わった瞬間にぷるんと動く
    if since < .3 and (it['i'] == 0 or its[it['i'] - 1]['ez' if w == 'Z' else 'em'] != e): q = math.sin(since / .3 * math.pi); sy *= 1 + .035 * q; sx *= 1 - .02 * q
    for a, n in mot[w]:
        d = ts - a
        if n == 'jump' and 0 <= d < .42: y -= 78 * math.sin(d / .42 * math.pi); sy *= 1 + .05 * math.sin(d / .42 * math.pi)
        if n == 'jump' and .42 <= d < .56: sy *= 1 - .05 * math.sin((d - .42) / .14 * math.pi)
        if n == 'shiver' and 0 <= d < 2.6: x += 4.5 * math.sin(ts * 58) * (1 - d / 2.6)
        if n == 'nod' and 0 <= d < .5: y += 16 * math.sin(d / .5 * math.pi); rot += 2.2 * math.sin(d / .5 * math.pi)
        if n == 'fall' and 0 <= d < 2.4: q = back(P(d, 0, .35)) if d < 1.7 else 1 - eo(P(d, 1.7, .5)); rot += 14 * q; y += 90 * q
    if pn == 'zrun' and w == 'Z' and pt > 1.15: x += 1500 * ((pt - 1.15) ** 2); rot += 8
    if it['who'] in 'ZM' and it['who'] != w and pn in ('normal', 'peek') and it['who'] != 'T': sp = memo(('dim', w, e, m, b), lambda: np.dstack([cv2.convertScaleAbs(sp[:, :, :3], alpha=.84), sp[:, :, 3]]))
    k = SCH[w] * s / .95; put(g, sp, x, y, k, rot, al, sx, sy, ay=0.)
    if e in ('shock', 'panic') and since < 1.2: put(g, txt('！', 'gothic', 110, YEL, INK, 12), x + (-150 if w == 'Z' else 170) * s, y + 40, back(P(since, .02, .25)) * (1 - P(since, .95, .2)), 12 if w == 'M' else -12)
    if e == 'think' and since < 1.6: put(g, txt('？', 'gothic', 100, YEL, INK, 12), x + (-150 if w == 'Z' else 170) * s, y + 40, back(P(since, .1, .25)) * (1 - P(since, 1.35, .2)), -10)
    if e in ('jito', 'angry') and w == 'M' and since < 1.6: put(g, memo('ang', lambda: anger()), x + 120 * s, y + 70, (1 + .12 * math.sin(ts * 14)) * s * back(P(since, 0, .2)))
def anger():
    s, c = surf(120, 120); c.translate(60, 60)
    for i in range(4): c.save(); c.rotate(i * math.pi / 2 + .2); c.move_to(12, -46); c.curve_to(10, -14, 14, -10, 46, -12); [(rgb(c, INK), c.set_line_width(22)), (rgb(c, (232, 40, 60)), c.set_line_width(12))]; c.set_line_cap(1); c.stroke(); c.restore()
    return arr(s)
# ---- 字幕 ----
SUBW, SUBH, SUBY, SUBPX = getattr(sc, 'SUB', (1150, 176, 866, 56))
PUNC = getattr(sc, 'NOPUNC', 0)  # 1=字幕に「、」「。」を出さない（声の間はそのまま）
HEADW = re.compile('([0-9]年|おお|さあ|ずんだもん|でも|しかも|そして|まず|あっ|えっ|ところが|すると|じゃあ|ただし|実は|さて|そう|もし|ちなみに|ほら|正解は|ヒントは|それとも|うーん|こうして|とうとう|今すぐ|[ABC])$')
def strip_punc(s):  # [(字, 色)] → 「、」は消す（つなぎ言葉の後だけ、すき間）、文の切れ目の「。」はすき間
    o = []; raw = ''.join(c for c, _ in s)
    for j, (c, k) in enumerate(s):
        if c == '、':
            if HEADW.search(raw[:j]) and o: o.append(('\u2005', k))
        elif c == '。':
            if j + 1 < len(raw) and o and o[-1][0] not in '…': o.append(('\u2003', k))
        else: o.append((c, k))
    while o and o[-1][0] in '\u2005\u2003': o.pop()
    while o and o[0][0] in '\u2005\u2003': o.pop(0)
    return o
def cw(f, c, px): return px * .34 if c == '\u2005' else px * .7 if c == '\u2003' else f.getlength(c)
def subtitle(it):
    def mk():
        px = SUBPX; s = segs(it['text']); lim = SUBW - 60; cl_ = strip_punc if PUNC else (lambda q: q)
        while True:
            f = F('maru', px); ln = lambda q: sum(cw(f, c, px) for c, _ in cl_(q)); lines = [s]
            if '^' in it['text']:
                lines = [[]]
                for q in s: lines.append([]) if q[0] == '^' else lines[-1].append(q)
                if max(map(ln, lines)) > lim: lines = None
            elif ln(s) > lim - 10:
                raw = ''.join(c for c, _ in s); cuts = np.cumsum([len(x) for x in BP.parse(raw)])[:-1]; tot = ln(s); best = None
                for j in cuts:
                    c, nx = raw[j - 1], raw[j]
                    if nx in '、。！？」』）…ー〜' or c in '「『（': continue
                    dep = raw[:j].count('「') - raw[:j].count('」') + raw[:j].count('『') - raw[:j].count('』'); a = ln(s[:j])
                    if max(a, tot - a) <= lim: v = abs(a / tot - .5) * .8 + (0 if c in '。！？' else .03 if c in '、…' else .14) + (.12 if dep else 0); best = min(best, (v, j)) if best else (v, j)
                lines = [s[:best[1]], s[best[1]:]] if best else None
            if lines: break
            px -= 2
        lines = [cl_(l) for l in lines]
        bw = SUBW; bh = SUBH; c0 = COL[it['who']]
        T0 = getattr(sc, 'TAGY', 34); im = Image.new('RGBA', (bw, bh + T0), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((3, T0, bw - 4, bh + T0 - 4), 26, fill=(14, 12, 20, 232), outline=(*c0, 255), width=5)
        nf = F('round', 32 if T0 == 34 else 28); nm = NAME[it['who']]; w = nf.getlength(nm); d.rounded_rectangle((34, 8, 34 + w + 44, 60) if T0 == 34 else (30, 6, 30 + w + 36, 52), 16, fill=(*c0, 255)); d.text((56, 9) if T0 == 34 else (48, 7), nm, font=nf, fill=WHITE)
        lh = int(px * 1.26); y = T0 + (bh - 2 - lh * len(lines)) / 2 - ((7 if len(lines) == 2 else 3) if T0 == 34 else 2)
        for l in lines:
            x = (bw - sum(cw(f, c, px) for c, _ in l)) / 2
            for ch, k in l:
                if ch not in '\u2005\u2003': d.text((x, y), ch, font=f, fill=EC[k], stroke_width=0)
                x += cw(f, ch, px)
            y += lh
        return bgra(im)
    return memo(('sub', it['i']), mk)
# ---- 背景 ----
def src(p):
    def mk():
        a = cv2.imread(p); h, w = a.shape[:2]; s = max(W / w, H / h); return a if s == 1 else cv2.resize(a, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_CUBIC)
    return memo(('src', p), mk)
FADE = shape('subfade', W, 420, lambda c: [(c.rectangle(0, y, W, 6), rgb(c, (8, 6, 12), .78 * (y / 420) ** 1.3), c.fill()) for y in range(0, 420, 6)])
def img_bg(b, ts):
    p, cap, cam = b['a'][1:4]; q0, q1 = [list(map(float, x.split(','))) for x in cam.split('>')]; k = (ts - b['t']) / (b['e'] - b['t']); k = .55 * eio(k) + .45 * k; cx, cy, z = [lerp(u, v, k) for u, v in zip(q0, q1)]
    z *= 1 + .06 * (1 - eo((ts - b['t']) / .35)); a = src(p); h, w = a.shape[:2]; z = max(z, 1.001); vw, vh = W / z, H / z; x = cl(cx * w - vw / 2, 0, w - vw); y = cl(cy * h - vh / 2, 0, h - vh)
    g = cv2.warpAffine(a, np.float32([[z, 0, -x * z], [0, z, -y * z]]), (W, H), flags=cv2.INTER_LINEAR); blend(g, FADE, 0, H - 420)
    if getattr(sc, 'SMALLCAP', 0): blend(g, txt(cap + '　' + sc.COPYR, 'round', 22, (236, 238, 246), INK, 5), 8, -6); return g
    s = txt(cap, 'round', 24, (236, 238, 246), INK, 4); blend(g, shape('cap', W, 78, lambda c: (c.rectangle(0, 0, W, 78), rgb(c, (8, 8, 14), .5), c.fill())), 0, 0); blend(g, s, 14, -2); r = txt(sc.COPYR, 'round', 24, WHITE, INK, 4); blend(g, r, 14, 28); return g
def room(b, ts):
    ng = b['a'][1] == 'night'
    def mk():
        s, c = surf(W, H); wall = (250, 226, 196) if not ng else (60, 56, 92); rgb(c, wall); c.paint()
        for i in range(0, W, 120): c.rectangle(i, 0, 60, 760); fill(c, (255, 236, 210) if not ng else (68, 64, 102))
        c.rectangle(0, 740, W, 340); fill(c, (206, 150, 104) if not ng else (62, 48, 66)); c.rectangle(0, 728, W, 22); fill(c, (160, 104, 70) if not ng else (44, 34, 52))
        for i in range(-2, 12): c.move_to(i * 220 + 200, 750); c.line_to(i * 260 - 160, H); rgb(c, (176, 122, 82) if not ng else (48, 36, 54)); c.set_line_width(5); c.stroke()
        rrect(c, 720, 110, 480, 380, 14); fill(c, (150, 214, 246) if not ng else (20, 22, 54), 1, (150, 98, 66), 18)
        if ng: c.arc(1080, 210, 44, 0, 7); fill(c, (255, 240, 180)); [(c.arc(x, y, 4, 0, 7), fill(c, WHITE)) for x, y in ((800, 180), (870, 260), (930, 170), (980, 330), (820, 380), (1130, 400))]
        else: [(c.arc(x, y, r, 0, 7), fill(c, WHITE, .95)) for x, y, r in ((830, 230, 34), (872, 214, 46), (918, 232, 34), (1050, 320, 26), (1084, 308, 36), (1120, 322, 26))]
        c.rectangle(952, 110, 14, 380); fill(c, (150, 98, 66)); c.rectangle(720, 292, 480, 12); fill(c, (150, 98, 66))
        for sg, x in ((1, 690), (-1, 1230)): c.move_to(x, 90); c.curve_to(x + sg * 130, 200, x + sg * 40, 380, x + sg * 14, 540); c.line_to(x - sg * 40, 540); c.line_to(x - sg * 40, 90); c.close_path(); fill(c, (240, 130, 130) if not ng else (110, 64, 96), 1, (120, 60, 60), 6)
        c.rectangle(330, 330, 330, 22); fill(c, (150, 98, 66), 1, (90, 56, 36), 5)
        for x, col in ((370, (110, 190, 120)), (440, (240, 170, 90))): rrect(c, x, 262, 48, 68, 10); fill(c, col, 1, (70, 50, 40), 5)
        rrect(c, 1330, 300, 210, 210, 105); fill(c, WHITE, 1, (110, 76, 54), 12)
        for a in range(12): c.arc(1435 + 82 * math.sin(a * math.pi / 6), 405 - 82 * math.cos(a * math.pi / 6), 6, 0, 7); fill(c, INK)
        rrect(c, 560, 690, 800, 46, 20); fill(c, (176, 112, 70), 1, (96, 58, 36), 8)
        for x in (640, 1240): c.rectangle(x, 736, 40, 150); fill(c, (150, 94, 58), 1, (96, 58, 36), 7)
        a = arr(s)[:, :, :3].copy(); return vig(a, .35 if not ng else .6)
    g = memo(('room', ng), mk).copy()
    for ln, a0, sp, w in ((46, 1.6, .002, 9), (68, .9, .03, 6)): a = a0 + ts * sp; x, y = 1435 + ln * math.sin(a), 405 - ln * math.cos(a); cv2.line(g, (1435, 405), (int(x), int(y)), INK[::-1], w, cv2.LINE_AA)
    if not ng and 'shard' in b['ev']:  # 机の下に、割れたかけら
        q = ts - b['ev']['shard']
        if q > 0:
            for i, (x, y, r) in enumerate(((1330, 812, 20), (1392, 830, -35), (1450, 806, 70))): put(g, shard(i), x, y, back(P(q, .06 * i, .25)), r)
            put(g, txt('カチャ…', 'pop', 60, WHITE, INK, 10), 1390, 735, back(P(q, .25, .3)) * (1 - P(q, 2.6, .2)), -6)
    return g
def shard(i):
    def f(c): poly(c, [[(10, 60), (40, 8), (92, 30), (76, 84)], [(8, 20), (70, 10), (90, 70), (40, 88)], [(14, 40), (60, 6), (94, 50), (50, 92)]][i]); fill(c, (255, 190, 206), 1, INK, 7); (i == 1) and (c.arc(50, 48, 13, 0, 7), fill(c, (236, 84, 120)))
    return shape(('shard', i), 104, 100, f)
def mug(broken):  # 自作のマグカップ（broken=ずんだもちでくっつけた）
    def f(c):
        c.arc(236, 130, 44, 0, 7); rgb(c, INK); c.set_line_width(34); c.stroke_preserve(); rgb(c, (255, 190, 206)); c.set_line_width(20); c.stroke()
        rrect(c, 40, 40, 190, 200, 26); fill(c, (255, 190, 206), 1, INK, 9); c.move_to(135, 180); c.curve_to(70, 130, 96, 84, 135, 116); c.curve_to(174, 84, 200, 130, 135, 180); fill(c, (236, 84, 120))
        if broken:
            for w, col in ((34, INK), (22, (150, 206, 96))): c.move_to(52, 90); [c.line_to(x, y) for x, y in ((96, 124), (84, 160), (140, 150), (176, 206), (222, 190))]; rgb(c, col); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1); c.stroke()
            for x, y in ((96, 124), (140, 150), (176, 206)): c.arc(x, y, 15, 0, 7); fill(c, (170, 222, 112))
    return shape(('mug', broken), 300, 270, f)
CONV = lambda b, ts: bd.B[b['a'][1]](ts - b['t'], {k: ts - v for k, v in b['ev'].items() if ts >= v}, '|'.join(b['a'][2:]))
def backdrop(k, ts):
    b = bgs[k]; kd = b['a'][0]; g = img_bg(b, ts) if kd == 'img' else room(b, ts) if kd == 'room' else CONV(b, ts); return g
def sunray(ts):
    return memo(('rage', int(ts * 12) % 3), lambda: rage(int(ts * 12) % 3))
def rage(s):
    r = np.random.default_rng(s); su, c = surf(W, H); c.translate(W / 2, 460)
    for i in range(90): a = r.uniform(0, 6.283); R0 = r.uniform(520, 820); w = r.uniform(.006, .022); poly(c, [(R0 * math.cos(a), R0 * .7 * math.sin(a)), (1500 * math.cos(a - w), 1500 * math.sin(a - w)), (1500 * math.cos(a + w), 1500 * math.sin(a + w))]); fill(c, (30, 0, 6), .85)
    return arr(su)
def frame(f):
    if hasattr(bd, 'C'): bd.C.FR = f
    ts = f / FPS; it = its[idx[f]]; k = bix[f]; b = bgs[k]; g = backdrop(k, ts); d = ts - b['t']; CTs = b['a'][1][:2] == 'ct' or k and bgs[k - 1]['a'][1][:2] == 'ct'
    if CTs or k and b['a'][1] == bgs[k - 1]['a'][1] == 'trz': pass
    elif k and d < .2 and b['a'][0] != 'board' or (k and d < .2 and b['a'][1] not in ('exp_b', 'quote', 'press', 'say')):  # 場面転換：横にすべる
        p = eo(d / .2); o = backdrop(k - 1, bgs[k]['t'] - 1e-3); x = int(W * (1 - p)); n = np.empty_like(g); n[:, x:] = g[:, :W - x]; n[:, :x] = o[:, W - x:] if x else o[:, :0]; g = n
    cold = next((ts - a for a, e, n in fxs if n in ('cold', 'clock') and a - .6 <= ts < e), None)
    if cold is not None: q = eo((cold + .6) / .6); gr = cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); g = cv2.addWeighted(g, 1 - .8 * q, cv2.multiply(gr, np.full_like(gr, 1) * 1, scale=1.), .8 * q, 0); g = vig(cv2.convertScaleAbs(g, alpha=1 - .42 * q), .85)
    rg = next((ts - a for a, e, n in fxs if n == 'rage' and a <= ts < e), None)
    if rg is not None: g = tint(g, (236, 40, 40), .45); blend(g, sunray(ts), 0, 0, cl(rg * 6))
    for a, e, v in tele:
        if a <= ts < e: put(g, txt(v, 'gothic', 92, WHITE, RED, 18, (0, 0, 0)), W / 2, 700, back((ts - a) / .35) * (1 - P(ts, e - .2, .2)), -2)
    quiet = it['who'] in 'ZM' and place('M', ts)[1] == 'mclose'
    if quiet: draw_char(g, 'Z', f, it); draw_char(g, 'M', f, it)
    else: draw_char(g, 'M', f, it); draw_char(g, 'Z', f, it)
    mg = next(((ts - a) for a, e, n in fxs if n == 'mug' and a <= ts < e + 1.2), None)
    if mg is not None: put(g, bubble(620, 520, WHITE, INK, 60, .86), 880, 360, back(mg / .35)); put(g, mug(True), 880, 290, 1.25 * back(mg / .4), 3 * math.sin(ts * 6)); put(g, txt('ずんだもち補修', 'pop', 54, GREEN, INK, 8), 880, 500, back(P(mg, .25, .3)))
    if it['text'] and ts >= it['vs'] - .12 and 'nosub:1' not in it['cs']: e = eo((ts - it['vs'] + .12) / .14); blend(g, subtitle(it), (W - SUBW) / 2, SUBY + 22 * (1 - e), e)
    sh = 0
    if rg is not None: sh = 16 * (1 - cl(rg / 1.4)) + 3
    if sh: g = cv2.warpAffine(g, np.float32([[1.02, 0, -19 + sh * math.sin(ts * 71)], [0, 1.02, -11 + sh * .7 * math.sin(ts * 83)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    if ts > TOTAL - .9: g = dark(g, cl((TOTAL - ts) / .9))
    return g
# ---- 音 ----
def mp3(p, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'], capture_output=True); return np.frombuffer(r.stdout, np.float32).reshape(-1, ch)
def audio(path):
    N = int(TOTAL * SR); vo, se, bg = (np.zeros((N, 2), np.float32) for _ in range(3)); c_ = {}; duckmap = np.zeros(N, np.float32)
    pan = {'Z': (.88, 1.), 'M': (1., .88)}
    for it in its:
        if it['who'] == 'T' or not it['text']: continue
        with wave.open(f"{WK}/voice/{it['i']:03d}.wav") as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        r = np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)) if (np.abs(a) > .01).any() else .1; tgt = .105 if g1(it['cs'], 'v') == 'quiet' else .15 if g1(it['cs'], 'v') == 'rage' else .125; a = a * min(tgt / r, 3)
        s = int(it['vs'] * SR); a = a[:N - s]
        if it['who'] == 'A': 
            for dl, gn in ((.11, .3), (.23, .18), (.37, .1)): q = int(dl * SR); n = min(len(a), N - s - q); vo[s + q:s + q + n] += (a[:n] * gn)[:, None]
        L_, R_ = pan.get(it['who'], (1, 1)); vo[s:s + len(a), 0] += a * L_; vo[s:s + len(a), 1] += a * R_; duckmap[max(0, s - int(.12 * SR)):s + len(a) + int(.18 * SR)] = 1
    cur, seg = None, []
    for it in its:
        b = g1(it['cs'], 'bgm')
        if b: seg.append((it['t0'], None if b == 'stop' else b))
        for c in it['cs']:
            if c.startswith('se:'):
                q = c[3:].split('@'); n = q[0]
                if n not in c_: c_[n] = mp3(f'se/{n}.mp3')
                a = c_[n] * {'drumroll': .3, 'horror': .26, 'fanfare': .3, 'jajean': .3, 'bomb': .34, 'doon': .42, 'press': .46, 'motor': .07}.get(n, .62 if n.startswith('own28') else .33)
                if len(q) > 2: a = a[:int(float(q[2]) * SR)].copy(); k = min(len(a), int(.25 * SR)); a[-k:] *= np.linspace(1, 0, k)[:, None]
                s = max(0, int(at(it, q[1] if len(q) > 1 else '0') * SR)); a = a[:N - s]; se[s:s + len(a)] += a
        if any(c.startswith('fx:clock') for c in it['cs']):  # 時計の音（自作）
            x = it['t0']; j = 0
            while x < it['t1'] - .2: n = int(.05 * SR); tt = np.arange(n) / SR; a = np.sin(2 * np.pi * (2300 if j % 2 else 1900) * tt) * np.exp(-tt * 130) * .22; s = int(x * SR); se[s:s + n] += a[:, None].astype(np.float32); x += .62; j += 1
    seg.append((TOTAL, None))
    for (a, b), (e, _) in zip(seg, seg[1:]):
        if not b: continue
        m = mp3(sc.BGMF[b]); own = 'own_' in sc.BGMF[b]; m = m if own else m[np.argmax(np.abs(m).max(1) > .02):]; r = np.sqrt(np.mean(m[:SR * 40] ** 2)); solo = b in ('heavy', 'fun'); fo = .35 if solo else .5; s = int(a * SR); n = min(N - s, int((e - a + fo) * SR)); x = np.tile(m, (n // len(m) + 1, 1))[:n] * (getattr(sc, 'SOLOV', .118) if solo else getattr(sc, 'BGVS', {}).get(b, getattr(sc, 'BGV', .062))) / r; ev = np.ones(n, np.float32); k = int(.004 * SR) if own else int(.4 * SR); k = min(k, n // 3); ev[:k] = np.linspace(0, 1, k); k2 = min(int(fo * SR), n // 3); ev[-k2:] = np.linspace(1, 0, k2); bg[s:s + n] += x * ev[:, None]
    w = int(.18 * SR); dk = np.convolve(duckmap, np.ones(w, np.float32) / w, 'same'); bg *= (1 - getattr(sc, 'DUCK', .52) * dk)[:, None]
    mix = np.tanh((vo * 1.25 + se + bg) * 1.05) * .95; k = int(.8 * SR); mix[-k:] *= np.linspace(1, 0, k)[:, None]
    with wave.open(path, 'wb') as w_: w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
if __name__ == '__main__':
    if os.environ.get('TL'):
        for it in its: print(f"{it['t0']:7.2f} {it['who']} {it['text'][:44]}")
        sys.exit()
    if os.environ.get('SHOTS'):
        os.makedirs(f'{WK}/prev', exist_ok=True); import time
        for s in os.environ['SHOTS'].split(','):
            q = float(s[1:]) if s[0] != 'i' else its[int(s[1:].split('+')[0])]['vs'] + (float(s.split('+')[1]) if '+' in s else its[int(s[1:].split('+')[0])]['dur'] * .7); a = time.time(); cv2.imwrite(f'{WK}/prev/{s}.jpg', frame(min(NF - 1, int(q * FPS))), [1, 90])
        sys.exit()
    if os.environ.get('AUDIO') or not os.environ.get('RANGE'): audio(f'{WK}/mix.wav'); print('audio ok', flush=True)
    if os.environ.get('AUDIO'): sys.exit()
    a, b = map(int, os.environ['RANGE'].split('-')) if os.environ.get('RANGE') else (0, NF); b = min(b, NF); out = f'{WK}/v_{a:06d}.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '18', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', out], stdin=subprocess.PIPE)
    import time; t0 = time.time()
    for f in range(a, b):
        p.stdin.write(frame(f).tobytes())
        if (f - a) % 600 == 0: print(f, '/', b, round(time.time() - t0), 's', flush=True)
    p.stdin.close(); p.wait(); os.rename(out, out.replace('.part', '')); print('done', round(time.time() - t0), 's')
