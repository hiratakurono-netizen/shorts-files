# -*- coding: utf-8 -*-
# ショート：16人の中に人間じゃない子が…　七海千秋の名前に入った「千の字」→ いちばん知りたい所で止めて、答えは長い動画で
from script_25 import READ, KFIX, DICT
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; THEME = ((50, 24, 44), (14, 10, 22), (255, 150, 170))
BGMF = {'scan': 'bgm/bgm_cyber29.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'talk': 'bgm/bgm_acoustic11.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'up': 'bgm/bgm_cyber08.mp3'}
V = 'cam:960,540,1350>960,540,1330'; B = lambda s: 'bg:board|' + s
im = lambda n, cam, c='『スーパーダンガンロンパ2』公式の画像より': f'bg:img|img/dr3/{n}.jpg|{c}|{cam}'
L = [
['M', 'serious', 'この16人の中に、《人間じゃない子》が、1人いる。', B('ctr'), V, 'pos:hide', 'bgm:mystery', 'nosub:1', 'se:doon@0.25', 'top:　'],
['T', '', '', B('ctr|on'), V, 'ev:scan@0', 'bgm:scan', 'pause:2.75', *[f'se:pico@{.15 + .13 * k:.2f}@0.3' for k in range(15)]],
['Z', 'shock', '七海千秋なのだーっ！？', 'nosub:1', 'ev:err@0', 'se:impact@0', 'bgm:stop', 'hold:0.25'],
['M', 'explain', 'いつもねむそうな、ゲーム好きの女の子よ。', im('c2_10', '.76,.34,1.0>.76,.32,1.12'), 'cam:1400,500,1000>1400,480,940', 'pos:normal', 'bgm:talk', 'o:shock', 'se:scene@0', 'top:人気投票2位^【七海千秋】'],
['M', 'point', '作者は、この子の名前に、どうしても【千の字】を、使いたかった。', B('sen1'), V, 'se:pico@0.7', 'se:correct@1.1', 'o:think', 'top:作者がこだわった^【千】の字'],
['Z', 'think', '千の字に、なにかあるのだ？', 'o:smile'],
['M', 'secret', '前の作品にも、いるの。千の字を持つ、《プログラマー》が。', B('pro'), V, 'ev:n@2.6', 'se:pico@0', 'se:slam@2.6', 'bgm:mystery', 'o:shock', 'top:もう1人の【千】^《不二咲千尋》'],
['Z', 'point', 'わかった！ きょうだいなのだ！', 'o:smile', 'z:jump@0'],
['M', 'smile', 'おしい。さいしょは、本当に【妹】だったの。', B('sisv'), V, 'ev:a@1.7', 'se:correct@1.7', 'o:happy', 'top:さいしょは^【妹】だった'],
['M', 'serious', 'でも、作り直されて、もっと《おどろく関係》になった。', 'ev:x@0.2', 'se:slam@0.2', 'bgm:dark', 'o:shock', 'top:でも《ボツ》^本当の関係は？'],
['M', 'secret', '七海千秋の、本当の正体は…', B('stopb'), V, 'bgm:stop', 'se:zoom@0@0.6', 'o:think', 'hold:0.7', 'top:七海千秋の^《正体》は…'],
['Z', 'panic', '読みこみ中で、止まったのだーっ！', 'ev:end@0', 'bgm:up', 'o:smile', 'z:jump@0'],
['M', 'smile', '【つづき】は、長い動画で、読みこんでね。', 'o:cry', 'hold:1.2', 'link:1', 'top:つづきは^【長い動画】で'],
]
