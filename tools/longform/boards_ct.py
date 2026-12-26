# 冒頭の学級裁判の場面（長尺・ショート共通）。関数(t, ev, arg) -> 画面
import court as C
from court import *
import boards_os as o
from boards_os import E, on
L_ = lambda a, b: b if por() else a
NOTE = '※声・絵・法廷は、すべて自作のパロディです'
def lead(yaw, t, e0=.0): return
def note(g, s): put(g, txt(s, 'round', L_(26, 30), WHITE, INK, 6), SZ[0] - 20, L_(128, 352), ax=1)
def seatY(w): return 0. if w == 'Z' else math.pi
def look(w, t, dist=2.6, h=1.35, lh=1.30, lx=0., roll=0., zoom=1., orbit=0.): return around(seatY(w), dist, h, lh, lx, roll, zoom, orbit)
def fly(t, k):  # 上空から回りながら、ずんだもんの前へ
    p = eo(P(t, 0, 1.0)); p2 = eio(P(t, 0, .95)); a = lerp(-5.2, 0, p2); r = lerp(5.6, L_(1.75, 1.35), p2); hh = lerp(5.4, 1.42, p2); tgt = np.array([0, lerp(.2, L_(1.18, 1.10), p2), lerp(0, RS + .42, p2 ** 1.5)]); pos = np.array([-math.sin(a) * r * (1 - p2), hh, -math.cos(a) * r * (1 - p2) + p2 * L_(2.05, 1.35)]); return Cam(pos, tgt, lerp(-16, L_(-4, -3), p2), lerp(.72, 1., p2) * (1 + .02 * max(t - 1, 0)))
RO = lambda t: 4 * math.sin(t * .9)
def ct1(t, ev, arg):  # 主張 → ねらう → 撃つ → それは違うよ！
    ts = C.FR / FPS; w, h = SZ; w1, w2, w3, w4, lock, fire, hit, cut = (E(ev, k) for k in ('w1', 'w2', 'w3', 'w4', 'lock', 'fire', 'hit', 'cut'))
    if cut >= 0:
        g = cutin(cut, ts, 'M', L_([('それは', 220, .20, .60, .05), ('違うよ！', 340, .60, .765, .48)], [('それは', 240, .35, .655, .05), ('違うよ！', 262, .52, .80, .48)]), (255, 70, 160), (110, 10, 80), (255, 40, 140)); return white(g, .75 * (1 - P(cut, 0, .12)))
    fz = lock if lock >= 0 else 0; tm = t - fz * .85  # ねらう間は、時間がゆっくり
    if w3 >= 0: q = eo(P(w3, 0, .25)); cam = look('Z', t, L_(lerp(2.4, 1.95, q), lerp(2.9, 2.5, q)) - .10 * min(w3, 3), lerp(1.42, .92, q), L_(lerp(1.18, 1.42, q), lerp(1.10, 1.32, q)), 0, lerp(-4, 7, q) + 1.2 * math.sin(tm * 1.3), 1, lerp(0, -24, q) + 3 * (tm - (t - w3)) * (lock < 0))
    else: cam = fly(t, 0)
    ez = 'point' if w3 >= 0 else 'angry'; ez = 'smug' if lock >= 0 else ez
    g = mblur(lambda u: court(fly(t + (u - ts), 0) if w3 < 0 else cam, u, ez, 'normal', 'Z'), ts, 1 if t < .95 else 0)
    if w3 >= 0 and w3 < .5: speed(g, ts, WHITE, .5 * (1 - P(w3, .2, .3)))
    def inn(v, d=.22): return back(P(v, 0, d), 1.4)
    out = eo(P(w3, 0, .25)) if w3 >= 0 else 0
    if w1 >= 0 and out < 1: ptxt(g, word('新作を作るなら', L_(150, 138)), L_(560, 540) + 22 * w1 - 1700 * out, L_(265, 440), (2.2 - 1.2 * inn(w1)), 24, 0, -4, cl(w1 * 8))
    if w2 >= 0 and out < 1: ptxt(g, word('【1から】のはず！', L_(178, 144)), L_(1240, 540) - 26 * w2 + 1900 * out, L_(790, 1330), (2.2 - 1.2 * inn(w2)), -20, 0, 3, cl(w2 * 8))
    if w3 >= 0 and hit < 0: ptxt(g, word('つまり『2』の新作は', L_(138, 116)), L_(640, 540) + 24 * w3, L_(250, 440), (2.2 - 1.2 * inn(w3)), 20, 0, 4, cl(w3 * 8) * (1 - .45 * P(lock, 0, .2) if lock >= 0 else 1))
    ux, uy = L_((1010, 830), (540, 1290)); bx, by = L_((640, 430), (420, 800)); pul = 1 + .035 * math.sin(ts * 9)
    if w4 >= 0:
        us = word('嘘', L_(400, 400), (255, 214, 50), (120, 10, 20), (255, 90, 20)); 
        if hit < 0: ptxt(g, us, ux, uy, (2.4 - 1.4 * inn(w4)) * pul, -8, 0, -4, cl(w4 * 8))
        k = 1 - .45 * P(lock, 0, .2) if lock >= 0 else 1; ptxt(g, word('なのだ！', L_(190, 178)), ux + L_(545, 0) + (900 * eo(P(hit, 0, .4)) if hit >= 0 else 0), uy + L_(30, 270), (2.2 - 1.2 * inn(w4 - .28)) if w4 > .28 else 0, -14, 0, -2, k)
    hud(g, ts); note(g, '※学級裁判のパロディです（絵・法廷は自作）')
    if lock >= 0:
        q = eo(P(lock, 0, .25)); g = cv2.addWeighted(g, 1 - .28 * q, np.full_like(g, (60, 10, 30)), .28 * q, 0)
        if hit < 0: ptxt(g, us, ux, uy, pul, -8, 0, -4); reticle(g, ux, uy, L_(1.15, 1.15), ts, P(lock, 0, .3))
        b = lock - .30; ang = math.degrees(math.atan2(uy - by, ux - bx)); rr = lambda: lerp(L_(-5, -8), ang, eio(P(lock, .92, .18)))
        if 0 <= b and fire < 0: p = eo(P(b, 0, .28)); put(g, bullet(), lerp(-900, bx, p) + 24 * b, by, L_(.92, .74) * (1 + .02 * math.sin(ts * 20)), rr())
    if fire >= 0 and hit < 0:
        q = P(fire, 0, .20) ** 2
        for j in range(4, -1, -1): u = max(q - j * .06, 0); put(g, bullet(), lerp(bx, ux, u), lerp(by, uy, u), L_(.92, .74) * lerp(1, .2, u), ang, .25 if j else 1)
        speed(g, ts, WHITE, .6)
    if hit >= 0: burst(g, shards('uso', word('嘘', 400, (255, 214, 50), (120, 10, 20), (255, 90, 20))), ux, uy, 1.15, hit * 1.1, -4); speed(g, ts, WHITE, .55 * (1 - P(hit, .1, .3)), ux / w, uy / h); g = white(g, .7 * (1 - P(hit, 0, .10)))
    return g
def calendar():
    def mk():
        a = shape('ctcal', 640, 700, lambda c: (rrect(c, 14, 40, 612, 646, 30), fill(c, (252, 248, 240), 1, INK, 14), rrect(c, 14, 40, 612, 170, 30), fill(c, (214, 24, 64), 1, INK, 14), [(rrect(c, x, 4, 34, 90, 16), fill(c, (180, 184, 196), 1, INK, 8)) for x in (150, 456)])).copy(); q = a[:, :, :3].copy(); put(q, txt('2027年 1月', 'gothic', 78, WHITE), 320, 130); put(q, txt('14', 'gothic', 330, (30, 26, 40)), 320, 400); put(q, txt('発売日', 'gothic', 92, (214, 24, 64)), 320, 610); a[:, :, :3] = q; return a
    return memo('ctcalendar', mk)
def ct2(t, ev, arg):  # めたん：証拠を出す
    ts = C.FR / FPS; c_ = E(ev, 'card'); pan = eio(P(t, 0, .45)); cam = around(lerp(1.2, math.pi, pan), L_(2.15, 2.6), 1.25, L_(1.26, .62), L_(.62, 0) * pan, lerp(-9, 3, pan), 1 + .02 * t, 6 * pan)
    g = mblur(lambda u: court(around(lerp(1.2, math.pi, eio(P(t + u - ts, 0, .45))), L_(2.15, 2.6), 1.25, L_(1.26, .62), L_(.62, 0) * pan, lerp(-9, 3, pan), 1 + .02 * t, 6 * pan), u, 'shock', 'point' if c_ < .8 else 'smile', 'M'), ts, 1 if t < .45 else 0); hud(g, ts)
    if c_ >= 0:
        x, y = L_((1370, 560), (540, 1015)); speed(g, ts, GOLD, .35 * (1 - P(c_, .5, .5)), x / SZ[0], y / SZ[1]); put(g, calendar(), x + (1 - eo(P(c_, 0, .25))) * 900, y, L_(.80, .64) * back(P(c_, 0, .3)), 4 + 1.5 * math.sin(ts * 2)); put(g, txt('スーパーダンガンロンパ2×2', 'gothic', L_(66, 62), YEL, INK, 16, (0, 0, 0)), x, y - L_(345, 275), back(P(c_, .18, .3)), -2)
    return g
def ct3(t, ev, arg):  # ずんだもんの反論カットイン
    ts = C.FR / FPS; g = cutin(t, ts, 'Z', L_([('反論', 330, .27, .73, .04), ('なのだ！', 225, .73, .83, .52)], [('反論', 360, .40, .66, .04), ('なのだ！', 230, .56, .81, .52)]), (120, 220, 60), (16, 84, 40), (60, 200, 60)); return white(g, .6 * (1 - P(t, 0, .1)))
def ct4(t, ev, arg):  # ずんだもん：作者は言った
    ts = C.FR / FPS; cam = look('Z', t, L_(2.05, 2.15) - .08 * t, 1.1, L_(1.32, 1.12), L_(.0, 0), -6 + 1.6 * t, 1, 20 - 7 * t); g = court(cam, ts, 'point', 'normal', 'Z'); hud(g, ts); return g
def ct6(t, ev, arg):  # おしまいの話に、新作が出るわけない
    ts = C.FR / FPS; a, b = E(ev, 'a'), E(ev, 'b'); cam = look('Z', t, L_(1.95, 2.3), .95, L_(1.40, 1.24), 0, 6 - 1.5 * t, 1, -26 + 8 * t); g = court(cam, ts, 'smug' if b < 0 else 'angry', 'normal', 'Z'); hud(g, ts); i_ = lambda v: 2.2 - 1.2 * back(P(v, 0, .22), 1.4)
    if a >= 0: ptxt(g, word('【おしまい】の話に', L_(150, 122)), L_(600, 540) + 20 * a, L_(260, 440), i_(a), 22, 0, 4, cl(a * 8))
    if b >= 0: ptxt(g, word('新作が出るわけない！', L_(150, 98)), L_(1010, 540) - 18 * b, L_(830, 1330), i_(b), -14, 0, -3, cl(b * 8))
    return g
def pcard(im, bx, s, col):
    def mk():
        import boards_zero as z; a = np.dstack([z.panel(im, bx, 640, 400, col, 14)[:, :, :3]] + [z.panel(im, bx, 640, 400, col, 14)[:, :, 3]]) if im else shape(('ctp', s), 668, 428, lambda c: (rrect(c, 14, 14, 640, 400, 20), fill(c, (30, 12, 40), 1, col, 14))).copy(); q = a[:, :, :3].copy()
        if im: q = cv2.addWeighted(q, .42, np.zeros_like(q), .58, 0)
        put(q, txt(s, 'gothic', 92, WHITE, INK, 16), a.shape[1] / 2, a.shape[0] / 2); f = a.copy(); f[:, :, :3] = q; return f
    return memo(('ctpc', s), mk)
def ct7(t, ev, arg):  # どっちも本当
    ts = C.FR / FPS; a, b, s_ = E(ev, 'a'), E(ev, 'b'), E(ev, 's'); cam = around(math.pi, L_(2.35, 2.7), 1.3, L_(1.12, 1.0), 0, -2, 1 + .02 * t, -8 + 5 * t); g = court(cam, ts, 'shock', 'smile' if s_ >= 0 else 'explain', 'M'); hud(g, ts)
    for v, x, y, c, r in ((a, *L_((430, 480), (540, 480)), pcard('2/s0', (.05, .15, .95, .95), 'おしまい^と言った', (255, 60, 150)), -4), (b, *L_((1490, 480), (540, 1200)), pcard('', None, '1月14日に^新作が出る', LIM), 4)):
        if v >= 0:
            put(g, c, x, y, L_(1., .92) * back(P(v, 0, .3)), r)
            if s_ >= 0: slam(g, txt('本当', 'gothic', 170, WHITE, RED, 26, (0, 0, 0)), x + L_(120, 170), y + 205, P(s_, .0 if x < 900 and r < 0 else .16, .2), -12)
    note(g, '画像：『スーパーダンガンロンパ2』公式ストアより　©Spike Chunsoft Co., Ltd.')
    return g
def ct8(t, ev, arg):  # えーっ！？
    ts = C.FR / FPS; k = eo(P(t, 0, .3)); cam = look('Z', t, lerp(3.4, L_(1.75, 2.0), k), 1.3, L_(1.36, 1.28), 0, 8 * math.sin(t * 3), lerp(1.3, 1., k), 0); g = court(cam, ts, 'panic', 'normal', 'Z', dict(dy=.16 * math.sin(math.pi * P(t, 0, .35)))); speed(g, ts, WHITE, .7); ptxt(g, word('えええーっ！？', L_(230, 170), WHITE, (24, 6, 34), (255, 60, 60)), SZ[0] / 2, L_(840, 1330), 2 - back(P(t, .02, .2)), 0, 0, -5); return g
def ct9(t, ev, arg):  # 引いていくカメラ：なぜ、また『2』？
    ts = C.FR / FPS; q = E(ev, 'q'); p = eio(P(t, .9, 4.2)); a = math.pi + .9 * p; d = lerp(L_(2.3, 2.7), 6.2, p); pos = np.array([math.sin(a) * (RS + .42 - d), lerp(1.3, 5.4, p), math.cos(a) * (RS + .42 - d)]); tg = np.array([0, lerp(L_(1.2, 1.05), .5, p), lerp(-(RS + .42), 0, p)]); cam = Cam(pos, tg, 5 * p, lerp(1., L_(.86, .8), p)); g = court(cam, ts, 'think', 'serious' if t < 3 else 'point', 'M')
    if q >= 0: g = cv2.convertScaleAbs(g, alpha=1 - .32 * P(q, 0, .3)); ptxt(g, word('なぜ', L_(200, 190)), L_(560, 540), L_(330, 560), 2 - back(P(q, 0, .25)), 14, 0, -4); ptxt(g, word('また『2』？', L_(330, 210), (255, 214, 50), (120, 10, 20), (255, 90, 20)), L_(1060, 540), L_(580, 830), 2.2 - 1.2 * back(P(q, .35, .25)) if q > .35 else 0, -8, 0, -3)
    else: hud(g, ts)
    note(g, '※犯人の名前など、核心のネタバレはありません'); return g
BC = dict(ct1=ct1, ct2=ct2, ct3=ct3, ct4=ct4, ct6=ct6, ct7=ct7, ct8=ct8, ct9=ct9)
