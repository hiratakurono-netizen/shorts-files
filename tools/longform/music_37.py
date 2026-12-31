# 自作曲（1/1 UNDERTALE回）：同じ子守歌を、やさしい／親子げんか／雪の町／かなしい に編曲。雪の町は 0.4倍・0.13倍の速さ版も作る。ゲームの曲はまねしない
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src)
import subprocess
MEL = [(0, 69, 1), (1, 72, .5), (1.5, 74, .5), (2, 77, 1.5), (3.5, 76, .5), (4, 74, 1), (5, 72, 1), (6, 69, 2), (8, 70, 1), (9, 74, .5), (9.5, 72, .5), (10, 69, 1), (11, 65, 1), (12, 67, 2.8),
       (16, 69, 1), (17, 72, .5), (17.5, 74, .5), (18, 79, 1.5), (19.5, 77, .5), (20, 76, 1), (21, 74, .5), (21.5, 76, .5), (22, 72, 2), (24, 74, 1), (25, 77, .5), (25.5, 76, .5), (26, 74, 1), (27, 70, 1), (28, 69, 1), (29, 67, 1), (30, 65, 2)]
CH = [(41, (57, 60, 65)), (38, (57, 62, 65)), (34, (58, 62, 65)), (36, (58, 60, 64)), (33, (57, 60, 65)), (33, (57, 60, 64)), (34, (58, 62, 67)), (41, (57, 60, 65))]
CM = [(38, (57, 62, 65)), (34, (58, 62, 65)), (31, (58, 62, 67)), (33, (57, 61, 64)), (38, (57, 62, 65)), (33, (57, 60, 64)), (31, (58, 62, 67)), (33, (57, 61, 64))]
def loop(N, P_, path, g, rev, beats, b, lift=.6):  # 2回ぶん描いて、2回目だけを切り出す
    global LEN; n = beats * b; LEN = 2 * n + 1.6; render(N + [(t + n, *r) for t, *r in N], P_, path, g, rev); w = wave.open(path); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2); w.close(); save(a[int(n * SR):int(2 * n * SR)].astype(np.float32) / 32768, path, lift)
def save(a, path, lift=0., tgt=.2):
    S_ = np.fft.rfft(a, axis=0); q = np.fft.rfftfreq(len(a), 1 / SR); a = np.fft.irfft(S_ * (1 + lift / (1 + np.exp(-(q - 500) / 120)))[:, None], len(a), axis=0); a = np.tanh(a / np.sqrt(np.mean(a ** 2)) * tgt)
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
    print(path, round(len(a) / SR, 2))
def rd(p): w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768; w.close(); return a
# ---- やさしい：78BPM オルゴールとハープ ----
b = 60 / 78; N = []; P_ = {'mb': (0, 10), 'fl': (0, 73), 'hp': (0, 46), 'st': (0, 49), 'bs': (0, 32)}
for t, n, d in MEL: N += [(t * b, 'mb', n + 12, d * b, 112), (t * b, 'fl', n, d * b * .95, 70)]
for i, (r, c) in enumerate(CH):
    t = i * 4 * b; N += [(t, 'bs', r, 3.6 * b, 92)] + [(t, 'st', n, 3.95 * b, 62) for n in c]
    for k, n in enumerate((r + 12, c[0], c[1], c[2], c[2] + (12 if i % 2 else 0), c[2], c[1], c[0])): N.append((t + k * .5 * b, 'hp', n, .8 * b, 84))
loop(N, P_, 'bgm/own_home37.wav', {'mb': 1.8, 'fl': .7, 'hp': 1.1, 'st': .8, 'bs': .9}, 1.5, 32, b)
# ---- 親子げんか：100BPM 電子音（短調の和音） ----
b = 60 / 100; N = []; P_ = {'sq': (0, 80), 'cl': (0, 71), 'sb': (0, 38), 'pz': (0, 45), 'st': (0, 48), 'dr': (128, 0)}
for t, n, d in MEL: N += [(t * b, 'sq', n + 12, d * b * .8, 96), (t * b, 'cl', n, d * b * .9, 92)]
for i, (r, c) in enumerate(CM):
    t = i * 4 * b; N += [(t, 'st', n, 3.95 * b, 74) for n in c]
    for k in range(8): N.append((t + k * .5 * b, 'sb', r + (12 if k % 2 else 0), .4 * b, 104)); N.append((t + (k * .5 + .25) * b, 'pz', c[k % 3] + 12, .2, 84))
    for k in range(4): N += [(t + k * b, 'dr', 36 if k % 2 == 0 else 40, .2, 104 if k % 2 == 0 else 78), (t + (k + .5) * b, 'dr', 54, .1, 78), (t + k * b, 'dr', 42, .05, 60)]
loop(N, P_, 'bgm/own_btl37.wav', {'sq': .34, 'cl': 1.2, 'sb': .8, 'pz': 1.0, 'st': .8, 'dr': .75}, .8, 32, b)
# ---- 雪の町：96BPM 鈴と鉄琴 ----
b = 60 / 96; N = []; P_ = {'gl': (0, 9), 'ce': (0, 8), 'pz': (0, 45), 'cl': (0, 71), 'bs': (0, 32), 'st': (0, 49), 'dr': (128, 0)}
for t, n, d in MEL: N += [(t * b, 'gl', n + 12, d * b, 108), (t * b, 'ce', n + 12, d * b, 96), (t * b, 'cl', n, d * b * .8, 74)]
for i, (r, c) in enumerate(CH):
    t = i * 4 * b; N += [(t, 'st', n, 3.95 * b, 58) for n in c]
    for k in range(4): N += [(t + k * b, 'bs', r + (7 if k % 2 else 0), .5 * b, 102), (t + (k + .5) * b, 'dr', 70, .05, 60)] + [(t + (k + .5) * b, 'pz', n, .2, 92) for n in c]
    for k in range(8): N.append((t + k * .5 * b, 'dr', 83, .1, 92 if k % 2 == 0 else 62))
loop(N, P_, 'bgm/own_town37.wav', {'gl': 1.5, 'ce': 1.2, 'pz': 1.1, 'cl': .7, 'bs': 1.0, 'st': .7, 'dr': .8}, 1.0, 32, b)
a = rd('bgm/own_town37.wav')
def slow(a, k, sec):  # テープのように、そのままおそくする（音も低くなる）
    n = min(int(sec * SR), int(len(a) / k) - 2); x = np.arange(n) * k; i = x.astype(int); f = (x - i)[:, None]; return a[i] * (1 - f) + a[i + 1] * f
save(slow(a, .42, 24), 'bgm/own_town37_s1.wav', 0, .2); save(slow(a, .137, 24), 'bgm/own_town37_s2.wav', 0, .2)
# ---- かなしい：58BPM ピアノだけ ----
b = 60 / 60; N = []; P_ = {'pf': (0, 0), 'pd': (0, 89)}
for t, n, d in MEL: N.append((t * b, 'pf', n, d * b * 1.3, 88))
for i, (r, c) in enumerate(CM):
    t = i * 4 * b; N += [(t, 'pf', r, 3.8 * b, 74), (t, 'pf', r + 12, 3.8 * b, 60)] + [(t + (k + 1) * b, 'pf', n, 1.8 * b, 54) for k, n in enumerate(c)] + [(t, 'pd', n, 3.9 * b, 56) for n in c]
loop(N, P_, 'bgm/own_sad37.wav', {'pf': 1.5, 'pd': .6}, 2.2, 32, b)
# ---- 効果音（自作）----
def wr(x, n, g=.85):
    x = np.asarray(x, np.float32); x = x if x.ndim == 2 else np.stack([x, x], 1); x = x / np.abs(x).max() * g; w = wave.open('/tmp/x.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/tmp/x.wav', '-b:a', '192k', f'se/{n}.mp3'], check=True)
T_ = lambda s: np.arange(int(s * SR)) / SR; sq = lambda f, t: np.sign(np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR)) * .5 + np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR) * .5
t = T_(.8); r = np.random.default_rng(1); x = sq(620 * np.exp(-t * 3.2) + 60, t) * np.exp(-t * 6) * .7; nz = np.repeat(r.normal(0, 1, len(t) // 24 + 1), 24)[:len(t)]; x += nz * np.exp(-t * 13) * .5; wr(x, 'own37_break', .8)            # ボタンがくだける
t = T_(.5); wr(np.sin(2 * np.pi * np.cumsum(190 + 210 * np.sin(np.minimum(t * 9, 3.14)) * np.exp(-t * 3)) / SR) * np.exp(-t * 7) * np.minimum(1, t / .004) + .4 * r.normal(0, 1, len(t)) * np.exp(-t * 60), 'own37_poyon', .9)   # もちが当たる
x = np.zeros(int(.5 * SR)); 
for i, f in enumerate((988, 1319, 1976)): k = int(i * .075 * SR); q = T_(.5)[:len(x) - k]; x[k:] += sq(f, q) * np.exp(-q * 13)
wr(x, 'own37_flip', .55)   # にがす、が出る
x = np.zeros((int(2.4 * SR), 2))
for i, n in enumerate((65, 69, 72, 77, 81, 84)): k = int(i * .13 * SR); q = T_(2.4)[:len(x) - k]; f = 440 * 2 ** ((n - 69) / 12); y = (np.sin(2 * np.pi * f * q) + .4 * np.sin(4 * np.pi * f * q) + .15 * np.sin(6 * np.pi * f * q)) * np.exp(-q * 2.6); x[k:, 0] += y * (1 - i * .08); x[k:, 1] += y * (.6 + i * .08)
wr(x, 'own37_door', .62)   # ドアが開く
a = rd('bgm/own_btl37.wav'); n = int(1.9 * SR); sp = np.linspace(1, 0, n) ** 1.3; p = np.cumsum(sp) + 2 * SR; i = p.astype(int); wr(a[i] * np.linspace(1, .25, n)[:, None] ** .6, 'own37_stop', .8)   # 曲が、止まる
t = T_(3.2); w_ = np.fft.irfft(np.fft.rfft(r.normal(0, 1, len(t))) / (1 + (np.fft.rfftfreq(len(t), 1 / SR) / 420) ** 2), len(t)); wr(w_ * (.55 + .45 * np.sin(2 * np.pi * .42 * t - 1)) * np.minimum(1, t / .5) * np.minimum(1, (3.2 - t) / .8), 'own37_wind', .6)   # 風
