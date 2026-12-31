# 動画のテンポを数字で見る：python3 tempo.py work_XX script_XX.py …
import json, sys, importlib.util, re, os
def one(wk, sf):
    sp = importlib.util.spec_from_file_location('s', sf); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D = json.load(open(f'{wk}/durs.json')); G = getattr(m, 'GAP', .2); g = lambda cs, k, d: float(next((c[len(k) + 1:] for c in cs if c.startswith(k + ':')), d)); t = 0; mo = 0; vo = 0; n = 0; gaps = []; cut = 0; ev = 0; prev = None
    for r, d in zip(m.L, D):
        cs = r[3:]; pre = g(cs, 'pre', 0); hold = g(cs, 'hold', 0); a = t + pre; b = a + d['dur']
        if r[0] != 'T': n += 1; mo += len([x for x in d['mora'] if x[1] != 'pau']); vo += d['dur']; prev is not None and gaps.append(a - prev + .15); prev = b
        cut += any(c.startswith('bg:') for c in cs); ev += sum(c.startswith('ev:') for c in cs); t = b + (G if r[0] != 'T' else 0) + hold
    print(f'{sf:22s} {t:6.1f}秒 せりふ{n:3d}（1分{n / t * 60:4.1f}） 声{mo / vo:4.2f}モーラ/秒 声の割合{vo / t * 100:3.0f}% 平均の間{sum(gaps) / len(gaps):.2f}秒 画面の切り替え 1分{cut / t * 60:4.1f} 動き 1分{ev / t * 60:4.1f}')
A = sys.argv[1:]
for w, s in zip(A[::2], A[1::2]):
    try: one(w, s)
    except Exception as e: print(s, 'x', repr(e)[:90])
