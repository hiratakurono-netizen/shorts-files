# 恋の深層心理 #2 単純接触効果（四国めたんの声のみ・キャラ絵なし）
from koi1 import *          # bg, card, sub, person, heart, broken, phone, ease, 色, CX0..CY1
TITLE = '見るだけで好きになる？'
def header2(d): tc(d, (540, 205), TITLE, fb(72), '#fff', 10)
def nobubble(d, x, y, s):
    d.rounded_rectangle([x - s, y - s * 0.6, x + s, y + s * 0.6], int(s * 0.4), fill='#fff', outline=(200, 190, 200), width=6)
    d.polygon([(x - s * 0.3, y + s * 0.55), (x - s * 0.55, y + s * 0.95), (x, y + s * 0.55)], fill='#fff')
    tc(d, (x, y), '…', fb(int(s * 0.8)), (150, 150, 160), 0)
    d.line([(x - s * 0.8, y - s * 0.5), (x + s * 0.8, y + s * 0.5)], fill=(210, 30, 40), width=14)
def c_hook(im, d, u):
    person(d, 300, 1230, 300, MAN); person(d, 790, 1230, 280, WOMAN, True)
    nobubble(d, 540, 520, 140)
    if u > 0.8: k = ease((u - 0.8) / 0.4); heart(d, 300, 470, 40 + 70 * k + 6 * math.sin(u * 8), DPINK)
def hall(d):
    d.rectangle([CX0, CY0, CX1, 520], fill=(90, 120, 100)); d.rectangle([CX0 + 30, CY0 + 30, CX1 - 30, 500], fill=(60, 95, 75))
    for r in range(3):
        y = 1000 + r * 110; d.rectangle([CX0 + 40, y, CX1 - 40, y + 26], fill=(180, 140, 100))
        for c in range(8): person(d, 110 + c * 122, y + 10, 50, GRAY)
def c_class(im, d, u):
    hall(d)
    for i in range(4): person(d, 240 + i * 200, 900, 110, WOMAN, True)
def c_count(im, d, u):
    hall(d)
    for i, n in enumerate((0, 5, 10, 15)):
        x = 240 + i * 200; person(d, x, 860, 110, WOMAN if n else (220, 200, 210), True)
        tc(d, (x, 610), f'{n}回', fb(64), DPINK, 0)
    if u > 1.2: nobubble(d, 900, 420, 70)
def c_rate(im, d, u):
    for i in range(4):
        x = 180 + i * 240; d.rounded_rectangle([x - 100, 380, x + 100, 640], 16, fill=(255, 240, 246), outline=(220, 200, 210), width=6)
        person(d, x, 620, 100, WOMAN, True)
    person(d, 300, 1260, 260, MAN)
    d.rounded_rectangle([520, 820, 900, 1200], 20, fill='#fff', outline=(200, 190, 200), width=6)
    for k in range(4):
        y = 880 + k * 80; d.line([(560, y), (700, y)], fill=(190, 190, 200), width=8)
        for j in range(5): d.ellipse([720 + j * 34, y - 14, 748 + j * 34, y + 14], fill=(255, 205, 60) if j <= k + (1 if u > 1.5 else 0) else (225, 225, 230))
VALS = (3.62, 3.88, 4.25, 4.38)    # 7段階の平均（Moreland & Beach 1992 の要約値）
def c_result(im, d, u):
    base = 1210
    for i, (n, v) in enumerate(zip((0, 5, 10, 15), VALS)):
        x = 220 + i * 215; k = ease((u - i * 0.25) / 0.6); h = (v - 1) / 6 * 640 * k
        d.rounded_rectangle([x - 70, base - h, x + 70, base], 18, fill=DPINK if i == 3 else PINK)
        person(d, x, base - h - 20, 70, WOMAN, True)
        tc(d, (x, base + 50), f'{n}回', fb(54), INK, 0)
    if u > 1.6: heart(d, 865, 440, 60 + 6 * math.sin(u * 8), DPINK)
def c_unaware(im, d, u):
    person(d, 330, 1250, 300, MAN)
    d.ellipse([500, 380, 1000, 800], fill=(240, 236, 246)); d.ellipse([470, 820, 520, 870], fill=(240, 236, 246)); d.ellipse([430, 890, 460, 920], fill=(240, 236, 246))
    person(d, 650, 740, 120, WOMAN, True); tc(d, (850, 590), '？', fb(170), (150, 140, 170), 0)
def eye(d, x, y, s):
    d.ellipse([x - s, y - s * 0.55, x + s, y + s * 0.55], fill='#fff', outline=INK, width=10); d.ellipse([x - s * 0.35, y - s * 0.35, x + s * 0.35, y + s * 0.35], fill=INK)
def c_rule(im, d, u):
    eye(d, 250, 760, 150)
    for i in range(3):
        k = ease((u - i * 0.4) / 0.5); x = 450 + 120 * i
        if k > 0: d.polygon([(x, 720), (x + 60 * k, 760), (x, 800)], fill=PINK)
    heart(d, 830, 760, 120 + 10 * math.sin(u * 8) * (u > 1.2), DPINK)
def c_peak(im, d, u):
    x0, y0, x1, y1 = 150, 1180, 980, 400
    d.line([(x0, y0), (x1, y0)], fill=INK, width=8); d.line([(x0, y0), (x0, y1)], fill=INK, width=8)
    k = ease(u / 1.6); pts = []
    for i in range(int(101 * k) + 1):
        t = i / 100; x = x0 + (x1 - x0) * t; y = y0 - (y0 - y1 - 80) * (1 - ((t - 0.45) / 0.45) ** 2) * (1 if t < 0.45 else 1)
        pts.append((x, max(y1, min(y0, y))))
    if len(pts) > 1: d.line(pts, fill=DPINK, width=14)
    px = x0 + (x1 - x0) * 0.45
    tc(d, (px - 70, y0 + 50), '10', fb(52), INK, 0); tc(d, (px + 70, y0 + 50), '20', fb(52), INK, 0)
    tc(d, (x1 - 40, y0 + 50), '回', fb(52), INK, 0)
    if u > 1.6: heart(d, px, y1 + 20, 55, DPINK)
def c_punch(im, d, u):
    phone(d, 330, 820, 380, (40, 40, 60))
    n = min(7, int(u / 0.25) + 1)
    for i in range(n): d.rounded_rectangle([170 + (i % 2) * 60, 500 + i * 80, 430 + (i % 2) * 60, 560 + i * 80], 26, fill=(120, 210, 120))
    person(d, 800, 1250, 280, GRAY if u > 1.2 else WOMAN, True)
    if u > 1.2: broken(d, 800, 470, 90, (110, 110, 140))
def c_next(im, d, u): heart(d, 540, 760, 260, PINK); tc(d, (540, 770), '#3', fb(190), '#fff', 0)
def mk2(art, text):
    def f(im, d, u, s, t):
        bg(im, d, t); d = ImageDraw.Draw(im); header2(d); card(d); art(im, d, u); sub(d, u, text)
    return f
L = [
    ('一度も話していないのに、好きになってもらえる方法。じつは、あるのよ。', c_hook, '話していないのに\n好かれる方法がある', [('whoosh', 0, .3)]),
    ('1992年、アメリカの大学の実験。見た目の印象がほぼ同じ女性4人に、大きな講義へ、学生のふりをして出てもらったの。', c_class, '印象がほぼ同じ女性4人が\n学生のふりで講義に出る', []),
    ('出席した回数は、0回、5回、10回、15回。誰とも話さず、ただ前の方に座るだけ。', c_count, '出席は0・5・10・15回\n誰とも話さない', []),
    ('学期の終わりに、学生たちへ4人の写真を見せて、魅力的かどうか点数をつけてもらったの。', c_rate, '学期の最後に写真を見せて\n魅力を点数で評価', []),
    ('すると、出席した回数が多い人ほど、魅力的だと評価されたの。', c_result, '出席が多い人ほど\n魅力的と評価された', [('ding', 1.6, .35)]),
    ('しかも、ほとんどの学生は、彼女たちを見かけた覚えがなかったのよ。', c_unaware, '見かけた覚えは\nほとんどなかった', []),
    ('これが単純接触効果。見るだけで、なじみが好意に変わるのね。', c_rule, '単純接触効果\n見るだけで好意が増す', []),
    ('ただし、多ければいいわけじゃない。効果のピークは10回から20回くらい。それ以上は下がることもあるの。', c_peak, 'ピークは10〜20回\n多すぎると下がることも', []),
    ('だから、毎日メッセージを送り続けるのは、単純接触じゃなくて、ただのしつこさよ。', c_punch, '毎日メッセージ連投は\nただのしつこさ', [('drum', 1.2, .4)]),
    ('明日も、恋の深層心理を話すわね。', c_next, '明日も\n恋の深層心理', []),
]
SEG2 = [dict(voice=M, speed=1.15, say=s, draw=mk2(a, sb), sfx=fx, zun=False, show_sub=False, punch=False) for s, a, sb, fx in L]
SEG2[-1]['pad'] = 1.2
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ims = []
        for i, sg in enumerate(SEG2):
            im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); s = dict(sg); s['sp'] = 3; sg['draw'](im, d, 2.6, s, i * 3.0); ims.append(im.resize((216, 384)))
        sh = Image.new('RGB', (216 * 5, 768)); [sh.paste(im, ((k % 5) * 216, (k // 5) * 384)) for k, im in enumerate(ims)]; sh.save('/tmp/koi2.jpg')
    else:
        print('ok', build(SEG2, '/home/claude/shorts/out/k_tanjun.mp4', seed=22, speed=1.15, bgvol=0.2))
