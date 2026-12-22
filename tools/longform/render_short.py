# 縦型ショート（1080x1920）。render_long.py の部品をそのまま使い、配置だけ縦画面用に差し替える
# 台本に SH_TITLE（上部の題名。改行は/、《》赤 【】黄）を書く
import re
src = open('render_long.py').read()
def r(a, b, n=1):
    global src
    assert src.count(a) >= 1, a
    src = src.replace(a, b)
r("W, H, FPS = 1920, 1080, 30", "W, H, FPS = 1080, 1658, 30\nOY = 262")
r("PX, PY, PW, PH = 200, 88, 1520, 855", "PX, PY, PW, PH = 20, 88, 1040, 610")
r("BX, BY, BW, BH = 330, 918, 1260, 150", "BX, BY, BW, BH = 30, 752, 1020, 236")
r("GAP = 0.32", "GAP = 0.16"); r("TOTAL = t + 2.0", "TOTAL = t + 0.5")
r("ZH = 610", "ZH = 640"); r("ZX = 1600", "ZX = 700")
r("F(px), PW - 320, 2)", "F(px), PW - 60, 2)"); r("for px in (112, 96, 84, 72, 62)", "for px in (104, 92, 80, 70, 62)")
r("F(px), PW - 260, 3)", "F(px), PW - 170, 3)"); r("PH // 2 - 40 - lh * len(lines) // 2", "PH // 2 - 60 - lh * len(lines) // 2")
r("(50, 46, 42, 39, 36, 34) if any(c == '^' for c, _ in segs) else (50, 46, 42, 39)", "(68, 62, 58, 54)")
r("lines = wrap_bal(segs, F(px), BW - 60, 2, strict=True)", "lines = wrap_bal(segs, F(px), BW - 60, 2 if px > 58 else 3, strict=True)")
r("if lines and len(lines) > 2 and px > 36: lines = None; continue", "if lines and len(lines) > 2 and px > 58: lines = None; continue")
r("        for px in (50, 46, 42):\n            lines = wrap(segs, F(px), BW - 60)\n            if len(lines) <= 2: break", "        for px in (58, 54, 50):\n            lines = wrap(segs, F(px), BW - 60)\n            if len(lines) <= 3: break")
r("px * 1.32)", "px * 1.26)")
r("mouth=lambda t:", "SC=.9, PDX=545, PDY=1330, mouth=lambda t:")
r("def frame(f):", '''def title_img():
    im = Image.new('RGBA', (W, OY + 86), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ls = CF('SH_TITLE', SERIES).split('/')
    d.rectangle((0, 0, W, OY + 80), fill=(*CARD_BG, 255)); d.rectangle((0, OY + 72, W, OY + 80), fill=(*ACC, 255))
    y = 84
    for l in ls:
        sg = parse_emph(l); n = ''.join(c for c, _ in sg); px = min(112, int((W - 60) / max(1, F(100).getlength(n)) * 100)); draw_rich(d, [sg], F(px), 0, y, px, stroke=6, center_w=W); y += int(px * 1.14)
    return to_bgra(im)
def frame(f):
    v = inner(f); o = np.zeros((1920, W, 3), np.uint8); o[OY:] = v
    ti = get('ttl', title_img); a = ti[..., 3:4].astype(np.uint16); o[:ti.shape[0]] = ((ti[..., :3].astype(np.uint16) * a + o[:ti.shape[0]].astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)
    return o
def inner(f):''')
r("    blend(out, get(('hdr', st['year'], st['chap']), lambda: header(st['year'], st['chap'])), 0, 0)\n", "")
r("if tsec > TOTAL - 1.2:", "if False:")
r("'-s', f'{W}x{H}'", "'-s', '1080x1920'")
exec(compile(src, 'render_short', 'exec'))
