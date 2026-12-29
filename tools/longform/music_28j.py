# 自作：刑事ドラマふうの曲（112BPM・ファンク）と、題字の「デデーン」
from music_28 import *
bt = 60 / 112; bar = 4 * bt; N = int(4 * bar * SR); b = np.zeros(N + SR); r2 = np.random.default_rng(3)
def clav(f, n): x = lp(sq(f, n, .22), 2600); return x * env(n, .002, .07, .12)
def brass(ms, n, v=1.): t = np.arange(n) / SR; x = sum(saw(n2f(m), n, (-8, 0, 8)) for m in ms) / len(ms); return lp(x, 3000) * np.minimum(t / .03, 1) * env(n, .02, .5, .55, .04) * v
for k in range(4):
    t = k * bar; rt = (40, 40, 43, 38)[k]
    for j in (0, 1.75, 2.5): add(b, kick(), t + j * bt, 1.)
    for j in (1, 3): add(b, snare(), t + j * bt, .9)
    for j in range(16): add(b, hat(), t + j * bt / 4, (.9, .4, .65, .45)[j % 4])
    for j, m, d in ((0, 0, .7), (.75, 12, .25), (1.5, 0, .4), (2, 10, .4), (2.5, 12, .3), (3, 7, .4), (3.5, 10, .4)): n = int(d * bt * SR); add(b, lp(saw(n2f(rt - 12 + m), n, (-4, 4)), 700) * env(n, .003, .2, .5), t + j * bt, .8)
    for j in (.5, .75, 1.25, 2.25, 2.75, 3.25, 3.75): n = int(.2 * bt * SR); [add(b, clav(n2f(rt + 24 + q), n), t + j * bt, .16) for q in (0, 3, 7)]
    for a, ms, d in (((0, (64, 67, 71), .4), (.75, (64, 67, 71), 1.6)), ((2.5, (62, 66, 69), .4), (3, (64, 67, 71), .9)), ((0, (67, 71, 74), .4), (.75, (67, 71, 74), 1.6)), ((0, (66, 69, 74), .4), (.5, (69, 74, 78), .4), (1, (71, 75, 78), 2.2)))[k]: n = int(d * bt * SR); add(b, brass(ms, n), t + a * bt, .55)
w = b[:N].copy(); w[:SR] += b[N:N + SR]; w = np.tanh(w * 1.1); w /= np.abs(w).max() / .8; f = wave.open('bgm/own_joe.wav', 'wb'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((w * 32767).astype(np.int16).tobytes()); f.close(); print(len(w) / SR)
b = np.zeros(int(2.6 * SR)); [add(b, brass((52, 59, 64, 67, 71), int(d * SR)), a, .9) for a, d in ((0, .16), (.24, 2.1))]; [add(b, kick(), a, 1.2) for a in (0, .24)]; add(b, crash(), .24, 1.4); add(b, snare(), .24, .8); save(b, 'own28_joe')
