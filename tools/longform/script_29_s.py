# -*- coding: utf-8 -*-
# ショート（1本で完結）：裁判の前に流れる重い曲は、もとは「おしおき」の曲だった。同じ曲のまま場面だけ変えて、先に体験してもらう。出典は desc_29_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; SUB = (1030, 256, 0, 80); CTSUB = 1330
BGMF = {'heavy': 'bgm/own_omoi30.wav', 'fun': 'bgm/own_press_fun_s.wav', 'talk': 'bgm/bgm_acoustic15.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'up': 'bgm/bgm_cyber08.mp3'}
READ = [('小高さん', 'こだかさん')]
KFIX = []; DICT = [('ダンガンロンパ', 'ダンガンロンパ', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'serious', 'この曲、よーく【聞いて】てね。', B('ctel'), 'pos:hide', 'bgm:heavy', 'nosub:1', 'se:motor@0', 'top:　'],
['Z', 'scared', 'ねえ、どこへ行くのだ…？', 'nosub:1'],
['T', '', '', 'nosub:1', 'pause:3.24', 'ev:op@2.36', 'se:impact@2.36'],
['M', 'smile', '次は、同じ曲のまま…【場面だけ】変えるわね。', B('ctsame'), 'nosub:1', 'bgm:stop', 'se:pico@0.1', 'ev:a@1.3', 'se:slam@1.3', 'hold:0.05'],
['T', '', '', B('ctmochi'), 'nosub:1', 'bgm:heavy', 'pause:6.75', 'se:impact@0', 'se:press@1.98', 'se:nyu@2.1', 'se:press@3.98', 'se:nyu@4.1', 'se:press@5.98', 'se:paku@6.1'],
['Z', 'panic', 'おもちに、なったのだーっ！', B('ctflat'), 'nosub:1', 'bgm:talk', 'se:cutesad@0'],
['M', 'point', '【裁判の前】にも、^【おしおき】にも、合うでしょ？', B('ctboth'), 'nosub:1', 'ev:a@0.05', 'ev:b@0.9', 'ev:c@e-0.7', 'se:pico@0.05', 'se:pico@0.9', 'se:slam@e-0.7'],
['M', 'secret', '『ダンガンロンパ』で、裁判の前に流れる、重い曲。', B('ctmoto'), 'nosub:1', 'bgm:mystery', 'se:scene@0'],
['M', 'point', 'もともと、^【おしおき】の曲だったの！', 'nosub:1', 'ev:a@0.75', 'se:impact@0.75', 'hold:0.1'],
['M', 'explain', 'でも、作者の小高さんは、おしおきを、【悪ふざけ】にしたかった。', B('ctswap'), 'nosub:1', 'bgm:talk', 'se:pico@0.3'],
['M', 'smile', 'だから、おしおきは、【楽しい曲】に。^重い曲は、【お引っこし】！', 'nosub:1', 'ev:f@0.9', 'ev:m@e-1.0', 'se:levelup@0.9', 'se:slide@e-1.0'],
['Z', 'scared', 'じゃあ、裁判の前から^【おしおきの曲】を聞いてたのだ！？', B('ctkiku'), 'nosub:1', 'bgm:mystery', 'ev:a@1.35', 'se:doon@1.35'],
['M', 'jito', '…もう、ふつうに聞けないわね。', B('ctm|jito|こわい'), 'nosub:1', 'se:stupid@0.1'],
['Z', 'panic', 'もう、乗りたくないのだーっ！', B('ctel|end'), 'nosub:1', 'bgm:up', 'se:motor@0', 'se:shakin@0'],
['M', 'smile', 'みんなの、^【トラウマの曲】は、どれ？', B('ctowari'), 'nosub:1', 'se:pico@0'],
['M', 'smile', 'この作品が、生まれた話は、^長い動画で、待ってるわね。', 'nosub:1', 'ev:a@0.2', 'hold:0.4'],
]
