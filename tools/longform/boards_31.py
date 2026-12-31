# ダンガンロンパ「血は、なぜピンク？」長尺の画面。場面の元ネタ＝原作の死体発見アナウンス・捜査・コトダマ・クライマックス推理（絵はすべて自作）。画像は公式のもの
from boards_30 import *
import boards_30 as b30, scene35 as S3
from scene35 import COLS, NAMES
LX, LY = 960, 395; NT = '※部屋と血の色は、自作の再現です（ゲームの画面ではありません）'
def nt(g, s=NT, y=22): put(g, txt(s, 'round', 27, WHITE, INK, 6), 1908, y, ax=1)
def lit(im, t, k=.62, cam=(.5, .45, 1.0, 1.1)): g = scr(im, t, k, cam).copy(); stripes(g, 40, 90, 60, (150, 20, 84)); return g   # 明るめの公式画像
def spk(): return C.RM.its[C.RM.idx[C.FR]]
def lab(g, k, q, pre='もし 血が'):  # 上の見出し：いまの色
    band(g, 40, 178, 34, BLK, .96, -10, 1130); stripes_(g, COLS[k]); put(g, txt(pre, 'gothic', 74, WHITE), 300, 98, 1, -1); put(g, txt(NAMES[k], 'gothic', 124 if len(NAMES[k]) < 3 else 108, COLS[k] if k != 'r' else (255, 60, 70)), 760, 86, q, -1)
def stripes_(g, col): blend(g, shape(('ss35', col), 1160, 60, lambda c: (poly(c, [(-10, 26), (1130, 6), (1112, 32), (-10, 52)]), c.clip(), [(poly(c, [(x, 60), (x + 26, 60), (x + 60, 0), (x + 34, 0)]), fill(c, col)) for x in range(-60, 1200, 52)])), 0, 154)
def tv35(g, t):  # 校内放送のモニター（自作）
    y = 250 - 420 * (1 - eo(P(t, .05, .3))); put(g, shape('tv35', 660, 470, lambda c: (c.rectangle(300, 0, 60, 60), fill(c, (70, 66, 90), 1, INK, 9), rrect(c, 12, 40, 636, 420, 30), fill(c, (54, 50, 72), 1, INK, 14), rrect(c, 46, 74, 568, 330, 14), fill(c, (40, 96, 74), 1, INK, 10), [(c.arc(x, 432, 9, 0, 7), fill(c, col)) for x, col in ((540, (255, 80, 80)), (570, YEL), (600, (120, 230, 120)))])), 1560, y + 60)
    a = spr30('Z', 'happy'); f = np.zeros((330, 568, 3), np.uint8); f[:] = (74, 96, 40); blend(f, cv2.resize(a, None, fx=.66, fy=.66, interpolation=cv2.INTER_AREA), 60, 20); f[::4] = (f[::4] * .72).astype(np.uint8); X, Y = 1560 - 330 + 46, int(y + 60 - 235 + 74); y0 = max(0, Y); 
    if Y + 330 > 4: g[y0:Y + 330, X:X + 568] = f[y0 - Y:]
    put(g, txt('校内放送', 'gothic', 50, YEL, INK, 9), 1560, y + 256)
def ctroom(t, ev, arg):  # 実験の部屋
    ts = TS(); it = spk(); ks = sorted([(k[0], t - v) for k, v in ev.items() if k[0] in 'rbgyp'], key=lambda q: q[1]); ks = ks or [('p', t)]; g = S3.scene(W, H, ks, t); cur_ = [q for q in ks if q[1] <= t]; k, a = cur_[-1]; u = t - a
    if k == 'p' and arg != 'last': C.speed(g, ts, (255, 60, 160), .22 + .35 * math.exp(-u * 3), .5, .36)
    if k == 'b' and 'B' in ev: q = ev['B']; put(g, bucket('b'), 640, 800 - 800 * (1 - eo(P(q, 0, .22))), .62, -12); put(g, roller('b'), 1290, 640, .68 * back(P(q, 0, .25)), 18 + 6 * math.sin(ts * 5))
    if u < .5: g = S3.shake(g, u, 18)
    if arg == 'open':
        x = E(ev, 'a'); x >= 0 and it['i'] == 0 and tv35(g, x); it['i'] == 0 and (put(g, txt('被害者：ずんだもち', 'gothic', 88, YEL, INK, 18), 470, 110, back(P(t, 1.3, .25)), -2)); it['i'] == 2 and u > .1 and ptxt(g, word('なぜ ピンク？', 170, YEL, (24, 6, 34)), LX, LY + 10, inn(t - (it['vs'] - C.RM.bgs[C.RM.bix[C.FR]]['t']) - .5), 10, 0, -5)
        nt(g, '※原作の「死体発見アナウンス」のパロディです（部屋・血の色は自作）'); return g
    if arg == 'last':
        if 'J' in ev: put(g, txt('いちごジャム？', 'pop', 170, WHITE, (170, 10, 70), 30, (0, 0, 0)), LX, LY, back(P(ev['J'], 0, .22)), -5)
        put(g, txt('犯人は…？', 'gothic', 110, YEL, INK, 20, (0, 0, 0)), 420, 120, back(P(t, .2, .25)), -3); nt(g); return g
    lab(g, k, back(P(u, 0, .2)), 'もし 血が' if k != 'p' else ('この部屋の 血') if u > 3 else '最後は…')
    for e, s, fn, col, st, px in (('R', '重い…', 'mincho', WHITE, (90, 0, 10), 210), ('B', 'ペンキ！', 'pop', WHITE, (20, 60, 170), 180), ('Y', 'カレー！', 'pop', WHITE, (150, 80, 0), 180), ('G', 'おかわり！', 'pop', YEL, (40, 100, 20), 170), ('P', 'かっこいい！', 'gothic', WHITE, (24, 6, 34), 150)):
        if e in ev and k == e.lower(): put(g, txt(s, fn, px, col, st, px // 7, (0, 0, 0)), LX, LY, back(P(ev[e], .02, .22)) * (1 + .02 * math.sin(ts * 9)), -5)
    nt(g); return g
def bucket(k): return shape(('bkt', k), 420, 420, lambda c: (c.arc(210, 190, 150, math.pi, 0), rgb(c, INK), c.set_line_width(26), c.stroke(), c.arc(210, 190, 150, math.pi, 0), rgb(c, (200, 200, 214)), c.set_line_width(11), c.stroke(), poly(c, [(50, 170), (370, 170), (330, 400), (90, 400)]), fill(c, (210, 210, 224), 1, INK, 13), poly(c, [(64, 236), (356, 236), (340, 336), (80, 336)]), fill(c, COLS[k], 1, INK, 8), c.save(), c.translate(210, 172), c.scale(1, .2), c.arc(0, 0, 160, 0, 7), c.restore(), fill(c, COLS[k], 1, INK, 12)))
def roller(k): return shape(('rol', k), 330, 460, lambda c: (rrect(c, 20, 20, 250, 110, 26), fill(c, COLS[k], 1, INK, 13), c.move_to(270, 75), c.line_to(306, 75), c.line_to(306, 210), c.line_to(150, 210), c.line_to(150, 260), rgb(c, INK), c.set_line_width(30), c.stroke(), c.move_to(270, 75), c.line_to(306, 75), c.line_to(306, 210), c.line_to(150, 210), c.line_to(150, 260), rgb(c, (190, 190, 206)), c.set_line_width(13), c.stroke(), rrect(c, 122, 250, 56, 190, 20), fill(c, (230, 60, 60), 1, INK, 12)))
def ctchigau(t, ev, arg): b = E(ev, 'b'); return C.white(C.cutin(t, TS(), 'M', [('それは…', 210, .20, .60, .05), ('違うわ！', 330, .60, .765, .5)], (255, 70, 160), (110, 10, 80), (255, 40, 140)), .5 * (1 - P(t, 0, .12)))
def title35(t, ev, arg):
    g = S3.scene(W, H, [('p', -9)], t).copy(); C.speed(g, TS(), (255, 60, 160), .35, .5, .4); k = eo(P(t, 0, .35)); quad(g, cv2.resize(raw('mk1')[:, 260:1660], (840, 648)), [(x + 900 * (1 - k), y) for x, y in ((1230, 170), (1910, 100), (1890, 820), (1190, 860))], PK, 16)
    band(g, 110, 250, 40, BLK, .96, -10, 1260)
    for s, fn, px, c, x, y, d in (('ダンガンロンパの 血は', 'gothic', 92, WHITE, 590, 170, .1), ('なぜ', 'mincho', 230, WHITE, 330, 440, .5), ('ピンク？', 'gothic', 250, (255, 90, 180), 700, 700, .9)): slam(g, txt(s, fn, px, c, INK if y > 300 else None, px // 7 if y > 300 else 0, (0, 0, 0) if y > 300 else None), x, y, P(t, d, .2), -2 if y < 300 else -4)
    cap(g); return g
# ---------- 捜査：コトダマ ----------
def koto(s, col=PK, w=1300):  # 証拠の弾（自作）
    def f(c):
        gr = cairo.LinearGradient(0, 20, 0, 280); [gr.add_color_stop_rgb(p, *[v / 255 for v in q]) for p, q in ((0, (120, 10, 60)), (.28, (255, 190, 226)), (.55, (255, 40, 140)), (1, (70, 4, 40)))]; c.rectangle(170, 24, w - 550, 252); c.set_source(gr); c.fill_preserve(); rgb(c, INK); c.set_line_width(13); c.stroke()
        x = w - 380; c.move_to(x, 24); c.curve_to(x + 190, 30, x + 310, 100, x + 356, 150); c.curve_to(x + 310, 200, x + 190, 270, x, 276); c.close_path(); gr = cairo.LinearGradient(0, 20, 0, 280); [gr.add_color_stop_rgb(p, *[v / 255 for v in q]) for p, q in ((0, (150, 110, 30)), (.3, (255, 246, 190)), (.6, (240, 186, 60)), (1, (96, 56, 10)))]; c.set_source(gr); c.fill_preserve(); rgb(c, INK); c.set_line_width(13); c.stroke()
        [(c.rectangle(q, 14, 34, 272), fill(c, (240, 186, 60), 1, INK, 9)) for q in (130, 196)]; rrect(c, 262, 70, w - 680, 160, 24); fill(c, BLK, .95, (255, 200, 230), 6)
    return shape(('koto', w), w, 300, f)
def koto35(t, ev, arg):
    n, s = arg.split('|')[:2]; g = lit('s3', t, .55); C.speed(g, TS(), PK, .4 * (1 - P(t, .3, .6)) + .08); e = eo(P(t, .02, .22)); x = lerp(-900, 980, e) + 14 * t; put(g, koto(s), x, 540, 1.12, -4); put(g, txt(s, 'gothic', 92, WHITE), x - 24, 548, 1.12, -4); bigt(g, 'コトダマ ゲット！', 960, 250, back(P(t, .3, .22)), 130, YEL, INK, 22, -3)
    for i in range(3): on = i < int(n); put(g, shape(('kd35', on), 210, 80, lambda c, on=on: (c.move_to(12, 12), c.line_to(140, 12), c.curve_to(176, 16, 196, 34, 200, 40), c.curve_to(196, 46, 176, 64, 140, 68), c.line_to(12, 68), c.close_path(), fill(c, PK if on else (70, 60, 84), 1, INK, 9))), 720 + 240 * i, 820, back(P(t, .45, .2)) * (1 + .15 * math.exp(-max(0, t - .5) * 8) * (i == int(n) - 1)))
    note(g, '※原作の証拠「コトダマ」のパロディです（絵は自作）'); cap(g); return g
def dare35(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = dkbg(t, 's3', .55); head(g, '作者に 聞いた人たち', back(P(t, .05, .25)))
    a < 0 and put(g, bubble(900, 260, (255, 214, 236), INK, 50, .2), 960, 440, back(P(t, .1, .22))) is None and put(g, txt('なぜ ピンク？', 'gothic', 120, (220, 10, 90)), 960, 414, back(P(t, .13, .22)))
    for i, (s, u, e, col) in enumerate((('大森元貴 さん', 'Mrs. GREEN APPLE（2026年9月の 対談）', a, (150, 220, 90)), ('にゃるら さん', '『NEEDY GIRL OVERDOSE』の 作者（2026年5月の 対談）', b, (255, 150, 210)))):
        if e >= 0: k = eo(P(e, 0, .25)); y = 390 + i * 270; blend(g, shape(('dar', i), 1480, 226, lambda c, col=col: (poly(c, [(46, 8), (1472, 8), (1430, 218), (8, 218)]), fill(c, BLK, .95, col, 10))), 220 + 1600 * (1 - k), y - 113); put(g, txt(s, 'gothic', 112, WHITE), 320 + 1600 * (1 - k), y - 34, ax=0); put(g, txt(u, 'round', 44, col), 326 + 1600 * (1 - k), y + 62, ax=0)
    cap(g); return g
def qa35(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); g = lit('mk3', t, .66, (.45, .45, 1.0, 1.1)); put(g, bubble(1260, 330, (255, 214, 236), INK, 50, .12), 800, 260, back(P(a, 0, .25))); put(g, txt('血が ピンクなのは^【審査】を 通すための 工夫？', 'gothic', 76, INK, None, 0, None, 1.3, 'c', (220, 10, 90)), 800, 236, back(P(a, .03, .25)))
    if b >= 0:
        put(g, bubble(1260, 400, WHITE, INK, 50, .88), 1110, 640, back(P(b, 0, .25))); put(g, txt('審査のため じゃなくて…', 'gothic', 70, INK), 1110, 540, back(P(b, .03, .25))); put(g, txt('小高和剛さん', 'round', 40, WHITE, INK, 8), 1600, 440, back(P(b, .1, .2)))
        c >= 0 and slam(g, txt('見た目', 'gothic', 220, (255, 40, 146), INK, 28), 1110, 690, P(c, 0, .2), -4)
    put(g, txt('ニコニコニュース文化部（2026年5月）より・要旨', 'round', 30, WHITE, INK, 7), 1908, 62, ax=1); cap(g); return g
def cero35(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); g = lit('s0', t, .62); q = back(P(t, .05, .3)); put(g, shape('crb', 1240, 640, lambda c: (rrect(c, 10, 10, 1220, 620, 18), fill(c, (252, 246, 232), 1, INK, 13), c.rectangle(10, 10, 1220, 120), fill(c, (46, 96, 78), 1, INK, 9), c.rectangle(60, 330, 1120, 5), fill(c, (190, 176, 160)))), 960, 470, q, -1.2); put(g, txt('ずんだもんの 答案', 'gothic', 74, WHITE), 960, 228, q, -1.2); put(g, txt('答え：規制のせい なのだ！', 'hand', 84, INK), 860, 400, q, -1.2)
    if a >= 0: put(g, txt('いちばんの 理由は 見た目', 'round', 52, (40, 120, 80)), 860, 560, back(P(a, 0, .2)), -1.2); put(g, txt('でも 年齢の審査（CERO）にも 配慮', 'round', 52, (40, 120, 80)), 860, 650, back(P(a, .25, .2)), -1.2)
    if b >= 0: slam(g, shape('sank', 330, 310, lambda c: (poly(c, [(165, 36), (296, 268), (34, 268)]), rgb(c, RED), c.set_line_width(30), c.set_line_join(1), c.stroke())), 1450, 430, P(b, 0, .2), 6)
    put(g, txt('電撃オンライン（2011年1月）より・要旨', 'round', 30, WHITE, INK, 7), 1908, 62, ax=1); cap(g); return g
def eiga35(t, ev, arg):  # 会議室で見せた映像（赤）
    ts = TS(); a, r = E(ev, 'a'), E(ev, 'r'); g = memo('kgi35', lambda: shape('kgis35', W, H, lambda k: (k.rectangle(0, 0, W, H), fill(k, (34, 32, 52)), [(k.rectangle(x, 0, 6, 820), fill(k, (52, 48, 74))) for x in range(80, W, 220)], k.rectangle(0, 820, W, 270), fill(k, (26, 22, 36)), rrect(k, 380, 60, 1160, 680, 12), fill(k, (240, 238, 244), 1, INK, 14)))[:, :, :3].copy()).copy(); x0, y0, w, h = 400, 80, 1120, 630
    if r < 0: s = cv2.resize(cv2.cvtColor(cv2.cvtColor(S3.room35(W, H).copy(), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), (w, h)); s = cv2.convertScaleAbs(s, alpha=.5); g[y0:y0 + h, x0:x0 + w] = s; bigt(g, '『おしおき』の 動画', 960, 250, back(P(t, .3, .25)), 104, WHITE, INK, 18, -2); bigt(g, '血の色は…？', 960, 470, back(P(t, 1.8, .25)), 120, YEL, INK, 20, -3)
    else: s = S3.scene(W, H, [('r', 0)], r, 0); s = cv2.resize(s, (w, h), interpolation=cv2.INTER_AREA); g[y0:y0 + h, x0:x0 + w] = s; a < 0 and put(g, txt('赤', 'mincho', 330, WHITE, (90, 0, 10), 44, (0, 0, 0)), 960, 330, 2 - back(P(r, .02, .2)), -5)
    for i in range(6): put(g, sil(i % 2, 0, (96, 84, 130))[:430], 180 + i * 312, 1150, .82, 0 if a < 0 else 3 * math.sin(ts * 30 + i) * math.exp(-a * 3), ay=1.)
    if a >= 0: put(g, bubble(1120, 300, WHITE, INK, 46, .3), 960, 420, back(P(a, 0, .22))); put(g, txt('生理的に^受け付けない', 'gothic', 104, (190, 10, 40), None, 0, None, 1.12), 960, 396, back(P(a, .03, .22)))
    note(g, '※映像は自作の再現です（CEDEC 2011の講演の記事／GAME Watch より）'); return g
def mini35(k): return memo(('mn35', k), lambda: cv2.resize(S3.scene(W, H, [(k, 0)], 3., 0)[20:760, 330:1590], (504, 296), interpolation=cv2.INTER_AREA))
def hakari(t, ev, arg):  # 重い ← → 事件に見えない
    a, b, c = (E(ev, k) for k in 'abc'); g = dkbg(t, None); head(g, 'ちょうどいい色は どこ？', back(P(t + .1, 0, .2)))
    blend(g, shape('hkr', 1700, 90, lambda k: (rrect(k, 10, 20, 1680, 50, 25), fill(k, WHITE, 1, INK, 10), poly(k, [(6, 45), (70, 4), (70, 86)]), fill(k, (220, 20, 40), 1, INK, 8), poly(k, [(1694, 45), (1630, 4), (1630, 86)]), fill(k, (40, 120, 255), 1, INK, 8))), 110, 700)
    for k, e, x, s, col in (('r', a, 380, '重すぎる', (255, 80, 90)), ('b', b, 1540, '事件に見えない', (120, 190, 255)), ('p', c, 960, 'ちょうどいい！', (255, 110, 190))):
        if e < 0: continue
        q = back(P(e, 0, .22)); z = 1.12 if k == 'p' else .94; im = cv2.copyMakeBorder(mini35(k), 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=COLS[k][::-1]); put(g, im, x, 440, q * z, 0); put(g, shape(('hkp', k), 60, 60, lambda c_, k=k: (c_.arc(30, 30, 22, 0, 7), fill(c_, COLS[k], 1, INK, 8))), x, 745, q * 1.3); bigt(g, s, x, 640 if k != 'p' else 650, q * min(1, 560 / (len(s) * 78)), 78, col, INK, 16, -2)
    nt(g); return g
def psy35(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); g = scr('mk2', t, .5, (.5, .45, 1.0, 1.1), blur=3).copy(); stripes(g, 60, 110, 60, PK); stripes(g, 800, 850, 60, PK)
    if b < 0: put(g, txt('この作品の 合言葉', 'gothic', 78, WHITE, INK, 14), 960, 210, back(P(t, .1, .25)), -1.5); a >= 0 and (ptxt(g, word('サイコ', 260, (255, 70, 90), (24, 6, 34)), 560, 470, inn(a), 14, 0, -5), a > .3 and ptxt(g, word('ポップ', 260, (255, 100, 190), (24, 6, 34)), 1320, 520, inn(a - .3), -14, 0, -5))
    else:
        for i, (s, u, e, x, col, fn) in enumerate((('サイコ', 'こわくて^ひどい話', b, 500, (150, 14, 34), 'mincho'), ('ポップ', '明るく^かわいく', c, 1420, (255, 50, 150), 'pop'))):
            if e >= 0: q = back(P(e, 0, .22)); put(g, shape(('psc', i), 760, 560, lambda k, col=col: (rrect(k, 12, 12, 736, 536, 50), fill(k, BLK, .95, col, 18), rrect(k, 12, 12, 736, 150, 50), fill(k, col))), x, 460, q, -2 + 4 * i); put(g, txt(s, 'gothic', 104, WHITE, INK, 10), x, 262, q, -2 + 4 * i); put(g, txt(u, fn, 130, WHITE), x, 540, q, -2 + 4 * i)
        c >= 0 and put(g, txt('＋', 'round', 200, YEL, INK, 24), 960, 460, back(P(c, .1, .2)))
    cap(g); return g
def hyou35(t, ev, arg):  # 同じ作戦
    es = [E(ev, k) for k in 'abcd']; g = dkbg(t, 'mk3', .46); head(g, 'サイコ → ポップ 作戦', back(P(t + .1, 0, .2)))
    for i, (s, u, v) in enumerate((('血', '赤', 'ピンク'), ('学園長', '人体模型', 'かわいいクマ'), ('おしおきの曲', '重い曲', '楽しい曲'))):
        e = es[i]
        if e < 0: continue
        k = eo(P(e, 0, .22)); y = 330 + i * 196; dx = 1600 * (1 - k); blend(g, shape('hy35', 1500, 172, lambda c: (poly(c, [(36, 8), (1492, 8), (1462, 164), (8, 164)]), fill(c, BLK, .95, WHITE, 8), poly(c, [(36, 8), (420, 8), (392, 164), (8, 164)]), fill(c, (90, 80, 120)))), 210 + dx, y - 86); im = txt(s, 'gothic', 72, WHITE); put(g, im, 410 + dx, y, min(1, 350 / im.shape[1])); im = txt(u, 'mincho', 84, (255, 90, 100)); put(g, im, 850 + dx, y, min(1, 380 / im.shape[1])); put(g, shape('ya35', 110, 90, lambda c: (poly(c, [(8, 28), (60, 28), (60, 8), (104, 45), (60, 82), (60, 62), (8, 62)]), fill(c, YEL, 1, INK, 7))), 1110 + dx, y, back(P(e, .25, .2))); im = txt(v, 'pop', 92, (255, 110, 190)); put(g, im, 1430 + dx, y, min(1, 460 / im.shape[1]) * back(P(e, .32, .22)))
    if es[3] >= 0: slam(g, txt('同じ作戦！', 'gothic', 210, WHITE, (200, 10, 90), 34, (0, 0, 0)), 960, 520, P(es[3], 0, .2), -8)
    cap(g); return g
# ---------- クライマックス推理（原作の遊びのパロディ）：マンガのコマを、うめる ----------
def ctall35(t, ev, arg): a = E(ev, 'a'); return C.white(C.cutin(t, TS(), 'M', [('これが', 210, .20, .24, max(0, t - a) and t - a or 99), ('事件の', 210, .30, .60, (t - a + .35) if a >= 0 else 99), ('すべてよ！', 300, .60, .80, (t - a + .8) if a >= 0 else 99)], (255, 70, 160), (110, 10, 80), (255, 40, 140)), .5 * (1 - P(t, 0, .12)))
PAN = (((40, 90), (930, 60), (880, 520), (40, 500)), ((960, 60), (1880, 90), (1880, 500), (910, 520)), ((40, 530), (870, 550), (820, 1040), (40, 1040)), ((900, 550), (1880, 530), (1880, 1040), (850, 1040)))
def climax35(t, ev, arg):
    ts = TS(); es = [E(ev, k) for k in 'abcd']; f = E(ev, 'e'); g = np.empty((H, W, 3), np.uint8); g[:] = (30, 14, 24); blend(g, dots((255, 30, 130), .18), -(ts * 14) % 46 - 46, -46)
    for i, (k, s, fn, px, who, em) in enumerate((('r', '企画では 赤', 'mincho', 92, 'M', 'serious'), ('r', '重すぎる…', 'mincho', 110, 'Z', 'scared'), ('b', 'ペンキ！', 'pop', 120, 'Z', 'happy'), ('p', 'ピンク！', 'gothic', 170, 'Z', 'banzai'))):
        pts = PAN[i]; e = es[i]; x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if e < 0 or i == 3 and f < 0:
            poly_ = np.int32(pts); cv2.fillPoly(g, [poly_], (56, 40, 50), cv2.LINE_AA); cv2.polylines(g, [poly_], True, (150, 130, 170), 8, cv2.LINE_AA); put(g, txt('？', 'gothic', 230, (150, 130, 170) if e < 0 else YEL, INK, 20), cx, cy, 1 + (.06 * math.sin(ts * 9) if e >= 0 else 0)); continue
        q = f if i == 3 else e; w, h = x1 - x0, y1 - y0; sc = S3.scene(W, H, [(k, 0)], q if i in (0, 3) else 3., 0); z = max(w / W, h / H) * (1.18 if i != 1 else 1.5); im = cv2.warpAffine(sc, np.float32([[z, 0, w / 2 - 960 * z], [0, z, h * .5 - (430 if i != 1 else 400) * z]]), (w, h), flags=cv2.INTER_AREA)
        ch = spr30(who, em); 
        if i != 0: put(im, ch, w * (.84 if i != 2 else .20), h * .22, .62 if i != 3 else .72, 0, ay=0.)
        put(im, txt(s, fn, px, WHITE, {'r': (90, 0, 10), 'b': (20, 60, 170), 'p': (24, 6, 34)}[k], px // 6, (0, 0, 0)), w * (.40 if i in (1, 3) else .5 if i == 0 else .62), h * (.42 if i else .5), 1, -5)
        S = np.float32(pts) - np.float32([x0, y0]); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32(S)], 255, cv2.LINE_AA); s4 = np.dstack([im, m]); put(g, s4, cx, cy, (1 + .5 * (1 - eo(P(q, 0, .18)))), 0, cl(q * 9)); q > .15 and cv2.polylines(g, [np.int32(pts)], True, (WHITE if i < 3 else PK)[::-1], 12, cv2.LINE_AA)
    if f >= 0: C.speed(g, ts, (255, 200, 230), .5 * (1 - P(f, .2, .5)), .72, .74); g = S3.shake(g, f, 20)
    put(g, txt('※原作の「クライマックス推理」のパロディです（絵は自作）', 'round', 27, WHITE, INK, 6), 14, 24, ax=0); return g
# ---------- オチ ----------
def jam():
    def f(c):
        BL = ((46, 62, 20), (66, 92, 19), (160, 60, 23), (148, 94, 17), (30, 36, 10), (188, 34, 12), (106, 124, 13), (18, 78, 8), (196, 84, 8)); r = np.random.default_rng(3)
        for d_, col in ((6, (120, 6, 60)), (0, COLS['p'])): [(c.arc(x, y, q + d_, 0, 7), fill(c, col)) for x, y, q in BL]
        for x, y, q in BL[:4]: [(c.arc(x + r.uniform(-.6, .6) * q, y + r.uniform(-.6, .6) * q, 2.6, 0, 7), fill(c, (255, 220, 120))) for _ in range(4)]; c.arc(x - q * .35, y - q * .4, q * .22, 0, 7); fill(c, WHITE, .85)
    return shape('jam35', 214, 150, f)
def face35(g, e, x, y, s): put(g, spr30('Z', e), x, y, s, 0, ay=0.); put(g, jam(), x + (312.5 - 342.5) * s, y + (322 - 8) * s, s * .60)
def ctjam(t, ev, arg):
    a, b = E(ev, 'a'), E(ev, 'b'); ts = TS(); g = cv2.GaussianBlur(cv2.convertScaleAbs(S3.scene(W, H, [('p', -9)], t), alpha=.75), (0, 0), 6); x = 1120 + (7 * math.sin(ts * 55) if b >= 0 else 0); s = 1.5 + .25 * eo(P(a, 0, .3)) * (a >= 0); y = 30 - 90 * eo(P(a, 0, .3)) * (a >= 0) - (9 * abs(math.sin(ts * 8.2)) if b >= 0 else 0)
    face35(g, 'panic' if b >= 0 else 'shock' if a >= 0 else 'happy', x, y, s); put(g, spr30('M', 'jito'), 330, 260, 1.05, 0, ay=0.)
    if a >= 0 and b < 0: k = 360 * eo(P(a, 0, .3)); [cv2.ellipse(g, (int(x - 30 * s), int(y + 322 * s)), (170, 128), -90, 0, k, col, lw, cv2.LINE_AA) for col, lw in (((255, 255, 255), 26), ((40, 30, 235), 14))]; bigt(g, 'ついてる', 1620, 480, back(P(a, .2, .2)), 130, YEL, INK, 24, 5)
    if b >= 0: put(g, txt('ジャムが 合うのだ！！', 'pop', 170, WHITE, (170, 10, 70), 30, (0, 0, 0)), 960, 900, back(P(b, .1, .2)), -4)
    return g
def ctnashi(t, ev, arg):
    a, b, c = (E(ev, k) for k in 'abc'); ts = TS(); g = scr('tri', t, .34, (.5, .5, 1.0, 1.1), blur=5).copy(); C.speed(g, ts, (255, 40, 60), .3); s = 1.06; face35(g, 'cry' if c >= 0 else 'scared', 1560 + (5 * math.sin(ts * 50)), 210, s); put(g, spr30('M', 'angry' if c < 0 else 'jito'), 330, 200, 1.12, 0, ay=0.)
    slam(g, txt('おしおき', 'mincho', 230, WHITE, (190, 10, 40), 38, (0, 0, 0)), 930, 200, P(a, 0, .16), -5); b >= 0 and slam(g, txt('おやつ^なし！', 'gothic', 190, YEL, (120, 10, 20), 32, (0, 0, 0), 1.12), 930, 580, P(b, 0, .2), -6)
    if c >= 0: put(g, txt('血も 涙も ないのだーっ！', 'pop', 140, WHITE, (40, 60, 170), 26, (0, 0, 0)), 960, 900, back(P(c, .05, .2)), -3)
    cap(g); return g
def dotti35(t, ev, arg):
    ts = TS(); g = np.empty((H, W, 3), np.uint8)
    for i, k in enumerate('rp'): g[:, i * 960:(i + 1) * 960] = memo(('dt35', k), lambda: S3.scene(W, H, [(k, 0)], 3., 0)[:, 480:1440].copy())
    cv2.line(g, (960, 0), (960, H), INK[::-1], 28); cv2.line(g, (960, 0), (960, H), WHITE[::-1], 11); band(g, 40, 200, 40, BLK, .95); put(g, txt('どっちが 怖い？', 'gothic', 124, YEL), 960, 98, back(P(t + .1, 0, .2)), -1.2)
    for x, s, col in ((480, '赤', (255, 60, 70)), (1440, 'ピンク', (255, 90, 180))): put(g, txt(s, 'gothic', 190 if len(s) < 2 else 150, col, WHITE, 20, (0, 0, 0)), x, 730, back(P(t, .15 if x < 900 else .45, .2)) * (1 + .03 * math.sin(ts * 7 + x)), -4)
    nt(g); return g
def end35(t, ev, arg): return end30(t, ev, arg)
B = dict(b30.B); B.update({k: globals()[k] for k in 'ctroom ctchigau title35 koto35 dare35 qa35 cero35 eiga35 hakari psy35 hyou35 ctall35 climax35 ctjam ctnashi dotti35 end35'.split()}); B['plate35'] = plate30
