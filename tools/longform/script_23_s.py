# -*- coding: utf-8 -*-
# ショート：狛枝凪斗の名前をならべかえると…　→ いちばん知りたい所で止めて、答えは長い動画で
from script_23 import READ, KFIX, DICT
READ = [('同級生狛枝', '同級生、狛枝')] + READ; KFIX = KFIX + [("ダレ'ナ/", "ダ'レナ/")]
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; THEME = ((14, 52, 46), (10, 14, 20), (70, 200, 150))
BGMF = {'warm': 'bgm/bgm_piano24.mp3', 'ana': 'bgm/bgm_cyber29.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'up': 'bgm/bgm_cyber08.mp3'}
V = 'cam:960,540,1350>960,540,1330'; B = lambda s: 'bg:board|' + s
im = lambda n, cam, c='『スーパーダンガンロンパ2』公式の画像より': f'bg:img|img/dr2k/{n}.jpg|{c}|{cam}'
L = [
['Z', 'happy', 'ねぇ…大丈夫なのだ？', B('cta0'), V, 'pos:hide', 'bgm:warm', 'pre:0.35', 'ev:near@0.9', 'se:recollect@0', 'top:　'],
['M', 'explain', 'いちばんやさしい同級生、狛枝凪斗。でも、この名前には、《秘密》があるの。', im('wake', '.52,.4,1.0>.55,.36,1.12'), 'cam:1150,520,1000>1150,520,940', 'pos:normal', 'o:happy', 'se:scene@0', 'top:やさしい同級生^【狛枝凪斗】'],
['M', 'point', 'カタカナにして、ならべかえると…', B('ctan'), V, 'bgm:stop', 'se:zoom@0@0.6'],
['T', '', '', 'ev:go@0', 'bgm:ana', 'pause:3.25', *[f'se:shot@{.75 + .34 * k:.2f}@0.3' for k in range(7)]],
['Z', 'shock', 'ナエギ、マコト、ダ…？', 'nosub:1', 'ev:end@0', 'se:doon@0.05', 'se:correct@0.3', 'hold:0.1'],
['M', 'serious', '苗木誠は、1作目の、【主人公】よ。', im('na', '.6,.5,1.0>.72,.32,1.1', '『ダンガンロンパ』公式の画像より'), 'cam:1240,540,1250>1240,540,1180', 'bgm:mystery', 'o:shock', 'top:前の作品の^【主人公の名前】！？'],
['M', 'point', 'しかも、才能も同じ。【声の人】も同じ。', B('two'), V, 'ev:l@0.7', 'ev:cv@1.9', 'se:pico@0.7', 'se:pico@1.9', 'o:scared', 'top:才能も【声】も^まったく同じ'],
['Z', 'banzai', 'じゃあ、本人なのだ！', 'o:serious', 'z:jump@0'],
['M', 'serious', 'ところが、『2』の最後に、苗木くん【本人】が、出てくるの。', B('two|all'), V, 'ev:ali@2.9', 'se:slam@2.9', 'o:shock', 'top:でも本人は^【別にいる】'],
['Z', 'panic', 'じゃあ、この人は、だれなのだーっ！？', im('trial', '.6,.4,1.35>.6,.4,1.05'), 'cam:1090,520,1150>1090,520,1080', 'bgm:dark', 'o:serious', 'se:impact@0', 'z:jump@0', 'top:じゃあ《この人》は^だれ？'],
['M', 'secret', 'ヒントは、作者が考えた、いちばん最初の設定。それは…', B('sil'), V, 'bgm:mystery', 'o:think', 'top:作者が明かした^【最初の設定】'],
['M', 'serious', '《闇に落ちた…》', 'ev:a@0', 'se:doon@0', 'bgm:stop', 'o:shock', 'hold:0.35'],
['Z', 'cry', 'そこで、止めないでほしいのだーっ！', im('ko', '.75,.4,1.0>.74,.34,1.1'), 'cam:1330,480,1150>1330,480,1080', 'bgm:up', 'o:smile', 'z:jump@0', 'top:狛枝凪斗の^本当の【正体】は？'],
['M', 'smile', '【本当の正体】は、長い動画で、待ってるわ。', 'o:happy', 'hold:1.2', 'link:1'],
]
