# 「おそくするだけで怖くなる」ショート用：own_town37（自作の雪の町の曲）を、速さだけ変える。0.13倍はスマホでも聞こえるように倍音を足す
import wave, numpy as np
SR = 48000
def rd(p): w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768; w.close(); return a
def sv(a, p, tgt=.2, drive=1.):
    a = a / np.sqrt(np.mean(a ** 2)) * tgt; a = np.tanh(a * drive) / drive; a = a / np.sqrt(np.mean(a ** 2)) * tgt; w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print(p, round(len(a) / SR, 2))
def spd(a, k, s0, sec): n = int(sec * SR); x = (np.arange(n) * k + s0 * SR) % (len(a) - 2); i = x.astype(int); f = (x - i)[:, None]; return a[i] * (1 - f) + a[i + 1] * f
def hp(a, fc): S = np.fft.rfft(a, axis=0); q = np.fft.rfftfreq(len(a), 1 / SR); return np.fft.irfft(S * (1 / (1 + (fc / np.maximum(q, 1)) ** 4))[:, None], len(a), axis=0)
a = rd('bgm/own_town37.wav'); sv(spd(a, .4, 0, 26), 'bgm/own_town37_u1.wav'); sv(hp(spd(a, .13, 0, 26), 90), 'bgm/own_town37_u2.wav', .22, 3.2); sv(spd(a, 2., 0, 16), 'bgm/own_town37_f.wav', .17)
for f in ('own_town37', 'own_town37_u1', 'own_town37_u2', 'own_town37_f'): x = rd(f'bgm/{f}.wav').mean(1); S = np.abs(np.fft.rfft(x)) ** 2; q = np.fft.rfftfreq(len(x), 1 / SR); print(f, '300Hzより上の割合', round(float(S[q > 300].sum() / S.sum()), 3))
