# ダンガンロンパ「裁判の前の曲は、もとは"おしおき"の曲」ショート。同じ曲のまま、場面だけを変える。エレベーターの扉・『千本ノック』（原作のおしおきがモデル）は自作の絵
from boards_28s import *
import boards_28s as b8, wave, json
B8 = b8.B; MO = (150, 214, 84)
def env_():
    def mk():
        w = wave.open('bgm/own_organ31.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).mean(1) / 32768.; k = w.getframerate() // FPS; a = a[:len(a) // k * k].reshape(-1, k); r = np.sqrt((a ** 2).mean(1)); return r / r.max()
    return memo('env30', mk)
def songbar(g, t, y=1560, lab='♪ この曲', col=R3, a=1.):  # 曲の動き
    f = int(t * FPS); e = env_(); lv = float(e[f]) if 0 <= f < len(e) else 0
    band(g, y - 150, y + 150, 36, BLK, .92 * a); stripes(g, y + 150, y + 176, 36, PK)
    for i in range(16): h = int((16 + 190 * lv) * (.35 + .65 * abs(math.sin(i * 1.9 + t * 7)))); x = 520 + i * 34; yy = y - int((x - 540) * .033); cv2.rectangle(g, (x, yy - h // 2), (x + 20, yy + h // 2), col[::-1], -1)
    put(g, txt(lab, 'gothic', 104, WHITE, INK, 12), 280, y + 6, 1 + .05 * lv, -1.9); put(g, txt('※曲と場面は 自作の再現です', 'round', 30, (230, 230, 240), INK, 5), 20, 1846, ax=0)

def gloom(g, k=.62):  # まわりを暗く、少し赤く
    m = memo(('gl30', k), lambda: (lambda y, x: np.clip(1.12 - k * ((x - 540) ** 2 / 760 ** 2 + (y - 900) ** 2 / 1150 ** 2), .25, 1.05)[:, :, None] * np.array((.86, .80, 1.08)))(*np.mgrid[0:VH, 0:VW]).astype(np.float32)); return np.clip(g * m, 0, 255).astype(np.uint8)
H31 = json.load(open('hits31.json')); HT, STOP, BOOM = H31['H'], H31['STOP'], H31['BOOM']
def hitn(t): return sum(1 for h in HT if h <= t + 1e-6)
def since(t): n = hitn(t); return t - HT[n - 1] if n else 9.
# ---------- ① エレベーター（自作）：中から見た、大きな両開きの扉。止まる → チーン → 左右に開く → 法廷 ----------
DX0, DX1, DY0, DY1 = 130, 950, 560, 1500   # 扉の口
FL = ('1F', 'B1', 'B2', 'B3', 'B4', '裁判場')
def panel(side):  # 扉1まい（0=左 1=右）
    def f(c):
        w, h = 410, DY1 - DY0; gr = cairo.LinearGradient(0, 0, w, 0); a, b = ((.30, .27, .36), (.52, .49, .60)); a, b = (a, b) if side == 0 else (b, a); gr.add_color_stop_rgb(0, *a); gr.add_color_stop_rgb(1, *b); c.rectangle(0, 0, w, h); c.set_source(gr); c.fill()
        c.rectangle(5, 5, w - 10, h - 10); rgb(c, INK); c.set_line_width(10); c.stroke()
        for y, hh in ((70, 300), (560, 310)): rrect(c, 60, y, w - 150, hh, 16) if side == 0 else rrect(c, 90, y, w - 150, hh, 16); fill(c, (66, 58, 84), 1, INK, 7)
        x = w - 54 if side == 0 else 0; c.save(); c.rectangle(x, 0, 54, h); c.clip(); c.rectangle(x, 0, 54, h); fill(c, YEL)
        for q in range(-2, 24): poly(c, [(x, q * 60), (x + 54, q * 60 - 54), (x + 54, q * 60 - 24), (x, q * 60 + 30)]); fill(c, INK)
        c.restore(); c.rectangle(x, 0, 54, h); rgb(c, INK); c.set_line_width(7); c.stroke()
    return shape(('pan31', side), 410, DY1 - DY0, f)
def wall31():  # 扉の口があいた、かべ
    def f(c):
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(0, 0, VW, VH); c.rectangle(DX0, DY0, DX1 - DX0, DY1 - DY0); fill(c, (62, 30, 50)); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for x in (0, 1000): [(rrect(c, x + 10, y, 60, 330, 10), fill(c, (84, 42, 66), 1, INK, 6)) for y in (600, 960)]
        c.rectangle(DX0 - 26, DY0 - 26, DX1 - DX0 + 52, DY1 - DY0 + 30); rgb(c, (214, 164, 90)); c.set_line_width(26); c.stroke(); c.rectangle(DX0 - 42, DY0 - 42, DX1 - DX0 + 84, DY1 - DY0 + 60); rgb(c, INK); c.set_line_width(7); c.stroke()
        c.rectangle(0, DY1, VW, VH); fill(c, (40, 24, 40)); c.rectangle(0, DY1, VW, 16); fill(c, (214, 164, 90))
        for q in range(-6, 7): c.move_to(540 + q * 90, DY1 + 16); c.line_to(540 + q * 260, VH); rgb(c, (62, 40, 60)); c.set_line_width(5); c.stroke()
    return shape('wall31', VW, VH, f)
def beam31():  # 開いた扉からもれる光（床と空中）
    def f(c):
        gr = cairo.LinearGradient(0, DY1, 0, VH); gr.add_color_stop_rgba(0, 1, .80, .55, .62); gr.add_color_stop_rgba(1, 1, .55, .5, 0); poly(c, [(DX0, DY1), (DX1, DY1), (1360, VH), (-280, VH)]); c.set_source(gr); c.fill()
    return shape('beam31', VW, VH, f)
def ctel(t, ev, arg):
    ts = TS(); end = arg == 'end'; mv = end or t < STOP; op = -1 if end else t - BOOM; n = hitn(t); k = since(t); q = eio(P(op, .02, .95)) if op >= 0 else 0; g = np.zeros((VH, VW, 3), np.uint8)
    prog = min(1., t / STOP) if not end else .35 + .1 * t; shk = (7 * math.exp(-k * 9) * math.sin(ts * 60) + 2.2 * math.sin(ts * 31)) if mv else 0
    dw, dh = DX1 - DX0, DY1 - DY0
    if q > 0:  # 扉のむこう：法廷
        c_ = court(ts, 0, 1.12, '', 'normal', 'normal', C.around(2.2 - .2 * eo(P(op, 0, 2)), 3.4, 2.1, 1.2, 0, -4, .9, 10)); g[DY0:DY1, DX0:DX1] = cv2.resize(c_[330:330 + int(1080 * dh / dw)], (dw, dh), interpolation=cv2.INTER_AREA)
    d = int(372 * q)
    for i, x in ((0, DX0 - d), (1, DX0 + 410 + d)):
        pn = panel(i).copy(); 
        blend(g, pn, x, DY0)
        if mv:  # 小窓：上へ流れる光で、下りているのが分かる
            for y in range(-1, 3): yy = DY0 + 90 + ((y * 330 - ts * 760) % 660); [cv2.rectangle(g, (x + (78 if i == 0 else 108), int(max(DY0 + a, min(DY0 + b, yy)))), (x + (302 if i == 0 else 332), int(max(DY0 + a, min(DY0 + b, yy + 70)))), (104, 168, 236), -1) for a, b in ((84, 356), (574, 856))]
    if 0 <= op and q < .98:  # すきまの光
        w = max(5, 2 * d); gl = memo('gl31', lambda: cv2.GaussianBlur(np.dstack([np.full((1100, 420, 3), (190, 235, 255), np.uint8), np.where(np.abs(np.mgrid[0:1100, 0:420][1] - 210) < 46, 255, 0).astype(np.uint8)]), (0, 0), 42)); blend(g, gl, 330, DY0 - 60, .95 * (1 - q)); cv2.rectangle(g, (540 - w // 2, DY0), (540 + w // 2, DY1), (225, 245, 255), -1) if w < 40 else None
    elif not end and t >= STOP and op < 0: cv2.line(g, (540, DY0), (540, DY1), (170, 225, 255), 5)
    if mv: g = cv2.convertScaleAbs(g, alpha=.86 + .14 * math.exp(-k * 4))
    blend(g, wall31(), 0, 0)
    if q > 0: blend(g, beam31(), 0, 0, q)
    # 階の表示：1F → 裁判場
    on = min(4, int(prog * 5)) if mv else 5; blend(g, shape('fl31', 1000, 190, lambda c: (rrect(c, 8, 8, 984, 174, 30), fill(c, BLK, 1, (214, 164, 90), 12))), 40, 286)
    for i, s in enumerate(FL): x = (138, 280, 422, 564, 706, 890)[i]; lit = i == on; put(g, shape(('flc', i, lit), 230, 130, lambda c, i=i, lit=lit: (rrect(c, (52, 8)[i == 5], 14, (126, 214)[i == 5], 102, 18), fill(c, ((220, 30, 60) if i == 5 else YEL) if lit else (48, 42, 60)))), x, 381, 1 + (.10 * math.exp(-(k if mv else max(0, t - STOP)) * 6) if lit else 0)); put(g, txt(s, 'gothic', 60 if i < 5 else 58, (WHITE if i == 5 else INK) if lit else (130, 124, 146)), x, 381)
    M = np.float32([[1, 0, 0], [0, 1, shk]]); g = cv2.warpAffine(g, M, (VW, VH), borderMode=cv2.BORDER_REPLICATE) if abs(shk) > .5 else g
    zz = eio(P(op, .75, 1.1)) if op >= 0 else 0
    if zz > 0: z = 1 + .42 * zz; g = cv2.warpAffine(g, np.float32([[z, 0, 540 - 540 * z], [0, z, 1000 - 1000 * z]]), (VW, VH), flags=cv2.INTER_LINEAR)
    ex = 'panic' if end else 'scared' if op < .5 else 'shock'; lean = 1.4 * math.sin(ts * 1.9); off = 260 * zz
    stand(g, 'M', 'jito' if end else 'serious', 205 - off, 850 + shk, .80, -lean * .5); stand(g, 'Z', ex, 880 + off, 905 + shk, .78, lean)
    if mv and not end: g = gloom(g, .5); [put(g, txt('▼', 'gothic', 74, (255, 90, 90), INK, 10), x, 500 + 20 * ((ts * 2.2) % 1), 1, 0, 1 - .6 * ((ts * 2.2) % 1)) for x in (64, 1016)]
    if not end and t >= STOP:
        if op < .5: put(g, txt('チーン', 'gothic', 150, YEL, INK, 24, (0, 0, 0)), 540, 640, back(P(t, STOP + .02, .16)), -5, 1 - P(op, .3, .2))
        if 0 <= op < 1.25: [put(g, txt('ゴゴゴ', 'gothic', 104, WHITE, INK, 20), 540 + s * (250 + d * .5) + 5 * math.sin(ts * 70 + s), 790, 1, 8 * s, 1 - P(op, .95, .25)) for s in (-1, 1)]
        if op > .95: slam(g, txt('学級裁判', 'mincho', 236, WHITE, (170, 10, 40), 38, (0, 0, 0)), VW / 2, 760, P(op, .95, .2), -6)
    hdr(g, 'もう 乗れない…' if end else 'この曲 おぼえてね', back(P(t + .2, 0, .2)), WHITE if end else YEL, 104)
    if not end and not cur()['text']: songbar(g, t, 1665); put(g, txt('場面1  裁判の前', 'gothic', 62, YEL, INK, 10), 40, 1476, 1, -1.9, ax=0)
    return g
# ---------- つなぎ：曲は同じ、場面だけ変える ----------
def ctsame(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 1.2, .5); hdr(g, '次は…', back(P(t + .1, 0, .2)))
    for i, (s, v, c) in enumerate((('曲', 'さっきと 同じ', R3), ('場面', 'ちがう！', YEL))):
        q = back(P(t, .12, .22)) if i == 0 else back(P(a, 0, .22)) if a >= 0 else 0; y = 560 + i * 400; put(g, shape(('sm30', i), 980, 330, lambda k: (rrect(k, 10, 10, 960, 310, 40), fill(k, BLK, .95, c, 16), rrect(k, 34, 34, 300, 262, 26), fill(k, c))), VW / 2, y, q, -2.4 + 4 * i); put(g, txt(s, 'gothic', 150 if i == 0 else 118, INK), 246, y + (10 if i == 0 else 0), q, -2.4 + 4 * i); put(g, txt(v, 'gothic', 90 if i == 0 else 128, WHITE), 688, y, q, -2.4 + 4 * i)
    return g

# ---------- ② おしおき『千本ノック』（原作のおしおきがモデル。絵は自作） ----------
ZX, ZY = 560, 1075   # ずんだもんの足もと
AIM = [(-205, -470), (215, -560), (-190, -250), (205, -330), (0, -735), (-215, -610), (210, -160), (-150, -700), (160, -690), (-225, -360), (228, -440), (-200, -130), (-235, -520), (232, -250), (-90, -760), (95, -755)]
rs31 = np.random.default_rng(31); EXT = [(float(a), float(b), float(4.2 + 1.76 * c ** .55)) for a, b, c in zip(rs31.uniform(-430, 430, 120), rs31.uniform(-860, -60, 120), np.linspace(0, 1, 120)) if not (-175 < a < 175 and b > -725)]
def ballimg(r): return shape(('ball31', r), 2 * r + 14, 2 * r + 14, lambda c: (c.arc(r + 7, r + 7, r, 0, 7), fill(c, (246, 242, 232), 1, INK, max(4, r // 9)), rgb(c, (214, 40, 50)), c.set_line_width(max(3, r // 14)), c.arc(r + 7 - r * 1.25, r + 7, r * .95, -.75, .75), c.stroke(), c.arc(r + 7 + r * 1.25, r + 7, r * .95, math.pi - .75, math.pi + .75), c.stroke()))
def park():  # 夜の球場：うしろの金あみ、照明
    def f(c):
        gr = cairo.LinearGradient(0, 0, 0, 1130); gr.add_color_stop_rgb(0, .05, .02, .08); gr.add_color_stop_rgb(1, .46, .06, .14); c.set_source(gr); c.paint()
        for x in (150, 930): poly(c, [(x - 60, 330), (x + 60, 330), (x + (420 if x < 500 else 90), 1130), (x - (90 if x < 500 else 420), 1130)]); fill(c, (255, 220, 170), .10); rrect(c, x - 120, 250, 240, 120, 14); fill(c, (50, 36, 56), 1, INK, 8); [(c.arc(x - 78 + 52 * i, 284 + 52 * j, 19, 0, 7), fill(c, (255, 244, 206))) for i in range(4) for j in range(2)]
        rgb(c, (150, 120, 140)); c.set_line_width(4)
        for i in range(-20, 42): c.move_to(i * 54, 400); c.line_to(i * 54 + 730, 1130); c.move_to(i * 54, 400); c.line_to(i * 54 - 730, 1130)
        c.stroke(); [(c.rectangle(x, 380, 22, 760), fill(c, (90, 74, 92), 1, INK, 6)) for x in (20, 340, 720, 1038)]; c.rectangle(0, 384, VW, 20); fill(c, (90, 74, 92), 1, INK, 6)
        gr = cairo.LinearGradient(0, 1080, 0, VH); gr.add_color_stop_rgb(0, .36, .17, .12); gr.add_color_stop_rgb(1, .12, .05, .06); c.rectangle(0, 1090, VW, VH); c.set_source(gr); c.fill(); c.rectangle(0, 1088, VW, 8); fill(c, INK)
        c.save(); c.translate(ZX, 1100); c.scale(1, .16); c.arc(0, 0, 330, 0, 7); c.restore(); fill(c, (150, 84, 54), 1, INK, 8)
    return memo('park31', lambda: shape('park31s', VW, VH, f)[:, :, :3].copy()).copy()
def machine(rec, ts):  # 手前のピッチングマシン（うしろ姿）。砲口は、まっすぐずんだもんへ
    def f(c):
        poly(c, [(250, 400), (300, 120), (420, 120), (470, 400)]); fill(c, (70, 74, 92), 1, INK, 13); poly(c, [(292, 400), (322, 130), (350, 130), (338, 400)]); fill(c, (120, 126, 150))
        c.save(); c.translate(360, 116); c.scale(1, .34); c.arc(0, 0, 74, 0, 7); c.restore(); fill(c, (40, 42, 54), 1, INK, 12); rrect(c, 130, 360, 460, 330, 34); fill(c, (150, 26, 44), 1, INK, 14); rrect(c, 160, 392, 400, 60, 16); fill(c, (206, 60, 74)); rrect(c, 262, 500, 196, 110, 14); fill(c, BLK, 1, INK, 8)
    x = 330; y = 930 + 26 * rec
    for i, xx in enumerate((-250, 250)): put(g_[0], shape('whl31', 250, 250, lambda c: (c.arc(125, 125, 112, 0, 7), fill(c, (48, 44, 58), 1, INK, 12), c.arc(125, 125, 62, 0, 7), fill(c, (170, 170, 186), 1, INK, 8), [(c.save(), c.translate(125, 125), c.rotate(a * math.pi / 3), c.rectangle(-9, -60, 18, 120), fill(c, (90, 90, 108)), c.restore()) for a in range(3)])), x + xx * .74, y + 470, 1, (ts * 900 * (1 if i else -1)) % 360)
    blend(g_[0], shape('mac31', 720, 720, f), x - 360, y)
g_ = [None]
def tied(g, em, x, y, s, rot=0):  # 柱と、しばるベルト
    blend(g, shape('pole31', 60, 800, lambda c: (c.rectangle(8, 4, 44, 790), fill(c, (120, 116, 136), 1, INK, 10), c.rectangle(16, 4, 10, 790), fill(c, (190, 188, 206)))), x - 30, y - 770); put(g, spr('Z', em), x, y, s, rot, ay=1.)
    for yy, w in ((-292, 206), (-236, 214)): put(g, shape(('belt31', w), w + 20, 60, lambda c: (rrect(c, 8, 10, w, 38, 12), fill(c, (92, 54, 40), 1, INK, 8), rrect(c, w / 2 - 18, 6, 48, 46, 8), fill(c, (226, 190, 90), 1, INK, 6))), x, y + yy, 1, rot)
NCNT = [1, 2, 3, 5, 9, 18, 36, 72, 140, 250, 380, 510, 640, 770, 890, 999]
HITP = [(-60, -380), (92, -560), (20, -270), (-92, -600), (62, -430), (-34, -310), (0, -650), (80, -330), (-80, -480), (30, -570), (-20, -240), (72, -610), (-60, -340), (10, -480), (-90, -560), (50, -280)]   # 体の、当たる所
HPV = [100, 92, 84, 75, 66, 57, 48, 40, 33, 27, 22, 17, 13, 9, 5, 3, 2]; BAM = ('バシッ！', 'ドガッ！', 'ボコッ！', 'バシッ！', 'ドカッ！', 'ボコッ！', 'バシッ！')
def _pile():  # 足もとにたまる球（低い所へころがって、なだらかな山になる）
    r = np.random.default_rng(8); top = {}; o = []
    for q in range(150):
        b = int(round(float(np.clip(r.normal(0, 200), -480, 480)) / 46))
        while True:
            h = top.get(b, 0); nb = min((b - 1, b + 1), key=lambda c: top.get(c, 0))
            if top.get(nb, 0) < h and abs(nb) <= 11: b = nb
            else: break
        h = top.get(b, 0); top[b] = h + 1; o.append((b * 46 + (h % 2) * 22 + float(r.uniform(-6, 6)), 46 - h * 40 + float(r.uniform(-4, 4))))
    return o
PILE = _pile(); PT = [h + .45 for h in HT[1:7]] + [4.3 + 1.66 * (i / 144) ** .62 for i in range(144)]
def zdm(em, st):  # きずあとのついた、ずんだもん（ばんそうこう・たんこぶ・よごれ）
    a0 = spr('Z', em)
    def ov(c):
        def bandage(x, y, r, s=1.): c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); rrect(c, -44, -15, 88, 30, 14); fill(c, (255, 240, 214), 1, INK, 7); c.rectangle(-15, -15, 30, 30); fill(c, (240, 196, 150)); c.restore()
        if st >= 1: bandage(420, 304, .75, .52); bandage(420, 304, -.75, .52)
        if st >= 2: c.save(); c.translate(452, 118); c.rotate(.35); c.arc(0, 0, 46, math.pi, 0); c.line_to(46, 26); c.line_to(-46, 26); c.close_path(); fill(c, (255, 170, 170), 1, INK, 8); c.arc(-14, -18, 9, 0, 7); fill(c, WHITE, .9); c.restore(); bandage(452, 108, .9, .62); bandage(452, 108, -.7, .62)
        if st >= 3: bandage(410, 880, .3, .9); [(c.move_to(x, y), [c.line_to(x + 13 * k, y + (12 if k % 2 else -8)) for k in range(1, 6)], rgb(c, (92, 66, 60), .75), c.set_line_width(6), c.stroke()) for x, y in ((300, 700), (392, 640), (318, 480), (250, 610))]
        if st >= 4: bandage(350, 176, .06, .9); [(c.move_to(x, y), [c.line_to(x + 13 * k, y + (12 if k % 2 else -8)) for k in range(1, 6)], rgb(c, (92, 66, 60), .75), c.set_line_width(6), c.stroke()) for x, y in ((400, 340), (270, 760), (380, 760))]
    def mk():
        a = a0.copy(); h, w = a.shape[:2]; o = shape(('ovz', st), 721, 1100, ov); o = cv2.resize(o, (w, h)) if (h, w) != (1100, 721) else o; al = o[:, :, 3:].astype(np.float32) / 255; a[:, :, :3] = (a[:, :, :3] * (1 - al) + o[:, :, :3] * al).astype(np.uint8); a[:, :, 3] = np.maximum(a[:, :, 3], o[:, :, 3]); return a
    return a0 if st <= 0 else memo(('zdm', em, st, talking('Z') if 'talking' in globals() else 0, cv2.mean(a0)[0]), mk)
def tied2(g, em, st, x, y, s, rot=0, sq=1., belt=1, dy=0):
    blend(g, shape('pole31', 60, 800, lambda c: (c.rectangle(8, 4, 44, 790), fill(c, (120, 116, 136), 1, INK, 10), c.rectangle(16, 4, 10, 790), fill(c, (190, 188, 206)))), ZX - 30, y - 770); put(g, zdm(em, st), x, y - dy, s, rot, 1, 2 - sq, sq, ay=1.)
    if belt: [put(g, shape(('belt31', w), w + 20, 60, lambda c: (rrect(c, 8, 10, w, 38, 12), fill(c, (92, 54, 40), 1, INK, 8), rrect(c, w / 2 - 18, 6, 48, 46, 8), fill(c, (226, 190, 90), 1, INK, 6))), x, y + yy * sq, 1, rot) for yy, w in ((-292, 206), (-236, 214))]
def hpbar(g, v, k=9., blink=0):  # 体力
    col = (90, 220, 90) if v > 50 else (255, 210, 50) if v > 20 else (255, 60, 70); z = 1 + .05 * math.exp(-k * 12); put(g, shape('hpb', 1000, 84, lambda c: (rrect(c, 6, 6, 988, 72, 20), fill(c, BLK, .95, WHITE, 7))), 540, 262, z); put(g, txt('体力', 'gothic', 50, WHITE), 112, 261); w = int(690 * v / 100); cv2.rectangle(g, (190, 240), (880, 284), (60, 50, 60), -1); w = max(w, 9); (not blink or math.sin(TS() * 9) > -.4) and cv2.rectangle(g, (190, 240), (190 + w, 284), col[::-1], -1); put(g, txt(str(v), 'gothic', 58, col), 958, 260)
def star31(): return shape('bam31', 300, 300, lambda c: (poly(c, [(150 + (140 if i % 2 == 0 else 74) * math.cos(i * math.pi / 9), 150 + (140 if i % 2 == 0 else 74) * math.sin(i * math.pi / 9)) for i in range(18)]), fill(c, (255, 226, 90), 1, INK, 9), poly(c, [(150 + (84 if i % 2 == 0 else 44) * math.cos(i * math.pi / 9), 150 + (84 if i % 2 == 0 else 44) * math.sin(i * math.pi / 9)) for i in range(18)]), fill(c, WHITE)))
def balls_down(g, t):  # つもった球
    for i, (x, y) in enumerate(PILE):
        if t >= PT[i]: e = P(t, PT[i], .12); put(g, ballimg(30), ZX + x, ZY + y - 120 * (1 - e) ** 2 * (1 if e < 1 else 0), 1, i * 37)
def dust31(i):
    def mk(): a = shape(('dsts', i % 5), 620, 620, lambda c: ([(c.arc(310 + 130 * math.cos(q + i), 310 + 130 * math.sin(q + i), 110, 0, 7), fill(c, WHITE)) for q in np.arange(0, 6.2, .8)], c.arc(310, 310, 160, 0, 7), fill(c, WHITE)))[:, :, 3]; al = cv2.GaussianBlur(a, (0, 0), 30); return np.dstack([np.full((620, 620, 3), ((206, 180, 160), (186, 156, 142), (162, 128, 124))[i % 3][::-1], np.uint8), al])
    return memo(('dst31', i), mk)
def dust(g, k, a=1.):  # 土けむり
    ts = TS()
    for i in range(22): r_ = np.random.default_rng(i); x, y = 540 + r_.uniform(-560, 560) * (1 + .25 * k), 900 + r_.uniform(-620, 560) - 130 * k * r_.uniform(.2, 1); put(g, dust31(i), x, y, r_.uniform(.9, 1.6) * (1 + .3 * k), (ts * 14 + i * 40) % 360 * (1 if i % 2 else -1), a)
def ctnock(t, ev, arg):  # 球は、つぎつぎ当たる。それでも、たおれない
    ts = TS(); n = hitn(t); k = since(t)
    if t >= BOOM + .16:  # さいごの1球：ドゴォン → けむりの中に、立っている影
        u = t - BOOM - .16; g = park(); balls_down(g, 99); a = 1 - .35 * eio(P(u, .5, .8)); dust(g, u, a); v = eio(P(u, .55, .5)); z0 = zdm('angry', 4); sl = memo('sil31', lambda: np.dstack([np.full(z0.shape[:2] + (3,), (52, 30, 40), np.uint8), cv2.GaussianBlur(z0[:, :, 3], (0, 0), 3)])); v > 0 and (blend(g, shape('pls31', 60, 800, lambda c: (c.rectangle(8, 4, 44, 790), fill(c, (40, 30, 52)))), ZX - 30, ZY - 770, v * .9), put(g, sl, ZX + 4 * math.sin(ts * 40), ZY, .80, 0, v * .95, ay=1.), u > 1.0 and [put(g, shape('eye31', 70, 40, lambda c: (poly(c, [(4, 20), (35, 6), (66, 20), (35, 34)]), fill(c, (255, 236, 150)))), ZX + e_, ZY - 662, back(P(u, 1.0, .12)) * 1.05) for e_ in (-52, 26)]); dust(g, u + 2, .22 * v); s = 26 * math.exp(-u * 5); g = np.ascontiguousarray(cv2.warpAffine(g, np.float32([[1.1, 0, 540 - ZX * 1.1 + s * math.sin(ts * 83)], [0, 1.1, 880 - 680 * 1.1 + s * math.cos(ts * 71)]]), (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))
        if u < .72: slam(g, txt('ドゴォン！', 'gothic', 190, WHITE, (150, 20, 30), 40, (0, 0, 0)), VW / 2, 760, P(u, 0, .14), -7)
        if u > .75: put(g, txt('立っている…！？', 'gothic', 118, WHITE, INK, 22), 540, 230, back(P(u, .75, .2)), -3)
        songbar(g, t, 1665, '♪ 同じ曲'); put(g, txt('場面2  おしおき', 'gothic', 62, YEL, INK, 10), 1044, 1440, 1, -1.9, ax=1); return g
    if t >= STOP:  # 静止：砲口が、こっちを向く
        def fr(c):
            gr = cairo.RadialGradient(540, 860, 60, 540, 860, 1100); gr.add_color_stop_rgb(0, .5, .05, .1); gr.add_color_stop_rgb(1, .04, .01, .05); c.set_source(gr); c.paint()
            for r, col in ((420, (150, 26, 44)), (350, (70, 74, 92)), (290, (36, 38, 50)), (238, (10, 8, 14))): c.arc(540, 860, r, 0, 7); fill(c, col, 1, INK, 14)
            for a in range(8): c.arc(540 + 385 * math.cos(a * math.pi / 4 + .39), 860 + 385 * math.sin(a * math.pi / 4 + .39), 17, 0, 7); fill(c, (226, 190, 90), 1, INK, 6)
        g = memo('muz31', lambda: shape('muz31s', VW, VH, fr)[:, :, :3].copy()).copy(); b = P(t, BOOM - .02, .18); put(g, ballimg(200), 540, 860, .62 + 6.5 * b ** 2.2, 200 * b)
        if b <= 0: put(g, txt('のこり 1球', 'gothic', 150, WHITE, (170, 10, 40), 26, (0, 0, 0)), 540, 420, back(P(t, STOP + .02, .12)), -4); hpbar(g, 2, 9, 1)
        return g
    rapid = t > 4.3; st = 0 if n < 3 else 1 if n < 5 else 2 if n < 7 else 3 if n < 11 else 4
    g = park(); [put(g, ballimg(30), ZX + a, ZY + b, 1) for a, b, h in EXT[::4] if t >= h]
    e = math.exp(-k * 10) if n else 0; hx, hy = HITP[(n - 1) % 16] if n else (0, 0); d = 1 if hx <= 0 else -1; hit = n and k < .22
    face = 3.22 <= t < 3.62 or 5.05 <= t < 5.5; em = 'scared' if n == 0 else 'angry' if face and (t > 5 or not hit) else 'cry' if hit or rapid else 'scared' if n < 3 else 'angry'; tr = (2 + 6 * cl(t / 6)) * math.sin(ts * 47)
    tied2(g, em, st, ZX + d * 30 * e + tr * .5, ZY, .80, d * 8 * e + (1.5 * math.sin(ts * 31) if rapid else math.sin(ts * 13)), 1 - .07 * e)
    for i in range(1, min(n, 9) + 1):  # 当たった球は、はねて落ちる
        q = t - HT[i - 1]; a, b = HITP[i - 1]; v = (1 if i % 2 else -1) * (230 + 37 * (i * 5 % 7)); yy = b - 520 * q + 1150 * q * q; q < .62 and yy < 40 and put(g, ballimg(46), ZX + a + v * q, ZY + yy, 1, 500 * q)
    balls_down(g, t)
    if n and not (face and hy < -420): 
        q = P(k, 0, .26); put(g, star31(), ZX + hx, ZY + hy, .55 + .75 * eo(q), n * 31, 1 - q ** 2)
        if n <= 7: put(g, txt(BAM[n - 1], 'gothic', 120, WHITE, (190, 20, 40), 22, (0, 0, 0)), ZX + (250 if hx > 0 else -290) + 0, ZY + hy - 90, back(P(k, 0, .1)), -9 * d, 1 - P(k, .32, .12))
    if rapid: 
        for q in range(3): r_ = np.random.default_rng(int(ts * 15) * 3 + q); a, b = r_.uniform(-110, 110), r_.uniform(-660 if not face else -400, -200); put(g, star31(), ZX + a, ZY + b, r_.uniform(.35, .75), int(r_.integers(0, 90)), .9)
    nx = next((i for i, h in enumerate(HT) if 0 < h - t <= .16), None); mx, my = 330, 1046
    if nx is not None and HT[nx] > 0: u = 1 - (HT[nx] - t) / .16; a, b = HITP[nx]; [put(g, ballimg(60), lerp(mx, ZX + a, u - .1 * j), lerp(my, ZY + b, u - .1 * j), lerp(1.5, .7, u), 700 * u, 1 - .3 * j) for j in (2, 1, 0) if u - .1 * j > 0]
    if rapid and not face: [put(g, ballimg(60), lerp(mx, ZX + HITP[(int(t * 9 + o) * 3 + j) % 16][0], u), lerp(my, ZY + HITP[(int(t * 9 + o) * 3 + j) % 16][1], u), lerp(1.3, .65, u), 0, .9) for j, o in enumerate((0, .37, .71)) for u in ((t * 9 + o) % 1,) if j <= (t - 4.3) * 2.4]
    fire = min((abs(h - .16 - t) for h in HT if h - .16 <= t + .02), default=9); rec = math.exp(-fire * 14); g_[0] = g; machine(rec if t < 4.4 else .5 + .5 * math.sin(ts * 70), ts)
    if rec > .3: put(g, shape('flm31', 220, 220, lambda c: [(c.arc(110, 110, r, 0, 7), fill(c, col, .55)) for r, col in ((92, (255, 150, 60)), (56, (255, 230, 150)))]), mx, my, .5 + .6 * rec, 0, rec * .7)
    # カメラ：引き → 顔のアップ（たえる顔）→ 引いて、にじり寄る
    if 3.22 <= t < 3.62 or 5.05 <= t < 5.5: z, cx, cy = 1.7 + .15 * P(t, 3.22 if t < 4 else 5.05, .5), ZX, ZY - 500
    else: z = 1 + .16 * eio(P(t, 5.5, .45)); cx, cy = lerp(540, ZX, P(t, 5.5, .45)), 860
    s = (24 * e + (9 if rapid else 0)) if n else 0; g = np.ascontiguousarray(cv2.warpAffine(g, np.float32([[z, 0, 540 - cx * z + s * math.sin(ts * 83)], [0, z, 860 - cy * z + s * math.cos(ts * 71)]]), (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)); g = gloom(g, .5)
    if t < 1.15: q = 1 - eo(P(t, .92, .22)); slam(g, txt('おしおき', 'mincho', 270, WHITE, (190, 10, 40), 44, (0, 0, 0)), VW / 2 - 1100 * (1 - q), 1130, P(t, .02, .16), -5); put(g, txt('『千本ノック』', 'gothic', 124, YEL, INK, 18), VW / 2 + 1100 * (1 - q), 1345, back(P(t, .25, .16)), -4)
    else: hdr(g, f'のこり {1000 - NCNT[max(0, n - 1)]}球', 1 + .10 * math.exp(-k * 12), (255, 80, 90) if rapid else WHITE, 128); hpbar(g, HPV[min(n, 16)], k)
    if 3.22 <= t < 3.62: put(g, txt('ぐぬぬ…！', 'gothic', 150, WHITE, (30, 90, 40), 26, (0, 0, 0)), 540, 1240, back(P(t, 3.24, .12)), -5)
    if 5.05 <= t < 5.5: put(g, txt('たおれないのだ！', 'gothic', 120, YEL, (150, 20, 30), 26, (0, 0, 0)), 540, 1240, back(P(t, 5.07, .12)), -5)
    songbar(g, t, 1665, '♪ 同じ曲'); put(g, txt('場面2  おしおき', 'gothic', 62, YEL, INK, 10), 1044, 1440, 1, -1.9, ax=1); put(g, txt('※原作のおしおき『千本ノック』がモデル', 'round', 30, YEL, INK, 5), 1060, 1846, ax=1); return g
def ctsafe(t, ev, arg):  # 耐えきった
    ts = TS(); f = E(ev, 'a'); g = park(); balls_down(g, 99); u = f if f >= 0 else 0; up = f >= 0; tied2(g, 'banzai' if up else 'angry', 4, ZX + (0 if up else 4 * math.sin(ts * 44)), ZY, .80, 2.5 * math.sin(ts * 9) if up else 0, 1 + .05 * math.exp(-u * 8) * up, not up, 46 * abs(math.sin(ts * 8)) * up)
    if up: [put(g, shape(('blt', q), 120, 60, lambda c: (rrect(c, 8, 10, 104, 38, 12), fill(c, (92, 54, 40), 1, INK, 8))), ZX + s_ * (90 + 900 * u), ZY - 270 - 700 * u + 1500 * u * u - q * 40, 1, s_ * 700 * u) for q, s_ in enumerate((-1, 1, -1, 1))]
    a = .5 * (1 - P(t, 0, .8)); a > .02 and dust(g, 1.3 + t, a)
    g = np.ascontiguousarray(cv2.warpAffine(g, np.float32([[1.1, 0, 540 - ZX * 1.1], [0, 1.1, 880 - 680 * 1.1]]), (VW, VH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)); g = gloom(g, .4 * (1 - P(u, 0, .3)))
    hdr(g, '1,000球 終わり', back(P(t + .1, 0, .2)), WHITE, 120); hpbar(g, 1, 9, 1)
    if up: ptxt(g, word('耐えきった！', 158, YEL, (24, 60, 10), (120, 220, 60)), VW / 2 + 10, 1160, inn(u), 12, 0, -6)
    return g
def mini(k, t):  # 見くらべ用の小さい場面
    def mk(): 
        f = B0[k]; a = f(t, {}, ''); y = 306 if k == 'ctnock' else 380; return a[y:y + 950].copy()
    return memo(('mini', k), mk)
def ctboth(t, ev, arg):
    a, b, c = (E(ev, q) for q in 'abc'); g = court(t, 1.6, .5); hdr(g, 'どっちも 合う！？', back(P(t + .1, 0, .2)), YEL)
    for i, (k, tt, s, x, y) in enumerate((('ctel', 2.9, '裁判の前', 290, 680), ('ctnock', 2.1, 'おしおき', 790, 730))):
        v = (a, b)[i]; q = back(P(v, 0, .22)) if v >= 0 else 0
        if q > .02: m = memo(('mn', i), lambda: cv2.copyMakeBorder(cv2.resize(mini(k, tt), (470, 414 + 90), interpolation=cv2.INTER_AREA), 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=(YEL if i else PK)[::-1])); put(g, np.dstack([m, np.full(m.shape[:2], 255, np.uint8)]), x, y, q, -3 + 6 * i); put(g, txt(s, 'gothic', 100, WHITE, INK, 16), x, y + 268, q, -3 + 6 * i)
    if c >= 0: slam(g, txt('同じ曲！', 'gothic', 210, WHITE, (200, 10, 90), 34, (0, 0, 0)), VW / 2, 1168, P(c, 0, .2), -5)
    return g
def note8(col, s, key):  # 曲のカード
    return shape(('nc30', key), 440, 300, lambda c: (rrect(c, 10, 10, 420, 280, 34), fill(c, BLK, 1, col, 16)))
def ctmoto(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 2, .55); quad(g, cut('tri', (0, 0, 1, 1), 960, 540), [(40, 390), (1050, 330), (1040, 880), (60, 940)]); hdr(g, '裁判の前の 重い曲', back(P(t + .1, 0, .2)), WHITE, 104)
    if a < 0: big(g, 'じつは…', VW / 2, 1110, back(P(t, .9, .2)), 190, YEL)
    else: ptxt(g, word('おしおき', 250, YEL, (120, 10, 20), (255, 60, 40)), VW / 2, 690, inn(a), -8, 0, -6); slam(g, txt('の曲だった！', 'gothic', 160, WHITE, (200, 10, 40), 28, (0, 0, 0)), VW / 2, 1090, P(a, .12, .2), -6); speed(g, TS(), (255, 80, 90), .5 * (1 - P(a, .3, .5)))
    return g
def ctswap(t, ev, arg):
    f, m = E(ev, 'f'), E(ev, 'm'); ts = TS(); g = court(t, 2.6, .5); two = f >= 0; hdr(g, '小高さん「悪ふざけに したい」' if not two else '曲の お引っこし', back(P(t + .1, 0, .2)) if not two else 1, YEL if not two else WHITE, 74 if not two else 112)
    for i, (s, c, x) in enumerate((('裁判の前', (110, 180, 255), 285), ('おしおき', R3, 795))): put(g, shape(('rm30', i), 480, 720, lambda k: (rrect(k, 10, 10, 460, 700, 40), fill(k, (30, 22, 40), .94, c, 14), rrect(k, 10, 10, 460, 130, 40), fill(k, c))), x, 790, back(P(t, .05 + .1 * i, .2))); put(g, txt(s, 'gothic', 92, WHITE, INK, 8), x, 505, back(P(t, .05 + .1 * i, .2)))
    q = eio(P(m, 0, .5)) if m >= 0 else 0; hx, hy = lerp(795, 285, q), lerp(700, 800, q) - 150 * math.sin(math.pi * q); w = 6 * math.sin(ts * 9) * (not two); put(g, note8((255, 96, 100), 0, 'h'), hx, hy, back(P(t, .3, .2)), w); put(g, txt('重い曲', 'mincho', 116, (255, 96, 100)), hx, hy, back(P(t, .3, .2)), w)
    if two: q2 = back(P(f, 0, .25)); by = 14 * abs(math.sin(ts * 8)); put(g, note8(YEL, 0, 'f'), 795, 985 - by if m < 0 else lerp(985, 800, q) - by, q2); put(g, txt('楽しい曲', 'pop', 96, YEL), 795, 985 - by if m < 0 else lerp(985, 800, q) - by, q2)
    if m >= .45: big(g, '捨てずに 使った！', VW / 2, 1240, back(P(m, .45, .2)), 116, YEL)
    return g
def ctkiku(t, ev, arg):  # ずっと聞かされていた
    a = E(ev, 'a'); ts = TS(); g = court(t, 5, .5); quad(g, cut('cast', (0, 0, 1, .78), 960, 500), [(40, 360), (1050, 300), (1040, 800), (60, 860)], (110, 180, 255)); hdr(g, '裁判の前から…', back(P(t + .1, 0, .2)))
    if a >= 0: [put(g, txt('♪', 'gothic', 150, R3, INK, 14), 160 + i * 190, 560 + 60 * math.sin(ts * 4 + i), back(P(a, .05 * i, .2)), 10 * math.sin(ts * 5 + i)) for i in range(5)]; slam(g, txt('おしおきの曲', 'mincho', 160, WHITE, (190, 10, 40), 28, (0, 0, 0)), VW / 2 - 10, 878, P(a, .2, .2), -5)
    stand(g, 'Z', 'scared' if a < 0 else 'panic', 880, 985, .54); return g
def ctowari(t, ev, arg):
    a = E(ev, 'a'); g = court(t, 7, .55); quad(g, cut('mk1', (.18, 0, .82, 1), 900, 700) if a < 0 else cut('s0', (0, 0, 1, 1), 960, 540), [(110, 350), (970, 300), (960, 860), (130, 910)] if a < 0 else [(40, 400), (1050, 340), (1040, 890), (60, 940)]); hdr(g, 'トラウマの曲は？' if a < 0 else 'くわしくは 長い動画で', 1, YEL, 112 if a < 0 else 84); stand(g, 'Z', 'scared' if a < 0 else 'happy', 790, 880, .66); stand(g, 'M', 'smile', 260, 860, .66); return g
B0 = {k: v for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v) and k != 'ct'}
def fin2(f): return lambda t, ev, arg: (lambda g: (sub(g), cr(g), g)[2])(np.ascontiguousarray(f(t, ev, arg)))
B = {k: fin2(v) for k, v in B0.items()}
