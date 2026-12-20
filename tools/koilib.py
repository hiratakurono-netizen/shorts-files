# 恋の深層心理シリーズ共通の描画部品（12/18 環境リセット後に作り直し）
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
_fc = {}
def fb(px):
    px = max(1, int(px))
    if px not in _fc: _fc[px] = ImageFont.truetype(FONT, px, index=0)   # index0 = JP
    return _fc[px]
def tc(d, xy, s, font, fill, stroke=0, sc='#000'):
    d.text(xy, s, font=font, fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=sc)
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
PINK, DPINK, INK, CARD = (255, 120, 170), (220, 60, 120), (50, 30, 60), (255, 248, 250)
MAN, WOMAN, GRAY = (70, 120, 200), (235, 90, 140), (170, 170, 185)
CX0, CY0, CX1, CY1 = 40, 300, 1040, 1320
def bg(im, d, t):
    for y in range(0, H, 8):
        k = y / H; d.rectangle([0, y, W, y + 8], fill=(int(44 - 26 * k), int(18 - 8 * k), int(56 - 26 * k)))
    rng = np.random.RandomState(3)
    for i in range(14):
        x = (rng.rand() * W + t * 12 * (0.5 + rng.rand())) % (W + 200) - 100; y = rng.rand() * H; r = 30 + rng.rand() * 70
        c = (90 + int(rng.rand() * 40), 40, 90 + int(rng.rand() * 30)); d.ellipse([x - r, y - r, x + r, y + r], fill=c)
def card(d): d.rounded_rectangle([CX0, CY0, CX1, CY1], 40, fill=CARD)
def title(d, s, px=72): tc(d, (540, 205), s, fb(px), '#fff', 10)
def sub(d, text):
    lines = text.split('\n'); fs = 72; lh = 92; h = len(lines) * lh + 50; y0 = 1350
    d.rounded_rectangle([50, y0, W - 50, y0 + h], 34, fill='#fff', outline=DPINK, width=7)
    for i, l in enumerate(lines): tc(d, (540, y0 + 25 + lh / 2 + i * lh), l, fb(fs), INK)
def person(d, x, y, s, col, woman=False):
    r = s * 0.32; hy = y - s * 1.95
    d.ellipse([x - r, hy - r, x + r, hy + r], fill=col)
    if woman: d.polygon([(x, y - s * 1.55), (x - s * 0.55, y - s * 0.45), (x + s * 0.55, y - s * 0.45)], fill=col)
    else: d.rounded_rectangle([x - s * 0.38, y - s * 1.55, x + s * 0.38, y - s * 0.6], int(s * 0.18), fill=col)
    d.rounded_rectangle([x - s * 0.3, y - s * 0.65, x - s * 0.08, y], int(s * 0.1), fill=col); d.rounded_rectangle([x + s * 0.08, y - s * 0.65, x + s * 0.3, y], int(s * 0.1), fill=col)
HEART = [(16 * math.sin(t) ** 3, 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) for t in [i / 120 * 2 * math.pi for i in range(120)]]
def heart(d, x, y, r, col):
    d.polygon([(x + r * hx / 16, y - 0.8 * r + (12 - hy) / 29 * 1.85 * r) for hx, hy in HEART], fill=col)
def broken(d, x, y, r, col):
    heart(d, x, y, r, col); d.line([(x - r * 0.1, y - r * 0.55), (x + r * 0.25, y - r * 0.1), (x - r * 0.2, y + r * 0.35), (x + r * 0.1, y + r * 0.9)], fill=CARD, width=int(r * 0.18))
def phone(d, x, y, s, col):
    d.rounded_rectangle([x - s * 0.5, y - s, x + s * 0.5, y + s], int(s * 0.2), fill=col); d.rectangle([x - s * 0.36, y - s * 0.75, x + s * 0.36, y + s * 0.6], fill='#fff')
