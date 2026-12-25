# ダンガンロンパ ショート（作り直し）「このクマの声、だれ？」：ゲーム画面の上に、答えの札だけを出す
from boards_dr2 import *
import boards_dr2 as d2
def im2(n): return memo(('g3', n), lambda: cv2.imread(f'img/{n}.jpg'))
def scr3(n, t, k, cam):
    a = im2(n); h, w = a.shape[:2]; s = max(W / w, H / h) * lerp(cam[2], cam[3], eo(P(t, 0, 5))); x = cl(cam[0] * w * s - W / 2, 0, w * s - W); y = cl(cam[1] * h * s - H / 2, 0, h * s - H)
    g = cv2.warpAffine(a, np.float32([[s, 0, -x], [0, s, -y]]), (W, H), flags=cv2.INTER_LINEAR); return dark(g, k) if k < 1 else g
SC = {'a': ('413410/s4', (.42, .38, 1.25, 1.35)), 'b': ('413420/s2', (.5, .42, 1.3, 1.4)), 'c': ('413410/s6', (.52, .30, 1.35, 1.45)), 'g': ('413420/s6', (.5, .34, 1.2, 1.35))}
def bgk(k, t, d=1.): n, c = SC[k]; return scr3(n, t, d, c)
def card(c, w=1240, h=330): return shape(('c3', c, w, h), w, h, lambda k: (rrect(k, 8, 8, w - 16, h - 16, 40), fill(k, (16, 12, 24), .93, c, 14)))
def voice(t, ev, arg):  # arg: 背景|何代目|名前|役|色
    k, no, nm, role, col = arg.split('|'); c = {'b': (70, 170, 255), 'r': (255, 96, 100), 'y': YEL}[col]; r = E(ev, 'r'); g = bgk(k, t)
    q = back(P(t, .05, .28)); put(g, card(c), W / 2, 850, q); put(g, txt(no, 'gothic', 76, WHITE, c, 18, (0, 0, 0)), 520, 690, q, -4)
    if r < 0: put(g, txt(nm, 'gothic', 124, WHITE, INK, 16), W / 2, 850, q)
    else: put(g, txt(nm, 'gothic', 74, WHITE, INK, 12), W / 2, 768, 1); put(g, txt(role, 'gothic', 132, c, INK, 20, (0, 0, 0)), W / 2, 890, back(P(r, 0, .26)) * (1 + .02 * math.sin(t * 9)))
    return g
def hint(t, ev, arg):
    g = bgk('a', t, .8); q = back(P(t, .05, .28)); put(g, card(YEL), W / 2, 850, q); put(g, txt('ヒント', 'gothic', 76, INK, YEL, 18, (0, 0, 0)), 520, 690, q, -4); put(g, txt('ポケットから^ひみつ道具を出すロボット', 'gothic', 78, WHITE, INK, 12), W / 2, 850, q); return g
def all3(t, ev, arg):
    g = bgk('g', t, .55)
    for i, (no, nm, ro, c) in enumerate((('初代', '大山のぶ代さん', 'ドラえもん', (70, 170, 255)), ('2代目', 'TARAKOさん', 'ちびまる子ちゃん', (255, 96, 100)), ('3代目', '水田わさびさん', '今のドラえもん', (70, 170, 255)))):
        q = back(P(t, .05 + .14 * i, .26)); y = 250 + i * 270; put(g, card(c, 1260, 236), W / 2, y, q); put(g, txt(no, 'gothic', 72, WHITE, c, 16), 480, y, q); put(g, txt(nm, 'round', 50, WHITE, INK, 8), 1080, y - 58, q); put(g, txt(ro, 'gothic', 88, c, INK, 14), 1080, y + 28, q)
    return g
def word(t, ev, arg):
    g = vig(bgk('b', t, .5), .4)
    for i, l in enumerate(('かわいい良い子だから', '大切にしてあげてね')): p = P(t, .1 + i * .6, .4); put(g, txt(l, 'mincho', 122, WHITE, INK, 18, (0, 0, 0)), W / 2, 420 + i * 180 + 20 * (1 - eo(p)), 1 + .008 * t, 0, p)
    put(g, txt('大山のぶ代さん（2016年・交代のときの言葉より）', 'round', 40, (236, 206, 150), INK, 8), W / 2, 780, 1, 0, P(t, .5, .3)); return g
B = dict(d2.B, voice=voice, hint=hint, all3=all3, word=word)
