# せりふごとの、声とBGMの差（スマホで聞こえる帯）。目安 7〜9dB。使い方：. ./env_XX.sh; bash stem.sh; python3 stemck2.py
import os; os.environ.setdefault('RANGE', '0-0')
import render_hq as R, numpy as np
from scipy.signal import butter, sosfilt
v, b, s = [np.load(f'/tmp/{k}.npy').mean(1) for k in ('vo', 'bg', 'se')]; sos = butter(2, [400, 5000], 'bandpass', fs=48000, output='sos'); v, b, s = (sosfilt(sos, x) for x in (v, b, s)); r = lambda x, a, c: 20 * np.log10(np.sqrt(np.mean(x[int(a * 48000):int(c * 48000)] ** 2)) + 1e-9); cur = ''
for it in R.its:
    cur = R.g1(it['cs'], 'bgm', cur); a, c = it['vs'] + .1, max(it['vs'] + .3, it['vs'] + it['dur'] - .15); print(it['i'], cur, 'BGMなし' if r(b, a, c) < -90 else '差%.1f' % (r(v, a, c) - r(b, a, c)), '効果音との差%.1f' % min(99, r(v, a, c) - r(s, a, c)), it['text'][:18])
