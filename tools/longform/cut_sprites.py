# カットイン用：原寸の立ち絵（口3段階）を書き出す。立ち絵：坂本アヒル様
import sys; sys.argv = ['x', sys.argv[1], 'none']; src = open('poses_hq.py').read().split("only = ")[0]; exec(src)
from PIL import Image
if who == 'met': cfg = {'!眉': '*おこ', RA: '*指差す'}; mouths = ('*む', '*△', '*わあー'); marks = []
else: cfg = {'!眉': '*怒り眉', RA: '*指差し', LA: '*腰'}; mouths = ('*むー', '*ほあ', '*んあー'); marks = []
c = dict(BASE); c.update(cfg)
for m, mo in zip('cho', mouths):
    for x in find('記号など'): x.visible = x.name in marks
    find('!顔色/かげり').visible = False
    for k in sorted(c, key=lambda k: k == '!目'): radio(k, c[k])
    radio('!口', mo); P.composite(force=True).save(f'hq/cut/{who}_{m}.png')
print('ok')
