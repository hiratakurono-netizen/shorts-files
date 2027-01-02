# -*- coding: utf-8 -*-
# ショート（1本で完結）：モノクマは最初「人体模型」だった。ずんだもんで2つの案をためす。出典は desc_38_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .26; SPD = .915; PZ = 1.12; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'cute': .12, 'cruel': .18, 'half': .155}
BGMF = {'cute': 'bgm/own_cute38.wav', 'cruel': 'bgm/own_cruel38.wav', 'half': 'bgm/own_half38.wav'}
READ = [('人体模型', 'じんたいもけい'), ('中身', 'なかみ'), ('丸見え', 'まるみえ'), ('白黒', 'しろくろ'), ('片方', 'かたほう'), ('注文', 'ちゅうもん'), ('犯人', 'はんにん')]
KFIX = [("ナカミガ'", "ナカ'ミガ"), ("カワイ'イ/ノニ'", "カワイ'イノニ"), ("ジ'ンタイモ/ケイトシ'ロクロノ/ク'マ", "ジンタイモ'ケイト/シロクロノ'/ク'マ"), ("サイショジンタイモ'ケイ", "サイショ'/ジンタイモ'ケイ"), ("ナカミズンダモチナ'/ノ'/ダアッ'", "ナカ'ミ/ズンダモチナ'ノダアッ"), ("アレナ'/ノダ'", "アレナ'ノダ"), ("オナジナ'/ノ'/ダアッ'", "オナジナ'ノダアッ"), ("コワ'イ/ノダ'", "コワ'イノダ")]; DICT = [('モノクマ', 'モノクマ', 0), ('ダンガンロンパ', 'ダンガンロンパ', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『ダンガンロンパ』のモノクマは、^最初、【人体模型】だったの。', B('ctmae'), 'pos:hide', 'bgm:cruel', 'top:　', 'ev:a@e-1.15', 'se:slam@e-1.15', 'hold:0.2', 'nosub:1'],
['M', 'explain', '理科室にある、^【中身が、丸見え】の、アレ。', B('ctjin'), 'bgm:cute', 'ev:o@0.9', 'se:own37_poyon@0.9', 'hold:0.15', 'nosub:1'],
['M', 'jito', 'でも、「さすがに、【アレ】だから」って、^ボツに、なったそうよ。', 'ev:b@e-0.9', 'se:own28_bad@e-0.9', 'hold:0.2', 'nosub:1'],
['M', 'explain', 'ゲームの中で、犯人は【クロ】。^ほかの人は、【シロ】と呼ぶの。', B('ctkuro'), 'bgm:half', 'ev:a@1.1', 'ev:b@2.3', 'se:pico@1.1', 'hold:0.1', 'nosub:1'],
['M', 'secret', 'だから、注文は…^【半分は白で、半分は黒】のクマ。', B('ctchumon'), 'ev:a@1.1', 'hold:0.05', 'nosub:1'],
['M', 'point', '片方は、すごく【かわいく】。^片方は、すごく【残酷】に。', 'ev:b@0.3', 'ev:c@1.8', 'se:peta@0.3', 'hold:0.15', 'nosub:1'],
['Z', 'scared', '【かわいい】のに、^【こわい】のだ…！', B('cthan'), 'pre:0.45', 'ev:h@-0.45', 'se:scene@-0.45', 'hold:0.35', 'nosub:1'],
['M', 'wow', 'この注文から、【5分後】。^できたのが、今のモノクマ。', B('ct5'), 'bgm:cruel', 'ev:a@e-1.5', 'se:own31_chin@e-1.5', 'hold:0.35', 'nosub:1'],
['M', 'point', '人体模型と、白黒のクマ。^あなたは、【どっち】が好き？', B('ctq'), 'bgm:half', 'hold:1.1', 'nosub:1'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
