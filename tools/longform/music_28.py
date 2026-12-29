# 自作の音（12/29）：校内放送のチャイム、ずんだもんのテーマ曲（名前→伴奏→メロディー→全部）、入場曲、時計。既存の曲は使わない・まねしない
import numpy as np, json, urllib.request, urllib.parse, io, wave, subprocess
SR = 48000; r = np.random.default_rng(7)
def n2f(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a=.004, d=.2, s=.0, rel=.02): t = np.arange(n) / SR; e = np.minimum(t / a, 1) * (s + (1 - s) * np.exp(-np.maximum(t - a, 0) / d)); k = int(rel * SR); e[-k:] *= np.linspace(1, 0, k); return e
def lp(x, fc): k = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(k / np.sqrt(1 + (f / fc) ** 4), len(x))
def hp(x, fc): k = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(k * (f / fc) ** 2 / np.sqrt(1 + (f / fc) ** 4), len(x))
def saw(f, n, det=(0,)): t = np.arange(n) / SR; return sum(2 * ((t * f * 2 ** (d / 1200) + .37 * i) % 1) - 1 for i, d in enumerate(det)) / len(det)
def sq(f, n, w=.5): t = np.arange(n) / SR; return np.where((t * f) % 1 < w, 1., -1.)
def kick(): n = int(.26 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * (48 * t + 34 * (1 - np.exp(-t * 32)) / 32 * 5)) * np.exp(-t * 13) * 1.15
def snare(): n = int(.2 * SR); t = np.arange(n) / SR; return (hp(r.normal(0, 1, n), 1200) * np.exp(-t * 24) * .55 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .5)
def hat(o=0): n = int((.05 if not o else .18) * SR); t = np.arange(n) / SR; return hp(r.normal(0, 1, n), 7000) * np.exp(-t * (80 if not o else 20)) * .28
def crash(): n = int(1.4 * SR); t = np.arange(n) / SR; return hp(r.normal(0, 1, n), 4000) * np.exp(-t * 3.4) * .3
def add(b, x, t, v=1.): i = int(t * SR); m = min(len(x), len(b) - i); b[i:i + m] += x[:m] * v if m > 0 else 0
def vv(s, sp=3, speed=1.0, pitch=0., inton=1.):
    q = json.load(urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:50021/audio_query?speaker=%d&text=%s' % (sp, urllib.parse.quote(s)), method='POST'))); q.update(speedScale=speed, pitchScale=pitch, intonationScale=inton, prePhonemeLength=.0, postPhonemeLength=.05, outputSamplingRate=SR, outputStereo=False)
    d = urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:50021/synthesis?speaker=%d' % sp, json.dumps(q).encode(), {'Content-Type': 'application/json'})).read(); w = wave.open(io.BytesIO(d)); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768.; i = np.argmax(np.abs(x) > .02); return x[i:]
def fx(x, dl, fb=.45, n=4, wet=.5): o = np.zeros(len(x) + int(dl * n * SR)); [add(o, x, dl * k, fb ** k if k else 1) for k in range(n)]; return o
def save(b, name, pk=.86):
    b = np.tanh(b * 1.1); b = b / np.abs(b).max() * pk; w = wave.open(f'/tmp/{name}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b * 32767).astype(np.int16).tobytes()); w.close(); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'/tmp/{name}.wav', '-ac', '2', '-b:a', '192k', f'se/{name}.mp3']); print(name, round(len(b) / SR, 2))
# ===== ずんだもんのテーマ曲（132BPM） =====
BT = 60 / 132; BAR = 4 * BT; ZD = vv('ず', speed=1.5); FULL = vv('ずんだもん', speed=1.25, pitch=.03); HEY = vv('ずんだ！', speed=1.4, pitch=.05); MOCHI = vv('なのだ！', speed=1.25, pitch=.03)
def voice(b, t0, bars):
    for k in range(bars):
        t = t0 + k * BAR
        if k % 2 == 0: [add(b, ZD[:int(.15 * SR)] * env(int(.15 * SR), .003, .3, 1)[:len(ZD[:int(.15 * SR)])], t + BT * j * .5, .9) for j in (0, 1, 2)]; add(b, fx(FULL, BT * .75, .35, 3), t + BT * 2, 1.1)
        else: add(b, HEY, t + BT * 1, .9); add(b, MOCHI, t + BT * 2.5, .95)
CH = [(45, (57, 60, 64)), (41, (57, 60, 65)), (43, (55, 59, 62)), (40, (56, 59, 64))]   # Am F G E
def drums(b, t0, bars, fill=1):
    for k in range(bars):
        t = t0 + k * BAR
        for j in range(4): add(b, kick(), t + j * BT, .95); add(b, hat(1), t + (j + .5) * BT, .8); add(b, hat(), t + (j + .25) * BT, .7); add(b, hat(), t + (j + .75) * BT, .7)
        for j in (1, 3): add(b, snare(), t + j * BT, .8)
def bass(b, t0, bars):
    for k in range(bars):
        rt, ch = CH[k % 4]; t = t0 + k * BAR
        for j in range(8): n = int(BT * .46 * SR); add(b, lp(saw(n2f(rt - 12 + (12 if j % 2 else 0)), n, (-6, 6)), 900) * env(n, .003, .16, .25), t + j * BT / 2, .62)
        for j in (.5, 1.5, 2.25, 3.0): n = int(BT * .4 * SR); add(b, sum(sq(n2f(m + 12), n, .3) for m in ch) / 3 * env(n, .003, .09, .1), t + j * BT, .30)
MEL = [(0, 76, 1), (1, 74, .5), (1.5, 72, .5), (2, 74, .75), (2.75, 76, .25), (3, 69, 1), (4, 72, .5), (4.5, 72, .5), (5, 74, .5), (5.5, 76, .5), (6, 77, 1.5), (7.5, 76, .5), (8, 74, 1), (9, 71, .5), (9.5, 74, .5), (10, 79, 1), (11, 77, .5), (11.5, 74, .5), (12, 76, 1.5), (13.5, 80, .5), (14, 83, 2)]
def lead(b, t0, sel=MEL, v=.42):
    for a, m, d in sel:
        n = int(d * BT * .96 * SR); t = np.arange(n) / SR; f = n2f(m) * (1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(t * 4, 1)); ph = np.cumsum(f) / SR; x = np.where(ph % 1 < .35, 1., -1.) * .6 + (2 * (ph * 1.004 % 1) - 1) * .4; x = lp(x, 5200) * env(n, .006, .5, .5, .03); add(b, fx(x, BT * .75, .3, 3), t0 + a * BT, v)
if __name__ == '__main__':
    b = np.zeros(int((2 * BAR + .5) * SR)); voice(b, 0, 2); save(b, 'own28_name')
    b = np.zeros(int((2 * BAR + .5) * SR)); drums(b, 0, 2); bass(b, 0, 2); save(b, 'own28_oke')
    b = np.zeros(int(2.4 * SR)); lead(b, 0, [(0, 72, .5), (.5, 78, .5), (1, 61, .4), (1.5, 85, .5), (2.2, 66, 1.4)], .5); save(b, 'own28_bad')
    b = np.zeros(int((4 * BAR + 1.6) * SR)); drums(b, 0, 4); bass(b, 0, 4); lead(b, 0); voice(b, 0, 4) if 0 else (add(b, fx(FULL, BT * .75, .35, 3), 0, .75), add(b, HEY, BAR + BT * 3, .8), add(b, fx(FULL, BT * .75, .35, 3), BAR * 2, .75), add(b, fx(vv('ずんだもーん！', speed=1.0, pitch=.04), .25, .4, 4), 4 * BAR, 1.2)); add(b, crash(), 0); add(b, crash(), 4 * BAR, 1.3); add(b, kick(), 4 * BAR, 1.2); [add(b, lp(saw(n2f(m), int(1.4 * SR), (-7, 7)), 3000) * env(int(1.4 * SR), .004, .6, .1), 4 * BAR, .22) for m in (45, 57, 64, 69)]; save(b, 'own28_full')
    # 入場曲（126BPM・重い太鼓と金管ふう）
    bt = 60 / 126; b = np.zeros(int(16 * bt * SR + SR))
    for k in range(4):
        t = k * 4 * bt; [add(b, kick(), t + j * bt, 1.1) for j in (0, .75, 2, 2.5)]; [add(b, snare(), t + j * bt, 1.) for j in (1, 3)]; [add(b, hat(), t + j * bt / 2, .7) for j in range(8)]; rt = (38, 38, 34, 36)[k]
        for j in (0, .75, 1.5, 2, 2.5, 3.25): n = int(bt * .42 * SR); add(b, np.tanh(3 * lp(saw(n2f(rt), n, (-8, 8)) + saw(n2f(rt + 7), n, (-5, 5)), 1500)) * env(n, .004, .2, .3), t + j * bt, .34)
        for a, m, d in (((0, 74, 1.5), (1.5, 72, .5), (2, 74, 2)), ((0, 74, 1), (1, 77, 1), (2, 76, 2)), ((0, 74, 1.5), (1.5, 70, .5), (2, 72, 2)), ((0, 72, 1), (1, 76, 1), (2, 79, 2)))[k]: n = int(d * bt * .95 * SR); add(b, lp(sum(saw(n2f(m + q), n, (-9, 0, 9)) for q in (0, -12, 7 - 12)) / 3, 2600) * env(n, .02, .8, .6, .05), t + a * bt, .5)
    add(b, crash(), 0); save(b, 'own28_ring')
    # 校内放送のチャイム（自作：4つの音）
    b = np.zeros(int(2.5 * SR))
    for i, m in enumerate((79, 76, 72, 67)): n = int(1.3 * SR); t = np.arange(n) / SR; f = n2f(m); add(b, (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 2.01 * t) + .12 * np.sin(2 * np.pi * f * 4.1 * t)) * np.exp(-t * 3.2) * np.minimum(t / .004, 1), i * .38, .5)
    save(b, 'own28_chime', .6)
    b = np.zeros(int(4.2 * SR))
    for i in range(8): n = int(.05 * SR); t = np.arange(n) / SR; add(b, np.sin(2 * np.pi * (2100 if i % 2 == 0 else 1600) * t) * np.exp(-t * 90), i * .5)
    save(b, 'own28_tick', .5)
    # 音量の直し（名前の声だけの所が小さい）と、ショート用の短い版
    b = np.zeros(int((2 * BAR + .5) * SR)); voice(b, 0, 2); b = np.tanh(b / np.abs(b).max() * 5); [add(b, kick(), j * BT * 2, .5) for j in range(4)]; save(b, 'own28_name', .9)
    b = np.zeros(int((2 * BAR + 1.6) * SR)); drums(b, 0, 2); bass(b, 0, 2); lead(b, 0, [q for q in MEL if q[0] < 8]); add(b, fx(FULL, BT * .75, .35, 3), 0, .8); add(b, HEY, BAR + BT * 2.5, .8); add(b, fx(vv('ずんだもーん！', speed=1.0, pitch=.04), .25, .4, 4), 2 * BAR, 1.2); add(b, crash(), 0); add(b, crash(), 2 * BAR, 1.3); [add(b, lp(saw(n2f(m), int(1.4 * SR), (-7, 7)), 3000) * env(int(1.4 * SR), .004, .6, .1), 2 * BAR, .22) for m in (45, 57, 64, 69)]; save(b, 'own28_short')
