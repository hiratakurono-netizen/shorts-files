# 恋の深層心理 #5（最終回）似た者どうしの法則（四国めたんの声のみ・キャラ絵なし）
from koilib import *
TITLE = '似た者どうしは惹かれ合う？'
def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col)
def sheet(d, x, y, marks, col, w=190, h=330):
    d.rounded_rectangle([x - w, y - h, x + w, y + h], 20, fill='#fff', outline=(200, 190, 200), width=8)
    for i, m in enumerate(marks):
        yy = y - h + 70 + i * 100; d.line([(x - w + 40, yy), (x + 20, yy)], fill=(200, 200, 210), width=10)
        cx = x + w - 70
        if m == 'o': d.ellipse([cx - 30, yy - 30, cx + 30, yy + 30], outline=col, width=12)
        elif m == 'x': d.line([(cx - 26, yy - 26), (cx + 26, yy + 26)], fill=(150, 150, 165), width=12); d.line([(cx - 26, yy + 26), (cx + 26, yy - 26)], fill=(150, 150, 165), width=12)
def c_hook(im, d, u):
    person(d, 260, 1250, 280, MAN); person(d, 820, 1250, 270, WOMAN, True)
    star(d, 260, 520, 80, (255, 205, 60)); star(d, 820, 520, 80, (255, 205, 60)); tc(d, (540, 520), '＝', fb(130), INK)
    if u > 1.0: heart(d, 540, 820, 50 + 40 * ease((u - 1.0) / 0.5), DPINK)
def c_survey(im, d, u):
    person(d, 260, 1250, 290, MAN); sheet(d, 720, 800, ['o', 'o', 'o', 'o', 'o'][:1 + int(min(4, u * 2))], MAN)
def c_fake(im, d, u):
    YOU = ['o', 'o', 'o', 'o', 'o']; ST = ['o', 'x', 'o', 'o', 'x']
    sheet(d, 270, 820, YOU, MAN); sheet(d, 810, 820, ST, WOMAN)
    person(d, 270, 470, 70, MAN); person(d, 810, 470, 70, GRAY)
    tc(d, (810, 333), '？', fb(40), '#fff')
    if u > 1.2:
        for i, m in enumerate(ST):
            if m == 'o': yy = 820 - 330 + 70 + i * 100; d.line([(430, yy), (650, yy)], fill=DPINK, width=10)
def c_rate(im, d, u):
    person(d, 300, 1250, 300, MAN)
    x0, y0 = 720, 420; d.rounded_rectangle([x0, y0, x0 + 110, y0 + 720], 55, fill='#fff', outline=(200, 190, 200), width=8)
    d.ellipse([x0 - 30, y0 + 660, x0 + 140, y0 + 830], fill=DPINK)
    k = 0.3 + 0.5 * (0.5 + 0.5 * math.sin(u * 2.5)); d.rounded_rectangle([x0 + 25, y0 + 700 - 640 * k, x0 + 85, y0 + 720], 30, fill=DPINK)
    heart(d, 775, 340, 50, DPINK)
def c_result(im, d, u):
    x0, y0, x1, y1 = 170, 1180, 960, 420
    d.line([(x0, y0), (x1, y0)], fill=INK, width=8); d.line([(x0, y0), (x0, y1)], fill=INK, width=8)
    k = ease(u / 1.5); pts = [(x0 + (x1 - x0) * t, y0 - 60 - (y0 - y1 - 140) * t) for t in (0, 0.25, 0.5, 0.75, 1.0)]
    m = int(k * 4)
    for i in range(m): d.line([pts[i], pts[i + 1]], fill=DPINK, width=14)
    for i in range(m + 1): d.ellipse([pts[i][0] - 22, pts[i][1] - 22, pts[i][0] + 22, pts[i][1] + 22], fill=DPINK)
    tc(d, (x0, y0 + 55), '0%', fb(52), INK); tc(d, (x1, y0 + 55), '100%', fb(52), INK)
    heart(d, x0 - 10, y1 + 10, 40, DPINK)
    if u > 1.5: heart(d, x1 - 40, y1 + 40, 60, DPINK)
def think(d, x, y, w, h):
    d.ellipse([x - w, y - h, x + w, y + h], fill=(240, 236, 246)); d.ellipse([x - w * 0.15 - 30, y + h + 20, x - w * 0.15 + 10, y + h + 60], fill=(240, 236, 246))
def c_couple(im, d, u):
    person(d, 170, 1250, 200, MAN); person(d, 350, 1250, 190, WOMAN, True); heart(d, 260, 700, 60, DPINK)
    k = ease(u / 1.2); base = 1090
    d.rounded_rectangle([540, base - 110 * k - 20, 720, base], 20, fill=(200, 200, 215)); tc(d, (630, base + 110), '＝', fb(110), INK)
    d.rounded_rectangle([800, base - 620 * k - 20, 980, base], 20, fill=DPINK)
    think(d, 890, base + 105, 95, 70); tc(d, (890, base + 105), '＝', fb(100), INK)
def c_rule(im, d, u):
    person(d, 250, 1250, 260, MAN); person(d, 830, 1250, 250, WOMAN, True)
    think(d, 540, 560, 260, 170); tc(d, (470, 560), '＝', fb(150), INK); heart(d, 640, 540, 60 + 8 * math.sin(u * 8), DPINK)
def c_punch(im, d, u):
    person(d, 200, 1250, 280, MAN); person(d, 860, 1250, 270, GRAY if u > 1.4 else WOMAN, True)
    n = min(5, int(u / 0.3) + 1)
    for i in range(n):
        x = 380 + (i % 2) * 90; y = 400 + i * 95
        d.rounded_rectangle([x, y, x + 200, y + 80], 30, fill='#fff', outline=(200, 190, 200), width=6); tc(d, (x + 100, y + 40), '！', fb(60), MAN)
    if u > 1.4: d.polygon([(920, 560), (900, 620), (940, 620)], fill=(120, 180, 230)); broken(d, 860, 440, 70, (110, 110, 140))
def c_end(im, d, u):
    for i in range(5):
        k = ease((u - i * 0.2) / 0.4); x = 160 + i * 190
        if k > 0: heart(d, x, 520, 60 * k, PINK if i < 4 else DPINK); tc(d, (x, 528), f'{i + 1}', fb(int(50 * k) + 1), '#fff')
    heart(d, 540, 940, 220, DPINK); tc(d, (540, 950), 'おわり', fb(90), '#fff')
def mk5(art, text):
    def f(im, d, u, s, t):
        bg(im, d, t); d = ImageDraw.Draw(im); title(d, TITLE); card(d); art(im, d, u); sub(d, text)
    return f
L = [
    ('似た者どうしは、本当に惹かれ合うの？シリーズ最終回は、似た者どうしの法則よ。', c_hook, '似た者どうしは\n本当に惹かれ合う？', [('whoosh', 0, .3)]),
    ('1960年代の実験。まず学生に、いろいろな話題について、意見のアンケートに答えてもらったの。', c_survey, 'まず学生が\n意見のアンケートに回答', []),
    ('後日、知らない学生の答えだというアンケートを見せたの。でも実はそれ、本人の答えと合う所と違う所を、研究者がわざと調節したものよ。', c_fake, '知らない人の答え…\n実は研究者が調節したもの', [('paper', 0.3, .4)]),
    ('そして、その知らない人を、どのくらい好きになれそうか、点数をつけてもらったの。', c_rate, 'その人を どのくらい\n好きになれそうか採点', []),
    ('結果は、意見が合う割合が多いほど、好感度もまっすぐ上がったの。', c_result, '意見が合うほど\n好感度がまっすぐ上がる', [('ding', 1.5, .35)]),
    ('でも、すでに付き合っている2人では、本当に似ているかより、似てると感じているかの方が、好意とつながっていたの。', c_couple, '付き合っている2人では\n「似てると感じる」が大事', []),
    ('つまり大事なのは、似ていることより、似ていると感じられることね。', c_rule, '似ていることより\n似ていると感じられること', []),
    ('だからって、相手の好きなものに、全部わたしも！って言うのはやめなさい。すぐバレるから。', c_punch, '全部「わたしも！」は\nすぐバレる', [('drum', 1.4, .4)]),
    ('恋の深層心理シリーズは、これでおしまい。どの回が一番役に立ったか、コメントで教えてね。', c_end, 'シリーズおしまい\nどの回が役に立った？', []),
]
SCENES = L
def render():
    from kbuild import build
    return build([(say, mk5(a, sb), fx) for say, a, sb, fx in L], '/home/claude/shorts/out/k_ruiji.mp4')
if __name__ == '__main__':
    ims = []
    for i, (say, a, sb, fx) in enumerate(L):
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); mk5(a, sb)(im, d, 2.6, {}, i * 3.0); ims.append(im.resize((216, 384)))
    sh = Image.new('RGB', (216 * 5, 768)); [sh.paste(im, ((k % 5) * 216, (k // 5) * 384)) for k, im in enumerate(ims)]; sh.save('/tmp/koi5.jpg'); print('preview ok')
