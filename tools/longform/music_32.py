# 『ペルソナ4』ショート用の自作曲と雨の音（ゲームの曲は使わない・まねしない）。晴れ＝明るい町のポップス 116BPM、雨＝ゆっくりしたエレピ 76BPM
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src)
import subprocess, sys
r_ = np.random.default_rng(11)
def rd(p): w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768; w.close(); return a
def wr(a, p):
    with wave.open(p, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
def mp(a, p): wr(a if a.ndim == 2 else np.stack([a, a], 1), '/tmp/x.wav'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/tmp/x.wav', '-b:a', '192k', p], check=True)
# ---- 晴れの町：エレピ＋ギター＋ベース＋ビブラフォン＋ブラス。ヘ長調 ----
b = 60 / 116; LEN = b * 4 * 8 + 1.6; N = []; P_ = {'ep': (0, 4), 'gt': (0, 27), 'bs': (0, 36), 'vb': (0, 11), 'br': (0, 61), 'fl': (0, 73), 'dr': (128, 0)}
CH = [(41, (57, 60, 64, 67)), (38, (57, 60, 65, 64)), (43, (58, 62, 65, 69)), (36, (58, 62, 64, 69)), (45, (55, 60, 64, 67)), (38, (54, 60, 64, 69)), (43, (58, 62, 65, 69)), (36, (58, 64, 67, 70))]
MEL = [(0, 72, .75), (.75, 76, .5), (1.5, 79, 1), (2.5, 77, .5), (3, 76, .75), (4.0, 74, .75), (4.75, 72, .5), (5.5, 69, 1.2), (7, 72, .5), (7.5, 74, .5), (8, 77, .75), (8.75, 74, .5), (9.5, 81, 1), (10.5, 79, .5), (11, 77, .75), (12, 76, .5), (12.5, 74, .5), (13, 76, .5), (13.5, 79, 1.6)]
for i, (bass, cho) in enumerate(CH):
    t = i * 4 * b
    for k in (0, 1.5, 2.5): 
        for n in cho: N.append((t + k * b, 'ep', n, b * .8, 82 if k == 0 else 70))
    for k in range(8):
        if k % 2: [N.append((t + k * .5 * b, 'gt', n + 12, b * .16, 72)) for n in cho[1:]]
    for k, n, d in ((0, 0, .7), (.75, 0, .2), (1.5, 7, .4), (2, 12, .4), (2.5, 10, .3), (3, 7, .4), (3.5, 5, .4)): N.append((t + k * b, 'bs', bass + n - (12 if bass > 43 else 0), d * b, 104))
    for k in range(4): N.append((t + k * b, 'dr', 36 if k % 2 == 0 else 38, .2, 112 if k % 2 == 0 else 104))
    N.append((t + 1.5 * b, 'dr', 36, .2, 92)); N.append((t + 2.75 * b, 'dr', 36, .2, 80))
    for k in range(16): N.append((t + k * .25 * b + (.03 if k % 2 else 0), 'dr', 42 if k != 14 else 46, .05, 74 if k % 4 == 0 else 46 + 12 * (k % 2 == 0)))
    if i % 4 == 3: [N.append((t + k * b, 'br', n, .22 * b, 104)) for k in (2.5, 3, 3.5) for n in (cho[1] + 12, cho[2] + 12, cho[3] + 12)]
for rep in (0, 16):
    for k, n, d in MEL: N.append(((k + rep) * b, 'vb', n, d * b, 108)); N.append(((k + rep) * b, 'fl', n + (12 if rep else 0), d * b * .9, 84 if rep else 62))
N += [(0, 'dr', 49, 2, 92), (16 * b, 'dr', 49, 2, 88)]
render(N, P_, 'bgm/own_sunny32.wav', {'ep': .9, 'gt': .7, 'bs': 1.1, 'vb': 1.25, 'br': .7, 'fl': .8, 'dr': .8}, 1.1)
if len(sys.argv) > 1:  # 雨がふる所で、テープが止まるように音程が落ちる
    S = float(sys.argv[1]); a = rd('bgm/own_sunny32.wav'); k = int(S * SR); D = .55; n = int(D * SR); sp = np.linspace(1, 0, n) ** 1.3; pos = k + np.cumsum(sp); i0 = pos.astype(int); f = (pos - i0)[:, None]; tail = (a[i0] * (1 - f) + a[i0 + 1] * f) * np.linspace(1, .35, n)[:, None]
    tail[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]; wr(np.concatenate([a[:k], tail, np.zeros((SR * 3, 2), np.float32)]), 'bgm/own_sunny32_stop.wav'); print('止まる', S, '〜', S + D)
# ---- 雨の音：しゃーっという雨＋しずく＋遠くの低い音 ----
M = 32 * SR
def band(x, lo, hi): X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); X[(q < lo)] *= (q[q < lo] / lo) ** 2 if lo else 1; X[q > hi] *= (hi / q[q > hi]) ** 2; return np.fft.irfft(X, len(x))
ra = np.stack([band(r_.normal(0, 1, M), 900, 7500) for _ in (0, 1)], 1); ra /= np.sqrt(np.mean(ra ** 2)); lo = band(r_.normal(0, 1, M), 60, 380); lo /= np.sqrt(np.mean(lo ** 2)); ra = ra * .8 + lo[:, None] * .45; ra *= (1 + .16 * np.sin(np.arange(M) / SR * .7) + .08 * np.sin(np.arange(M) / SR * 1.9))[:, None]
for _ in range(1500):  # しずく
    t = r_.integers(0, M - 6000); f0 = r_.uniform(700, 2600); n = int(r_.uniform(.02, .07) * SR); x = np.arange(n) / SR; d = np.sin(2 * np.pi * (f0 + 5200 * x) * x) * np.exp(-x * 90) * r_.uniform(.5, 2.6); p = r_.uniform(.15, .85); ra[t:t + n, 0] += d * (1 - p); ra[t:t + n, 1] += d * p
ra /= np.abs(ra).max() / .9; en = np.minimum(1, .15 + np.arange(M) / SR / .35); wr(ra * en[:, None], 'bgm/own_rain32.wav')
# ---- 雨の日の曲（自作）：エレピ＋ウッドベース＋ビブラフォン。ニ短調 ----
b = 60 / 76; LEN = b * 4 * 3 + 2.4; N = []; P_ = {'ep': (0, 4), 'bs': (0, 32), 'vb': (0, 11), 'st': (0, 48), 'dr': (128, 40)}
for i, (bass, cho) in enumerate(((38, (60, 64, 65, 69)), (43, (59, 62, 65, 69)), (36, (59, 62, 64, 67)))):
    t = i * 4 * b
    for j, n in enumerate(cho): N.append((t + j * .045, 'ep', n, 3.6 * b, 84)); N.append((t + 2.5 * b + j * .03, 'ep', n, 1.3 * b, 66)); N.append((t, 'st', n - 0, 3.9 * b, 50))
    for k, n, d in ((0, 0, 1.4), (1.5, 7, .5), (2, 12, 1), (3, 10, .5), (3.5, 5, .5)): N.append((t + k * b, 'bs', bass + n, d * b, 100))
    for k in range(4): N.append((t + k * b, 'dr', 38 if k % 2 else 36, .2, 60 if k % 2 else 70)); N.append((t + (k + .66) * b, 'dr', 42, .1, 44))
for k, n, d in ((0, 76, 1), (1, 77, .5), (1.5, 81, 1.2), (3, 79, .5), (3.5, 77, .5), (4, 74, 1.4), (5.5, 76, .5), (6, 77, 1), (7, 72, 1), (8, 71, .75), (8.75, 74, .5), (9.5, 79, 2)): N.append((k * b, 'vb', n, d * b * 1.3, 104))
render(N, P_, 'bgm/own_rainjazz32.wav', {'ep': 1.2, 'bs': 1.0, 'vb': 1.2, 'st': .5, 'dr': .6}, 1.8)
j = rd('bgm/own_rainjazz32.wav'); q = rd('bgm/own_rain32.wav')[SR * 4:SR * 4 + len(j)]; wr(np.tanh((j * 1.5 + q * .36)), 'bgm/own_rainsong32.wav')
x = np.arange(int(.35 * SR)) / SR; mp(np.sin(2 * np.pi * (900 + 3600 * x) * x) * np.exp(-x * 26) * .8 + np.sin(2 * np.pi * 420 * x) * np.exp(-x * 40) * .35, 'se/own28_potsu.mp3')
