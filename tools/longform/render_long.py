# 16:9 長尺レンダラ（参考動画風レイアウト）
import json, os, re, sys, math, subprocess, wave, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
FB = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
FBo = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
_fc = {}
def F(px, bold=False):
    k = (px, bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(FBo if bold else FB, px, index=0)
    return _fc[k]

SCRIPT = os.environ.get('SCRIPT', 'script_re.py')
WK = os.environ.get('WORK', 'work')
spec = importlib.util.spec_from_file_location('sc', SCRIPT)
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
L = sc.L
durs = json.load(open(f'{WK}/voice_durs.json'))
CF = lambda k, d: getattr(sc, k, d)
ACC = CF('ACC', (170, 30, 40)); ACCD = CF('ACCD', (150, 26, 36))
CARD_BG = CF('CARD_BG', (16, 10, 14)); CARD_LN = CF('CARD_LN', (20, 12, 17)); CARD_BAND = CF('CARD_BAND', (28, 10, 16))
NONE_BG = CF('NONE_BG', (12, 10, 14)); NONE_FG = CF('NONE_FG', (34, 20, 26))
BG_TOP = CF('BG_TOP', (14, 12, 32)); BG_BOT = CF('BG_BOT', (36, 18, 22)); BG_LINE = CF('BG_LINE', (30, 22, 30))
SERIES = CF('SERIES', 'コード:ベロニカの26年'); NONE_BIG = CF('NONE_BIG', 'CODE:Veronica'); NONE_SMALL = CF('NONE_SMALL', '26年の記録')
COPYR = CF('COPYR', '© CAPCOM'); COPY_PX = CF('COPY_PX', 24)
PREVIEW = os.environ.get('PREVIEW')  # "i,j,..." で静止画プレビュー
RANGE = os.environ.get('RANGE')      # "a-b" で部分レンダリング

PX, PY, PW, PH = 200, 88, 1520, 855     # メインパネル
BX, BY, BW, BH = 330, 918, 1260, 150    # 字幕帯
COL = {'Z': (120, 200, 60), 'M': (235, 90, 150), 'N': (120, 130, 150), 'Q': (210, 165, 50), 'X': (130, 90, 190), 'J': (120, 84, 50)}
NAME = {'Z': 'ずんだもん', 'M': '四国めたん', 'N': 'ナレーション', 'Q': '発言の要旨', 'X': 'もうひとりのずんだもん', 'J': '裁判長（寸劇）'}
BGMF = CF('BGMF', {'watch': 'bgm/bgm_cyber29.mp3', 'calm': 'bgm/bgm_cyber45.mp3', 'trap': 'bgm/bgm_cyber19.mp3',
        'dark': 'bgm/bgm_cyber34.mp3', 'emo': 'bgm/bgm_piano24.mp3'})

# ---------- タイムライン ----------
GAP = 0.32
items = []
t = 0.0
for i, row in enumerate(L):
    cues = row[3:]
    pre = 1.3 if any(c.startswith('chap:') and not c.startswith('chap:0|') for c in cues) else 0.0
    d = durs[i]['dur']
    items.append({'i': i, 'who': row[0], 'expr': row[1], 'text': row[2], 'cues': cues, 't0': t, 'vs': t + pre, 'dur': d})
    t += pre + d + GAP + sum(float(c[5:]) for c in cues if c.startswith('hold:'))
TOTAL = t + 2.0
NF = int(TOTAL * FPS)
print('total sec', round(TOTAL, 1), 'frames', NF, flush=True)

# ---------- 状態の展開 ----------
def metan_expr(it):
    t = it['text']
    if any(c == 'se:tsukkomi' for c in it['cues']): return 'angry'
    if '！？' in t or '？！' in t: return 'shock'
    if '…' in t: return 'trouble'
    if t.endswith('ね。') or 'えらい' in t: return 'smile'
    return 'normal'
state = {'cardbg': None, 'visual': ('none', None), 'year': '', 'chap': ('', ''), 'save': None, 'zexpr': 'normal', 'mexpr': 'normal', 'bgm': None}
for it in items:
    vis_changed = False
    for c in it['cues']:
        k, _, v = c.partition(':')
        if k == 'img': state['visual'] = ('img', tuple(v.split('|'))); vis_changed = True; state['cardbg'] = tuple(v.split('|'))
        elif k == 'cardbg': state['cardbg'] = None if v == 'none' else tuple(v.split('|'))
        elif k == 'card': state['visual'] = ('card', tuple(v.split('|')) + (state['cardbg'] if CF('CARD_ON_IMG', False) else None,)); vis_changed = True
        elif k == 'quote': state['visual'] = ('quote', tuple(v.split('|'))); vis_changed = True
        elif k == 'clear': state['visual'] = ('none', None); vis_changed = True
        elif k == 'year': state['year'] = v
        elif k == 'chap':
            n, title = v.split('|'); state['chap'] = (n, title); state['zexpr'] = 'normal'; state['cardbg'] = None
        elif k in ('save', 'badge'): state['save'] = None if v == 'hide' else v
        elif k == 'bgm': state['bgm'] = v
    state['zexpr'] = (it['expr'] or 'normal') if it['who'] == 'Z' else 'normal'
    state['mexpr'] = metan_expr(it) if it['who'] == 'M' else 'normal'
    it['st'] = {k: v for k, v in state.items()}
    it['vis_changed'] = vis_changed
    it['chapcard'] = next((c[5:] for c in it['cues'] if c.startswith('chap:') and not c.startswith('chap:0|')), None)

# ---------- 描画部品 ----------
def bg_base():
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    t = y * (1 - x * 0.5)
    ch = [BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t for i in (2, 1, 0)]
    a = np.stack([np.broadcast_to(c, (H, W)) for c in ch], -1).astype(np.uint8)  # BGR
    # 斜めのうっすら線
    for k in range(-H, W, 48): cv2.line(a, (k, 0), (k + H, H), BG_LINE[::-1], 1, cv2.LINE_AA)
    return a
BG = bg_base()

def rr(d, box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def to_bgra(im):  # PIL RGBA -> np BGRA
    a = np.array(im.convert('RGBA')); return a[:, :, [2, 1, 0, 3]]

def blend(dst, src, x, y, alpha=1.0):
    h, w = src.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]
    if s.shape[2] == 4:
        a = s[:, :, 3:4].astype(np.uint16) * int(alpha * 256) >> 8
        d = dst[y0:y1, x0:x1]
        d[:] = ((s[:, :, :3].astype(np.uint16) * a + d.astype(np.uint16) * (255 - a)) // 255).astype(np.uint8)
    else:
        if alpha >= 0.999: dst[y0:y1, x0:x1] = s
        else: dst[y0:y1, x0:x1] = cv2.addWeighted(s, alpha, dst[y0:y1, x0:x1], 1 - alpha, 0)

def parse_emph(text):
    segs = []; cur = 'w'
    for ch in text:
        if ch == '【': cur = 'y'; continue
        if ch == '】': cur = 'w'; continue
        if ch == '《': cur = 'r'; continue
        if ch == '》': cur = 'w'; continue
        segs.append((ch, cur))
    return segs

ECOL = {'w': (255, 255, 255), 'y': (255, 222, 60), 'r': (255, 85, 85)}
KINSOKU = set('、。！？」』）…ー・，．!?')

def wrap(segs, font, maxw):
    lines = [[]]; wcur = 0
    for ch, c in segs:
        cw = font.getlength(ch)
        if wcur + cw > maxw and lines[-1] and ch not in KINSOKU:
            lines.append([]); wcur = 0
        lines[-1].append((ch, c)); wcur += cw
    return lines

BRK = set('、。！？」』）はがをにとので…')
PUNC = set('、。！？」』）…')
def wrap_bal(segs, font, maxw, nmax=3, strict=False):
    if any(ch == '^' for ch, _ in segs):
        out = [[]]
        for ch, c in segs:
            if ch == '^': out.append([])
            else: out[-1].append((ch, c))
        if strict and any(sum(font.getlength(ch) for ch, _ in ln) > maxw for ln in out): return None
        return out
    tot = sum(font.getlength(ch) for ch, _ in segs)
    if tot <= maxw: return [segs]
    n = min(nmax, int(tot // maxw) + 1)
    lines = []; rest = segs
    for li in range(n - 1):
        rw = sum(font.getlength(ch) for ch, _ in rest); target = rw / (n - li)
        best = None; acc = 0
        for j, (ch, _) in enumerate(rest):
            acc += font.getlength(ch)
            if acc > maxw: break
            if j + 1 < len(rest) and rest[j + 1][0] not in KINSOKU:
                nx = rest[j + 1][0]
                hira = lambda c: '\u3041' <= c <= '\u309f'
                pen = None
                if ch in PUNC and not (ch in '」』）' and nx in 'はもがをとにのでよっ'): pen = 0
                elif ch in BRK and not hira(nx) and nx not in 'ー': pen = 0.22 * maxw
                elif hira(ch) and not hira(nx) and nx not in 'ー・': pen = 0.32 * maxw
                if pen is not None:
                    sc = abs(acc - target) + pen
                    if best is None or sc < best[0]: best = (sc, j + 1)
        if best is None:
            return None if strict else wrap(segs, font, maxw)
        lines.append(rest[:best[1]]); rest = rest[best[1]:]
    lines.append(rest)
    if any(sum(font.getlength(ch) for ch, _ in ln) > maxw for ln in lines): return None if strict else wrap(segs, font, maxw)
    return lines

def draw_rich(d, lines, font, x, y, lh, stroke=5, center_w=None):
    for li, ln in enumerate(lines):
        lw = sum(font.getlength(ch) for ch, _ in ln)
        cx = x + ((center_w - lw) / 2 if center_w else 0)
        for ch, c in ln:
            d.text((cx, y + li * lh), ch, font=font, fill=ECOL[c], stroke_width=stroke, stroke_fill=(10, 10, 14))
            cx += font.getlength(ch)

def subtitle(it):
    im = Image.new('RGBA', (BW, BH + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rr(d, (0, 30, BW, BH + 40), 18, (8, 8, 12, 236), outline=(*COL[it['who']], 255), width=3)
    nm = NAME[it['who']]; f = F(30)
    tw = f.getlength(nm)
    rr(d, (24, 6, 24 + tw + 36, 56), 12, (*COL[it['who']], 255))
    d.text((42, 10), nm, font=F(30), fill=(255, 255, 255))
    segs = parse_emph(it['text'])
    lines = None
    for px in ((50, 46, 42, 39, 36, 34) if any(c == '^' for c, _ in segs) else (50, 46, 42, 39)):
        lines = wrap_bal(segs, F(px), BW - 60, 2, strict=True)
        if lines and len(lines) > 2 and px > 36: lines = None; continue
        if lines: break
    if not lines:
        segs = [(c, k) for c, k in segs if c != '^']
        for px in (50, 46, 42):
            lines = wrap(segs, F(px), BW - 60)
            if len(lines) <= 2: break
    lh = int(px * 1.32)
    y0 = 30 + (BH + 10 - lh * len(lines)) // 2 + 4
    draw_rich(d, lines, F(px), 30, y0, lh, stroke=4)
    return to_bgra(im)

_imgc = {}
def load_img(p):
    if p not in _imgc:
        a = cv2.imread(p, cv2.IMREAD_COLOR)
        h, w = a.shape[:2]
        if w / h < 1.5:  # 縦長・正方形の画面はぼかし背景の上に全体表示
            TW, TH = int(PW * 1.08) + 2, int(PH * 1.08) + 2
            sc = max(TW / w, TH / h)
            bgi = cv2.resize(a, (int(w * sc / 4) + 1, int(h * sc / 4) + 1), interpolation=cv2.INTER_AREA)
            bgi = cv2.GaussianBlur(bgi, (0, 0), 6)
            bgi = cv2.resize(bgi, (int(w * sc) + 1, int(h * sc) + 1), interpolation=cv2.INTER_LINEAR)
            y0 = (bgi.shape[0] - TH) // 2; x0 = (bgi.shape[1] - TW) // 2
            bgi = (bgi[y0:y0 + TH, x0:x0 + TW].astype(np.float32) * 0.42).astype(np.uint8)
            fh = int(PH * 0.86); fs = fh / h; fw = int(w * fs)
            fg = cv2.resize(a, (fw, fh), interpolation=cv2.INTER_NEAREST if fs >= 2 else cv2.INTER_AREA)
            ox = (TW - fw) // 2; oy = (TH - fh) // 2 + 20
            cv2.rectangle(bgi, (ox - 6, oy - 6), (ox + fw + 5, oy + fh + 5), (255, 255, 255), -1)
            bgi[oy:oy + fh, ox:ox + fw] = fg
            _imgc[p] = bgi
            return bgi
        # パネル比率に合わせて中央トリミング（少し余裕を持たせる）
        s = max(PW * 1.08 / w, PH * 1.08 / h)
        a = cv2.resize(a, (int(w * s) + 1, int(h * s) + 1), interpolation=cv2.INTER_AREA)
        _imgc[p] = a
    return _imgc[p]

def caption_bar(cap):
    im = Image.new('RGBA', (PW, 46), (0, 0, 0, 170)); d = ImageDraw.Draw(im)
    d.text((16, 7), cap, font=F(24, True), fill=(235, 235, 235))
    c = COPYR; d.text((PW - 16 - F(COPY_PX).getlength(c), 7 + (24 - COPY_PX) // 2), c, font=F(COPY_PX), fill=(255, 255, 255))
    return to_bgra(im)

def panel_frame():
    im = Image.new('RGBA', (PW + 12, PH + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, PW + 11, PH + 11), outline=(*ACCD, 255), width=6)
    return to_bgra(im)
PFRAME = panel_frame()

def card_img(big, small, bg=None):
    if bg:
        src = load_img(bg[0]); ih, iw = src.shape[:2]; x0 = (iw - PW) // 2; y0 = (ih - PH) // 2
        b = cv2.GaussianBlur(cv2.resize(src[y0:y0 + PH, x0:x0 + PW], (PW // 4, PH // 4), interpolation=cv2.INTER_AREA), (0, 0), 2)
        b = cv2.resize(b, (PW, PH), interpolation=cv2.INTER_LINEAR)
        b = (b.astype(np.float32) * 0.5).astype(np.uint8)
        im = Image.fromarray(cv2.cvtColor(b, cv2.COLOR_BGR2RGB)).convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
        d.rectangle((0, PH // 2 - 170, PW, PH // 2 + 170), fill=(*CARD_BAND, 215))
    else:
        im = Image.new('RGB', (PW, PH), CARD_BG); d = ImageDraw.Draw(im)
        for k in range(0, PW, 6): d.line((k, 0, k, PH), fill=CARD_LN)
        d.rectangle((0, PH // 2 - 170, PW, PH // 2 + 170), fill=CARD_BAND)
    d.rectangle((0, PH // 2 - 170, PW, PH // 2 - 162), fill=ACC)
    d.rectangle((0, PH // 2 + 162, PW, PH // 2 + 170), fill=ACC)
    segs = parse_emph(big)
    for px in (112, 96, 84, 72, 62):
        lines = wrap_bal(segs, F(px), PW - 320, 2)
        if len(lines) <= 2 and (len(lines) == 1 or px <= 84): break
    lh = int(px * 1.2)
    f2 = F(46, True)
    sl = wrap_bal(parse_emph(small), f2, PW - 120, 2)
    tot = lh * len(lines) + 24 + 58 * len(sl)
    by = PH // 2 - tot // 2 - 8
    # 大見出しは黄色を基本色に
    lines = [[(ch, 'y' if c == 'w' else c) for ch, c in ln] for ln in lines]
    draw_rich(d, lines, F(px), 0, by, lh, stroke=6, center_w=PW)
    draw_rich(d, sl, f2, 0, by + lh * len(lines) + 24, 58, stroke=4, center_w=PW)
    im = im.convert('RGB')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def quote_img(who, gist):
    im = Image.new('RGB', (PW, PH), (14, 12, 10)); d = ImageDraw.Draw(im)
    rr(d, (60, 90, PW - 60, PH - 90), 24, (30, 26, 18), outline=(200, 160, 60), width=4)
    d.text((110, 50), '“', font=F(200), fill=(200, 160, 60))
    segs = parse_emph(gist)
    for px in (78, 68, 60):
        lines = wrap_bal(segs, F(px), PW - 260, 3)
        if len(lines) <= 3: break
    lh = int(px * 1.3)
    draw_rich(d, lines, F(px), 0, PH // 2 - 40 - lh * len(lines) // 2, lh, stroke=5, center_w=PW)
    f2 = F(34, True)
    wl = wrap_bal(parse_emph(who), f2, PW - 220, 2)
    draw_rich(d, [[(c, 'y') for c, _ in ln] for ln in wl], f2, 0, PH - 200 - (len(wl) - 1) * 44, 44, stroke=3, center_w=PW)
    d.text((PW - 420, PH - 140), '※発言の要旨（翻訳・要約）', font=F(26, True), fill=(200, 190, 170))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def none_img(chap):
    im = Image.new('RGB', (PW, PH), NONE_BG); d = ImageDraw.Draw(im)
    t = NONE_BIG; fb = F(150) if F(150).getlength(t) < PW - 80 else F(110)
    d.text(((PW - fb.getlength(t)) / 2, PH / 2 - 150), t, font=fb, fill=NONE_FG)
    t2 = NONE_SMALL
    d.text(((PW - F(70).getlength(t2)) / 2, PH / 2 + 30), t2, font=F(70), fill=tuple(min(255, c + 6) for c in NONE_FG))
    if chap[1]:
        t3 = chap[1]
        f3 = F(52); d.text(((PW - f3.getlength(t3)) / 2, PH - 150), t3, font=f3, fill=(200, 200, 210), stroke_width=4, stroke_fill=(0, 0, 0))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def header(year, chap):
    im = Image.new('RGBA', (W, 86), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if year:
        rr(d, (20, 10, 34 + F(54).getlength(year) + 4 + F(30).getlength('年') + 12, 78), 12, (*ACC, 255))
        d.text((34, 6), year, font=F(54), fill=(255, 255, 255))
        d.text((34 + F(54).getlength(year) + 4, 34), '年', font=F(30), fill=(255, 230, 230))
    if chap[1]:
        n = chap[0]
        lab = '' if n == '0' else ('第%s章' % n if n != '6' else '')
        x = int(34 + F(54).getlength(year) + F(30).getlength('年') + 34) if year else 30
        if lab:
            d.text((x, 20), lab, font=F(40), fill=(255, 210, 90))
            d.text((x + F(40).getlength(lab) + 18, 20), chap[1], font=F(40), fill=(240, 240, 245))
        else:
            d.text((x, 20), chap[1], font=F(40), fill=(240, 240, 245))
    t = SERIES
    d.text((W - 30 - F(30).getlength(t), 28), t, font=F(30), fill=(160, 150, 160))
    return to_bgra(im)

SAVE_TXT = CF('BADGES', None) or {'show': ('SAVE 01', '輸送機の前／弾 3発', (90, 160, 230)),
            'stuck': ('SAVE 01', '輸送機の前／弾 3発　詰み', (230, 70, 70)),
            'new': ('SAVE 02', '弾をのこして保存！', (110, 200, 90)),
            'delete': ('SAVE 01', '削除してやり直し', (160, 160, 160))}
BADGE_ICON = CF('BADGE_ICON', 'MEM')
def save_badge(st):
    t1, t2, c = SAVE_TXT[st]
    w1 = F(38).getlength(t1) + 14 + F(20, True).getlength('※創作'); w2 = F(32, True).getlength(t2)
    bw = int(max(430, 116 + max(w1, w2) + 22))
    im = Image.new('RGBA', (bw, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rr(d, (0, 0, bw - 1, 119), 16, (10, 10, 16, 225), outline=(*c, 255), width=4)
    rr(d, (18, 18, 98, 102), 10, (*c, 255))
    rr(d, (32, 30, 84, 66), 6, (20, 24, 30, 255))
    d.text((58 - F(18).getlength(BADGE_ICON) / 2, 70), BADGE_ICON, font=F(18), fill=(255, 255, 255))
    d.text((116, 12), t1, font=F(38), fill=(*c, 255))
    d.text((116 + F(38).getlength(t1) + 14, 26), '※創作', font=F(20, True), fill=(200, 200, 200))
    d.text((116, 62), t2, font=F(32, True), fill=(255, 255, 255))
    return to_bgra(im)

def chap_card(n, title):
    im = Image.new('RGB', (W, H), (8, 6, 10)); d = ImageDraw.Draw(im)
    ly = H // 2 + 110 if n in ('0', '6') else H // 2
    d.rectangle((0, ly - 4, W, ly + 4), fill=ACCD)
    lab = 'はじめに' if n == '0' else ('おわりに' if n == '6' else '第%s章' % n)
    if n in ('0', '6'):
        d.text(((W - F(120).getlength(lab)) / 2, H / 2 - 90), lab, font=F(120), fill=(255, 255, 255))
    else:
        d.text(((W - F(60).getlength(lab)) / 2, H / 2 - 150), lab, font=F(60), fill=(255, 210, 90))
        f = F(92) if F(92).getlength(title) < W - 160 else F(72)
        d.text(((W - f.getlength(title)) / 2, H / 2 + 40), title, font=f, fill=(255, 255, 255))
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

# キャラ
ZH = 610
ZIMG = {}
for e in ['normal', 'happy', 'smug', 'shock', 'sad', 'think', 'point', 'angry']:
    for m in 'oc':
        im = Image.open(f'zun/{e}_{m}.png'); s = ZH / im.height
        im = im.resize((int(im.width * s), ZH), Image.LANCZOS)
        ZIMG[(e, m)] = to_bgra(im)
ZX = 1600
MIMG = {}
for e in ['normal', 'angry', 'shock', 'trouble', 'smile']:
    for m in 'oc':
        im = Image.open(f'met/{e}_{m}.png'); s = ZH / im.height
        im = im.resize((int(im.width * s), ZH), Image.LANCZOS).transpose(Image.FLIP_LEFT_RIGHT)
        MIMG[(e, m)] = to_bgra(im)

def metan_icon(active):
    im = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = (235, 90, 150) if active else (120, 60, 90)
    d.ellipse((4, 4, 166, 166), fill=(40, 16, 30, 255), outline=(*c, 255), width=6)
    d.text((85 - F(34).getlength('めたん') / 2, 62), 'めたん', font=F(34), fill=(255, 255, 255) if active else (180, 160, 170))
    return to_bgra(im)
MET = {True: metan_icon(True), False: metan_icon(False)}

# ---------- 音声 ----------
def _at(it, v):
    return it['vs'] + (it['dur'] + float(v[1:] or 0) if v.startswith('e') else float(v))
import fx as fxm
_ev = []
for it in items:
    for c in it['cues']:
        if c.startswith('fx:'):
            q = c[3:].split('@'); _ev.append((_at(it, q[1] if len(q) > 1 else '0'), q[0], q[2] if len(q) > 2 else ''))
def _vis_end(t):  # いまの画像が次に切り替わる時刻
    cur = [it for it in items if it['t0'] <= t][-1]['st']['visual']
    return next((it['t0'] for it in items if it['t0'] > t and it['st']['visual'] != cur), TOTAL)
_ev = [(t, n, str(_vis_end(t))) if n == 'scorch' else (t, n, a) for t, n, a in _ev]
FXS = fxm.FX(_ev, blend, dict(ZX=ZX, ZH=ZH, W=W, H=H, PX=PX, PY=PY, PW=PW, PH=PH, F=F, to_bgra=to_bgra, zimg=ZIMG, mouth=lambda t: bool(mouth[min(NF - 1, int(t * FPS))]))) if _ev else None

SR = 48000
def read_wav(p):
    with wave.open(p) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2: a = a.reshape(-1, 2).mean(1)
    return a
def read_mp3(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)

N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
spk_track = np.zeros(NF, np.int8)  # 0 無音 1 Z 2 M 3 N/Q
rms = np.zeros(NF, np.float32)
for it in items:
    a = read_wav(f"{WK}/voice/{it['i']:03d}.wav")
    s0 = int(it['vs'] * SR); voice[s0:s0 + len(a)] += a[:max(0, N - s0)]
    f0 = int(it['vs'] * FPS); f1 = int((it['vs'] + it['dur']) * FPS)
    code = {'Z': 1, 'M': 2}.get(it['who'], 3)
    spk_track[f0:f1] = code
    for f in range(f0, min(f1, NF)):
        seg = a[int((f / FPS - it['vs']) * SR):int(((f + 1) / FPS - it['vs']) * SR)]
        rms[f] = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0

def build_audio(path):
    se = np.zeros(N, np.float32); bgm = np.zeros(N, np.float32)
    cache = {}
    for it in items:
        for c in it['cues']:
            if c.startswith('se:'):
                n = c[3:]
                if n not in cache: cache[n] = read_mp3(f'se/{n}.mp3')
                a = cache[n] * (0.38 if n not in ('drumroll', 'despair') else 0.3)
                s0 = int(it['t0'] * SR); e = min(N, s0 + len(a)); se[s0:e] += a[:e - s0]
            elif c.startswith('seat:'):
                n, v, *mx = c[5:].split('@')
                if n not in cache: cache[n] = read_mp3(f'se/{n}.mp3')
                a = cache[n] * 0.34
                if mx: a = a[:int(float(mx[0]) * SR)].copy(); k = min(len(a), int(.3 * SR)); a[-k:] *= np.linspace(1, 0, k)  # 長い音は@秒数で切る
                s0 = int(_at(it, v) * SR); e = min(N, s0 + len(a)); se[s0:e] += a[:e - s0]
    # BGM 区間
    segs = []; cur = None
    for it in items:
        b = it['st']['bgm']
        if b != cur: segs.append([b, it['t0']]); cur = b
    segs.append([None, TOTAL])
    fade = int(1.5 * SR)
    for (b, t0), (_, t1) in zip(segs, segs[1:]):
        if not b: continue
        src = read_mp3(BGMF[b]); s0 = int(t0 * SR); e = min(N, int(t1 * SR) + fade)
        n = e - s0; rep = np.tile(src, n // len(src) + 1)[:n].copy()
        env = np.ones(n, np.float32); k = min(fade, n // 2)
        env[:k] = np.linspace(0, 1, k); env[-k:] = np.minimum(env[-k:], np.linspace(1, 0, k))
        bgm[s0:e] += rep * env
    # ダッキング
    v = np.abs(voice); win = int(0.25 * SR)
    sm = np.convolve(v, np.ones(win, np.float32) / win, 'same')
    duck = np.where(sm > 0.01, 0.10, 0.17).astype(np.float32)
    duck = np.convolve(duck, np.ones(int(0.2 * SR), np.float32) / int(0.2 * SR), 'same')
    mix = voice * 1.0 + se + bgm * duck
    mix = np.tanh(mix * 1.1) * 0.92
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------- フレーム ----------
cache = {}
def get(key, fn):
    if key not in cache:
        if len(cache) > 60: cache.clear()
        cache[key] = fn()
    return cache[key]

item_at = np.zeros(NF, np.int32)
for k, it in enumerate(items):
    item_at[int(it['t0'] * FPS):] = k
vis_start = {}
last = None
for k, it in enumerate(items):
    v = it['st']['visual']
    if v != last: vis_start[k] = it['t0']; last = v
    else: vis_start[k] = vis_start[k - 1]

mouth = np.zeros(NF, bool); op = False
for f in range(NF):
    if rms[f] > 0.06: op = True
    elif rms[f] < 0.03: op = False
    mouth[f] = op and (f % 6 < 4)

def frame(f):
    k = item_at[f]; it = items[k]; st = it['st']; tsec = f / FPS
    out = BG.copy()
    # パネル
    kind, val = st['visual']; vt = tsec - vis_start[k]
    if kind == 'img':
        src = load_img(val[0]); ih, iw = src.shape[:2]
        z = 1.0 + 0.05 * min(vt / 8.0, 1.0)
        sc = min(iw / (PW * 1.0), ih / (PH * 1.0))
        cw, ch = int(PW * sc / z), int(PH * sc / z)
        x0 = (iw - cw) // 2; y0 = (ih - ch) // 2
        crop = cv2.resize(src[y0:y0 + ch, x0:x0 + cw], (PW, PH), interpolation=cv2.INTER_LINEAR)
        p = min(vt / 0.35, 1.0); e = 1 - (1 - p) ** 3
        blend(out, crop, PX + int((1 - e) * 80), PY, alpha=e)
        blend(out, get(('cap', val[1]), lambda: caption_bar(val[1])), PX, PY)
    elif kind == 'card':
        im = get(('card', val), lambda: card_img(*val))
        p = min(vt / 0.25, 1.0); e = 1 - (1 - p) ** 3
        if e < 1:
            s = 0.92 + 0.08 * e; tmp = cv2.resize(im, (int(PW * s), int(PH * s)))
            blend(out, tmp, PX + (PW - tmp.shape[1]) // 2, PY + (PH - tmp.shape[0]) // 2, alpha=e)
        else: blend(out, im, PX, PY)
        if val[2]: blend(out, get(('cap', val[2][1]), lambda: caption_bar(val[2][1])), PX, PY)
    elif kind == 'quote':
        im = get(('q', val), lambda: quote_img(*val)); p = min(vt / 0.3, 1.0)
        blend(out, im, PX, PY, alpha=p)
    else:
        im = get(('none', st['chap']), lambda: none_img(st['chap'])); blend(out, im, PX, PY)
    blend(out, PFRAME, PX - 6, PY - 6)
    blend(out, get(('hdr', st['year'], st['chap']), lambda: header(st['year'], st['chap'])), 0, 0)
    if st['save'] and kind != 'quote':
        sb = get(('save', st['save']), lambda: save_badge(st['save'])); blend(out, sb, PX + PW - 20 - sb.shape[1], PY + 62)
    if FXS: FXS.mid(out, tsec)
    # 字幕（話している間＋直後の間）
    blend(out, get(('sub', k), lambda: subtitle(it)), BX, BY - 40)
    # めたん
    mt = spk_track[f] == 2
    me = st['mexpr']
    mi = MIMG[(me, 'o' if (mt and mouth[f]) else 'c')]
    hid = bool(FXS and FXS.hide(tsec)); frz = bool(FXS and FXS.frozen(tsec))
    if frz: mi = get(('frz', me), lambda: np.dstack([np.clip(MIMG[(me, 'c')][:, :, :3].mean(2, keepdims=True) * np.array([[[.62, .44, .48]]]), 0, 255).astype(np.uint8), MIMG[(me, 'c')][:, :, 3:]]))
    mbob = 0 if frz else int(5 * math.sin(tsec * 2.0 + 1.3)) + (int(4 * abs(math.sin(tsec * 9))) if mt else 0)
    if not hid: blend(out, mi, 6, H - ZH + 24 + mbob)
    # ずんだもん
    talking = spk_track[f] == 1
    ex = st['zexpr'] if (talking or it['who'] == 'Z') else st['zexpr']
    if FXS: ex = FXS.expr(tsec) or ex
    m = 'o' if (talking and mouth[f]) else 'c'
    zi = ZIMG[(ex, m)]
    bob = int(6 * math.sin(tsec * 2.2)) + (int(4 * abs(math.sin(tsec * 9))) if talking else 0)
    dx, dy, sx, sy = FXS.zun(tsec) if FXS else (0, 0, 1, 1)
    if (sx, sy) != (1, 1): zi = fxm.resize(zi, sx, sy)
    if dy < -400: yy = int(H - ZH + 24 + dy)          # 天井側は頭を基準に
    else: yy = int(H + 24 - zi.shape[0] + dy)
    if not hid: blend(out, zi, ZX + (320 - zi.shape[1]) // 2 + dx, yy + (bob if dy == 0 else 0))
    if FXS:
        FXS.top(out, tsec); qx, qy = FXS.shake(tsec)
        if qx or qy: out = cv2.warpAffine(out, np.float32([[1, 0, qx], [0, 1, qy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    # 章カード（フェード、点滅なし）
    if it['chapcard'] is not None and tsec < it['vs'] + 0.9:
        n, title = it['chapcard'].split('|')
        a = min((tsec - it['t0']) / 0.3, 1.0, (it['vs'] + 0.9 - tsec) / 0.4)
        blend(out, get(('chap', n), lambda: chap_card(n, title)), 0, 0, alpha=max(0.0, a))
    # 終端フェード
    if tsec > TOTAL - 1.2:
        out = (out.astype(np.float32) * max(0.0, (TOTAL - tsec) / 1.2)).astype(np.uint8)
    return out

if os.environ.get('SHOTS'):
    os.makedirs(f'{WK}/prev', exist_ok=True)
    for s in os.environ['SHOTS'].split(','): cv2.imwrite(f'{WK}/prev/s{s}.jpg', frame(int(float(s) * FPS)), [cv2.IMWRITE_JPEG_QUALITY, 88])
    sys.exit()
if PREVIEW:
    os.makedirs(f'{WK}/prev', exist_ok=True)
    for s in PREVIEW.split(','):
        k = int(s); it = items[k]
        f = int((it['vs'] + min(1.2, it['dur'] * 0.5)) * FPS)
        cv2.imwrite(f'{WK}/prev/p{k:03d}.jpg', frame(f), [cv2.IMWRITE_JPEG_QUALITY, 88])
    sys.exit()

build_audio(f'{WK}/mix.wav')
print('audio done', flush=True)
if os.environ.get('AUDIO'): sys.exit()  # 音だけ作り直す
fa, fb = 0, NF
if RANGE: a, b = RANGE.split('-'); fa, fb = int(float(a) * FPS), int(float(b) * FPS)
out = f'{WK}/video_{fa}_{fb}.part.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '2', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
import time; t0 = time.time()
for f in range(fa, fb):
    p.stdin.write(frame(f).tobytes())
    if f % 900 == 0: print('frame', f, '/', fb, round(time.time() - t0), 's', flush=True)
p.stdin.close(); p.wait()
os.rename(out, out.replace('.part', ''))
print('done', round(time.time() - t0), 's')
