# -*- coding: utf-8 -*-
# 少し長いショート：『ペルソナ4』ウラ話3選（見やすさ重視）。真犯人の名前は出さない。出典は desc_30_u.txt
COPYR = '©ATLUS ©SEGA'
NOPUNC = 1; FLOW = 1; GAP = .18; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .13; BGV = .13; DUCK = .60; BGVS = {'tv': .125, 'susp': .13, 'end': .125}
BGMF = {'tv': 'bgm/own_tv34.wav', 'susp': 'bgm/own_susp34.wav', 'end': 'bgm/own_sunny32.wav'}
READ = [('黄色', 'きいろ'), ('3選', 'さんせん'), ('1つ目', 'ひとつめ'), ('2つ目', 'ふたつめ'), ('3つ目', 'みっつめ'), ('天城雪子', 'あまぎゆきこ'), ('橋野', 'はしの'), ('『3』', 'スリー')]
KFIX = [("コノ'/コダッタ'", "コノコ'ダッタ"), ("アマギ'/ユ'_キコ", "アマギユ'キコ"), ("フウドコ'オトデ/_キキコミ'", "フウドコ'オトデ/キキコミ'")]
B = lambda s: 'bg:board|' + s
N = "'nosub:1'"
L = [
['Z', 'shock', '『ペルソナ4』の、犯人は…^【この子】だった！？', B('cthook'), 'pos:hide', 'nosub:1', 'bgm:susp', 'top:　', 'se:shock@0.15', 'se:slam@0.45'],
['M', 'smile', '『ペルソナ4』の、^【ウラ話・3選】よ。', B('ctlist'), 'nosub:1', 'bgm:tv', 'se:pico@0.1', 'se:pico@0.32', 'se:pico@0.54', 'hold:0.35'],
['M', 'point', '1つ目。^【フードコート】で、聞き込み。', B('ctnum|1|フードコートで 聞き込み'), 'nosub:1', 'se:slam@0.05'],
['M', 'explain', 'ディレクターの橋野さんは、^作る前、スタッフに、たのんだの。', B('ctimg|1|フードコートで 聞き込み|s2|'), 'nosub:1', 'se:slide@0'],
['M', 'explain', '【田舎のジャスコ】で、^聞いてきて、と。', B('ctfood'), 'nosub:1', 'se:slide@0'],
['M', 'point', '「殺人事件を、解くゲームって、^【どう思う？】」', 'nosub:1', 'ev:a@0', 'se:pico@0'],
['Z', 'panic', 'ごはん中に、^聞く話じゃないのだーっ！', 'nosub:1', 'ev:b@0', 'se:tsukkomi@0', 'hold:0.1'],
['M', 'smile', 'でも、反応は、【よかった】。^それで、いけると思ったそうよ。', B('ctimg|1|フードコートで 聞き込み|s7|反応は よかった'), 'nosub:1', 'ev:a@0.6', 'se:correct@0.6', 'hold:0.1'],
['M', 'point', '2つ目。^【黄色】で、社内が、大もめ。', B('ctnum|2|黄色で 大もめ'), 'nosub:1', 'se:slam@0.05'],
['M', 'explain', '前の『3』は、【寒い色】。', B('ctcolor'), 'nosub:1', 'se:slide@0'],
['M', 'point', 'だから次は、反対の、^【黄色】にしようと、言ったら…', 'nosub:1', 'ev:a@0.9', 'se:pico@0.9'],
['M', 'wow', '会社で、^【大きな議論】に、なったの。', B('ctdebate'), 'nosub:1', 'se:shakin@0', 'se:slam@0.72'],
['M', 'explain', '黄色に決まっても、^なやんだのが、【昔のテレビ】。', B('cttv'), 'nosub:1', 'se:slide@0'],
['M', 'think', 'うすく見えたり、^目が、つかれたり。', 'nosub:1', 'ev:a@0.1', 'ev:b@1.25', 'se:pico@0.1', 'se:pico@1.25', 'hold:0.25'],
['M', 'smile', 'たくさん試して、^【この黄色】に、なったのね。', B('ctimg|2|黄色で 社内が 大もめ|s3|この 黄色！'), 'nosub:1', 'ev:a@1.3', 'se:jajean@1.3', 'hold:0.2'],
['M', 'serious', '3つ目。^最初の、【犯人候補】。', B('ctnum|3|最初の 犯人候補'), 'nosub:1', 'bgm:susp', 'se:slam@0.05'],
['M', 'explain', '犯人は、作る途中で、^【何度か】、変わったの。', B('ctcards'), 'nosub:1', 'ev:a@1.7', 'se:paku@0.1', 'se:paku@0.4', 'se:paku@0.7', 'se:pico@1.7'],
['M', 'secret', '最初に、出た名前は…', B('ctyuki'), 'nosub:1', 'se:drumroll@0.2@.9', 'hold:0.5'],
['M', 'point', '仲間の、^【天城雪子】！', 'nosub:1', 'ev:a@0', 'se:slam@0.05', 'se:shock@0.2', 'hold:0.3'],
['Z', 'panic', 'ヒロインが、^犯人なのだーっ！？', 'nosub:1', 'se:tsukkomi@0'],
['M', 'serious', 'でも、【仲間】を、^犯人には、したくなかったそうよ。', B('ctimg|3|最初の 犯人候補|s8|仲間は 犯人に しない'), 'nosub:1', 'ev:a@1.5', 'se:pico@1.5'],
['Z', 'happy', 'よかったのだ…！', 'nosub:1'],
['M', 'smile', '本当の犯人は、^【遊んで】、たしかめてね。', B('ctimg|3|本当の 犯人は…|s4|遊んで たしかめてね'), 'nosub:1', 'ev:a@0.9', 'se:pico@0.9', 'hold:0.15'],
['M', 'smile', 'どのウラ話が、^一番、びっくりした？', B('ctask34'), 'nosub:1', 'bgm:end', 'se:pico@0.05', 'hold:0.3'],
['Z', 'banzai', 'ボクも、ジャスコで、^聞き込みなのだーっ！', B('ctaeon'), 'nosub:1', 'se:slide@0'],
['M', 'jito', '【もう、イオンよ】。', 'nosub:1', 'ev:a@0', 'se:slam@0.05', 'hold:0.9'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
