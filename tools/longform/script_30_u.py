# -*- coding: utf-8 -*-
# 少し長いショート：『ペルソナ4』ウラ話3選（見やすさ重視）。真犯人の名前は出さない。出典は desc_30_u.txt
COPYR = '©ATLUS ©SEGA'
NOPUNC = 1; FLOW = 1; GAP = .36; SPD = .86; PZ = 1.35; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .13; BGV = .13; DUCK = .60; BGVS = {'tv': .125, 'susp': .13, 'end': .125}
BGMF = {'tv': 'bgm/own_tv34s.wav', 'susp': 'bgm/own_susp34s.wav', 'end': 'bgm/own_sunny32.wav'}
READ = [('黄色', 'きいろ'), ('3選', 'さんせん'), ('1つ目', 'ひとつめ'), ('2つ目', 'ふたつめ'), ('3つ目', 'みっつめ'), ('天城雪子', 'あまぎゆきこ'), ('橋野', 'はしの'), ('『3』', 'スリー')]
KFIX = [("コノ'/コダッタ'", "コノコ'ダッタ"), ("アマギ'/ユ'_キコ", "アマギユ'キコ"), ("フウドコ'オトデ/_キキコミ'", "フウドコ'オトデ/キキコミ'")]
B = lambda s: 'bg:board|' + s
N = "'nosub:1'"
L = [
['Z', 'shock', '『ペルソナ4』の、犯人は…^【この子】だった！？', B('cthook'), 'pos:hide', 'nosub:1', 'bgm:susp', 'top:　', 'se:shock@0.15', 'hold:0.5'],
['M', 'smile', '『ペルソナ4』の、^【ウラ話】を、3つ、紹介するわね。', B('ctlist'), 'nosub:1', 'bgm:tv', 'se:pico@0.1', 'hold:0.8'],
['M', 'explain', '1つ目。ディレクターの橋野さんは、^スタッフに、【聞き込み】を、たのんだの。', B('ctimg|1|フードコートで 聞き込み|s2|'), 'nosub:1', 'se:slide@0', 'hold:0.35'],
['M', 'explain', '場所は、【田舎のジャスコ】の、^フードコート。', B('ctfood'), 'nosub:1', 'se:slide@0', 'hold:0.35'],
['M', 'point', '「殺人事件を、解くゲームって、^【どう思う？】」', 'nosub:1', 'ev:a@0', 'se:pico@0', 'hold:0.4'],
['Z', 'panic', 'ごはん中に、^聞く話じゃないのだーっ！', 'nosub:1', 'ev:b@0', 'hold:0.4'],
['M', 'smile', 'でも、反応は、【よかった】。^それで、いけると思ったそうよ。', B('ctimg|1|フードコートで 聞き込み|s7|反応は よかった'), 'nosub:1', 'ev:a@0.7', 'se:correct@0.7', 'hold:0.7'],
['M', 'explain', '2つ目。^前の『3』は、【寒い色】だったの。', B('ctcolor'), 'nosub:1', 'se:slide@0', 'hold:0.3'],
['M', 'point', 'だから次は、反対の、^【黄色】にしようと、したら…', 'nosub:1', 'ev:a@1.1', 'se:pico@1.1', 'hold:0.3'],
['M', 'wow', '会社で、^【大きな議論】に、なったの。', B('ctdebate'), 'nosub:1', 'se:slide@0', 'hold:0.5'],
['M', 'explain', 'なやんだのが、【昔のテレビ】。^うすく見えたり、目が、つかれたり。', B('cttv'), 'nosub:1', 'se:slide@0', 'ev:a@2.2', 'ev:b@3.4', 'hold:0.7'],
['M', 'smile', 'たくさん試して、^【この黄色】に、なったのね。', B('ctimg|2|黄色で 社内が 大もめ|s3|この 黄色！'), 'nosub:1', 'ev:a@1.5', 'se:pico@1.5', 'hold:0.8'],
['M', 'serious', '3つ目。犯人は、作る途中で、^【何度か】、変わったの。', B('ctcards'), 'nosub:1', 'bgm:susp', 'ev:a@2.4', 'se:slide@0', 'hold:0.5'],
['M', 'secret', '最初に、出た名前は…', B('ctyuki'), 'nosub:1', 'hold:1.0'],
['M', 'point', '仲間の、^【天城雪子】！', 'nosub:1', 'ev:a@0', 'se:slam@0.05', 'hold:0.9'],
['Z', 'panic', 'ヒロインが、^犯人なのだーっ！？', 'nosub:1', 'hold:0.4'],
['M', 'serious', 'でも、【仲間】を、^犯人には、したくなかったそうよ。', B('ctimg|3|最初の 犯人候補|s8|仲間は 犯人に しない'), 'nosub:1', 'ev:a@1.7', 'se:pico@1.7', 'hold:0.9'],
['M', 'smile', 'どのウラ話が、^一番、びっくりした？', B('ctask34'), 'nosub:1', 'bgm:end', 'se:pico@0.05', 'hold:1.1'],
['Z', 'banzai', 'ボクも、ジャスコで、^聞き込みなのだーっ！', B('ctaeon'), 'nosub:1', 'se:slide@0', 'hold:0.35'],
['M', 'jito', '【もう、イオンよ】。', 'nosub:1', 'ev:a@0', 'se:slam@0.05', 'hold:1.5'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
