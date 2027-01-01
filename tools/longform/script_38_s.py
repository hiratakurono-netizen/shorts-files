# -*- coding: utf-8 -*-
# ショート（1本で完結）：モノクマは最初「人体模型」だった。ずんだもんで2つの案をためす。出典は desc_38_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .26; SPD = .94; PZ = 1.12; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'cute': .12, 'cruel': .18, 'half': .155}
BGMF = {'cute': 'bgm/own_cute38.wav', 'cruel': 'bgm/own_cruel38.wav', 'half': 'bgm/own_half38.wav'}
READ = [('人体模型', 'じんたいもけい'), ('中身', 'なかみ'), ('白黒', 'しろくろ'), ('片方', 'かたほう'), ('注文', 'ちゅうもん'), ('犯人', 'はんにん')]
KFIX = [("ジ'ンタイモ/ケイトシ'ロクロノ/ク'マ", "ジンタイモ'ケイト/シロクロノ'/ク'マ"), ("サイショジンタイモ'ケイ", "サイショ'/ジンタイモ'ケイ"), ("ナカミズンダモチナ'/ノ'/ダアッ'", "ナカ'ミ/ズンダモチナ'ノダアッ"), ("アレナ'/ノダ'", "アレナ'ノダ"), ("オナジナ'/ノ'/ダアッ'", "オナジナ'ノダアッ"), ("コワ'イ/ノダ'", "コワ'イノダ")]; DICT = [('モノクマ', 'モノクマ', 0), ('ダンガンロンパ', 'ダンガンロンパ', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『ダンガンロンパ』のモノクマは、^最初、【人体模型】だったの。', B('ctmae'), 'pos:hide', 'bgm:cruel', 'top:　', 'ev:a@e-1.15', 'se:slam@e-1.15', 'hold:0.35', 'nosub:1'],
['Z', 'shock', '理科室にある、^【アレ】なのだ！？', 'hold:0.1', 'nosub:1'],
['M', 'smile', 'ためしに、^【ずんだもん】で、やってみるわね。', B('ctjin'), 'bgm:cute', 'hold:0.1', 'nosub:1'],
['Z', 'panic', 'ボクの中身、^【ずんだもち】なのだーっ！', 'pre:0.75', 'ev:o@-0.65', 'se:own37_poyon@-0.65', 'hold:0.45', 'nosub:1'],
['M', 'jito', 'さすがに、「【アレ】だから」って、^ボツに、なったそうよ。', 'ev:b@e-0.5', 'se:own28_bad@e-0.5', 'hold:0.4', 'nosub:1'],
['M', 'explain', 'ゲームの中で、犯人は【クロ】。^ほかの人は、【シロ】と呼ぶの。', B('ctkuro'), 'bgm:half', 'ev:a@1.1', 'ev:b@2.3', 'se:pico@1.1', 'hold:0.25', 'nosub:1'],
['M', 'secret', 'だから、注文は…^【半分は白で、半分は黒】のクマ。', B('ctchumon'), 'ev:a@1.1', 'hold:0.1', 'nosub:1'],
['M', 'point', '片方は、すごく【かわいく】。^片方は、すごく【残酷】に。', 'ev:b@0.3', 'ev:c@1.8', 'se:peta@0.3', 'hold:0.35', 'nosub:1'],
['Z', 'scared', 'ま…まさか…^それも、【ボク】で？', B('cthan'), 'bgm:stop', 'hold:0.1', 'nosub:1'],
['Z', 'scared', '【かわいい】のに、^【こわい】のだ…！', 'bgm:half', 'pre:1.25', 'ev:h@-1.15', 'se:scene@-1.15', 'hold:0.6', 'nosub:1'],
['M', 'wow', 'この注文から、【5分後】。^できたのが、今のモノクマ。', B('ct5'), 'bgm:cruel', 'ev:a@e-1.5', 'se:own31_chin@e-1.5', 'hold:0.6', 'nosub:1'],
['Z', 'happy', '【カップうどん】と、^同じなのだーっ！', B('ctudon'), 'bgm:cute', 'hold:0.45', 'nosub:1'],
['M', 'jito', '食べ物から、離れなさい。', 'hold:0.35', 'nosub:1'],
['M', 'point', '人体模型と、白黒のクマ。^あなたは、【どっち】が好き？', B('ctq'), 'bgm:half', 'hold:1.1', 'nosub:1'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
