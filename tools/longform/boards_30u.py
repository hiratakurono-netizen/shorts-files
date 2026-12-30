# 『ペルソナ4』ウラ話3選（見やすさ重視）：1画面に1つの話、文字は大きく短く。字幕はYouTubeのボタンや題名と重ならない高さに置く。公式の画像は四角のまま。フードコート・テレビは自作
from boards_30p import *
import boards_30p as p4
CR2 = '©ATLUS ©SEGA　画像：『ペルソナ4 ザ・ゴールデン』　※非公式の個人チャンネルです'
SY = 1250   # 字幕の上のはし
def face(w, e):  # 話している人の顔の丸
    def mk(): 
        a = spr(w, e); h, ww = a.shape[:2]; al = a[:, :, 3]; top = int(np.where(al.max(1) > 40)[0].min()); s = int(ww * (.62 if w == 'Z' else .66)); x0 = int(ww * (.5 if w == 'Z' else .5) - s / 2); c = a[max(0, top - 6):top - 6 + s, max(0, x0):x0 + s]; c = cv2.resize(c, (190, 190), interpolation=cv2.INTER_AREA)
        g = np.full((190, 190, 3), ((206, 240, 170) if w == 'Z' else (255, 214, 232))[::-1], np.uint8); blend(g, c, 0, 0); m = np.zeros((190, 190), np.uint8); cv2.circle(m, (95, 95), 88, 255, -1, cv2.LINE_AA); return np.dstack([g, m])
    return mk()
def sub2(g):  # 字幕：大きく、白地に黒（いちばん読みやすい組み合わせ）
    it = cur(); ts = TS()
    if not it['text'] or ts < it['vs'] - .1: return
    e = eo((ts - it['vs'] + .1) / .12); z = it['who'] == 'Z'; col = (120, 190, 40) if z else (240, 90, 160)
    a, n = subimg(it, 'gothic', 84, 1000, {'w': BK, 'y': (214, 20, 40), 'r': (214, 20, 40)}, WHITE, 2, 1.34); y = SY + 24 * (1 - e)
    blend(g, shape(('sb34', z), 1060, 330, lambda c: (rrect(c, 8, 8, 1044, 314, 30), fill(c, WHITE, 1, BK, 12), rrect(c, 20, 20, 1020, 20, 10), fill(c, col))), 10, y, e); put(g, a, VW / 2, y + 180, min(1, 1000 / a.shape[1]), 0, e)
    put(g, shape(('fr34', z), 214, 214, lambda c: (c.arc(107, 107, 98, 0, 7), fill(c, WHITE, 1, col, 12))), 104, y - 4, e * .82); put(g, face(it['who'], it['ex'] if 'ex' in it else 'normal'), 104, y - 4, e * .82)
def note34(g, s=''): put(g, txt(CR2, 'round', 25, WHITE, BK, 5), VW / 2, 1612); s and put(g, txt(s, 'round', 30, P4Y, BK, 6), VW / 2, 1656)
def bar3(g, n, s, q=1.):  # 上の見出し：番号と、いまの話
    y = -260 * (1 - q); blend(g, shape('br34', VW, 250, lambda c: (c.rectangle(0, 0, VW, 214), fill(c, BK), [(c.rectangle(0, 214 + i * 7, VW, 7), fill(c, RB[i])) for i in range(5)])), 0, y)
    put(g, shape(('no34', n), 180, 180, lambda c: (rrect(c, 10, 10, 160, 160, 26), fill(c, P4Y))), 108, 106 + y); put(g, txt(n, 'gothic', 140, BK), 108, 104 + y); im = txt(s, 'gothic', 96, WHITE); put(g, im, 214, 88 + y, min(1, 830 / im.shape[1]), ax=0)
    for i in range(3): on = str(i + 1) == n; x = 226 + i * 92; cv2.rectangle(g, (x, int(170 + y)), (x + 78, int(184 + y)), (P4Y if on else (92, 92, 96))[::-1], -1) if y > -40 else None
def plate(g, s, y, q, col=P4Y, px=120, tc=BK): im = txt(s, 'gothic', px, tc); w = int(min(1030, im.shape[1] + 90)); h = px + 66; put(g, shape(('pl34', w, h, col), w, h, lambda c: (rrect(c, 8, 8, w - 16, h - 16, 24), fill(c, col, 1, BK, 12))), VW / 2, y, q); put(g, im, VW / 2, y - 2, q * min(1, (w - 70) / im.shape[1]))
def tag34(g, s, x, y, q, col, tc, px=84): im = txt(s, 'gothic', px, tc); w = im.shape[1] + 60; put(g, shape(('tg34', w, col), w, px + 44, lambda c: (rrect(c, 7, 7, w - 14, px + 30, 20), fill(c, col, 1, BK, 10))), x, y, q); put(g, im, x, y - 2, q)
def bg34(k=0): g = np.empty((VH, VW, 3), np.uint8); g[:] = (P4Y if not k else (46, 40, 52))[::-1]; d = shape(('d34', k), VW + 160, VH + 160, lambda c: [(c.arc(i * 80 + (j % 2) * 40, j * 40, 9, 0, 7), fill(c, P4O if not k else P4Y, .35 if not k else .07)) for j in range(52) for i in range(16)]); ts = TS(); blend(g, d, -(ts * 16) % 80 - 80, -80); return g
IY = 320
def ring(g, x, y, r, q):  # 赤い丸で、場所を示す
    if q > 0: cv2.ellipse(g, (int(x), int(y)), (int(r), int(r)), -90, 0, 360 * q, WHITE[::-1] if 0 else (255, 255, 255), 26, cv2.LINE_AA); cv2.ellipse(g, (int(x), int(y)), (int(r), int(r)), -90, 0, 360 * q, (50, 30, 230), 14, cv2.LINE_AA)
YK = (900, IY + 150, 150)   # s6 の中の、雪子の顔
def cthook(t, ev, arg):
    g = bg34(1); a = E(ev, 'a'); panel(g, 's6', IY, 1); blend(g, shape('br34', VW, 250, lambda c: (c.rectangle(0, 0, VW, 214), fill(c, BK), [(c.rectangle(0, 214 + i * 7, VW, 7), fill(c, RB[i])) for i in range(5)])), 0, 0); put(g, txt('最初の 犯人候補は…', 'gothic', 96, P4Y), VW / 2, 106); ring(g, *YK, eo(P(t, .15, .35))); t > .4 and plate(g, 'この子！？', 1055, back(P(t, .4, .2)), (230, 30, 50), 130, WHITE); sub2(g); note34(g); return g
LIST = (('1', 'フードコートで 聞き込み'), ('2', '黄色で 社内が 大もめ'), ('3', '最初の 犯人候補'))
def rows(g, q, hide=0, y0=420, dy=250, on=-1):
    for i, (n, s) in enumerate(LIST):
        k = back(q[i]); y = y0 + i * dy; s = '？？？' if hide and i == 2 else s; hot = on in (-1, i); put(g, shape(('rw34', hot), 1000, 216, lambda c: (rrect(c, 10, 10, 980, 196, 28), fill(c, WHITE if hot else (200, 196, 180), 1, BK, 12))), VW / 2, y, k); put(g, shape(('no35',), 160, 160, lambda c: (rrect(c, 10, 10, 140, 140, 24), fill(c, BK))), 146, y, k); put(g, txt(n, 'gothic', 120, P4Y), 146, y - 2, k); im = txt(s, 'gothic', 80, BK if i < 2 else (214, 20, 40)); put(g, im, 620, y - 2, k * min(1, 740 / im.shape[1]))
def titlebar(g, s, px=104): blend(g, shape('br34', VW, 250, lambda c: (c.rectangle(0, 0, VW, 214), fill(c, BK), [(c.rectangle(0, 214 + i * 7, VW, 7), fill(c, RB[i])) for i in range(5)])), 0, 0); im = txt(s, 'gothic', px, P4Y); put(g, im, VW / 2, 106, min(1, 1010 / im.shape[1]))
def ctlist(t, ev, arg): g = bg34(); titlebar(g, 'ペルソナ4 ウラ話3選'); rows(g, [P(t, .1 + .22 * i, .2) for i in range(3)], 1); sub2(g); note34(g); return g
def ctnum(t, ev, arg):  # 番号の大きな札
    n, s = arg.split('|'); g = bg34(1 if n == '3' else 0); bar3(g, n, 'ウラ話'); k = back(P(t, 0, .22)); put(g, shape('nb34', 520, 520, lambda c: (rrect(c, 16, 16, 488, 488, 70), fill(c, BK, 1, WHITE, 16))), VW / 2, 560, k); put(g, txt(n, 'gothic', 430, P4Y), VW / 2, 552, k); plate(g, s, 960, back(P(t, .25, .2)), WHITE if n != '3' else (230, 30, 50), 112, BK if n != '3' else WHITE); sub2(g); note34(g); return g
def court34():  # フードコート（自作）
    def f(c):
        c.rectangle(0, 0, VW, 1260); fill(c, (255, 240, 206)); [(c.rectangle(x, 300, 250, 190), fill(c, (190, 226, 246), 1, BK, 9), c.rectangle(x + 120, 300, 9, 190), fill(c, BK)) for x in (40, 415, 790)]
        for i, (col, x) in enumerate((((226, 60, 50), 20), ((60, 130, 210), 370), ((70, 160, 80), 720))): c.rectangle(x, 560, 340, 330); fill(c, (246, 246, 240), 1, BK, 10); [(poly(c, [(x + k * 56.7, 560), (x + (k + 1) * 56.7, 560), (x + (k + 1) * 56.7, 640), (x + k * 56.7, 640)]), fill(c, col if k % 2 == 0 else WHITE, 1, BK, 5)) for k in range(6)]; c.rectangle(x + 14, 760, 312, 130); fill(c, (206, 172, 130), 1, BK, 8)
        c.rectangle(0, 890, VW, 1100); fill(c, (226, 206, 176)); c.rectangle(0, 886, VW, 10); fill(c, BK); [(c.move_to(540 + q * 90, 896), c.line_to(540 + q * 640, 1920), rgb(c, (200, 178, 146)), c.set_line_width(6), c.stroke()) for q in range(-6, 7)]
    g = memo('fc34', lambda: (lambda a: ([put(a, txt(s, 'gothic', 60, BK), x, 700) for s, x in (('ラーメン', 190), ('うどん', 540), ('アイス', 890))], a)[1])(shape('fcs34', VW, VH, f)[:, :, :3].copy())).copy(); return g
def table(g): blend(g, shape('tb34', 900, 330, lambda c: (c.rectangle(420, 90, 60, 230), fill(c, (120, 120, 132), 1, BK, 9), c.save(), c.translate(450, 70), c.scale(1, .16), c.arc(0, 0, 430, 0, 7), c.restore(), fill(c, (250, 250, 250), 1, BK, 12), c.move_to(560, 20), c.curve_to(566, 84, 700, 84, 706, 20), c.close_path(), fill(c, (220, 40, 40), 1, BK, 9), c.save(), c.translate(633, 20), c.scale(1, .24), c.arc(0, 0, 74, 0, 7), c.restore(), fill(c, (250, 220, 150), 1, BK, 8), c.rectangle(610, -4, 10, 26), fill(c, (150, 90, 50)))), 90, 1000)
def ctfood(t, ev, arg):  # 聞き込み
    a, b = E(ev, 'a'), E(ev, 'b'); g = court34(); em = 'normal' if a < 0 else ('panic' if b >= 0 else 'hip'); man(g, 'M', 'point' if a >= 0 else 'normal', 230, 1180, .60); man(g, 'Z', em, 830, 1180, .60); table(g); bar3(g, '1', 'フードコートで 聞き込み')
    if a < 0: plate(g, '田舎の ジャスコ', 380, back(P(t, .1, .2)), WHITE, 112)
    else: q = back(P(a, 0, .22)); put(g, bubble(1000, 330, WHITE, BK, 50, .24), VW / 2, 450, q); put(g, txt('殺人事件を 解くゲームって^どう思う？', 'gothic', 82, BK), VW / 2, 425, q * .98)
    sub2(g); note34(g, '※場面は 自作のイメージです'); return g
def ctimg(t, ev, arg):  # 公式の画像＋ひとこと
    n, h, im, s = arg.split('|')[:4]; a = E(ev, 'a'); g = bg34(1 if n == '3' else 0); bar3(g, n, h); panel(g, im, IY, P(t, 0, .2)); s and a >= 0 and plate(g, s, 1055, back(P(a, 0, .2)), P4Y if n == '3' else WHITE, 112); sub2(g); note34(g); return g
def ctcolor(t, ev, arg):  # 寒い色 → 黄色
    a, b = E(ev, 'a'), E(ev, 'b'); g = bg34(1); bar3(g, '2', '黄色で 社内が 大もめ')
    for i, (y, col, s, u, e, tc) in enumerate(((520, (40, 120, 220), '『3』', '寒い色', t, WHITE), (900, P4Y, '『4』', 'あたたかい色', a, BK))):
        if e < 0: continue
        k = back(P(e, .05, .22)); put(g, shape(('cl34', i), 980, 330, lambda c, col=col: (rrect(c, 12, 12, 956, 306, 40), fill(c, col, 1, WHITE, 14))), VW / 2, y, k); put(g, txt(s, 'gothic', 170, tc), 290, y, k); im = txt(u, 'gothic', 96, tc); put(g, im, 720, y, k * min(1, 500 / im.shape[1]))
    a >= 0 and put(g, shape('ya34', 160, 110, lambda c: (poly(c, [(10, 10), (150, 10), (80, 100)]), fill(c, WHITE, 1, BK, 10))), VW / 2, 712, back(P(a, 0, .2))); sub2(g); note34(g); return g
def ctdebate(t, ev, arg):  # 議論
    ts = TS(); g = bg34(1); bar3(g, '2', '黄色で 社内が 大もめ'); put(g, shape('yq34', 420, 420, lambda c: (rrect(c, 14, 14, 392, 392, 50), fill(c, P4Y, 1, WHITE, 16))), VW / 2, 640, back(P(t, 0, .2))); put(g, txt('黄色', 'gothic', 160, BK), VW / 2, 636, back(P(t, 0, .2)))
    for i, (x, y, s) in enumerate(((180, 430, '！？'), (900, 430, '？'), (170, 820, '…'), (910, 820, '！'))): put(g, bubble(270, 180, WHITE, BK, 60, .5), x, y, back(P(t, .25 + .14 * i, .18)) * (1 + .03 * math.sin(ts * 7 + i))); put(g, txt(s, 'gothic', 110, (214, 20, 40)), x, y - 14, back(P(t, .25 + .14 * i, .18)))
    plate(g, '大きな 議論に！', 1040, back(P(t, .7, .2)), (230, 30, 50), 120, WHITE); sub2(g); note34(g); return g
def tvpic():  # 画面に映す、黄色い絵（自作）
    def mk(): a = np.empty((380, 700, 3), np.uint8); a[:] = P4Y[::-1]; [cv2.rectangle(a, (0, 316 + i * 13), (700, 329 + i * 13), RB[i][::-1], -1) for i in range(5)]; blend(a, cv2.resize(spr('Z', 'happy')[:520], None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA), 410, 24); put(a, txt('黄色', 'gothic', 150, BK), 210, 170); return a
    return memo('tvp34', mk)
def cttv(t, ev, arg):  # 今の画面と、昔のテレビ（見え方は自作のイメージ）
    a, b = E(ev, 'a'), E(ev, 'b'); ts = TS(); g = bg34(1); bar3(g, '2', '黄色で 社内が 大もめ'); p = tvpic(); q = eo(P(t, .05, .2)); x = 330
    for i, y in enumerate((300, 760)):
        blend(g, shape(('tvb34', i), 760, 440, lambda c, i=i: (rrect(c, 8, 8, 744, 424, 20 if i == 0 else 50), fill(c, (30, 30, 34) if i == 0 else (150, 110, 80), 1, WHITE, 10))), x - 30, y - 30)
        s = p.copy()
        if i: # ブラウン管：うすく、にじんで、横しま
            s = cv2.GaussianBlur(s, (0, 0), 2.2); s = cv2.addWeighted(s, .52, np.full_like(s, 246), .48, 0); s[::4] = (s[::4] * .84).astype(np.uint8); m = np.zeros((380, 700), np.uint8); m[:] = 0; cv2.fillPoly(m, [np.array([(350 + 346 * np.sign(math.cos(q)) * abs(math.cos(q)) ** .34, 190 + 186 * np.sign(math.sin(q)) * abs(math.sin(q)) ** .34) for q in np.linspace(0, 6.283, 120)], np.int32)], 255, cv2.LINE_AA); s = np.where(m[:, :, None] > 0, s, np.array([80, 110, 150], np.uint8))
        g[y:y + 380, x:x + 700] = s
        put(g, txt(('今の^画面', '昔の^テレビ')[i], 'gothic', 76, WHITE, BK, 12), 160, y + 190)
    if a >= 0: tag34(g, 'うすい', 480, 768, back(P(a, 0, .2)), WHITE, BK)
    if b >= 0: tag34(g, '目が つかれる', 760, 1128, back(P(b, 0, .2)), (230, 30, 50), WHITE)
    sub2(g); note34(g, '※見え方は 自作のイメージです'); return g
def ctcards(t, ev, arg):  # 犯人は、何度か変わった
    a = E(ev, 'a'); ts = TS(); g = bg34(1); bar3(g, '3', '最初の 犯人候補')
    for i in range(3):
        k = back(P(t, .1 + .3 * i, .2)); old = i < 2 and t > .4 + .3 * i; x = 200 + i * 340; put(g, shape(('cd34', old), 310, 430, lambda c, old=old: (rrect(c, 12, 12, 286, 406, 26), fill(c, WHITE if not old else (150, 146, 156), 1, BK, 12), c.arc(155, 160, 62, 0, 7), fill(c, BK if not old else (96, 92, 104)), c.move_to(50, 330), c.curve_to(56, 236, 254, 236, 260, 330), c.close_path(), fill(c, BK if not old else (96, 92, 104)))), x, 600, k); put(g, txt('？', 'gothic', 110, P4Y if not old else (170, 166, 176)), x, 545, k); old and put(g, shape('bt34', 200, 200, lambda c: (rgb(c, (230, 30, 50)), c.set_line_width(28), c.move_to(24, 24), c.line_to(176, 176), c.move_to(176, 24), c.line_to(24, 176), c.stroke())), x, 600, back(P(t, .4 + .3 * i, .15)))
    a >= 0 and plate(g, '何度か 変わった', 985, back(P(a, 0, .2)), P4Y, 116); sub2(g); note34(g); return g
def ctyuki(t, ev, arg):  # 天城雪子
    a, b = E(ev, 'a'), E(ev, 'b'); g = bg34(1); bar3(g, '3', '最初の 犯人候補'); panel(g, 's6', IY, 1 if a >= 0 else 0)
    if a < 0: put(g, txt('？', 'gothic', 520, P4Y, WHITE, 30), VW / 2, 660, 1 + .05 * math.sin(TS() * 8)); plate(g, '最初に 出た名前は', 1050, back(P(t, .1, .2)), WHITE, 100)
    else: ring(g, *YK, eo(P(a, .1, .3))); plate(g, '仲間の 天城雪子', 1055, back(P(a, .05, .2)), (230, 30, 50), 124, WHITE)
    sub2(g); note34(g); return g
def ctask34(t, ev, arg): g = bg34(); titlebar(g, 'どれが びっくり？'); rows(g, [P(t, .05 + .12 * i, .2) for i in range(3)], 0, 420, 235); plate(g, 'コメントで 教えてね', 1080, back(P(t, .6, .2)), BK, 88, P4Y); sub2(g); note34(g); return g
def ctaeon(t, ev, arg):  # オチ
    a = E(ev, 'a'); g = court34(); man(g, 'M', 'jito' if a >= 0 else 'normal', 230, 1180, .60); man(g, 'Z', 'cry' if a >= 0 else 'banzai', 830, 1180, .60); table(g); titlebar(g, 'ペルソナ4 ウラ話3選'); a >= 0 and plate(g, 'もう イオンよ', 420, back(P(a, 0, .2)), (170, 40, 130), 130, WHITE); a < 0 and plate(g, 'ジャスコへ 行くのだ！', 420, back(P(t, .1, .2)), WHITE, 96); sub2(g); note34(g, '※場面は 自作のイメージです'); return g
B = {k: v for k, v in globals().items() if k.startswith('ct') and callable(v)}
