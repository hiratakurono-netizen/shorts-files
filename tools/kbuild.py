# 恋の深層心理シリーズ用：VOICEVOX（ローカルエンジン 127.0.0.1:50021）で読み上げ → PIL で描画 → ffmpeg で動画化
import io, json, math, subprocess, urllib.parse, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw
from koilib import W, H
SR = 48000; FPS = 30; ENGINE = 'http://127.0.0.1:50021'
def tts(text, speaker=2, speed=1.15, intonation=1.1):
    q = urllib.parse.quote(text)
    req = urllib.request.Request(f'{ENGINE}/audio_query?speaker={speaker}&text={q}', method='POST')
    aq = json.loads(urllib.request.urlopen(req).read())
    aq.update(speedScale=speed, intonationScale=intonation, outputSamplingRate=SR, outputStereo=False, prePhonemeLength=0.05, postPhonemeLength=0.08)
    req = urllib.request.Request(f'{ENGINE}/synthesis?speaker={speaker}', data=json.dumps(aq).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    wav = urllib.request.urlopen(req).read()
    with wave.open(io.BytesIO(wav)) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x
# ---------------------------------------------------------------- 効果音・BGM（自作の合成音）
def env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
def sfx(name):
    if name == 'ding':
        t = np.arange(int(SR * 0.9)) / SR; return (np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2637 * t)) * env(len(t), 0.003, 0.35) * 0.5
    if name == 'drum':
        t = np.arange(int(SR * 0.5)) / SR; f = 110 * np.exp(-t * 6) + 45; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.18) * 0.9
    if name == 'pop':
        t = np.arange(int(SR * 0.15)) / SR; f = 900 - 3000 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.002, 0.05) * 0.6
    if name == 'paper':
        rng = np.random.RandomState(5); n = int(SR * 0.35); x = rng.randn(n) * env(n, 0.02, 0.12); return np.convolve(x, np.ones(6) / 6, 'same') * 0.35
    if name == 'whoosh':
        rng = np.random.RandomState(7); n = int(SR * 0.6); x = rng.randn(n); k = np.sin(np.linspace(0, np.pi, n)) ** 2
        y = np.zeros(n); a = 0.0
        for i in range(0, n, 256):   # 簡単なローパスの掃引
            c = 0.02 + 0.25 * k[i]; seg = x[i:i + 256]; out = np.empty_like(seg)
            for j, v in enumerate(seg): a += c * (v - a); out[j] = a
            y[i:i + 256] = out
        return y * k * 0.8
    return np.zeros(1)
def bgm(T, seed=0):
    # やわらかいパッド＋ゆっくりしたアルペジオ（C–Am–F–G）
    n = int(T * SR); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
    chords = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    bar = 2.4
    for i in range(int(T / bar) + 1):
        a, b = int(i * bar * SR), min(n, int((i + 1) * bar * SR))
        if a >= n: break
        tt = np.arange(b - a) / SR; ch = chords[i % 4]
        pad = sum(np.sin(2 * np.pi * f * tt) for f in ch) / 3 * np.minimum(1, tt / 0.3) * np.minimum(1, (bar - tt) / 0.3)
        out[a:b] += pad * 0.10
        for k in range(8):
            s = a + int(k * bar / 8 * SR); f = ch[k % 3] * 2
            m = min(n, s + int(0.5 * SR)) - s
            if m <= 0: continue
            ttt = np.arange(m) / SR; out[s:s + m] += np.sin(2 * np.pi * f * ttt) * np.exp(-ttt * 7) * 0.08
    return out
def build(L, out, pad=0.35, last_pad=1.2, speaker=2, speed=1.15, bgvol=0.2):
    """L: [(セリフ, 描画関数 f(im,d,u,s,t), sfxリスト[(名前, 秒, 音量)]), ...]"""
    segs = []; t = 0.1
    for i, (say, draw, fx) in enumerate(L):
        x = tts(say, speaker, speed); sp = len(x) / SR; dur = sp + (last_pad if i == len(L) - 1 else pad)
        segs.append(dict(t0=t, sp=sp, dur=dur, x=x, draw=draw, fx=fx)); t += dur
    T = t; n = int(T * SR); narr = np.zeros(n, np.float32); fxa = np.zeros(n, np.float32)
    for s in segs:
        a = int(s['t0'] * SR); narr[a:a + len(s['x'])] += s['x'][:n - a]
        for name, off, g in s['fx']:
            y = sfx(name) * g; b = int((s['t0'] + off) * SR); m = min(len(y), n - b)
            if m > 0: fxa[b:b + m] += y[:m]
    mus = bgm(T)[:n]
    # ナレーション中は BGM を下げる
    envl = np.convolve(np.abs(narr), np.ones(2400) / 2400, 'same'); duck = 1 - 0.55 * np.clip(envl / 0.03, 0, 1)
    mix = narr + fxa + mus * duck * bgvol / 0.2 * 0.6
    mix = mix / max(1e-6, np.abs(mix).max()) * 0.9
    wavp = out.replace('.mp4', '.wav')
    with wave.open(wavp, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    tmp = out.replace('.mp4', '.part.mp4')
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wavp,
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', tmp], stdin=subprocess.PIPE)
    for f in range(int(T * FPS)):
        tt = f / FPS; s = segs[0]
        for x in segs:
            if tt >= x['t0']: s = x
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
        s['draw'](im, d, tt - s['t0'], {'sp': s['sp']}, tt)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
    if ff.returncode != 0: raise RuntimeError('ffmpeg failed')
    import os; os.replace(tmp, out)
    return T
