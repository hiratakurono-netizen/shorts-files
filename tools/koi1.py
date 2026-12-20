# 恋の深層心理 #1 吊り橋効果は逆効果にもなる（四国めたんの声のみ・キャラ絵なし）
from vnarr import *
import numpy as np
M = 2
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
PINK, DPINK, INK, CARD = (255, 120, 170), (220, 60, 120), (50, 30, 60), (255, 248, 250)
CX0, CY0, CX1, CY1 = 60, 360, 1020, 1180
def bg(im, d, t):
    for y in range(0, H, 8):
        k = y / H; d.rectangle([0, y, W, y + 8], fill=(int(44 - 26 * k), int(18 - 8 * k), int(56 - 26 * k)))
    rng = np.random.RandomState(3)
    for i in range(14):   # ゆっくり漂う光の玉（点滅なし）
        x = (rng.rand() * W + t * 12 * (0.5 + rng.rand())) % (W + 200) - 100; y = rng.rand() * H; r = 30 + rng.rand() * 70
        c = (90 + int(rng.rand() * 40), 40, 90 + int(rng.rand() * 30)); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    for y in range(0, H, 8):   # 玉を少し沈める
        pass
def header(d):
    d.rounded_rectangle([60, 120, 470, 186], 33, fill=PINK); tc(d, (265, 153), '恋の深層心理 #1', fb(40), '#fff', 0)
    tc(d, (540, 262), '吊り橋効果、じつは逆効果？', fb(76), '#fff', 10)
def card(d):
    d.rounded_rectangle([CX0, CY0, CX1, CY1], 40, fill=CARD)
def sub(d, u, text):
    lines = text.split('\n'); fs = 56; lh = 74; h = len(lines) * lh + 50; y0 = 1235
    d.rounded_rectangle([50, y0, W - 50, y0 + h], 34, fill='#fff', outline=DPINK, width=7)
    for i, l in enumerate(lines): tc(d, (540, y0 + 25 + lh / 2 + i * lh), l, fb(fs), INK, 0)
# ---------------------------------------------------------------- 絵
def bridge(d, high, u, x0=110, x1=970, ytop=560):
    sway = math.sin(u * 3.2) * (14 if high else 0)
    if high:
        d.polygon([(CX0, ytop), (300, ytop), (360, 1060), (CX0, 1060)], fill=(150, 120, 100)); d.polygon([(CX1, ytop), (780, ytop), (720, 1060), (CX1, 1060)], fill=(150, 120, 100))
        d.polygon([(360, 1060), (720, 1060), (680, 1150), (400, 1150)], fill=(120, 170, 210))
        pts = [(300 + (780 - 300) * k / 20, ytop + math.sin(math.pi * k / 20) * (60 + sway)) for k in range(21)]
        d.line(pts, fill=(110, 70, 40), width=14); d.line([(p[0], p[1] - 70) for p in pts], fill=(90, 90, 90), width=4)
        for p in pts[::2]: d.line([p, (p[0], p[1] - 70)], fill=(90, 90, 90), width=3)
        tc(d, (540, 1110), '高さ約70m・ゆれる吊り橋', fb(40), INK, 0)
    else:
        d.rectangle([CX0, 900, CX1, 1060], fill=(160, 200, 120)); d.rectangle([CX0, 1000, CX1, 1060], fill=(120, 170, 210))
        d.rectangle([220, 930, 860, 975], fill=(140, 90, 50)); d.rectangle([220, 880, 860, 892], fill=(140, 90, 50))
        for x in range(240, 860, 80): d.rectangle([x, 880, x + 12, 935], fill=(140, 90, 50))
        tc(d, (540, 1110), '低くて頑丈な橋', fb(40), INK, 0)
def phones(d, n, hit, k, y=430):
    cols = 9 if n > 16 else 8; w = 92
    x0 = 540 - cols * w / 2
    for i in range(n):
        x = x0 + (i % cols) * w + w / 2; yy = y + (i // cols) * 110
        on = i < hit and k > i / max(hit, 1) * 0.8
        col = DPINK if on else (215, 205, 215)
        d.rounded_rectangle([x - 26, yy - 42, x + 26, yy + 42], 10, fill=col); d.rectangle([x - 18, yy - 30, x + 18, yy + 24], fill=(255, 255, 255) if on else (240, 236, 240))
def c_hook(im, d, u):
    bridge(d, True, u, ytop=620)
    r = 60 + 10 * math.sin(u * 6); hx, hy = 540, 560 + 20 * math.sin(u * 3.2)
    heart(d, hx, hy, r, DPINK)
    if u > 1.2:
        k = ease((u - 1.2) / 0.3); s = int(90 * k) + 1
        d.rounded_rectangle([700, 400, 980, 520], 20, outline=(210, 30, 40), width=10); tc(d, (840, 460), '逆効果？', fb(max(10, int(64 * k))), (210, 30, 40), 0)
def heart(d, x, y, r, col):
    d.ellipse([x - r, y - r * 0.8, x, y + r * 0.2], fill=col); d.ellipse([x, y - r * 0.8, x + r, y + r * 0.2], fill=col)
    d.polygon([(x - r * 0.97, y - 0.15 * r), (x + r * 0.97, y - 0.15 * r), (x, y + r * 1.05)], fill=col)
def c_high(im, d, u):
    bridge(d, True, u, ytop=760); phones(d, 18, 9, ease(u / 2.5), 440)
    if u > 2.2: tc(d, (540, 690), '18人中 9人が電話', fb(62), DPINK, 0)
def c_low(im, d, u):
    bridge(d, False, u); phones(d, 16, 2, ease(u / 0.8), 440)
    tc(d, (540, 690), '16人中 2人だけ', fb(62), (90, 90, 120), 0)
def c_mis(im, d, u):
    pts = []
    for i in range(200):
        x = 100 + i * 4.4; ph = (x / 120 - u * 2.2) % 1
        y = 640 - (120 if 0.45 < ph < 0.5 else -50 if 0.5 < ph < 0.55 else 0)
        pts.append((x, y))
    d.line(pts, fill=DPINK, width=8)
    tc(d, (300, 470), '怖さのドキドキ', fb(52), (90, 90, 120), 0); tc(d, (780, 470), '恋のドキドキ？', fb(52), DPINK, 0)
    tc(d, (540, 470), '→', fb(60), INK, 0)
    if u > 1.0: tc(d, (540, 900), 'カラダは同じ反応 → 勘違い', fb(54), INK, 0)
def face_card(d, x, label, up, k, good):
    d.rounded_rectangle([x - 200, 450, x + 200, 1080], 30, fill=(255, 235, 242) if good else (236, 236, 244))
    tc(d, (x, 510), label, fb(40), INK, 0)
    if good: heart(d, x, 700, 70 + 50 * k, DPINK)
    else:
        heart(d, x, 700, 90, (150, 150, 170)); d.line([(x - 10, 620), (x + 25, 690), (x - 15, 740), (x + 10, 790)], fill=(236, 236, 244), width=14)
    arrow = '好き ↑↑' if good else '苦手 ↑↑'
    if k > 0.2: tc(d, (x, 960), arrow, fb(64), DPINK if good else (90, 90, 120), 0)
def c_good(im, d, u): face_card(d, 300, '魅力を感じる相手', True, ease(u / 1.5), True); face_card(d, 780, '感じない相手', True, 0, False) if False else None
def c_both(im, d, u):
    face_card(d, 300, '魅力を感じる相手', True, 1, True); face_card(d, 780, '感じない相手', True, ease(u / 1.0), False)
def c_good1(im, d, u):
    face_card(d, 300, '魅力を感じる相手', True, ease(u / 1.5), True)
    d.rounded_rectangle([580, 450, 980, 1080], 30, fill=(240, 240, 246)); tc(d, (780, 765), '？', fb(160), (200, 200, 215), 0)
def c_amp(im, d, u):
    tc(d, (540, 470), 'ドキドキ ＝ 印象のボリューム', fb(54), INK, 0)
    k = ease(u / 1.5)
    for i, (lab, col, val) in enumerate((('好き', DPINK, 0.45 + 0.45 * k), ('苦手', (110, 110, 140), 0.4 + 0.45 * k))):
        y = 640 + i * 200; tc(d, (190, y + 40), lab, fb(56), col, 0)
        d.rounded_rectangle([280, y, 940, y + 80], 40, fill=(236, 228, 236)); d.rounded_rectangle([280, y, 280 + 660 * val, y + 80], 40, fill=col)
    tc(d, (540, 1060), '好きも苦手も 強くなる', fb(54), DPINK, 0)
def c_salient(im, d, u):
    d.rounded_rectangle([300, 440, 780, 760], 30, fill=(70, 60, 90)); tc(d, (540, 540), '怖さの原因が', fb(56), '#fff', 0); tc(d, (540, 640), 'はっきり', fb(76), (255, 220, 90), 0)
    if u > 0.8: tc(d, (540, 880), '→ 勘違いしにくい', fb(64), DPINK, 0)
    tc(d, (540, 1060), '（1979年・4つの追試）', fb(38), (120, 110, 130), 0)
def c_punch(im, d, u):
    d.polygon([(260, 700), (540, 470), (820, 700)], fill=(80, 60, 100)); d.rectangle([300, 700, 780, 1000], fill=(100, 80, 120))
    d.rectangle([480, 840, 600, 1000], fill=(40, 30, 50)); tc(d, (540, 760), 'お化け屋敷', fb(48), '#fff', 0)
    if u > 1.0:
        k = ease((u - 1.0) / 0.3); d.rounded_rectangle([140, 380, 940, 520], 30, fill=DPINK); tc(d, (540, 450), 'まずは普通に好かれよう', fb(int(56 * k) + 1), '#fff', 0)
def c_next(im, d, u):
    heart(d, 540, 680, 160, PINK); tc(d, (540, 690), '#2', fb(110), '#fff', 0); tc(d, (540, 960), '明日も恋の深層心理', fb(58), INK, 0)
# ---------------------------------------------------------------- 台本
def mk(art, text):
    def f(im, d, u, s, t):
        bg(im, d, t); d = ImageDraw.Draw(im); header(d); card(d); art(im, d, u); sub(d, u, text)
    return f
L = [
    ('吊り橋効果で、好きになってもらう作戦。それ、逆効果になるかもしれないわよ。', c_hook, '吊り橋効果で好かれる作戦\nそれ、逆効果かも', [('whoosh', 0, .3)]),
    ('1974年の実験。高くて揺れる吊り橋を渡った男性は、18人中9人が、橋で会った女性に電話をかけたの。', c_high, '揺れる吊り橋の後\n18人中9人が電話した', []),
    ('低くて頑丈な橋だと、16人中2人だけ。', c_low, '頑丈な橋では\n16人中2人だけ', []),
    ('怖さのドキドキを、恋のドキドキと勘違いした、というわけね。', c_mis, '怖さのドキドキを\n恋と勘違いした', []),
    ('でも1981年の研究では、ドキドキした人は、魅力を感じる相手をもっと好きになった一方で…', c_good1, 'ドキドキした人は\n魅力的な相手をもっと好きに', []),
    ('魅力を感じない相手は、もっと苦手になったの。', c_both, '魅力を感じない相手は\nもっと苦手に', [('drum', 0.3, .4)]),
    ('つまりドキドキは、好きも苦手も、強くしてしまうのね。', c_amp, 'ドキドキは\n好きも苦手も強くする', []),
    ('しかも、怖さの原因がはっきりしていると、勘違いは起きにくい、という追試もあるわ。', c_salient, '怖さの原因がはっきりだと\n勘違いは起きにくい', []),
    ('だから、お化け屋敷デートの前に…まずは普通に、好かれておきなさい。', c_punch, 'お化け屋敷デートの前に\nまずは普通に好かれて', [('ding', 1.0, .35)]),
    ('明日も、恋の深層心理を話すわね。', c_next, '明日も\n恋の深層心理', []),
]
SEG = [dict(voice=M, speed=1.15, say=s, draw=mk(a, sb), sfx=fx, zun=False, show_sub=False, punch=False, pal=None) for s, a, sb, fx in L]
SEG[-1]['pad'] = 1.2
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ims = []
        for i, sg in enumerate(SEG):
            im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); s = dict(sg); s['sp'] = 3; sg['draw'](im, d, 2.6, s, i * 3.0); ims.append(im.resize((216, 384)))
        sh = Image.new('RGB', (216 * 5, 768)); [sh.paste(im, ((k % 5) * 216, (k // 5) * 384)) for k, im in enumerate(ims)]; sh.save('/tmp/koi.jpg')
    else:
        print('ok', build(SEG, '/home/claude/shorts/out/k_turibashi.mp4', seed=21, speed=1.15, bgvol=0.2))
