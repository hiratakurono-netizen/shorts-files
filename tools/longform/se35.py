# 飛びちる音（自作）：低い「ドンッ」＋ぬれた「ビシャッ」＋小さなしずく
import numpy as np, wave, subprocess
SR = 48000; n = int(.95 * SR); t = np.arange(n) / SR; r = np.random.default_rng(35)
def bp(x, lo, hi): S = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(S / (1 + np.exp(-(f - lo) / (lo * .12))) / (1 + np.exp((f - hi) / (hi * .1))), len(x))
th = np.sin(2 * np.pi * (52 * t + 60 * (1 - np.exp(-t * 28)) / 28)) * np.exp(-t * 11) * .95
nz = bp(r.normal(0, 1, n), 500, 6500); nz /= np.abs(nz).max(); am = np.zeros(n)
for a, g, d in ((0, 1, 26), (.035, .8, 22), (.09, .5, 24), (.15, .32, 30), (.24, .2, 34), (.33, .14, 40)): k = int(a * SR); am[k:] += g * np.exp(-(t[:n - k]) * d) * np.minimum(1, t[:n - k] / .003)
x = th + nz * am * 1.5
for a, f in ((.42, 760), (.55, 980), (.71, 620)): k = int(a * SR); q = t[:n - k]; x[k:] += .16 * np.sin(2 * np.pi * (f * q + 260 * q * q * 6)) * np.exp(-q * 42)
x = np.tanh(x * 1.3) * .9; w = wave.open('/tmp/x.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(np.stack([x, x], 1), -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '/tmp/x.wav', '-b:a', '192k', 'se/own35_splat.mp3'], check=True)
