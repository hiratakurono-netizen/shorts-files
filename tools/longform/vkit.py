# 縦ショート（1080x1920）の共通部品：字幕を、ゲームに合わせた見た目で画面側に描く
from hqlib import *
import hqlib, court as C, budoux
hqlib.FN['dot'] = 'fonts/DotGothic16-Regular.ttf'; VW, VH = 1080, 1920; _bp = budoux.load_default_japanese_parser()
C.SZ[:] = [VW, VH]; TS = lambda: C.FR / FPS; R3 = (255, 84, 90)
def E(ev, k): return ev.get(k, -1)
def cur(): return C.RM.its[C.RM.idx[C.FR]]
def talking(w): it = cur(); return it['who'] == w and it['vs'] <= TS() < it['vs'] + it['dur']
def spr(w, e, sc=1.): m = C.RM.mouth[C.FR] if talking(w) else 'h' if w == 'Z' and e in ('panic', 'shock', 'scared', 'cry') else 'c'; return C.RM.chara(w, e, m, int((C.RM.blinkZ if w == 'Z' else C.RM.blinkM)[C.FR]) if e != 'panic' else 0)
def stand(g, w, e, x, y, s=1., rot=0.):  # しゃべると少しはずむ立ち絵（y=頭の上）
    ts = TS(); b = (9 * (.45 if CALM else 1)) * abs(math.sin(ts * (5 if CALM else 8.2))) if talking(w) else 3 * math.sin(ts * 1.7); put(g, spr(w, e), x, y - b, s, rot, 1, 1, 1 + .008 * math.sin(ts * 2.3), ay=0.)
def lines(it, font, px, lim):  # 句読点を消して、2行までに分ける
    def mk():
        if '^' in it['text']:
            ls = [C.RM.strip_punc(segs(x)) for x in it['text'].split('^')]; p = px
            while max(sum(C.RM.cw(F(font, p), c, p) for c, _ in l) for l in ls) > lim: p -= 3
            return ls, p
        s = C.RM.strip_punc(segs(it['text'])); raw = ''.join(c for c, _ in s); p = px
        while True:
            f = F(font, p); wd = lambda q: sum(C.RM.cw(f, c, p) for c, _ in q)
            if wd(s) <= lim: return [s], p
            best = None; n = 0
            for w in _bp.parse(raw)[:-1]:
                n += len(w)
                if raw[n - 1] in '「『（' or raw[n] in '！？」』）…ー〜': continue
                a, b = wd(s[:n]), wd(s[n:])
                if max(a, b) <= lim: v = abs(a - b) + (0 if raw[n - 1] in '\u2003\u2005！？…' else 60); best = min(best, (v, n)) if best else (v, n)
            if best: return [s[:best[1]], s[best[1]:]], p
            p -= 3
    return memo(('vl', it['i'], font, px, lim), mk)
def subimg(it, font, px, lim, cols, st, sw, lh=1.24):
    def mk():
        ls, p = lines(it, font, px, lim); f = F(font, p); L = int(p * lh); w = lim + 2 * sw + 40; im = Image.new('RGBA', (w, L * len(ls) + 2 * sw + 30), (*st, 0)); d = ImageDraw.Draw(im)
        for pas in (0, 1):
            for i, l in enumerate(ls):
                l = [q for q in l]; 
                while l and l[-1][0] in '\u2003\u2005': l.pop()
                while l and l[0][0] in '\u2003\u2005': l.pop(0)
                x = (w - sum(C.RM.cw(f, c, p) for c, _ in l)) / 2; y = sw + 8 + i * L
                for c, k in l:
                    if c not in '\u2003\u2005': d.text((x, y), c, font=f, fill=(*(st if not pas else cols[k]), 255), stroke_width=0 if pas else sw, stroke_fill=(*st, 255))
                    x += C.RM.cw(f, c, p)
        return bgra(im), len(ls)
    return memo(('vs', it['i'], font, px, lim, st, sw), mk)
def fit(a, w, h=None):  # 公式の画像：形も色も変えずに、幅に合わせる
    k = w / a.shape[1]; return cv2.resize(a, (w, int(a.shape[0] * k)), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
def paste(g, a, x, y):  # 左上 x,y（はみ出しは切る）
    x, y = int(x), int(y); h, w = a.shape[:2]; X0, Y0, X1, Y1 = max(x, 0), max(y, 0), min(x + w, VW), min(y + h, VH)
    if X1 > X0 and Y1 > Y0: g[Y0:Y1, X0:X1] = a[Y0 - y:Y1 - y, X0 - x:X1 - x]
