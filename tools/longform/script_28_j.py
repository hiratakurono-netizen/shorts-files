# -*- coding: utf-8 -*-
# ショート（1本で完結）：FF7の最初の案にいた「熱血刑事ジョー」。刑事ドラマふう＋魔晄の緑。出典は desc_28_j.txt
COPYR = '© SQUARE ENIX'
NOPUNC = 1; FLOW = 1; GAP = .16; SUB = (1030, 256, 0, 80); CTSUB = 1330
BGMF = {'joe': 'bgm/own_joe.wav', 'mystery': 'bgm/bgm_cyber19.mp3', 'sad': 'bgm/bgm_piano31.mp3'}
READ = [('『FF7』', 'エフエフセブン'), ('FFの', 'エフエフの'), ('4月8日', 'しがつようか'), ('神羅', 'しんら'), ('魔晄炉', 'まこうろ'), ('摩天楼', 'まてんろう')]
KFIX = [("オヤ'サカグ_チサン", "オ'ヤ、サカグチサン'"), ("シガ'/ツヨ'ウカニワ", "シガツ'/ヨオカ'ニワ"), ("ジョ'オオオッ", "ジョ'オオオオオオッ"), ("ネッケ_ツケイジ'ジョオ", "ネッケツケ'エジ、ジョ'オ"), ("エフエフニ'/ケ'エジ", "エフエフニ'、ケ'エジ")]; DICT = [('ジョー', 'ジョー', 1), ('熱血刑事ジョー', 'ネッケツケイジジョー', 7), ('坂口さん', 'サカグチサン', 0), ('ミッドガル', 'ミッドガル', 3), ('まこうろ', 'マコウロ', 2), ('しんら', 'シンラ', 1), ('リベレーション', 'リベレーション', 3), ('エフエフセブン', 'エフエフセブン', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'secret', '『FF7』の最初の案には、主人公を追いかける、【刑事】がいたの。', B('ctopen'), 'pos:hide', 'bgm:joe', 'nosub:1', 'ev:a@1.5', 'ev:b@e-1.35', 'se:shakin@0', 'se:slam@e-1.35', 'top:　'],
['Z', 'shock', 'FFに、刑事！？', B('ctz|shock'), 'nosub:1', 'se:pico@0', 'hold:0.05'],
['M', 'point', 'その名も、【熱血刑事ジョー】！', B('ctjoe'), 'bgm:stop', 'nosub:1', 'ev:a@e-1.45', 'se:own28_joe@e-1.45', 'hold:1.0'],
['Z', 'jito', '世界観が、ちがいすぎるのだ。', B('ctworld'), 'nosub:1', 'bgm:joe', 'ev:a@0.2', 'ev:b@0.75', 'se:peta@0.2', 'se:peta@0.75'],
['M', 'explain', '考えたのは、^FFの生みの親、 坂口さん。', B('ctfile'), 'nosub:1', 'ev:a@0.8', 'se:slide@0'],
['M', 'explain', 'ニューヨークの、摩天楼が舞台の、【刑事ドラマ】だったの。', 'nosub:1', 'ev:b@0.2', 'ev:c@e-1.1', 'se:pico@0.2', 'se:slam@e-1.1'],
['M', 'serious', '主人公が、街を【爆破】する。それを、ジョーが、追いかける！', B('ctchase'), 'nosub:1', 'ev:a@0.9', 'ev:b@2.4', 'se:bomb@0.9@1.2', 'se:shakin@2.4'],
['Z', 'angry', '待つのだーっ！ 逮捕なのだーっ！', B('ctrun'), 'nosub:1', 'se:hyun@0', 'hold:0.1'],
['M', 'sad', 'でも、作っていくうちに、ジョーは…いなくなった。', B('ctgone'), 'nosub:1', 'bgm:sad', 'ev:a@e-1.5', 'se:drop@e-1.1', 'hold:0.2'],
['Z', 'cry', 'ジョーーーっ！！', 'nosub:1', 'ev:b@0', 'se:shock@0', 'hold:0.2'],
['M', 'secret', 'ところが、^ジョーの【敵】は、残ったの。', B('ctboard'), 'nosub:1', 'bgm:mystery', 'se:peta@0.2', 'ev:a@0.9'],
['M', 'explain', '「刑事の敵なら、どんな相手？」…そこから出てきたのが、【大企業】。', 'nosub:1', 'ev:b@0.1', 'ev:c@e-1.0', 'se:pico@0.1', 'se:slam@e-1.0'],
['Z', 'shock', 'それって、まさか…', 'nosub:1', 'ev:d@0', 'bgm:stop', 'hold:0.2'],
['M', 'smile', 'そう。【神羅カンパニー】！', B('ctshinra'), 'nosub:1', 'bgm:joe', 'ev:a@0.4', 'se:own28_joe@0.35', 'hold:0.7'],
['M', 'explain', 'ビルの街は、【ミッドガル】に。爆破は、あの【魔晄炉】の場面に。', B('ctba'), 'nosub:1', 'ev:a@0.1', 'ev:b@2.3', 'se:pico@0.1', 'se:pico@2.3'],
['Z', 'cry', 'ジョーの捜査は、むだじゃなかったのだ…！', B('ctz|cry'), 'nosub:1', 'se:recollect@0', 'hold:0.1'],
['M', 'smile', '来年の4月8日には、^完結編、『リベレーション』も出るわ。', B('ctdate'), 'nosub:1', 'se:kira@0.2'],
['Z', 'hip', 'ジョーも、出るのだ？', B('ctz|hip'), 'nosub:1', 'se:question@0', 'bgm:stop'],
['M', 'jito', '…たぶん、出ないわ。', B('ctm|jito'), 'nosub:1', 'se:stupid@0.2', 'hold:0.1'],
['Z', 'smug', 'この事件、^まだ、終わっていないのだ…。', B('ctend'), 'nosub:1', 'bgm:joe', 'se:own28_joe@0.1', 'hold:1.1'],
]
