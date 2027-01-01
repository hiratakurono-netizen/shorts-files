# -*- coding: utf-8 -*-
# ショート（1本で完結）：UNDERTALE を並べかえると DELTARUNE。ラルセイも並べかえ。オチは、ずんだもん・めたんの名前。出典は desc_39_s.txt
COPYR = 'DELTARUNE / UNDERTALE © Toby Fox'
NOPUNC = 1; FLOW = 1; GAP = .22; SPD = .94; PZ = 1.12; SUB = (1030, 256, 0, 80)
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'puzzle': .14, 'quest': .205}
BGMF = {'puzzle': 'bgm/own_puzzle39.wav', 'quest': 'bgm/own_quest39.wav', 'dream': 'bgm/own_dream39.wav'}
READ = [('9文字', 'きゅうもじ'), ('1つ', 'ひとつ'), ('あの子', 'あのこ'), ('何に', 'なにに')]
KFIX = [("カ'エス/ノダアアッ'", "カ'エスノダアアッ"), ("ナラベカエ'ル/ノダ'", "ナラベカエ'ルノダ"), ("ナ'ッタ/ノダ'", "ナ'ッタノダ"), ("ウレ'ソオナ/ノダ'", "ウレソ'オナノダ"), ("ミ'ル/ノダ'", "ミ'ルノダ")]; DICT = [('アズリエル', 'アズリエル', 3), ('ラルセイ', 'ラルセイ', 1), ('だんもんず', 'ダンモンズ', 3)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『アンダーテール』の文字を、^【並べかえる】と…？', B('ctut'), 'pos:hide', 'bgm:puzzle', 'nosub:1', 'top:　', 'o:think', 'ev:m@e-0.35', 'se:own37_flip@e-0.35', 'hold:1.15'],
['Z', 'shock', '【デルタルーン】に、^なったのだ！？', 'nosub:1', 'o:smile', 'hold:0.3'],
['M', 'explain', '作者が同じの、^【もうひとつの物語】なの。', B('ctlogo'), 'nosub:1', 'bgm:quest', 'se:scene@0', 'hold:0.25'],
['M', 'point', '新しい仲間の、【ラルセイ】。^英語だと…【こう】。', B('ctral'), 'nosub:1', 'ev:q@e-0.8', 'se:pico@e-0.8', 'hold:0.4'],
['Z', 'think', 'まさか、これも…^【並べかえる】のだ？', 'nosub:1', 'hold:0.1'],
['M', 'secret', '前のゲームの、^【大事なあの子】に、なるの。', 'nosub:1', 'pre:0.8', 'ev:m@-0.75', 'se:own37_flip@-0.75', 'hold:0.45'],
['M', 'explain', 'どう生まれたか、聞かれた作者は…^「たぶん、【説明は、いらない】」って。', B('ctint'), 'nosub:1', 'bgm:puzzle', 'ev:a@e-1.3', 'se:slam@e-1.3', 'hold:0.6'],
['Z', 'happy', 'じゃあ、ボクも！^【ずんだもん】を、並べかえるのだ！', B('ctzun'), 'nosub:1', 'o:jito', 'ev:m@e-0.1', 'se:own37_flip@e-0.1', 'hold:1.1'],
['Z', 'banzai', '【だんもんず】！^なんか、売れそうなのだ！', B('ctdan'), 'nosub:1', 'bgm:quest', 'se:correct@0', 'hold:0.5'],
['M', 'smile', 'わたしは…^【たんめ】？', B('ctmet'), 'nosub:1', 'bgm:puzzle', 'pre:1.15', 'ev:m@-1.0', 'se:own37_flip@-1.0', 'o:normal', 'hold:0.2'],
['M', 'jito', '「ん」が、^【1つ、足りない】わね…。', 'nosub:1', 'ev:q@e-0.2', 'se:pico@e-0.2', 'o:normal', 'hold:0.6'],
['Z', 'scared', 'な…なんで、^【ボク】を、見るのだ？', 'nosub:1', 'bgm:stop', 'o:jito', 'hold:0.2'],
['M', 'wow', '【タンメン】、^完成よーっ！', 'nosub:1', 'bgm:quest', 'pre:0.85', 'ev:s@-0.8', 'se:own37_poyon@-0.8', 'se:correct@0.05', 'o:shock', 'hold:0.4'],
['Z', 'panic', 'ボクの、「【ん】」！^返すのだーーっ！', 'nosub:1', 'o:smile', 'hold:0.5'],
['M', 'point', 'あなたの名前は、並べかえると…^【何に、なる】？', B('ctlast'), 'nosub:1', 'bgm:puzzle', 'o:sad', 'hold:1.2'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
