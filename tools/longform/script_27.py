# -*- coding: utf-8 -*-
# 初代ダンガンロンパ、ツッコミどころ多すぎ裁判（作品全体・ネタ5割／解説5割）。出典は desc_27.txt
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
SMALLCAP = 1; NOPUNC = 1; FLOW = 1; GAP = .34; TAGY = 48; SUB = (1290, 146, 882, 52)
PS = {'normal': dict(Z=(1764, 672, .80, 1), M=(160, 652, .80, 1)), 'monly': dict(Z=(1764, 1120, .8, 0), M=(160, 652, .80, 1)), 'peek': dict(Z=(1764, 760, .72, 1), M=(160, 745, .72, 1)), 'end': dict(Z=(1690, 470, 1.05, 1), M=(236, 440, 1.05, 1))}
BGMF = {'trial': 'bgm/bgm_cyber29.mp3', 'talk': 'bgm/bgm_acoustic15.mp3', 'talk2': 'bgm/bgm_acoustic11.mp3', 'talk3': 'bgm/bgm_acoustic30.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'up': 'bgm/bgm_cyber08.mp3', 'end': 'bgm/bgm_piano31.mp3'}
READ = [('そのころアドベンチャー', 'そのころ、アドベンチャー'), ('あとプロデューサー', 'あと、プロデューサー'), ('ところアドベンチャー', 'ところ、アドベンチャー'), ('占い師葉隠', '占い師、葉隠'), ('ゲーム会社が', 'ゲーム、会社が'), ('学園先生は', '学園、先生は'), ('売れたのは2万本', '売れたのは、2万本'), ('悪ければ1万か2万', '悪ければ、いちまんか、にまん'), ('15人', 'じゅうごにん'), ('1つ', 'ひとつ'), ('2つ', 'ふたつ'), ('その1', 'そのいち'), ('その2', 'そのに'), ('その3', 'そのさん'), ('その4', 'そのよん'), ('その5', 'そのご'), ('5分', 'ごふん'), ('1章', 'いっしょう'), ('『V3』', 'ブイスリー'), ('『2×2』', 'ツーバイツー'), ('2万本', 'にまんぼん'), ('10万本', 'じゅうまんぼん'), ('1,200万本', 'せんにひゃくまんぼん'), ('4万本', 'よんまんぼん'), ('1万本', 'いちまんぼん'), ('1人', 'ひとり'), ('（実は、尼）', 'じつは、アマ'), ('変な所', 'へんなところ'), ('ツッコみ', 'つっこみ')]
KFIX = [("ソレ'/ハズンダネ'", "ソレワ'/ズンダ'ネ"), ("ヨン'/マ'ンボン", "ヨンマ'ンボン"), ("ノワ'、ニ'/マンボンク'ライ", "ノワ'、ニマンボンク'ライ"), ("センニ'/ヒャク'マン/ボ'ン/イ'ジョオ", "セ'ン/ニヒャクマンボ'ン/イ'ジョオ"), ("ノ'/マゼ'/ゴ'ハンヨ", "ノ'/マゼゴ'ハンヨ")]; DICT = [('小高和剛', 'コダカカズタカ', 5), ('小高さん', 'コダカサン', 0), ('小松崎さん', 'コマツザキサン', 0), ('ダンガンロンパ', 'ダンガンロンパ', 5), ('モノクマ', 'モノクマ', 0), ('ツーバイツー', 'ツーバイツー', 4), ('ブイスリー', 'ブイスリー', 4), ('葉隠', 'ハガクレ', 2), ('葉隠康比呂', 'ハガクレヤスヒロ', 6), ('舞園さん', 'マイゾノサン', 0), ('サイコポップ', 'サイコポップ', 4)]
def I(n, cam='.5,.45,1.0>.5,.45,1.08', c='『ダンガンロンパ 希望の学園と絶望の高校生』公式の画像・映像より'): return f'bg:img|img/dr1/{n}.jpg|{c}|{cam}'
B = lambda s: 'bg:board|' + s
def charge(n, ex, a, b, *x): return [['Z', ex, a, B(f'ctc|{n}'), 'pos:hide', 'bgm:trial', 'ev:p@0.95', 'se:shakin@0', 'se:slam@0.97', 'se:slam@1.17', 'nosub:1', *x], ['Z', ex, b]] if b else [['Z', ex, a, B(f'ctc|{n}'), 'pos:hide', 'bgm:trial', 'ev:p@0.95', 'se:shakin@0', 'se:slam@0.97', 'se:slam@1.17', 'nosub:1', *x]]
def verdict(v, s): return ['T', '', '', B(f'ctv|{v}|{s}'), 'pos:hide', 'bgm:stop', 'se:gavel@0.05', 'se:doon@0.27', 'pause:1.75']
L = [
# ===== 0. 開廷 =====
['Z', 'angry', '血がピンク！ 学園長がクマ！', B('ctop'), 'pos:hide', 'bgm:trial', 'nosub:1', 'se:hyun@-0.1@1.0', 'ev:w1@0.12', 'ev:w2@1.1', 'se:shakin@0.12', 'se:shakin@1.1', 'o:normal'],
['Z', 'angry', 'こんなゲーム、変なのだ！', 'nosub:1', 'ev:w3@0.05', 'ev:w4@0.85', 'se:slide@0.05', 'se:doon@0.85', 'hold:0.1'],
['M', 'angry', 'それは違うわ！', 'pre:1.75', 'nosub:1', 'v:iken', 'ev:lock@-1.75', 'ev:fire@-0.62', 'ev:hit@-0.42', 'ev:cut@-0.08', 'se:gunready@-1.5', 'se:shot@-0.62', 'se:tear@-0.42@0.6', 'se:impact@-0.08', 'se:slam@0.42', 'hold:0.45'],
['M', 'point', '初代『ダンガンロンパ』の変な所には、ぜんぶ【わけ】があるの。', B('ctm'), 'ev:a@2.3', 'se:zoom@0@0.6', 'se:correct@2.3', 'o:shock', 'nosub:1', 'hold:0.2'],
['Z', 'angry', 'なら、裁判なのだ！', B('ctz|開廷|なのだ！'), 'nosub:1', 'v:hanron', 'pre:0.1', 'se:shakin@-0.1', 'se:gavel@0.5', 'hold:0.25'],
['T', '', '', B('title'), 'pos:hide', 'bgm:stop', 'se:slam@0.15', 'se:slam@0.5', 'se:jajean@0.95', 'pause:3.0'],
['M', 'explain', 'まず、どんなゲームか。15人の高校生が、学園に【閉じこめられる】。', I('grid', '.5,.5,1.0>.5,.5,1.1'), 'pos:normal', 'bgm:talk2', 'o:normal', 'se:scene@0'],
['M', 'serious', '出る方法は、1つだけ。事件を起こして、裁判で、《バレない》こと。', B('rule'), 'ev:a@0.2', 'ev:b@3.2', 'se:doon@3.2', 'o:shock'],
['Z', 'hip', '退学届じゃ、だめなのだ？', B('taigaku'), 'ev:x@e0.1', 'se:slam@e0.1', 'o:jito', 'hold:0.75'],

# ===== 1. 血がピンク =====
*charge(1, 'angry', '罪状その1！ 血が、ピンクすぎるのだ！', ''),
['Z', 'jito', 'だれかが、いちごミルクを、こぼしただけなのだ。', I('mk2', '.45,.5,1.0>.4,.45,1.15'), 'pos:normal', 'bgm:talk', 'o:jito'],
['M', 'explain', '作者の小高和剛さんは、ふつうの【赤】だと、暗くて、重すぎると思ったの。', B('lab1'), 'ev:r@1.7', 'se:peta@1.7', 'o:think'],
['M', 'explain', '次に、【青】を試したら…ペンキに見えた。', 'ev:b@0.5', 'se:peta@0.5', 'o:normal'],
['Z', 'point', 'なら、緑は！？', 'ev:g@0.3', 'se:peta@0.3', 'o:shock', 'z:jump@0'],
['M', 'jito', 'それは、ずんだね。', 'o:sad', 'se:stupid@0.6'],
['M', 'smile', 'それで、怖いのに明るい、【ピンク】になったの。', 'ev:p@1.35', 'se:correct@1.35', 'o:happy'],
['M', 'point', '合言葉は、《サイコポップ》。怖いと楽しいの、まぜごはんよ。', B('bowl'), 'ev:a@1.7', 'ev:b@2.2', 'se:peta@1.7', 'se:peta@2.2', 'o:shock'],
['Z', 'jito', '急に、まずそうなのだ…。', 'o:smile'],
verdict('無罪', 'わけがある'),

# ===== 2. 学園長がクマ =====
*charge(2, 'point', '罪状その2！ 学園長が、クマなのだ！', ''),
['Z', 'angry', '先生なら、免許を見せるのだ！', B('menkyo'), 'pos:normal', 'bgm:talk3', 'ev:n@e0.05', 'se:slam@e0.05', 'o:jito', 'hold:0.7'],
['M', 'secret', 'モノクマのもとは、理科室の、【人体模型】だったの。', B('model'), 'ev:m@e0.3', 'se:pico@0', 'se:correct@e0.3', 'o:shock', 'hold:1.0'],
['Z', 'scared', '夜に、走るやつなのだ！', 'o:smile', 'z:shiver@0'],
['M', 'point', '小高さんの注文は、「半分は、すごくかわいく。半分は、すごく残酷に」。', B('order'), 'ev:a@1.9', 'ev:b@3.7', 'se:pico@1.9', 'se:doon@3.7', 'o:think'],
['Z', 'jito', 'むちゃぶりなのだ…。', 'o:smile'],
['M', 'wow', 'ところが、絵の小松崎さんは…【5分】で、描いてきた！', B('five'), 'ev:d@2.3', 'se:type@0.3@1.4', 'se:correct@2.3', 'o:shock', 'hold:0.2'],
['Z', 'shock', '5分！？ うどんしか、できないのだ！', 'ev:u@0.5', 'o:smile', 'z:jump@0'],
['M', 'smile', 'しかも、そこから、いっさい直していないんですって。', I('mk3', '.5,.45,1.0>.45,.42,1.2'), 'o:shock'],
['Z', 'smug', 'なら、ボクも、半分だけ、黒くするのだ。', B('halfz'), 'pos:hide', 'ev:k@1.6', 'se:levelup@1.6', 'hold:0.7'],
['M', 'jito', '…日焼けに、失敗した人ね。', 'se:stupid@0.2', 'hold:0.3'],
verdict('無罪', '5分で天才'),

# ===== 3. 肩書き =====
*charge(3, 'angry', '罪状その3！ 肩書きが、おかしいのだ！', ''),
['Z', 'angry', '同人作家！ 暴走族！ ギャンブラー！', B('kata'), 'nosub:1', 'bgm:talk', 'ev:a@0', 'ev:b@1.24', 'ev:c@2.36', 'se:shakin@0', 'se:shakin@1.24', 'se:shakin@2.36', 'hold:0.4'],
['Z', 'jito', 'この学園、先生は、だれも止めないのだ？', I('c07', '.7,.3,1.0>.75,.3,1.2'), 'pos:normal', 'o:smile'],
['M', 'smile', 'でも、《ボツ》になった肩書きは、もっとすごいわよ。', I('cast', '.5,.45,1.0>.5,.42,1.15'), 'o:think'],
['M', 'explain', '超高校級の、ドッグトレーナー。', B('botsu|d'), 'se:pico@0', 'o:normal'],
['Z', 'happy', 'ふつうに、いい子そうなのだ。', 'o:secret'],
['M', 'jito', '【動物が出てこない】から、ボツ。', 'ev:n@e-0.2', 'se:slam@e-0.2', 'o:shock', 'hold:0.2'],
['Z', 'panic', '呼ぶ前に、気づくのだーっ！', 'o:smile', 'z:jump@0'],
['M', 'explain', '次は、超高校級の、【女王】。', B('botsu|q'), 'se:pico@0', 'se:kira@1.6', 'o:happy'],
['Z', 'banzai', 'これは、かっこいいのだ！', 'o:secret'],
['M', 'secret', 'でも、設定のメモに、こう書いてあった。《（実は、尼）》。', 'ev:m@2.8', 'se:doon@2.8', 'o:shock', 'hold:0.5'],
['Z', 'panic', 'どっちなのだーっ！？', 'o:smile', 'z:jump@0'],
['M', 'smile', '小高さん本人も、「意味がわからない」と、笑っていたわ。', 'o:jito', 'ev:n@2.2', 'se:slam@2.2'],
['Z', 'jito', 'これは、有罪でいいのだ。', 'o:jito'],
['M', 'jito', '…弁護、できないわね。'],
verdict('有罪', '弁護人も あきらめた'),

# ===== 4. ジャンル =====
*charge(4, 'jito', '罪状その4！ ジャンルが、意味不明なのだ！', ''),
['Z', 'hip', '『ハイスピード推理アクション』って、なんなのだ？', B('genre'), 'pos:normal', 'bgm:talk2', 'se:slam@0.1', 'se:slam@0.32', 'se:slam@0.54', 'o:secret'],
['M', 'secret', 'じつは、先に【名前】だけ、決めたの。中身は、そのあと。', 'ev:a@0.9', 'ev:b@2.2', 'se:pico@0.9', 'se:pico@2.2', 'o:shock'],
['Z', 'smug', 'ボクも、宿題は、表紙だけ先に作るのだ。', B('note'), 'ev:o@e0.1', 'se:paku@e0.1', 'o:jito', 'hold:0.8'],
['M', 'explain', 'そのころ、アドベンチャーゲームは、売れにくいと言われていた。', B('erase'), 'o:sad'],
['M', 'point', 'だから、企画書から、その言葉を、ぜんぶ【消した】の！', 'ev:e@0.6', 'se:slide@0.75', 'se:slide@1.25', 'se:slide@1.75', 'se:slide@2.25', 'o:shock', 'hold:0.3'],
['Z', 'shock', '証拠を、消しているのだ！', 'o:smile'],
['M', 'smile', 'でも、発売のあと、プロデューサーは、こう話した。', I('tri', '.5,.5,1.0>.5,.5,1.1'), 'o:think'],
['Q', '', '結局のところ、アドベンチャーなんですが。', B('say|s4|結局のところ^【アドベンチャー】なんですが|プロデューサー 寺澤善徳さん（2011年の講演より・要旨）'), 'pos:peek', 'se:recollect@0', 'o:shock', 'hold:0.2'],
['Z', 'panic', '自白したのだーっ！', 'pos:normal', 'o:smile', 'z:jump@0'],
verdict('無罪', '自首したので ゆるす'),

# ===== 5. ヒロイン =====
*charge(5, 'cry', '罪状その5！ これが、いちばん許せないのだ！', '', 'hold:0.2'),
['Z', 'cry', 'ヒロインだと思った舞園さんが…最初に、いなくなったのだ…！', B('maiz'), 'pos:normal', 'bgm:dark', 'o:sad', 'telop:※ここは 1章のネタバレです'],
['M', 'secret', 'それは、びっくりさせるための、《わざと》よ。', 'ev:w@1.9', 'se:doon@1.9', 'o:shock'],
['Z', 'angry', 'オニなのだ！ ボクの涙を、返すのだ！', 'o:smile'],
['M', 'explain', 'だから、発売前の【体験版】では、バレないように、別の人が被害者になった。', B('hag'), 'bgm:talk3', 'o:think'],
['M', 'point', '超高校級の占い師、葉隠康比呂。', 'ev:a@0', 'se:slam@0.35', 'o:shock'],
['M', 'smile', '『V3』の体験版でも、葉隠。『2×2』の試遊版でも、葉隠。', 'ev:b@0', 'ev:c@2.2', 'se:slam@0.35', 'se:slam@2.55', 'o:shock'],
['Z', 'sad', '自分の未来だけは、占えなかったのだ…。', 'o:sad'],
verdict('有罪', '葉隠が かわいそう'),

# ===== 6. 会社 =====
*charge(6, 'point', '最後の罪状！ こんなゲーム、会社が、許すわけないのだ！', '', 'hold:0.2'),
['M', 'serious', 'そのとおり。会社の会議は、本物の【学級裁判】だったの。', I('tri', '.5,.4,1.1>.5,.55,1.0'), 'pos:normal', 'bgm:mystery', 'o:shock'],
['Q', '', 'おもしろそうだけど、ダメだね。', B('ctk|0|おもしろそうだけど|《ダメだね》'), 'pos:hide', 'nosub:1', 'bgm:trial', 'ev:a@0', 'ev:b@1.3', 'se:shakin@0', 'se:doon@1.3', 'hold:0.1'],
['Q', '', '生理的に、受け付けない。', B('ctk|1|生理的に|《受け付けない》'), 'nosub:1', 'ev:a@0', 'ev:b@0.85', 'se:shakin@0', 'se:doon@0.85', 'hold:0.1'],
['Q', '', '売れても4万本。悪ければ、1万か2万。', B('ctk|2|売れても4万本|《悪ければ 1〜2万本》'), 'nosub:1', 'ev:a@0', 'ev:b@1.64', 'se:shakin@0', 'se:doon@1.64', 'hold:0.2'],
['Z', 'scared', '会社のほうが、超高校級の、毒舌なのだ…。', I('s6', '.5,.4,1.3>.5,.35,1.1'), 'pos:normal', 'bgm:dark', 'o:serious'],
['M', 'serious', '小高さんたちに残った弾は、1つだけ…', B('ctl'), 'pos:hide', 'bgm:stop', 'ev:lock@0.9', 'se:gunready@1.2'],
['M', 'angry', '【熱意】よ！', 'nosub:1', 'v:iken', 'ev:fire@0.45', 'ev:hit@0.65', 'ev:ok@1.1', 'se:shot@0.45', 'se:tear@0.65@0.6', 'se:slam@1.1', 'se:fanfare@1.2', 'hold:1.4'],
['Z', 'panic', '会社を、ロンパしたのだーっ！', B('ctz|会社を|ロンパ！'), 'nosub:1', 'bgm:up', 'se:impact@0', 'hold:0.2'],
['M', 'explain', '発売した週に売れたのは、2万本くらい。', B('count'), 'pos:normal', 'ev:a@0.3', 'se:pico@0.3', 'o:normal'],
['Z', 'sad', '会社の人、ほぼ正解なのだ…。', 'o:smile'],
['M', 'wow', 'でも、口コミが、じわじわ広がって…次の年には、もう少しで10万本！', 'ev:b@3.1', 'se:levelup@3.1', 'o:happy'],
['M', 'wow', 'そして今は、シリーズ合計、【1,200万本】以上！', 'ev:c@1.0', 'se:drumroll@1.0@1.5', 'se:fanfare@2.5', 'o:shock', 'hold:0.5'],
['Z', 'banzai', '売れ方まで、ハイスピードなのだーっ！', 'o:smile', 'z:jump@0'],

# ===== 7. 判決 =====
['M', 'point', 'さあ、判決は？', I('mk1', '.5,.45,1.1>.5,.4,1.4'), 'bgm:mystery', 'o:think', 'hold:0.2'],
['Z', 'think', '変な所は、ぜんぶ、本気で作った所だったのだ。だから…', 'o:smile'],
['Z', 'banzai', '無罪なのだーっ！', B('ctz|無罪|なのだ！'), 'pos:hide', 'nosub:1', 'v:hanron', 'bgm:up', 'se:gavel@0.05', 'se:fanfare@0.4', 'hold:0.6'],
['M', 'secret', 'ということは…まちがえて、うったえた人が、いるわね？', I('mk3', '.5,.4,1.0>.42,.4,1.35'), 'pos:normal', 'bgm:stop', 'o:shock'],
['Z', 'scared', 'え？', 'o:scary2', 'z:shiver@0', 'hold:0.3'],
['M', 'angry', 'おしおきの、時間よ！', B('cto'), 'pos:hide', 'nosub:1', 'se:impact@0', 'se:doon@0.6', 'hold:0.5'],
['Z', 'scared', 'いやなのだーっ！', B('osio'), 'bgm:trial', 'nosub:1', 'ev:d@e0.1', 'se:falldown@e-0.3@0.6', 'se:landing@e0.3', 'hold:1.0'],
['Z', 'happy', '…ちょっと、おいしいのだ。', 'ev:f@0', 'bgm:stop', 'se:paku@0', 'hold:0.5'],
['M', 'smile', 'あなたが、いちばん、ツッコみたい所は、どこ？ コメントで、教えてね。', B('ask'), 'pos:normal', 'bgm:end', 'o:happy', 'se:pico@0'],
['T', '', '', B('end'), 'pos:end', 'pause:7.0'],
]
