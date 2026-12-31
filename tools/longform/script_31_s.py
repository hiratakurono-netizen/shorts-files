# -*- coding: utf-8 -*-
# ショート（1本で完結）：ダンガンロンパの血は、なぜピンク？ 同じ部屋・同じ形のまま、色だけ変えて体験する。被害者は「ずんだもち」。出典は desc_31_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .14; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'red': .145, 'blue': .125, 'green': .125, 'pink': .145, 'talk': .11, 'mystery': .15}
BGMF = {'red': 'bgm/own_red35.wav', 'blue': 'bgm/own_blue35.wav', 'green': 'bgm/own_green35.wav', 'pink': 'bgm/own_pink35.wav', 'talk': 'bgm/bgm_acoustic15.mp3', 'mystery': 'bgm/bgm_cyber19_b.mp3'}
READ = [('血は', 'ちは'), ('血の', 'ちの'), ('血が', 'ちが')]
KFIX = [("ダンガンロンパノチワ'", "ダンガンロ'ンパノ/チワ'"), ("オモイ'/ノダ'", "オモイ'ノダ"), ("ペンキナ'/ノ'/ダアッ'", "ペンキナノダ'アッ"), ("ズ'ンダナノ/ダアッ'", "ズ'ンダナノダアッ"), ("イタダキマ'_スナノ/ダアッ'", "イタダキマ'スナノダアッ"), ("コラタベ'ナイノ", "コ'ラ、タベ'ナイノ"), ("ギリギリ'/チョオド'/ヨ'カッタ/ノガ'", "ギリギ'リ/チョオド'/ヨ'カッタノガ"), ("_キセエノ'/セ'イジャナカッタ/ノダ'", "キセエノセ'エジャ/ナ'カッタノダ"), ("コワ'イ/ノワ'", "コワ'イノワ"), ("ミミ'ドリワ/ジ'ケンジャナイ/ノ'/ダアッ'", "ミ'、ミ'ドリワ/ジ'ケンジャ/ナ'イノダアッ")]; DICT = [('ダンガンロンパ', 'ダンガンロンパ', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『ダンガンロンパ』の血は、^【なぜピンク】？', B('ctgen'), 'pos:hide', 'bgm:pink', 'nosub:1', 'ev:p@-0.05', 'se:own35_splat@0', 'top:　'],
['M', 'smile', '色を変えると、分かるわ。まず、【赤】。', 'nosub:1', 'ev:r@e-0.42', 'se:own35_splat@e-0.42'],
['Z', 'scared', 'うっ…。急に、【重い】のだ…。', 'nosub:1', 'bgm:red', 'pre:0.55', 'ev:x@0.1', 'hold:0.35'],
['M', 'point', 'じゃあ、【青】！', 'nosub:1', 'bgm:stop', 'ev:b@0.42', 'se:own35_splat@0.42', 'hold:0.05'],
['Z', 'laugh', 'ただの、【ペンキ】なのだーっ！', 'nosub:1', 'bgm:blue', 'pre:0.25', 'ev:w@0.1', 'se:bonk@0.1', 'hold:0.25'],
['M', 'smile', 'なら、【緑】は？', 'nosub:1', 'bgm:stop', 'ev:g@0.4', 'se:own35_splat@0.4'],
['Z', 'banzai', 'ずんだなのだーっ！^いただきますなのだーっ！', 'nosub:1', 'bgm:green', 'pre:0.15', 'ev:z@0.05', 'se:kira@0.05', 'hold:0.1'],
['M', 'jito', 'こら、食べないの。', 'nosub:1', 'bgm:stop', 'se:stupid@0'],
['M', 'secret', '実は、作った人たちも、^【青】を、試していたの。', B('cttry'), 'nosub:1', 'bgm:mystery', 'ev:a@0.9', 'se:scene@0', 'se:pico@0.9'],
['M', 'explain', '赤だと、【重すぎる】。^青だと、【ペンキ】に見える。', B('ct2way'), 'nosub:1', 'ev:a@0', 'ev:b@1.45', 'se:slide@0', 'se:slide@1.45'],
['M', 'wow', 'ぎりぎり、ちょうどよかったのが…^【ピンク】！', B('ctgen|2'), 'nosub:1', 'bgm:stop', 'ev:p@e-0.5', 'se:drumroll@0@1.3', 'se:own35_splat@e-0.5'],
['T', '', '', 'bgm:pink', 'nosub:1', 'ev:q@0', 'pause:1.3'],
['Z', 'shock', '【規制】のせいじゃ、^なかったのだ！？', B('ctkisei'), 'nosub:1', 'ev:a@0.05', 'se:shock@0'],
['M', 'smile', '作者いわく、審査のためじゃなくて、^【見た目】で、選んだそうよ。', 'nosub:1', 'ev:b@0.7', 'ev:c@e-1.3', 'se:slam@0.7', 'se:jajean@e-1.3'],
['M', 'point', '赤と、ピンク。^【怖い】のは、どっち？', B('ctdotti'), 'nosub:1', 'bgm:pink', 'se:slide@0', 'hold:0.35'],
['M', 'jito', 'ところで、その、口の、緑…。^わたしの、【ずんだもち】よね？', B('ctkuchi'), 'nosub:1', 'bgm:mystery', 'ev:a@0.7', 'se:pico@0.7'],
['Z', 'panic', 'み、緑は、^【事件じゃない】のだーっ！', 'nosub:1', 'bgm:green', 'ev:b@0', 'se:tsukkomi@0', 'hold:0.1'],
['M', 'smile', 'くわしい話は、長い動画でね。', B('ctend'), 'nosub:1', 'bgm:pink', 'se:slide@0', 'hold:0.5'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
