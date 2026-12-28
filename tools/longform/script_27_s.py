# -*- coding: utf-8 -*-
# ショート（1本で完結）：体験版だけ、毎回やられる男・葉隠康比呂（ダンガンロンパ）。最後に軽く長尺を案内
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; THEME = ((30, 34, 70), (10, 10, 24), (120, 200, 255)); SUB = (1030, 256, 0, 80); CTSUB = 1330
BGMF = {'fun': 'bgm/bgm_acoustic15.mp3', 'warm': 'bgm/bgm_acoustic11.mp3', 'mystery': 'bgm/bgm_cyber19.mp3'}
READ = [('葉隠の占いは30％', '葉隠のうらないは、さんじゅっパーセント'), ('新作『2×2』', '新作、ツーバイツー'), ('『2×2』', 'ツーバイツー'), ('『V3』', 'ブイスリー'), ('15秒', 'じゅうごびょう'), ('30％', 'さんじゅっパーセント'), ('占い師葉隠', '占い師、葉隠'), ('…', '、')]
KFIX = [("サン'/ジュ'ッ/パアセ'ント_シカ", "サンジュッパアセ'ントシカ")]; DICT = [('葉隠', 'ハガクレ', 2), ('葉隠康比呂', 'ハガクレヤスヒロ', 6), ('ダンガンロンパ', 'ダンガンロンパ', 5), ('ツーバイツー', 'ツーバイツー', 4), ('ブイスリー', 'ブイスリー', 4)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', 'ダンガンロンパの【体験版】には、毎回やられる男がいるの。', B('ctop'), 'pos:hide', 'bgm:fun', 'nosub:1', 'se:pico@0', 'se:doon@0.4', 'top:　'],
['Z', 'shock', 'だれなのだ！？', B('ctwho'), 'o:smile', 'se:pico@0'],
['M', 'explain', '超高校級の占い師、【葉隠康比呂】。', 'o:think'],
['M', 'point', 'まず、初代の体験版。被害者は、葉隠。', B('ctn|1|1回目|初代の 体験版'), 'ev:v@e-0.95', 'se:slam@e-0.8', 'o:shock'],
['M', 'smile', '次は、『V3』の体験版。登場人物じゃないのに…葉隠。', B('ctn|2|2回目|『V3』の 体験版'), 'ev:v@e-0.8', 'se:slam@e-0.65', 'o:jito'],
['Z', 'panic', 'なんで、いるのだーっ！？', 'o:smile'],
['M', 'secret', 'そして新作、『2×2』の試遊版。始まって、【15秒】で…', B('ct15'), 'bgm:stop', 'se:type@0.2@1.4', 'o:scared', 'hold:0.2'],
['M', 'smile', '葉隠。', 'ev:v@0', 'se:slam@0.15', 'bgm:fun', 'o:shock', 'hold:0.15'],
['Z', 'panic', 'はやすぎるのだーっ！', 'o:smile'],
['M', 'explain', 'でも、最初の時は、わけがあったの。', B('ctwhy'), 'bgm:warm', 'o:think'],
['M', 'point', '体験版で、本当の犯人を見せたら、びっくりできないでしょ？', 'ev:a@0.4', 'se:pico@0.4', 'o:think'],
['M', 'explain', 'だから、体験版だけの、【別の事件】を作ったの。', 'ev:c@0.3', 'se:correct@0.3', 'o:normal'],
['Z', 'happy', '葉隠は、ネタバレを守った、ヒーローなのだ！', B('cthero'), 'se:kira@0.3', 'o:smile'],
['M', 'smile', 'ちなみに、葉隠の占いは、【30％】しか当たらない。', B('ctura'), 'se:pico@0.3', 'o:jito'],
['Z', 'smug', 'ボクなら、100％当てられるのだ。次の体験版の、被害者は…', B('ctnext'), 'bgm:stop', 'se:question@0', 'o:think', 'hold:0.1'],
['Z', 'banzai', '葉隠なのだーっ！', 'ev:v@0', 'se:slam@0.12', 'se:correct@0.2', 'bgm:fun', 'o:smile', 'hold:0.15'],
['M', 'smile', 'ツッコミどころを、もっと知りたい人は、長い動画も、のぞいてみてね。', B('ctq'), 'o:happy', 'se:pico@0', 'hold:0.4'],
]
