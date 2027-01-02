# -*- coding: utf-8 -*-
# ショート（1本で完結）：UNDERTALE を並べかえると DELTARUNE。ラルセイも並べかえ。オチは、ずんだもん・めたんの名前。出典は desc_39_s.txt
COPYR = 'DELTARUNE / UNDERTALE © Toby Fox'
NOPUNC = 1; FLOW = 1; GAP = .22; SPD = .915; PZ = 1.12; SUB = (1030, 256, 0, 80)
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'puzzle': .14, 'quest': .205}
BGMF = {'puzzle': 'bgm/own_puzzle39.wav', 'quest': 'bgm/own_quest39.wav', 'dream': 'bgm/own_dream39.wav'}
READ = [('9文字', 'きゅうもじ'), ('1つ', 'ひとつ'), ('あの子', 'あのこ'), ('何に', 'なにに')]
KFIX = [("ラ'ルセイモナラベカエ'ルト", "ラ'ルセイモ/ナラベカエ'ルト"), ("カ'エス/ノダアアッ'", "カ'エスノダアアッ"), ("ナラベカエ'ル/ノダ'", "ナラベカエ'ルノダ"), ("ナ'ッタ/ノダ'", "ナ'ッタノダ"), ("ウレ'ソオナ/ノダ'", "ウレソ'オナノダ"), ("ミ'ル/ノダ'", "ミ'ルノダ")]; DICT = [('アズリエル', 'アズリエル', 3), ('ラルセイ', 'ラルセイ', 1), ('だんもんず', 'ダンモンズ', 3)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『アンダーテール』の文字を、^【並べかえる】と…？', B('ctut'), 'pos:hide', 'bgm:puzzle', 'nosub:1', 'top:　', 'o:think', 'ev:m@e-0.75', 'se:own37_flip@e-0.75', 'hold:0.7'],
['Z', 'shock', '【デルタルーン】に、^なったのだ！？', 'nosub:1', 'o:smile', 'hold:0.1'],
['M', 'explain', '作者が同じの、^【もうひとつの物語】なの。', B('ctlogo'), 'nosub:1', 'bgm:quest', 'se:scene@0', 'hold:0.15'],
['M', 'point', '新しい仲間の【ラルセイ】も、^並べかえると…？', B('ctral'), 'nosub:1', 'ev:q@0.5', 'ev:m@e-0.5', 'se:own37_flip@e-0.5', 'hold:0.6'],
['M', 'secret', '前のゲームの、大事なあの子。^【アズリエル】に、なるの。', 'nosub:1', 'hold:0.25'],
['M', 'explain', 'どう生まれたか、聞かれた作者は…^「たぶん、【説明は、いらない】」って。', B('ctint'), 'nosub:1', 'bgm:puzzle', 'ev:a@e-1.3', 'se:slam@e-1.3', 'hold:0.35'],
['M', 'point', 'あなたの名前は、並べかえると…^【何に、なる】？', B('ctlast'), 'nosub:1', 'bgm:quest', 'o:happy', 'hold:1.3'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
