# -*- coding: utf-8 -*-
# ショート：「おしまい」と言ったのに、なぜまた『2』？　話は1つだけ → 答え：続きではなく、となりに「もう1つ」
C2 = '『スーパーダンガンロンパ2 さよなら絶望学園』Steamストアページより'
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .2
BGMF = {'mystery': 'bgm/bgm_cyber19.mp3', 'up': 'bgm/bgm_cyber08.mp3', 'dark': 'bgm/bgm_cyber34.mp3'}
from script_22 import READ, KFIX, DICT
V = 'cam:960,470,1350>960,470,1310'; VT = 'cam:960,540,1350>960,540,1330'
im = lambda n, cam: f'bg:img|img/413420/{n}.jpg|{C2}|{cam}'
L = [
['M', 'point', 'この絵の、【みんなの物語】は、もう、《おしまい》のはずだったの。', 'bg:board|beach', V, 'pos:normal', 'bgm:mystery', 'ev:end@2.0', 'se:scene@0', 'se:doon@2.0', 'o:think', 'top:ダンガンロンパ2の^【みんなの物語】は…'],
['Z', 'think', 'えっ？ でも来月、新しいゲームが出るのだ。', 'o:normal'],
['M', 'serious', '作者の小高さんは、10年前に、こう言っていたの。', im('s8', '.55,.45,1.3>.5,.45,1.05'), 'o:normal', 'top:作者が言った^【まさかの言葉】'],
['Q', '', 'あのキャラたちの物語は、あれで、おしまい。', 'bg:board|quote', V, 'o:shock', 'se:recollect@0', 'hold:0.2'],
['Z', 'panic', 'じゃあ、なんで、また『2』を作るのだ！？', im('s1', '.68,.4,1.25>.66,.42,1.05'), 'o:smile', 'z:jump@0', 'top:なのになぜ^また【2】を作る？'],
['M', 'explain', '終わった物語の上に、続きをのせるのは、《「乱暴だ」》と考えたから…', 'bg:board|tw|add', VT, 'ev:add@0.6', 'ev:wob@1.4', 'ev:fall@3.0', 'se:landing@0.9', 'se:falldown@3.0', 'bgm:up', 'o:think', 'top:【続き】を作ると^こわれてしまう'],
['M', 'wow', 'こわさずに、となりに、【もう1つ】作った！', 'bg:board|tw|side', VT, 'ev:side@0.67', 'se:landing@0.97', 'se:jajean@1.0', 'o:shock', 'z:jump@1.1', 'top:だから【となりに】^もう1つ！'],
['M', 'secret', '同じメンバーで、同じ島。でも、被害者も犯人も、《ぜんぶ違う》の。', im('s0', '.35,.55,1.25>.7,.55,1.25'), 'o:shock', 'top:同じメンバーなのに^【犯人がちがう】'],
['Z', 'wow', '推しが、今度は、【生き残る】かもしれないのだ！', 'o:smile', 'z:jump@0', 'se:kira@0.3'],
['M', 'secret', 'しかも、いなかったはずの、《17人目》まで…', 'bg:board|seven', V, 'bgm:dark', 'se:horror@0.7', 'o:shock', 'top:いないはずの^《17人目》'],
['Z', 'scared', 'だれなのだ…！？', 'z:shiver@0', 'o:smile'],
['M', 'point', '今度こそ、【生き残ってほしい推し】は、だれ？', 'bg:board|oshi', V, 'bgm:up', 'o:happy', 'se:pico@0', 'top:生き残ってほしい^【推しはだれ？】'],
['M', 'smile', 'くわしい話は、【長い動画】で待ってるわ。', 'o:happy', 'hold:1.1', 'link:1'],
]
