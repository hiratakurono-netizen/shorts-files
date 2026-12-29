# -*- coding: utf-8 -*-
# ショート（1本で完結）：ダンガンロンパのテーマ曲は、締め切り当日に20分で作られた。学級裁判のデザイン。出典は desc_28_s.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .16; SUB = (1030, 256, 0, 80); CTSUB = 1330
BGMF = {'trial': 'bgm/bgm_cyber29.mp3', 'fun': 'bgm/bgm_acoustic15.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'up': 'bgm/bgm_cyber08.mp3'}
READ = [('0小節', 'ゼロしょうせつ'), ('1つ', 'ひとつ'), ('16年', 'じゅうろくねん'), ('20分', 'にじゅっぷん')]
KFIX = [("ニ'/ジュ'ッ/プ'ン", "ニジュ'ップン")]; DICT = [('ダンガンロンパ', 'ダンガンロンパ', 5), ('高田さん', 'タカダサン', 0)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', '『ダンガンロンパ』のテーマ曲は、締め切り当日まで…【0小節】だったの！', B('ctop'), 'pos:hide', 'bgm:trial', 'nosub:1', 'ev:a@e-1.45', 'se:shakin@0', 'se:impact@e-1.45', 'top:　'],
['Z', 'panic', 'まっしろなのだーっ！？', B('ctz|panic|まっしろ！？'), 'nosub:1', 'se:shakin@0', 'hold:0.05'],
['M', 'explain', '決まっていたのは、たった【1つ】。', B('ctkoe'), 'nosub:1', 'bgm:fun', 'se:pico@0'],
['M', 'point', '曲の中で、『ダンガンロンパ』って、【名前を言う】こと。', 'nosub:1', 'ev:a@0.9', 'se:slam@0.9'],
['Z', 'hip', 'なんで、名前を言うのだ？', B('ctz|hip|なんで？'), 'nosub:1', 'se:question@0'],
['M', 'smile', 'まだ、【無名】だったから。曲で、自己紹介したの。', B('ctmu'), 'nosub:1', 'ev:a@0.4', 'ev:b@1.8', 'se:slam@0.4', 'se:pico@1.8'],
['Z', 'banzai', '選挙カーと、^同じ作戦なのだ！', B('ctcar'), 'nosub:1', 'se:levelup@0', 'hold:0.1'],
['M', 'explain', '次に、伴奏だけ作った。メロディーは…【なし】！', B('cttrk'), 'nosub:1', 'ev:b@0.2', 'ev:n@e-0.6', 'se:pico@0.2', 'se:doon@e-0.6'],
['Z', 'shock', 'いちばん、^だいじな所なのだ！？', B('ctz|shock|メロディーは！？'), 'nosub:1', 'se:shakin@0'],
['M', 'wow', '録音を始めて、その場で弾いたら…【生まれた】の！', B('cttrk|2'), 'nosub:1', 'ev:r@0', 'ev:c@e-1.0', 'se:pico@0', 'se:kira@e-1.0'],
['M', 'point', 'ここまで、だいたい【20分】！', B('ct20'), 'nosub:1', 'ev:d@e-0.55', 'se:type@0@1.0', 'se:fanfare@e-0.55', 'hold:0.5'],
['Z', 'panic', 'カップめん、6個分なのだーっ！', B('ctcup'), 'nosub:1', 'se:pico@0'],
['M', 'smile', 'その20分の曲が…【16年】たった今も、流れているわ！', B('ct16'), 'nosub:1', 'bgm:up', 'ev:a@0.2', 'ev:b@1.4', 'se:pico@0.2', 'se:slam@1.4', 'hold:0.2'],
['Z', 'smug', 'それなら、ボクも、作ってみたのだ。', B('ctz|smug|できたのだ'), 'nosub:1', 'bgm:stop', 'se:shakin@0'],
['T', '', '', B('ctlive'), 'nosub:1', 'se:own28_short@0', 'pause:5.1'],
['M', 'jito', '…ちょっと、いいのが、くやしいわ。', B('ctm|jito|くやしい'), 'nosub:1', 'bgm:fun', 'se:stupid@0.1', 'hold:0.1'],
['Z', 'happy', 'みんなの、^好きな曲は、なんなのだ？', B('ctq'), 'nosub:1', 'se:pico@0'],
['M', 'smile', 'くわしい話は、^長い動画でも、待ってるわね。', 'nosub:1', 'ev:a@0.2', 'hold:0.4'],
]
