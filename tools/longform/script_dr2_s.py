# -*- coding: utf-8 -*-
# ダンガンロンパのショート2：伸びた「曲だけ変えると、どっちが怖い？」と同じ、見る人がその場で比べる型。今度は「言いかた」だけ変える
D1 = 'img/413410/'
C1 = '『ダンガンロンパ 希望の学園と絶望の高校生』Steamストアページより'
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
NOPUNC = 1; FLOW = 1; GAP = .22
BGMF = {'mystery': 'bgm/bgm_cyber19.mp3', 'up': 'bgm/bgm_cyber08.mp3', 'talk': 'bgm/bgm_acoustic11.mp3'}
READ = [('…', '、'), ('〜', 'ー'), ('①', 'いち'), ('3番', 'さんばん')]
KFIX = [("サ'ンバン/ノメ'タ/ン'ガ", "サ'ンバンノ/メ'タンガ")]
DICT = [('モノクマ役', 'モノクマヤク', 0), ('大山のぶ代', 'オオヤマノブヨ', 5), ('ダンガンロンパ', 'ダンガンロンパ', 5)]
I = lambda n, cam: f'bg:img|{D1}{n}.jpg|{C1}|{cam}'
SEQ = ['se:bonk@0.62', 'se:bonk@1.5', 'se:motor@2.3@1.3']
WIDE = 'cam:960,560,1330>960,560,1330'
L = [
['Z', 'panic', 'ハンマーが、ボクを見てるのだーっ！？', 'bg:board|mogura|hold', 'cam:960,560,800>960,560,1000', 'pos:monly', 'ev:talk@0', 'ev:quiet@e', 'se:impact@0', 'o:smile', 'top:【言いかた】だけ変えると^どれが怖い？'],
['M', 'secret', '言いかただけ変えるわね。【どれがいちばん怖い？】', WIDE, 'hold:0.05'],
['A', '', 'これより、処刑を開始する。', 'bg:board|mogura|run', WIDE, 'pos:hide', 'num:1|かたい声|mincho|r', 'hold:1.98', *SEQ],
['B', '', 'さあ、おしおきの時間だよ〜！', 'bg:board|mogura|run', WIDE, 'num:2|かわいい声|pop|y', 'hold:2.00', *SEQ],
['M', 'scary', '怒ってないよ。…あとで、おしおき、しようね？', 'bg:board|mogura|run', WIDE, 'v:quiet', 'num:3|やさしい声|maru|b', 'hold:0.41', *SEQ],
['Z', 'scared', '3番の、めたんが、いちばん怖いのだ…！', 'bg:board|vote', WIDE, 'ev:hot@0.2', 'pos:normal', 'bgm:mystery', 'z:shiver@0', 'o:smile', 'top:何番が怖かった？^【コメント】で教えて！', 'hold:0.5'],
['M', 'point', '実は、『ダンガンロンパ』も、作っている途中は「処刑」だったの。', I('s4', '.42,.42,1.1>.42,.4,1.4'), 'o:shock', 'se:scene@0', 'top:『ダンガンロンパ』^【おしおき】のひみつ'],
['M', 'serious', 'でも、モノクマ役の大山のぶ代さんが…', I('s6', '.5,.4,1.05>.52,.34,1.3'), 'o:think', 'bgm:stop'],
['S', '', '「処刑」という言葉は、いやだわ。', 'bg:board|sayd|s4|「処刑」という^言葉はいやだわ|大山のぶ代さん（小高和剛さんの話より・要旨）', 'cam:960,540,1350>960,540,1300', 'o:sad', 'se:recollect@0', 'hold:0.25', 'top:モノクマの声の人が^【ひとこと】'],
['M', 'wow', 'まわりの声もあって、【「おしおき」】に変わったのよ。', 'bg:board|kaeta', 'cam:960,480,1350>960,480,1280', 'ev:f@1.2', 'se:hyun@1.15', 'se:kira@1.4', 'o:wow', 'bgm:up', 'top:「処刑」から^【「おしおき」】へ'],
['Z', 'panic', 'やさしくしたのに、もっと怖くなってるのだ！', 'z:jump@0', 'o:secret'],
['M', 'smile', 'なぜ怖くなるのか、^答えは【長い動画】で！', I('s6', '.5,.36,1.2>.5,.4,1.0'), 'o:banzai', 'z:jump@0.6', 'hold:0.9', 'top:続きは^【長い動画】で！', 'link:1'],
]
