# -*- coding: utf-8 -*-
# ショート（1本で完結）：裁判の前に流れる重い曲は、もとは「おしおき」の曲だった。同じ曲のまま場面だけ変えて、先に体験してもらう。出典は desc_29_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; SUB = (1030, 256, 0, 80); CTSUB = 1330; SOLOV = .215; BGV = .098; DUCK = .62; BGVS = {'talk': .13, 'mystery': .17, 'up': .17}
BGMF = {'heavy': 'bgm/own_organ31.wav', 'fun': 'bgm/own_press_fun_s.wav', 'talk': 'bgm/bgm_acoustic15.mp3', 'mystery': 'bgm/bgm_cyber19_b.mp3', 'up': 'bgm/bgm_cyber08_b.mp3'}
READ = [('耐えきった', 'たえきった'), ('小高さん', 'こだかさん')]
KFIX = []; DICT = [('ダンガンロンパ', 'ダンガンロンパ', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'serious', 'この曲、よーく【聞いて】てね。', B('ctel'), 'pos:hide', 'bgm:heavy', 'nosub:1', 'se:motor@0', 'top:　'],
['Z', 'scared', 'ねえ、どこへ行くのだ…？', 'nosub:1'],
['T', '', '', 'nosub:1', 'pause:4.44', 'se:own31_chin@2.34', 'se:own31_door@2.66', 'se:impact@3.61'],
['M', 'smile', '次は、同じ曲のまま…【場面だけ】変えるわね。', B('ctsame'), 'nosub:1', 'bgm:stop', 'se:pico@0.1', 'ev:a@1.3', 'se:slam@1.3', 'hold:0.05'],
['T', '', '', B('ctnock'), 'nosub:1', 'bgm:heavy', 'pause:7.75', 'se:impact@0', 'se:shot@1.07', 'se:shot@2.07', 'se:shot@2.87', 'se:shot@3.52', 'se:shot@4.02', 'se:shot@4.42', 'se:blow@1.20@.75', 'se:blow@2.20@.75', 'se:blow@3.00@.75', 'se:blow@3.65@.75', 'se:blow@4.15@.75', 'se:blow@4.55@.75', 'se:blow@4.87@.75', 'se:blow@5.12@.75', 'se:blow@5.32@.75', 'se:blow@5.48@.75', 'se:blow@5.60@.75', 'se:gunready@6.0', 'se:bomb@6.32'],
['Z', 'banzai', 'ぜんぶ、^【耐えきった】のだーっ！', B('ctsafe'), 'nosub:1', 'bgm:talk', 'ev:a@e-1.05', 'se:jajean@e-1.05', 'hold:0.35'],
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
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'  # 曲をしっかり聞かせる仕上げ（12/30 の指摘）
