# 自作曲：プレス機の場面（120BPM、8秒＋余韻）。同じ長さ・同じ「ドン」の位置で、重い曲と楽しい曲
import sys, types, numpy as np, wave
sys.modules.setdefault('pyaudio', types.ModuleType('pyaudio'))
import tinysoundfont as T
SR = 48000; LEN = 10.4; B = .5
def render(notes, progs, path, gains, rev):
    out = np.zeros((int(LEN * SR), 2), np.float32)
    for ch, (bank, pr) in progs.items():   # 楽器ごとに分けて描いて混ぜる
        sy = T.Synth(samplerate=SR, gain=0); sid = sy.sfload('/usr/share/sounds/sf2/TimGM6mb.sf2'); sy.program_select(0, sid, bank, pr, bank == 128)
        ev = []
        for t, c, n, d, v in notes:
            if c == ch: ev += [(t, 1, n, v), (t + d, 0, n, 0)]
        ev.sort(key=lambda e: (e[0], e[1])); pos = 0; buf = []
        for t, on, n, v in ev + [(LEN, 0, 0, 0)]:
            k = int(t * SR) - pos
            if k > 0: buf.append(np.frombuffer(bytes(sy.generate(k)), np.float32).reshape(-1, 2).copy()); pos += k
            if on: sy.noteon(0, n, v)
            elif t < LEN: sy.noteoff(0, n)
        a = np.concatenate(buf); out[:len(a)] += a[:len(out)] * gains.get(ch, 1)
    if rev:  # かんたんな残響
        n = int(rev * SR); r = np.random.default_rng(3); ir = r.normal(0, 1, (n, 2)) * np.exp(-np.arange(n) / SR * 6.9 / rev)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); m = 1 << int(np.ceil(np.log2(len(out) + n)))
        wet = np.stack([np.fft.irfft(np.fft.rfft(out[:, c], m) * np.fft.rfft(ir[:, c], m), m)[:len(out)] for c in (0, 1)], 1); out = out + wet * .38
    out = np.tanh(out / np.sqrt(np.mean(out[:8 * SR] ** 2)) * .16 * 1.1); k = int(1.2 * SR); out[-k:] *= np.linspace(1, 0, k)[:, None]
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
# ---- 重い曲：低い弦のふるえ＋合唱＋金管＋ティンパニ＋鐘。ハ短調、半音で沈む ----
N = []
P_ = {'st': (0, 44), 'ch': (0, 52), 'br': (0, 57), 'tu': (0, 58), 'ti': (0, 47), 'be': (0, 14), 'dr': (128, 0)}
for i, (bass, cho) in enumerate(((36, (60, 63, 67)), (34, (58, 63, 67)), (32, (60, 63, 68)), (31, (59, 62, 65, 68)))):
    t = i * 2.0; v = 74 + i * 14
    for n in (bass, bass + 12, bass + 19 if i < 3 else bass + 18): N.append((t, 'st', n, 1.98, v))
    for n in cho: N.append((t, 'ch', n, 1.98, v + 8))
    N.append((t, 'be', 60 if i % 2 == 0 else 55, 1.9, 84))
    for k, dv in ((0, 0), (1, -14)): N.append((t + k, 'tu', bass, .85, v + 14 + dv)); N.append((t + k, 'br', bass + 12, .85, v + 6 + dv))
    N += [(t, 'ti', bass + 12 if bass < 36 else 36, .9, 110), (t, 'dr', 36, .5, 118)]
    for j in range(12): N.append((t + 1.25 + j * .0625, 'ti', 43 if i < 3 else 36, .1, 34 + j * 6))   # ドンの前の連打
    N += [(t + 1.5, 'br', bass + 13, .24, v + 4), (t + 1.75, 'br', bass + 14, .24, v + 12)]
for n in (24, 36, 48, 51, 55, 60, 63): N.append((8.0, 'br' if n > 40 else 'tu', n, 1.6, 120)); N.append((8.0, 'ch', n + 12 if n < 50 else n, 2.0, 112))
N += [(8.0, 'ti', 36, 1.5, 127), (8.0, 'dr', 36, 1, 127), (8.0, 'dr', 49, 2, 100), (8.0, 'be', 48, 2.2, 120)]
render(N, P_, 'bgm/own_press_heavy.wav', {'ch': 1.5, 'st': 1.2, 'br': .8, 'be': .7, 'ti': 1.2}, 2.6)
# ---- 楽しい曲：サーカス風のマーチ。チューバのぶんちゃか＋手回しオルガン＋鉄琴＋笛。ハ長調 ----
N = []
P_ = {'tu': (0, 58), 'ac': (0, 21), 'or': (0, 82), 'gl': (0, 9), 'pi': (0, 72), 'xy': (0, 13), 'dr': (128, 0)}
BA = [(36, 43), (41, 36), (43, 38), (43, 47)]; CH = [(60, 64, 67), (60, 65, 69), (59, 62, 67), (59, 65, 67)]
MEL = [[76, 79, 84, 79, 76, 79, 83, 84], [81, 84, 86, 84, 81, 77, 79, 81], [79, 78, 79, 83, 86, 83, 79, 77], [74, 76, 77, 78, 79, 81, 83, 86]]
for i in range(4):
    t = i * 2.0
    for k in range(4):
        N += [(t + k * B, 'tu', BA[i][k % 2], .3, 108), (t + k * B, 'dr', 36, .1, 100), (t + k * B + .25, 'dr', 38, .1, 74), (t + k * B + .25, 'dr', 42, .1, 80)]
        for n in CH[i]: N.append((t + k * B + .25, 'ac', n, .16, 92))
    for k, n in enumerate(MEL[i]):
        for c, o, v in (('or', 0, 92), ('gl', 12, 104), ('pi', 0, 88)): N.append((t + k * .25, c, n + o, .2, v + (10 if k % 2 == 0 else 0)))
    N += [(t, 'dr', 57 if i else 49, 1, 84), (t + 1.75, 'dr', 76, .1, 100), (t + 1.875, 'dr', 77, .1, 100)]
    for j in range(5): N.append((t + 1.5 + j * .0625, 'xy', 84 + (0, 2, 4, 5, 7)[j], .08, 90))
for c, ns in (('ac', (60, 64, 67, 72)), ('or', (84,)), ('gl', (96, 100, 103)), ('pi', (84, 88)), ('tu', (36, 24)), ('xy', (84, 96))):
    for n in ns: N.append((8.0, c, n, .35, 118))
N += [(8.0, 'dr', 36, .3, 120), (8.0, 'dr', 49, 1.5, 110), (8.5, 'gl', 103, .4, 96), (8.75, 'gl', 108, 1.2, 104), (8.5, 'dr', 81, .5, 90)]
render(N, P_, 'bgm/own_press_fun.wav', {'or': .55, 'gl': 1.1, 'ac': .9, 'tu': 1.3, 'pi': .8, 'dr': .8}, .7)
