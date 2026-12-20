# 恋の深層心理 #4 自己開示の返報性（36の質問）（四国めたんの声のみ・キャラ絵なし）
from koilib import *
TITLE = '45分で仲良くなる質問？'
def header4(d): title(d, TITLE)
DEEP = [(190, 220, 245), (110, 160, 220), (40, 80, 160)]
def qcard(d, x, y, s, col, q='？'):
    d.rounded_rectangle([x - s * 0.7, y - s, x + s * 0.7, y + s], int(s * 0.18), fill=col, outline='#fff', width=max(3, int(s * 0.06)))
    tc(d, (x, y), q, fb(int(s * 1.0)), '#fff', 0)
def clock(d, x, y, r, k):
    d.ellipse([x - r, y - r, x + r, y + r], fill='#fff', outline=INK, width=12)
    d.pieslice([x - r + 16, y - r + 16, x + r - 16, y + r - 16], -90, -90 + 270 * k, fill=PINK)
    d.line([(x, y), (x + (r - 30) * math.cos(math.radians(-90 + 270 * k)), y + (r - 30) * math.sin(math.radians(-90 + 270 * k)))], fill=INK, width=12)
def c_hook(im, d, u):
    person(d, 230, 1250, 280, MAN); person(d, 850, 1250, 270, WOMAN, True)
    k = ease(u / 2.0); clock(d, 540, 520, 150, k); tc(d, (540, 760), '45分', fb(90), DPINK, 0)
    if u > 1.6: heart(d, 540, 950, 60 + 40 * ease((u - 1.6) / 0.6), DPINK)
def c_pair(im, d, u):
    d.rectangle([220, 1050, 860, 1090], fill=(180, 140, 100))
    person(d, 230, 1250, 280, MAN); person(d, 850, 1250, 270, WOMAN, True)
    ph = (u * 0.8) % 1; x = 380 + 320 * (ph if int(u * 0.8) % 2 == 0 else 1 - ph)
    qcard(d, x, 600, 110, DPINK)
    d.line([(380, 820), (700, 820)], fill=(200, 190, 200), width=10); d.polygon([(720, 820), (690, 800), (690, 840)], fill=(200, 190, 200)); d.polygon([(360, 820), (390, 800), (390, 840)], fill=(200, 190, 200))
def c_sets(im, d, u):
    for i in range(3):
        k = ease((u - i * 0.5) / 0.5); x = 220 + i * 320; y = 560 + i * 150
        if k > 0: qcard(d, x, y, 120 * (0.6 + 0.4 * k), DEEP[i])
        tc(d, (x, y + 200), '15分', fb(60), INK, 0)
    d.line([(150, 1150), (930, 1150)], fill=INK, width=8)
    tc(d, (540, 1230), '浅い  →  深い', fb(64), (40, 80, 160), 0)
def sun(d, x, y, r):
    for a in range(8):
        t = a * math.pi / 4; d.line([(x + r * 1.2 * math.cos(t), y + r * 1.2 * math.sin(t)), (x + r * 1.6 * math.cos(t), y + r * 1.6 * math.sin(t))], fill=(255, 180, 40), width=12)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 205, 60))
def c_control(im, d, u):
    d.rounded_rectangle([CX0 + 20, CY0 + 20, 530, CY1 - 20], 30, fill=(236, 242, 252)); d.rounded_rectangle([550, CY0 + 20, CX1 - 20, CY1 - 20], 30, fill=(252, 248, 236))
    person(d, 180, 1250, 190, MAN); person(d, 400, 1250, 180, WOMAN, True); qcard(d, 290, 560, 110, DEEP[2])
    person(d, 690, 1250, 190, MAN); person(d, 910, 1250, 180, WOMAN, True); sun(d, 800, 560, 70)
def circles(d, x, y, r, ov, col):
    d.ellipse([x - r - (1 - ov) * r, y - r, x + r - (1 - ov) * r, y + r], outline=MAN, width=14)
    d.ellipse([x - r + (1 - ov) * r, y - r, x + r + (1 - ov) * r, y + r], outline=col, width=14)
def c_measure(im, d, u):
    person(d, 230, 1250, 280, MAN)
    d.rounded_rectangle([450, 400, 1000, 1200], 24, fill='#fff', outline=(200, 190, 200), width=8)
    for i, ov in enumerate((0.0, 0.35, 0.7, 1.0)):
        y = 520 + i * 180; circles(d, 700, y, 60, ov * 0.95, DPINK)
        if u > 1.0 and i == 3 - int(u * 1.5) % 4: d.rounded_rectangle([480, y - 80, 970, y + 80], 20, outline=(255, 180, 40), width=8)
def c_result(im, d, u):
    k = ease(u / 1.4)
    d.rounded_rectangle([CX0 + 20, CY0 + 20, 530, CY1 - 20], 30, fill=(236, 242, 252)); d.rounded_rectangle([550, CY0 + 20, CX1 - 20, CY1 - 20], 30, fill=(252, 248, 236))
    qcard(d, 290, 450, 80, DEEP[2]); sun(d, 800, 450, 55)
    circles(d, 290, 820, 110, 0.15 + 0.75 * k, DPINK); circles(d, 800, 820, 110, 0.15 + 0.15 * k, DPINK)
    if u > 1.4: heart(d, 290, 1120, 80, DPINK)
def c_rule(im, d, u):
    person(d, 230, 1250, 280, MAN); person(d, 850, 1250, 270, WOMAN, True)
    for i in range(4):
        k = ease((u - i * 0.5) / 0.4); left = i % 2 == 0; y = 470 + i * 140
        if k > 0:
            x = 380 + 320 * (k if left else 1 - k); heart(d, x, y, 40 + 8 * i, DPINK if left else PINK)
    tc(d, (540, 1060), '⇄', fb(140), INK, 0)
def c_punch(im, d, u):
    person(d, 260, 1250, 280, MAN); person(d, 840, 1250, 260, GRAY, True)
    k = ease(u / 0.6); qcard(d, 560, 380 + 260 * k, 170, (30, 40, 90), '？')
    if u > 0.8:
        for i in range(3): d.ellipse([700 + i * 90, 360 + (i % 2) * 30, 790 + i * 90, 430 + (i % 2) * 30], fill=(150, 150, 170))
        d.polygon([(880, 760), (860, 820), (900, 820)], fill=(120, 180, 230))
def c_next(im, d, u): heart(d, 540, 760, 260, PINK); tc(d, (540, 770), '#5', fb(190), '#fff', 0)
def mk4(art, text):
    def f(im, d, u, s, t):
        bg(im, d, t); d = ImageDraw.Draw(im); header4(d); card(d); art(im, d, u); sub(d, text)
    return f
L = [
    ('たった45分で、初対面の人と、ぐっと近くなれる質問があるの。', c_hook, '45分で 初対面の人と\nぐっと近くなれる', [('whoosh', 0, .3)]),
    ('1997年の実験。初対面の大学生がペアになって、用意された質問を、交互に聞き合ったの。', c_pair, '初対面のペアが\n質問を交互に聞き合う', []),
    ('質問は3つのセット。だんだん深くなって、最後は家族のことまで。15分ずつ、合計45分よ。', c_sets, '3セット・だんだん深く\n15分ずつ 合計45分', []),
    ('比べたのは、天気の話みたいな、浅い質問を聞き合ったペア。', c_control, '比べたのは\n浅い質問のペア', []),
    ('最後に、相手とどのくらい近く感じるか、アンケートで答えてもらったの。', c_measure, '相手をどのくらい\n近く感じるか回答', []),
    ('すると、深い質問を聞き合ったペアの方が、相手をずっと近く感じていたの。', c_result, '深い質問のペアの方が\nずっと近く感じた', [('ding', 1.4, .35)]),
    ('ポイントは、自分を少しずつ見せて、相手も同じだけ見せること。これが、自己開示の返報性よ。', c_rule, '少しずつ見せ合う\n＝自己開示の返報性', []),
    ('ただし、いきなり最後の重い質問からはダメ。初対面でそれをやったら、ただの重い人だから。', c_punch, 'いきなり重い質問は\nただの重い人', [('drum', 0.6, .4)]),
    ('明日は、いよいよ最終回。恋の深層心理を話すわね。', c_next, '明日は最終回', []),
]
SCENES = L
if __name__ == '__main__':
    ims = []
    for i, (say, a, sb, fx) in enumerate(L):
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); mk4(a, sb)(im, d, 2.6, {}, i * 3.0); ims.append(im.resize((216, 384)))
    sh = Image.new('RGB', (216 * 5, 768)); [sh.paste(im, ((k % 5) * 216, (k // 5) * 384)) for k, im in enumerate(ims)]; sh.save('/tmp/koi4.jpg'); print('preview ok')

def render():
    from kbuild import build
    return build([(say, mk4(a, sb), fx) for say, a, sb, fx in L], '/home/claude/shorts/out/k_36q.mp4')
