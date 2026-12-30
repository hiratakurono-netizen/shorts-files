# 長尺用の自作曲：和太鼓と三味線の、せまってくる曲（148BPM・ホ短調）。前の2曲（弦と鐘／オルガン）とは別もの。くり返して使える長さ（8小節）
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src)
b = 60 / 148; LEN = b * 4 * 8; N = []; P_ = {'tk': (0, 116), 'sh': (0, 106), 'kt': (0, 107), 'lo': (0, 48), 'hn': (0, 60), 'bs': (0, 38), 'sk': (0, 77), 'dr': (128, 0)}
ROOT = [40, 40, 43, 42, 40, 40, 36, 35]; SCALE = [0, 1, 5, 7, 8, 12, 13, 17]
r = np.random.default_rng(2)
for i, rt in enumerate(ROOT):
    t = i * 4 * b; q = 1 + .12 * (i >= 4)
    for k, v in ((0, 127), (.75, 96), (1.5, 118), (2.5, 104), (3, 124), (3.5, 100)): N += [(t + k * b, 'tk', rt - 4 if k in (0, 3) else rt + 3, .4, min(127, int(v * q)))]
    for k in range(16): N.append((t + k * .25 * b, 'dr', 76 if k % 4 else 77, .05, 40 + 26 * (k % 4 == 0) + 12 * (i >= 4)))
    for k in range(16): N.append((t + k * .25 * b, 'bs', rt, .2 * b, 84 + 18 * (k % 4 == 0)))
    for n in (rt + 12, rt + 19, rt + 24): N.append((t, 'lo', n, 3.9 * b, 74 + i * 4))
    pat = [0, 5, 4, 3, 2, 3, 1, 0] if i % 2 == 0 else [5, 6, 5, 4, 3, 2, 1, 2]
    for k, d in enumerate(pat): N.append((t + k * .5 * b, 'sh', rt + 24 + SCALE[d] - (12 if rt > 41 else 0), .45 * b, 118)); (k % 2 == 0) and N.append((t + (k * .5 + .25) * b, 'sh', rt + 24 + SCALE[d] - (12 if rt > 41 else 0), .2 * b, 84))
    if i % 4 == 3: [N.append((t + (2 + j * .125) * b, 'tk', 45, .1, 56 + j * 4)) for j in range(16)]
    if i % 2 == 0: [N.append((t, 'hn', n, 2.8 * b, 100)) for n in (rt + 12, rt + 18)]; N.append((t, 'dr', 49, 2, 84))
render(N, P_, 'bgm/own_taiko33.wav', {'tk': 1.6, 'sh': 1.5, 'lo': .9, 'hn': .8, 'bs': .6, 'dr': 1.0}, .9)
w = wave.open('bgm/own_taiko33.wav'); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).copy(); w.close(); n = int(LEN * SR); print(len(a) / SR, LEN)
