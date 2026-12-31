# -*- coding: utf-8 -*-
# ショート（1本で完結）：アンダーテールから「にがす」を1つ消したら？ → 実は、最初のトリエルがそうだった。出典は desc_37_s.txt
COPYR = 'UNDERTALE © Toby Fox 2015-2018'
NOPUNC = 1; FLOW = 1; GAP = .36; SPD = .89; PZ = 1.35; SUB = (1030, 256, 0, 80)
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'home': .135, 'btl': .13, 'sad': .135}
BGMF = {'home': 'bgm/own_home37.wav', 'btl': 'bgm/own_btl37.wav', 'sad': 'bgm/own_sad37.wav'}
READ = [('通さない', 'とおさない'), ('通して', 'とおして')]
KFIX = [("ナ'イ/ノ'/ダアッ'", "ナ'イノダアッ"), ("コンナ'/ノカ'/ナ_シスギ'ル/ノ'/ダアッ'", "コンナノ'/カナシスギ'ルノダアッ"), ("ダ'レモ/シナナ_クテイイ'/ゲ'エムガ", "ダレモ'/シナナ'クテ/イ'イ/ゲ'エムガ"), ("ア'ル/ノ'/ダアッ'", "ア'ルノダアッ"), ("ナ'イ/ノダアアッ'", "ナ'イノダアアッ"), ("トキ'トリエルオ", "トキ'/ト'リエルオ"), ("ツヨ'クナッタワネ", "ツヨ'ク/ナ'ッタワネ"), ("タタカウ'_シカ/ナ'イ", "タタカウ_シカ'/ナ'イ")]; DICT = [('アンダーテール', 'アンダーテール', 5), ('トリエル', 'トリエル', 1)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『アンダーテール』から、^【にがす】を、消したら…？', B('ctbtl|a'), 'pos:hide', 'bgm:home', 'nosub:1', 'ev:k@e-0.55', 'se:own37_break@e-0.45', 'top:　', 'o:normal', 'hold:1.1'],
['M', 'serious', '外は、あぶないわ。^ここは、【通さない】。', 'nosub:1', 'bgm:btl', 'o:hip', 'hold:0.2'],
['Z', 'think', 'えーっと…【たたかう】。^【たたかう】。【たたかう】…。', 'nosub:1', 'ev:c1@0.5', 'se:cur@0.5', 'ev:c2@1.3', 'se:cur@1.3', 'ev:c3@2.1', 'se:cur@2.1', 'ev:c4@2.8', 'se:cur@2.8', 'o:serious', 'hold:0.3'],
['Z', 'panic', '【たたかう】しか、^ないのだーっ！？', 'nosub:1', 'o:serious', 'hold:0.2'],
['T', '', '', 'nosub:1', 'bgm:stop', 'ev:h@0.1', 'se:own37_poyon@0.62', 'se:own37_stop@0.55', 'msg:めたんは たおれた', 'zx:shock', 'pause:2.7'],
['M', 'sad', 'ふふ…。^【つよく、なった】わね…。', 'nosub:1', 'bgm:sad', 'ev:d@e+0.0', 'o:scared', 'hold:1.7'],
['Z', 'cry', 'こんなの、^【かなしすぎる】のだーっ！', 'nosub:1', 'hold:0.5'],
['M', 'secret', '実は、最初は、^【本当に、こう】だったの。', B('ctreal'), 'nosub:1', 'hold:0.4'],
['M', 'explain', 'トリエルは、^【倒すしかない】、予定だった。', 'nosub:1', 'ev:a@0.2', 'se:pico@0.45', 'hold:0.7'],
['M', 'serious', 'でも、作者は、思ったの。^「それは…【悲しすぎる】！」', B('ctsad'), 'nosub:1', 'ev:a@e-1.1', 'hold:0.6'],
['M', 'smile', 'だから、生まれたの。^【誰も死ななくていい】、ゲームが。', B('cttag'), 'nosub:1', 'bgm:home', 'hold:0.8'],
['Z', 'happy', '【にがす】が、^あるのだーっ！', B('ctbtl|b'), 'nosub:1', 'pre:0.7', 'ev:n@-0.25', 'se:own37_flip@-0.25', 'o:smile', 'hold:0.3'],
['M', 'smile', '…いってらっしゃい。^【気をつけて】ね。', 'nosub:1', 'pre:0.5', 'ev:s@-0.45', 'ev:o@-0.1', 'se:own37_door@-0.1', 'o:happy', 'hold:0.8'],
['M', 'jito', 'あ。^【宿題】は、終わったの？', 'nosub:1', 'bgm:stop', 'ev:q@e+0.05', 'se:own37_break@e+0.05', 'o:shock', 'hold:0.8'],
['Z', 'panic', '【にげる】が、^ないのだーーっ！！', 'nosub:1', 'bgm:btl', 'hold:0.5'],
['M', 'point', 'はじめての時、トリエルを、^【どうした】？', B('ctq'), 'nosub:1', 'bgm:home', 'hold:1.3'],
['M', 'smile', 'くわしい話は、^【長い動画】でね。', B('ctend'), 'nosub:1', 'o:happy', 'hold:0.8'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
