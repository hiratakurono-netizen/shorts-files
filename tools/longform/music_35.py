# 自作曲（12/31）：同じメロディを、血の色ごとに編曲する。赤＝重い（低いピアノと鼓動）／青＝とぼけた（チューバとファゴット）／緑＝ずんだ祭り／ピンク＝サイコポップ（オルゴール＋ひずんだビート）。既存の曲はまねしない
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src)
MEL = [(0, 74, 1), (1, 77, .5), (1.5, 76, .5), (2, 74, 1), (3, 69, 1), (4, 70, 1), (5, 73, .5), (5.5, 76, .5), (6, 74, 2), (8, 77, 1), (9, 81, .5), (9.5, 79, .5), (10, 77, 1), (11, 74, 1), (12, 76, 1), (13, 73, .5), (13.5, 76, .5), (14, 74, 2)]
MAJ = {74: 74, 77: 78, 76: 76, 69: 69, 70: 71, 73: 73, 81: 81, 79: 79}
PEN = {74: 74, 77: 78, 76: 76, 69: 69, 70: 71, 73: 74, 81: 81, 79: 78}
def loop(N, P_, path, g, rev, beats, b):  # 2回ぶん描いて、2回目だけを切り出す（つなぎ目が切れない）
    global LEN; n = beats * b; LEN = 2 * n + 1.6; render(N + [(t + n, *r) for t, *r in N], P_, path, g, rev); w = wave.open(path); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2); w.close(); a = a[int(n * SR):int(2 * n * SR)]
    a = a.astype(np.float32) / 32768; S_ = np.fft.rfft(a, axis=0); q = np.fft.rfftfreq(len(a), 1 / SR); a = np.fft.irfft(S_ * (1 + .8 / (1 + np.exp(-(q - 500) / 120)))[:, None], len(a), axis=0); a = np.tanh(a / np.sqrt(np.mean(a ** 2)) * .2)
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
    print(path, round(len(a) / SR, 2))
# ---- 赤：76BPM ----
b = 60 / 80; N = []; P_ = {'pf': (0, 0), 'lo': (0, 0), 'ce': (0, 42), 'st': (0, 44), 'ch': (0, 52), 'be': (0, 14), 'ti': (0, 47), 'dr': (128, 0)}
for t, n, d in MEL: N += [(t * b, 'pf', n - 12, d * b * 1.1, 104), (t * b, 'pf', n - 24, d * b * 1.1, 92), (t * b, 'ce', n - 24, d * b, 104)]
for i, r in enumerate((26, 22, 29, 25)):
    t = i * 4 * b
    for n in (r, r + 12): N.append((t, 'lo', n, 3.9 * b, 118)); N.append((t + 2 * b, 'lo', n, 1.9 * b, 92))
    for n in (r + 24, r + 31, r + 36, r + 39 if i != 3 else r + 40): N.append((t, 'st', n, 3.95 * b, 78)); N.append((t, 'ch', n + 12, 3.95 * b, 84))
    for k in range(4): N += [(t + k * b, 'dr', 36, .3, 118), (t + (k + .32) * b, 'dr', 36, .3, 84), (t + k * b, 'ti', r + 12, .4, 96)]     # 鼓動
    N.append((t, 'be', 62 if i % 2 == 0 else 61, 3.5 * b, 104))
loop(N, P_, 'bgm/own_red35.wav', {'pf': 1.5, 'lo': 1.2, 'ce': 1.4, 'st': 1.0, 'ch': 1.3, 'be': .8, 'ti': .9, 'dr': 1.0}, 2.4, 16, b)
# ---- 青：126BPM、とぼけた ----
b = 60 / 126; N = []; P_ = {'fg': (0, 70), 'tu': (0, 58), 'pz': (0, 45), 'xy': (0, 13), 'dr': (128, 0)}
for t, n, d in MEL: N += [(t * b, 'fg', MAJ[n] - 12, d * b * .55, 112), (t * b, 'xy', MAJ[n] + 12, .2, 84)]
for i, (r, ch) in enumerate(((38, (62, 66, 69)), (43, (62, 67, 71)), (38, (62, 66, 69)), (33, (61, 64, 69)))):
    t = i * 4 * b
    for k in (0, 1, 2, 3): N.append((t + k * b, 'tu', r if k % 2 == 0 else r + 7, .4 * b, 112)); [N.append((t + (k + .5) * b, 'pz', n, .15, 92)) for n in ch]; N.append((t + (k + .5) * b, 'dr', 76, .05, 88)); N.append((t + k * b, 'dr', 36, .1, 76))
    N.append((t + 3.5 * b, 'dr', 77, .05, 96))
loop(N, P_, 'bgm/own_blue35.wav', {'fg': 1.6, 'tu': 1.3, 'pz': 1.1, 'xy': 1.0, 'dr': .8}, .7, 16, b)
# ---- 緑：138BPM、ずんだ祭り ----
b = 60 / 138; N = []; P_ = {'fu': (0, 72), 'sh': (0, 106), 'tk': (0, 116), 'bs': (0, 32), 'dr': (128, 0)}
for t, n, d in MEL: N += [(t * b, 'fu', PEN[n] + 12, d * b * .9, 112), (t * b, 'sh', PEN[n], d * b * .5, 104), ((t + .5) * b, 'sh', PEN[n], .2 * b, 80)]
for i, r in enumerate((38, 43, 38, 45)):
    t = i * 4 * b; N += [(t + k * b, 'tk', 50, .3, v) for k, v in ((0, 124), (1.5, 100), (2, 116), (3, 108), (3.5, 96))]; N += [(t + k * b, 'bs', r, .5 * b, 108) for k in (0, 1, 2, 3)]; N += [(t + k * .5 * b, 'dr', 56, .05, 92 if k % 2 == 0 else 64) for k in range(8)]
loop(N, P_, 'bgm/own_green35.wav', {'fu': 1.6, 'sh': 1.3, 'tk': 1.2, 'bs': 1.0, 'dr': .6}, .8, 16, b)
# ---- ピンク：144BPM、サイコポップ ----
b = 60 / 144; N = []; P_ = {'mb': (0, 10), 'hc': (0, 6), 'sq': (0, 80), 'gt': (0, 30), 'bs': (0, 38), 'ch': (0, 52), 'dr': (128, 0)}
for rep in (0, 16):
    for t, n, d in MEL: N += [((t + rep) * b, 'mb', n + 12, d * b, 118), ((t + rep) * b, 'hc', n, d * b * .8, 104)] + ([((t + rep) * b, 'sq', n, d * b * .8, 96)] if rep else [])
    for i, (r, ch) in enumerate(((38, (62, 65, 69)), (34, (62, 65, 70)), (41, (60, 65, 69)), (33, (61, 64, 67, 69)))):
        t = (rep + i * 4) * b
        for k in range(8): N.append((t + k * .5 * b, 'bs', r + (12 if k % 2 else 0), .4 * b, 114))
        for k in range(4): N += [(t + k * b, 'dr', 36, .2, 122), (t + (k + .5) * b, 'dr', 46, .1, 86)] + ([(t + k * b, 'dr', 39, .1, 108), (t + k * b, 'dr', 38, .1, 92)] if k % 2 else [])
        for k, d in ((0, .7), (1.5, .4), (2.5, .9)): [N.append((t + k * b, 'gt', n, d * b, 96)) for n in (r + 12, r + 19)]
        for k in (.75, 1.75, 2.75, 3.75): [N.append((t + k * b, 'hc', n, .12, 78)) for n in ch]
        if rep: [N.append((t, 'ch', n + 12, 3.8 * b, 92)) for n in ch]
    N.append((rep * b, 'dr', 49, 1.5, 104))
loop(N, P_, 'bgm/own_pink35.wav', {'mb': 1.9, 'hc': 1.0, 'sq': .28, 'gt': .7, 'bs': .9, 'ch': .5, 'dr': 1.0}, .7, 32, b)
