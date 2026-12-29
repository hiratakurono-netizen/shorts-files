# 自作曲（12/30 作り直し）：重い曲その2。オルガン＋ひずんだギター＋大だいこ。だんだん速く打ち、5.98秒で止まり、6.30秒で一撃。前の2曲（弦・合唱・鐘の120BPM）とは別もの。既存の曲はまねしない
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src); LEN = 9.4
import subprocess, json
H = [0.0, 1.2, 2.2, 3.0, 3.65, 4.15, 4.55, 4.87, 5.12, 5.32, 5.48, 5.60, 5.70, 5.78, 5.85, 5.91]   # 打つ時刻（おしおきの球・階の表示と同じ）
STOP, BOOM = 5.98, 6.30
N = []; P_ = {'org': (0, 19), 'ped': (0, 19), 'rock': (0, 18), 'gt': (0, 30), 'bs': (0, 38), 'tk': (0, 116), 'ch': (0, 52), 'be': (0, 14), 'dr': (128, 0)}
top = [68, 69, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84]                      # 上の声は、上がり続ける
low = [37, 36, 35, 34, 33, 32, 31, 30, 30, 29, 29, 29, 29, 29, 29, 29]                      # 下の声は、沈み続ける
for i, t in enumerate(H):
    e = (H + [STOP])[i + 1]; d = max(.05, e - t - .01); v = min(124, 84 + i * 4)
    for n in (top[i], top[i] - 5, top[i] - 12): N.append((t, 'org', n, d, min(120, v)))
    N.append((t, 'rock', top[i] + 12, d, 60 + i * 3))
    for n in (low[i], low[i] + 12): N.append((t, 'ped', n, d, v))
    for n in (low[i] + 12, low[i] + 18, low[i] + 24): N.append((t, 'gt', n, min(d, .62), min(118, 92 + i * 2)))     # 減5度のひずみ
    N.append((t, 'bs', low[i], min(d, .5), 108))
    N += [(t, 'tk', 38, .5, 127), (t, 'tk', 45, .5, 112), (t, 'dr', 36, .3, 122), (t, 'dr', 41, .3, 110)]
    if 1 <= i <= 7: N += [(t - .10, 'tk', 41, .08, 62), (t - .05, 'tk', 41, .08, 80)]
    if i < 4:                                                                                                    # 間をつなぐ、低いきざみ
        k = t + .3
        while k < e - .16: N.append((k, 'gt', low[i] + 12, .09, 70 + i * 6)); N.append((k, 'dr', 42, .05, 58)); k += .2
t = 3.65
while t < STOP - .02: N.append((t, 'dr', 38, .04, int(30 + 84 * ((t - 3.65) / 2.3) ** 1.3))); t += .0625                      # スネアの連打
for n in (25, 37, 49, 56, 61, 64, 68, 73, 76, 80): N += [(BOOM, 'org', n, 2.9, 122)] + ([(BOOM, 'ch', n, 2.9, 120)] if n > 48 else [(BOOM, 'ped', n, 2.9, 124)])
for n in (37, 44, 49): N.append((BOOM, 'gt', n, 2.7, 120))
N += [(BOOM, 'tk', 34, 2, 127), (BOOM, 'tk', 38, 2, 127), (BOOM, 'dr', 36, 1, 127), (BOOM, 'dr', 41, 1, 127), (BOOM, 'dr', 49, 2.5, 118), (BOOM, 'dr', 57, 2.5, 108), (BOOM, 'be', 61, 2.6, 118), (BOOM + 1.05, 'tk', 34, 1, 104), (BOOM + 1.05, 'dr', 36, 1, 104)]
F = 'bgm/own_organ31.wav'; render(N, P_, F, {'org': 2.3, 'ped': .5, 'rock': 1.1, 'gt': 1.0, 'bs': .3, 'tk': .95, 'ch': 1.7, 'be': .7, 'dr': 1.0}, 1.9)
w = wave.open(F); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768; w.close()
S_ = np.fft.rfft(a, axis=0); q_ = np.fft.rfftfreq(len(a), 1 / SR); a = np.fft.irfft(S_ * (1 + .9 / (1 + np.exp(-(q_ - 600) / 120)))[:, None], len(a), axis=0).astype(np.float32); a *= .24 / np.sqrt(np.mean(a[:6 * SR] ** 2))   # スマホのスピーカーで聞こえる高さを強める
s = lambda x: int(x * SR); g = np.ones(len(a), np.float32); k = s(.03); g[s(STOP):s(BOOM)] = .035; g[s(STOP):s(STOP) + k] = np.linspace(1, .035, k); a = a * g[:, None]   # 急に、しずかになる
a[:s(BOOM)] *= np.linspace(1.25, .92, s(BOOM))[:, None]; a[s(BOOM):] *= .55; a = np.tanh(a * 1.25) * .93
with wave.open(F, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())
# エレベーターの「チーン」と、扉の動く音（自作）
def save(x, p): x = np.stack([x, x], 1) if x.ndim == 1 else x; wave_ = wave.open('/tmp/x.wav', 'wb'); wave_.setnchannels(2); wave_.setsampwidth(2); wave_.setframerate(SR); wave_.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); wave_.close(); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/tmp/x.wav', '-b:a', '192k', p], check=True)
T_ = np.arange(s(1.6)) / SR; save(sum(A * np.sin(2 * np.pi * f * T_) * np.exp(-T_ * d) for f, A, d in ((1318.5, .42, 3.2), (2637, .20, 4.5), (3955, .12, 7), (1320.8, .22, 3.0), (7100, .05, 16))) * np.minimum(1, T_ / .002), 'se/own31_chin.mp3')
T_ = np.arange(s(1.3)) / SR; r = np.random.default_rng(5); nz = np.convolve(r.normal(0, 1, len(T_)), np.ones(90) / 90, 'same'); nz /= np.abs(nz).max(); en = np.minimum(1, T_ / .08) * np.clip((1.12 - T_) / .12, 0, 1); x = (nz * .75 + .28 * np.sign(np.sin(2 * np.pi * 47 * T_)) * (.6 + .4 * np.sin(2 * np.pi * 9 * T_)) + .12 * np.sin(2 * np.pi * (310 + 60 * T_) * T_)) * en; j = s(1.08); T2 = np.arange(len(T_) - j) / SR; x[j:] += .9 * np.sin(2 * np.pi * 70 * T2) * np.exp(-T2 * 22); save(x * .8, 'se/own31_door.mp3')
json.dump({'H': H, 'STOP': STOP, 'BOOM': BOOM}, open('hits31.json', 'w'))
