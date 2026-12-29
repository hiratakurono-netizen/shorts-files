# 高品質版の縦ショート（1080x1920）。台本の合図：cam:中心x,中心y,幅>… / top:上の題 / lab:曲名 / link:長尺への案内
import os, sys, subprocess
os.environ.setdefault('RANGE', '0-0'); RG = os.environ.pop('RANGE')
import render_hq as R
from hqlib import *
import hqlib, boards_os
# 縦では横の見出しと注記が切れるので、場面側では消して、ここで描き直す
boards_os.head = lambda *a, **k: None; _t = boards_os.txt; boards_os.txt = lambda v, *a, **k: _t('　' if v.startswith('※') else v, *a, **k)
for m in (R.bd,): m.head = lambda *a, **k: None
if hasattr(R.bd, 'cap'): R.bd.cap = lambda *a, **k: None
T1, T2, TC = getattr(R.sc, 'THEME', ((52, 16, 40), (20, 10, 18), ROSE))
VW, VH, PH, PY = 1080, 1920, 864, 262; its, bgs, L = R.its, R.bgs, R.L; g1 = R.g1
R.SUBW = 1030; R.SCH.update(Z=.66, M=.70)
R.PS.update(normal=dict(Z=(800, 1385, 1.1, 1), M=(262, 1352, 1.08, 1)), monly=dict(Z=(800, 1960, 1, 0), M=(262, 1352, 1.08, 1)), hide=dict(Z=(800, 1960, 1.1, 0), M=(262, 1960, 1.1, 0)))
cams, tops, labs, links = [], [], [], []
for it in its:
    c = g1(it['cs'], 'cam'); 
    if c: cams.append((it['t0'], [list(map(float, x.split(','))) for x in c.split('>')]))
    elif g1(it['cs'], 'bg'): cams.append((it['t0'], [[960, 610, 1150], [960, 625, 1120]] if g1(it['cs'], 'bg').startswith('img') else [[960, 500, 1350], [960, 500, 1290]]))
    if g1(it['cs'], 'top'): tops.append((it['t0'], g1(it['cs'], 'top')))
    if g1(it['cs'], 'lab'): labs.append((it['t0'], it['t1'], g1(it['cs'], 'lab'), R.mp3(R.sc.BGMF[g1(it['cs'], 'bgm')], 1)[:, 0]))
    if g1(it['cs'], 'link'): links.append(it['t0'])
nums = [(it['t0'], it['t1'], g1(it['cs'], 'num').split('|')) for it in its if g1(it['cs'], 'num')]
R.poss[0] = (-1., 'monly'); cams[0] = (-1., cams[0][1]); tops[0] = (-1., tops[0][1])
for i, c in enumerate(cams): cams[i] = (*c, cams[i + 1][0] if i + 1 < len(cams) else R.TOTAL)
def panel(ts, k):
    b = bgs[k]; w = R.CONV(b, ts) if b['a'][0] == 'board' else R.img_bg(b, ts) if b['a'][0] == 'img' else R.room(b, ts)
    a, (q0, q1), e = [c for c in cams if c[0] <= ts + 1e-6][-1]; p = eio((ts - a) / (e - a)); cx, cy, cw = [lerp(u, v, p) for u, v in zip(q0, q1)]; ch = cw * PH / VW; x = cl(cx - cw / 2, 0, W - cw); y = cl(cy - ch / 2, 0, H - ch); s = VW / cw
    g = cv2.warpAffine(w, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (VW, PH), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_LINEAR)
    if b['a'][0] == 'img': blend(g, shape('capS', VW, 74, lambda c: (c.rectangle(0, 0, VW, 74), rgb(c, (8, 8, 14), .62), c.fill())), 0, PH - 74); blend(g, txt(b['a'][2], 'round', 24, (236, 238, 246), INK, 4), 6, PH - 86); blend(g, txt(R.sc.COPYR, 'round', 24, WHITE, INK, 4), 6, PH - 54)
    if hasattr(R.bd, 'cap') and b['a'][0] == 'board': blend(g, txt(R.sc.COPYR, 'round', 26, WHITE, INK, 5), 8, PH - 58)
    if b['a'][1] == 'kikaku': blend(g, txt('※紙のデザインは再現イメージです（題名は、2回目の社内会議のもの）', 'round', 26, WHITE, INK, 5), 14, PH - 52)
    return g
BG = None
def base(ts):
    def mk():
        k = np.linspace(0, 1, VH)[:, None, None]; a = np.array(T1[::-1], np.float32) * (1 - k) + np.array(T2[::-1], np.float32) * k; return np.clip(np.broadcast_to(a, (VH, VW, 3)), 0, 255).astype(np.uint8)
    g = memo('sbase', mk).copy(); d = shape('sdots', VW + 120, VH + 120, lambda c: [(c.arc(i * 60 + (j % 2) * 30, j * 60, 8, 0, 7), fill(c, TC, .10)) for j in range(34) for i in range(21)]); blend(g, d, -(ts * 12) % 60 - 60, -(ts * 9) % 120 - 120 + 60); return g
def card(g, v, fn, c, on, n, z):
    put(g, shape(f'songcard{n}{on}', 520, 144, lambda q: (rrect(q, 6, 6, 508, 132, 26), fill(q, (30, 14, 30), 1, c if on else (96, 84, 100), 8))), 775, 1440 + 170 * n, z); put(g, txt(v, fn, 78, c if on else (120, 108, 124), INK, 8), 775, 1440 + 170 * n, z)
def frame(f):
    if hasattr(R.bd, 'C'): R.bd.C.FR = f
    ts = f / FPS; it = its[R.idx[f]]; k = R.bix[f]; CT = lambda j: bgs[j]['a'][1][:2] == 'ct'
    if CT(k):  # 学級裁判：画面いっぱい
        g = R.CONV(bgs[k], ts)
        if it['text'] and ts >= it['vs'] - .12 and 'nosub:1' not in it['cs']: e = eo((ts - it['vs'] + .12) / .14); blend(g, R.subtitle(it), (VW - R.SUBW) / 2, getattr(R.sc, 'CTSUB', 1255) + 20 * (1 - e), e)
        return g
    g = base(ts); p = panel(ts, k); d = ts - bgs[k]['t']
    if k and d < .16 and not CT(k - 1) and bgs[k]['a'][1] != 'press': x = int(VW * (1 - eo(d / .16))); o = panel(bgs[k]['t'] - 1e-3, k - 1); n = np.empty_like(p); n[:, x:] = p[:, :VW - x]; n[:, :x] = o[:, VW - x:] if x else o[:, :0]; p = n
    g[PY:PY + PH] = p; g[PY - 8:PY] = TC[::-1]; g[PY + PH:PY + PH + 8] = TC[::-1]
    a, v = [x for x in tops if x[0] <= ts + 1e-6][-1]; q = back((ts - a) / .28) if a > .2 else 1; ls = v.split('^')
    for i, l in enumerate(ls):
        s = txt(l, 'gothic', 92, WHITE, INK, 14, (0, 0, 0)); z = min(1, 1040 / s.shape[1]); put(g, s, VW / 2, 74 + i * 112, z * q)
    for a, e, n, au in labs:
        if a <= ts < e:
            t = ts - a - .25
            if t <= 0: continue
            hv = n == '重い曲'; c = (255, 96, 100) if hv else YEL; i0 = int(t * R.SR); lv = float(np.sqrt(np.mean(au[i0:i0 + 2400] ** 2) + 1e-9)) * 5.2 if i0 < len(au) - 2400 else 0
            put(g, txt(n, 'mincho' if hv else 'pop', 190, c, INK, 20, (0, 0, 0)), VW / 2, 1262, back(t / .3) * (1 + .05 * lv))
            for i in range(19): h = 24 + 250 * lv * (.35 + .65 * abs(math.sin(i * 1.7 + t * (5 if hv else 11)) * math.cos(i * .6 - t * 3))); x = VW / 2 + (i - 9) * 48; cv2.rectangle(g, (int(x - 15), int(1640 - h / 2)), (int(x + 15), int(1640 + h / 2)), c[::-1], -1, cv2.LINE_AA)
            put(g, txt('※2回とも同じ映像・同じ効果音（自作の再現）', 'round', 34, (226, 214, 226), INK, 5), VW / 2, 1418)
    R.draw_char(g, 'M', f, it); R.draw_char(g, 'Z', f, it)
    if labs and it['i'] in (1, 3):
        for n, (v, fn, c) in enumerate((('重い曲', 'mincho', (255, 96, 100)), ('楽しい曲', 'pop', YEL))):
            on = it['i'] == 1 or n == 1; q = back((ts - it['t0'] - .1 - .25 * n) / .3) if it['i'] == 1 else 1
            card(g, v, fn, c, on, n, q * (1 + .03 * math.sin(ts * 7 + n) * on))
    if it['text'] and ts >= it['vs'] - .12 or not it['i']: e = eo((ts - it['vs'] + .12) / .14) if it['i'] else 1; blend(g, R.subtitle(it), (VW - R.SUBW) / 2, PY + PH + 6 + 20 * (1 - e), e)
    for a, e, (n, v, fn, c) in nums:  # 聞きくらべの番号
        if a <= ts < e: c = {'r': (255, 96, 100), 'y': YEL, 'b': (150, 220, 255)}[c]; q = back((ts - a) / .28); put(g, txt(n, 'gothic', 300, c, INK, 24, (0, 0, 0)), 150, 1560, q); put(g, txt(v, fn, 132, WHITE, INK, 18, (0, 0, 0)), 670, 1500, q); put(g, txt('※3回とも同じ映像・同じ効果音（自作）', 'round', 34, (226, 214, 226), INK, 5), 660, 1650)
    for a in links:
        if ts >= a + 1.0: put(g, txt('▼ 下の「関連動画」から', 'gothic', 66, YEL, INK, 12, (0, 0, 0)), VW / 2, (960 if bgs[k]['a'][0] == 'img' else 1030) + 8 * math.sin(ts * 7), back((ts - a - 1.) / .3))
    return g
if __name__ == '__main__':
    print('ショート', round(R.TOTAL, 1), '秒')
    if os.environ.get('SHOTS'):
        os.makedirs(f'{R.WK}/prev', exist_ok=True)
        for s in os.environ['SHOTS'].split(','): q = float(s[1:]) if s[0] == 's' else its[int(s[1:].split('+')[0])]['vs'] + (float(s.split('+')[1]) if '+' in s else its[int(s[1:].split('+')[0])]['dur'] * .7); cv2.imwrite(f'{R.WK}/prev/{s}.jpg', frame(min(R.NF - 1, int(q * FPS))), [1, 90])
        sys.exit()
    R.audio(f'{R.WK}/mix.wav')
    out = f'{R.WK}/v.mp4'; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', out], stdin=subprocess.PIPE)
    for f in range(R.NF): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out, '-i', f'{R.WK}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', getattr(R.sc, 'MASTER', 'loudnorm=I=-14.5:TP=-1.5:LRA=11'), '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', os.environ['OUT']]); print('完成', os.environ['OUT'])
