# -*- coding: utf-8 -*-
# ショート（1本で完結）：サンズの名前は、友だちへのいたずらから生まれた（UNDERTALE）　作り直し版：1画面1つ・大きい字
COPYR = 'UNDERTALE © Toby Fox 2015-2017'
NOPUNC = 1; FLOW = 1; GAP = .16; THEME = ((30, 34, 70), (10, 10, 24), (120, 200, 255)); SUB = (1030, 256, 0, 80); CTSUB = 1330
BGMF = {'fun': 'bgm/bgm_acoustic15.mp3', 'warm': 'bgm/bgm_acoustic11.mp3'}
READ = [('2人', 'ふたり'), ('2つ', 'ふたつ'), ('骨だけに', 'ほねだけに'), ('…', '、')]
KFIX = []; DICT = [('サンズ', 'サンズ', 1), ('パピルス', 'パピルス', 1), ('ジョーンズ', 'ジョーンズ', 1), ('トビーさん', 'トビーサン', 1), ('ガイコツ', 'ガイコツ', 1), ('アンダーテール', 'アンダーテール', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', 'サンズの名前は、友だちへの【いたずら】から生まれたの。', B('ctop'), 'pos:hide', 'bgm:fun', 'nosub:1', 'se:pico@0', 'se:doon@0.45', 'top:　'],
['Z', 'shock', 'ええーっ！？ あの大人気の、サンズの名前が！？', B('ctsans'), 'o:smile'],
['M', 'explain', '作者のトビーさんには、【ガイコツが大好き】な友だちがいた。', B('ctfriend'), 'ev:a@1.35', 'ev:b@1.55', 'se:pico@0', 'se:pico@1.35', 'o:happy'],
['M', 'secret', 'でも、《ガイコツのダジャレ》だけは、大きらい。', 'ev:x@0.1', 'se:slam@1.2', 'o:hip'],
['M', 'smile', 'そこで、からかうために、ガイコツを2人、作った。', B('ctpair'), 'se:pico@0.3', 'o:jito'],
['M', 'point', '名前は、アメリカで《ダサい》と言われる、2つの【文字】から！', B('ctname'), 'ev:a@0.3', 'ev:b@0.8', 'ev:n@1.35', 'se:pico@0.3', 'se:pico@0.8', 'se:slam@1.35', 'o:shock'],
['Z', 'panic', 'フォントの、名前だったのだーっ！？', 'o:smile'],
['M', 'smile', 'しかも、ガイコツの【ダジャレ】を、ずーっと言わせたの。', B('ctpun'), 'se:pico@0', 'se:pico@1.05', 'se:pico@2.1', 'se:pico@3.15', 'o:shock'],
['Z', 'scared', 'おこられるのだ！', 'o:secret'],
['M', 'secret', 'ところが、ジョーンズは…', B('ctbut'), 'bgm:stop', 'o:scared', 'hold:0.25'],
['M', 'wow', 'この2人を、【気に入ってくれた】！', B('ctlove'), 'bgm:warm', 'se:correct@0', 'se:kira@0.4', 'o:happy'],
['Z', 'happy', 'いたずらは大失敗、でも大成功なのだ！', 'o:smile'],
['M', 'smile', 'あなたは、サンズ派？ パピルス派？', B('ctwhich'), 'se:pico@0.25', 'se:pico@0.6', 'o:happy'],
['Z', 'smug', 'えらぶのも、骨が折れるのだ。ガイコツだけに！', 'o:jito', 'bgm:stop'],
['M', 'jito', '…さむいわ。', 'o:lie', 'se:stupid@0', 'hold:0.6'],
]
