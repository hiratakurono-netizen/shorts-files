# 恋の深層心理 #3 ゲイン・ロス効果（四国めたんの声のみ・キャラ絵なし）
from koi1 import *
TITLE = '最初は冷たい人の方が好かれる？'
def header3(d): tc(d, (540, 205), TITLE, fb(64), '#fff', 10)
def mini(d, x, y, good, r=34):
    (heart if good else broken)(d, x, y, r, DPINK if good else (130, 130, 150))
PAT = {'gain': [0, 0, 0, 1, 1, 1, 1], 'pos': [1] * 7, 'neg': [0] * 7, 'loss': [1, 1, 1, 0, 0, 0, 0]}
def c_hook(im, d, u):
    person(d, 540, 1260, 260, MAN)
    person(d, 200, 900, 170, WOMAN, True); person(d, 880, 900, 170, WOMAN, True)
    heart(d, 200, 430, 70, PINK)
    k = ease((u - 0.6) / 1.2); heart(d, 880, 430, 30 + 90 * k, DPINK)
    if k > 0.9: d.polygon([(820, 300), (850, 340), (880, 290), (910, 340), (940, 300), (930, 360), (830, 360)], fill=(255, 205, 60))
def bubble(d, x, y, w, h, col=(255, 255, 255)):
    d.rounded_rectangle([x - w, y - h, x + w, y + h], int(h * 0.6), fill=col, outline=(210, 200, 210), width=6)
def c_talk(im, d, u):
    d.rectangle([200, 1050, 880, 1090], fill=(180, 140, 100))
    person(d, 280, 1250, 280, MAN); person(d, 800, 1250, 270, WOMAN, True)
    bubble(d, 330, 500, 110, 60); bubble(d, 760, 600, 110, 60)
    for i in range(3): d.ellipse([290 + i * 40 - 10, 490, 290 + i * 40 + 10, 510], fill=(150, 150, 160)); d.ellipse([720 + i * 40 - 10, 590, 720 + i * 40 + 10, 610], fill=(150, 150, 160))
    tc(d, (540, 400), '7回', fb(110), DPINK, 0)
def ear(d, x, y, s):
    d.ellipse([x - s * 0.6, y - s, x + s * 0.6, y + s], fill=(241, 201, 165)); d.ellipse([x - s * 0.3, y - s * 0.5, x + s * 0.3, y + s * 0.5], fill=(220, 170, 135))
def c_overhear(im, d, u):
    d.rectangle([520, CY0, 560, CY1], fill=(150, 130, 120))
    person(d, 200, 1250, 230, WOMAN, True); person(d, 410, 1250, 220, GRAY)
    d.rounded_rectangle([230, 760, 330, 880], 8, fill='#fff', outline=(170, 170, 185), width=6)
    bubble(d, 280, 470, 150, 70); mini(d, 220, 470, True, 30); mini(d, 300, 470, False, 30)
    person(d, 820, 1250, 260, MAN); ear(d, 700, 720, 70)
    for i in range(3):
        r = 50 + i * 40 + (u * 60) % 40; d.arc([600 - r, 720 - r, 600 + r, 720 + r], 150, 210, fill=DPINK, width=10)
def c_four(im, d, u):
    for row, key in enumerate(('pos', 'neg', 'gain', 'loss')):
        y = 420 + row * 230; k = ease((u - row * 0.3) / 0.6)
        d.rounded_rectangle([CX0 + 30, y - 85, CX1 - 30, y + 85], 30, fill=(250, 238, 244) if row % 2 == 0 else (244, 240, 248))
        for i, g in enumerate(PAT[key]):
            if k * 7 > i: mini(d, 140 + i * 132, y, g, 44)
def c_measure(im, d, u):
    person(d, 330, 1250, 300, MAN)
    x0, y0 = 720, 420; d.rounded_rectangle([x0, y0, x0 + 110, y0 + 720], 55, fill='#fff', outline=(200, 190, 200), width=8)
    d.ellipse([x0 - 30, y0 + 660, x0 + 140, y0 + 830], fill=DPINK)
    k = 0.3 + 0.5 * (0.5 + 0.5 * math.sin(u * 2.5)); d.rounded_rectangle([x0 + 25, y0 + 700 - 640 * k, x0 + 85, y0 + 720], 30, fill=DPINK)
    heart(d, 775, 340, 50, DPINK)
ORDER = [('gain', 1.0), ('pos', 0.8), ('neg', 0.45), ('loss', 0.3)]
def chart(d, u, hl):
    base = 1050
    for i, (key, v) in enumerate(ORDER):
        x = 200 + i * 230; k = ease((u - i * 0.15) / 0.6); h = 560 * v * k
        col = DPINK if key == hl == 'gain' else (110, 110, 140) if key == hl == 'loss' else (235, 200, 215)
        d.rounded_rectangle([x - 85, base - h, x + 85, base], 20, fill=col)
        # 下に評価の流れ（最初→最後）
        a, b = PAT[key][0], PAT[key][-1]; mini(d, x - 42, base + 90, a, 32); tc(d, (x, base + 90), '→', fb(40), INK, 0); mini(d, x + 42, base + 90, b, 32)
    if hl == 'gain' and u > 1.0: d.polygon([(140, 380), (170, 420), (200, 370), (230, 420), (260, 380), (250, 440), (150, 440)], fill=(255, 205, 60))
    if hl == 'loss' and u > 1.0: tc(d, (890, 640), '↓', fb(150), (110, 110, 140), 0)
def c_gain(im, d, u): chart(d, u, 'gain')
def c_loss(im, d, u): chart(d, 9, 'loss')
def c_rule(im, d, u):
    for i in range(5):
        x = 180 + i * 170; y = 1150 - i * 150; d.rectangle([x - 80, y, x + 80, 1220], fill=(235, 200, 215) if i < 4 else DPINK)
    k = ease(u / 1.2); heart(d, 860, 420, 40 + 80 * k, DPINK)
    d.line([(180, 1080), (700, 520)], fill=DPINK, width=22); d.polygon([(740, 480), (660, 510), (720, 570)], fill=DPINK)
def snow(d, x, y, r):
    for a in range(3):
        t = a * math.pi / 3; d.line([(x - r * math.cos(t), y - r * math.sin(t)), (x + r * math.cos(t), y + r * math.sin(t))], fill=(120, 180, 230), width=12)
def c_punch(im, d, u):
    person(d, 280, 1250, 280, WOMAN, True); snow(d, 280, 450, 80)
    k = ease((u - 0.8) / 1.2); person(d, 780 + 160 * k, 1250, 260, MAN)
    if k > 0.3: broken(d, 780 + 160 * k, 480, 70, (110, 110, 140))
    tc(d, (560, 760), '→', fb(130), (150, 150, 165), 0)
def c_next(im, d, u): heart(d, 540, 760, 260, PINK); tc(d, (540, 770), '#4', fb(190), '#fff', 0)
def mk3(art, text):
    def f(im, d, u, s, t):
        bg(im, d, t); d = ImageDraw.Draw(im); header3(d); card(d); art(im, d, u); sub(d, u, text)
    return f
L = [
    ('最初からずっと褒めてくれる人より、もっと好かれる人がいるの。', c_hook, 'ずっと褒める人より\n好かれる人がいる', [('whoosh', 0, .3)]),
    ('1965年の実験。参加した学生は、別の学生と7回おしゃべりをしたの。', c_talk, '別の学生と\n7回おしゃべり', []),
    ('そして毎回、相手が自分のことをどう話しているか、こっそり聞こえるようにしたの。相手は、台本どおりに話す協力者よ。', c_overhear, '相手が自分をどう話すか\nこっそり聞こえる', []),
    ('相手の評価は4通り。ずっと高い。ずっと低い。低いから高いへ。高いから低いへ。', c_four, '評価の変わり方は4通り', []),
    ('最後に、その相手をどのくらい好きか、答えてもらったの。', c_measure, '最後に\n相手をどのくらい好きか', []),
    ('一番好かれたのは、低い評価から高い評価に変わった人。ずっと高評価の人より上だったの。', c_gain, '1位は 低い→高い\nずっと高評価より上', [('ding', 1.0, .35)]),
    ('逆に一番好かれなかったのは、高い評価から低い評価に変わった人。ずっと低評価の人より下よ。', c_loss, '最下位は 高い→低い\nずっと低評価より下', [('drum', 0.4, .4)]),
    ('これがゲイン・ロス効果。評価の変わり方が、心に響くのね。', c_rule, 'ゲイン・ロス効果\n評価の変化が心に響く', []),
    ('だからって、初対面でわざと冷たくするのはやめなさい。その7回目、来ないかもしれないわよ。', c_punch, 'わざと冷たくすると\n7回目は来ないかも', []),
    ('明日も、恋の深層心理を話すわね。', c_next, '明日も\n恋の深層心理', []),
]
SEG3 = [dict(voice=M, speed=1.15, say=s, draw=mk3(a, sb), sfx=fx, zun=False, show_sub=False, punch=False) for s, a, sb, fx in L]
SEG3[-1]['pad'] = 1.2
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ims = []
        for i, sg in enumerate(SEG3):
            im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); s = dict(sg); s['sp'] = 3; sg['draw'](im, d, 2.6, s, i * 3.0); ims.append(im.resize((216, 384)))
        sh = Image.new('RGB', (216 * 5, 768)); [sh.paste(im, ((k % 5) * 216, (k // 5) * 384)) for k, im in enumerate(ims)]; sh.save('/tmp/koi3.jpg')
    else:
        print('ok', build(SEG3, '/home/claude/shorts/out/k_gainloss.mp4', seed=23, speed=1.15, bgvol=0.2))
