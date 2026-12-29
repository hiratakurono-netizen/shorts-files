# 自作曲（12/30）：裁判の前にも、おしおきにも聞こえる、重い曲。120BPM、ドンは 0/2/4/6秒。既存の曲はまねしない
src = open('music_press.py').read().split('# ---- 重い曲')[0]; exec(src); LEN = 8.6
import subprocess
N = []; P_ = {'st': (0, 44), 'lo': (0, 48), 'ch': (0, 52), 'br': (0, 57), 'tu': (0, 58), 'ti': (0, 47), 'be': (0, 14), 'pf': (0, 0), 'dr': (128, 0)}
for i, (b, ch) in enumerate(((38, (62, 65, 69)), (36, (60, 63, 69)), (34, (58, 62, 67, 70)))):
    t = i * 2.0; v = 72 + i * 16
    for k, d in enumerate((0, 0, 1, 0, 0, 0, 1, -1)): N.append((t + k * .25, 'lo', b + d, .22, v + (16 if k % 4 == 0 else 0))); N.append((t + k * .25, 'lo', b + 12 + d, .22, v))
    for n in (b, b + 12, b + 19): N.append((t, 'st', n, 1.98, v))
    for n in ch: N.append((t, 'ch', n, 1.98, v + 10)); (i == 2) and N.append((t, 'ch', n + 12, 1.98, v))
    for k, n in enumerate((ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12) * 2): N.append((t + k * .25, 'pf', n, .24, 58 + i * 14))   # 時計のようなピアノ
    N += [(t, 'be', b + 24, 1.9, 96), (t, 'tu', b, .9, v + 24), (t, 'br', b + 12, .9, v + 14), (t, 'ti', 36 if i else 38, .9, 116), (t, 'dr', 36, .5, 120), (t + 1, 'tu', b, .4, v + 6), (t + 1, 'dr', 36, .3, 92)]
    for k in range(4): N.append((t + k * .5, 'dr', 76 if k % 2 == 0 else 77, .1, 78))
    for j in range(12): N.append((t + 1.25 + j * .0625, 'ti', 38, .1, 34 + j * 7))
    N += [(t + 1.5, 'br', b + 13, .24, v + 6), (t + 1.75, 'br', b + 14, .24, v + 16)]
for n in (26, 38, 50, 53, 57, 62, 65): N.append((6.0, 'br' if n > 40 else 'tu', n, 1.7, 122)); N.append((6.0, 'ch', n + 12 if n < 50 else n, 2.2, 116))
N += [(6.0, 'ti', 38, 1.5, 127), (6.0, 'dr', 36, 1, 127), (6.0, 'dr', 49, 2, 108), (6.0, 'be', 50, 2.4, 122), (6.0, 'st', 26, 2, 116), (6.0, 'lo', 38, 2, 116)]
render(N, P_, 'bgm/own_omoi30.wav', {'ch': 1.45, 'st': 1.1, 'lo': 1.3, 'br': .75, 'be': .7, 'ti': 1.15, 'pf': .9}, 2.4)
print(subprocess.run(['ffmpeg', '-hide_banner', '-i', 'bgm/own_omoi30.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-420:])
