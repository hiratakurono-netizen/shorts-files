# -*- coding: utf-8 -*-
# 【高品質版の型】なぜ“処刑”は“おしおき”になったのか（ダンガンロンパ）
# 1行 = [話者, 表情, セリフ, 合図...]   Z=ずんだもん M=めたん A/B=聞きくらべの声 Q=発言の要旨
# 話者の後ろの /xx は声の種類（render側ではなく tts_hq.py の V を参照）
D1, D2, D3 = 'img/413410/', 'img/413420/', 'img/567640/'
C1 = '『ダンガンロンパ 希望の学園と絶望の高校生』Steamストアページより'
C2 = '『スーパーダンガンロンパ2 さよなら絶望学園』Steamストアページより'
C3 = '『ニューダンガンロンパV3 みんなのコロシアイ新学期』Steamストアページより'
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.'
BGMF = {'talk': 'bgm/bgm_acoustic11.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'warm': 'bgm/bgm_piano24.mp3',
        'home': 'bgm/bgm_acoustic30.mp3', 'heavy': 'bgm/own_press_heavy.wav', 'fun': 'bgm/own_press_fun.wav', 'up': 'bgm/bgm_cyber08.mp3', 'end': 'bgm/bgm_piano31.mp3'}
READ = [('1,000万本', '1000万本'), ('2人', 'ふたり'), ('1回目', 'いっかいめ'), ('2番目', 'にばんめ'), ('5年ほど', 'ごねんほど'), ('…', '、'), ('〜', 'ー'), ('わはは', 'あははっ'), ('」「', '、'), ('ダンガンロンパ』発売', 'ダンガンロンパ、発売'), ('1ぴき', 'いっぴき')]
KFIX = [("モノ'/ク'マノ", "モノクマノ'"), ("モノ'/クマ'ヤクノ", "モノクマヤクノ'")]
DICT = [('モノクマの', 'モノクマノ', 0), ('モノクマ役', 'モノクマヤク', 0), ('モノクマ', 'モノクマ', 0), ('小高', 'コダカ', 0), ('和剛', 'カズタカ', 2), ('大山のぶ代', 'オオヤマノブヨ', 5), ('大山さん', 'オオヤマサン', 0), ('小高さん', 'コダカサン', 0), ('寺澤さん', 'テラサワサン', 0), ('石田彰さん', 'イシダアキラサン', 4),
        ('水田わさび', 'ミズタワサビ', 4), ('TARAKO', 'タラコ', 1), ('包み紙', 'ツツミガミ', 3), ('処刑学園', 'ショケイガクエン', 5), ('ダンガンロンパ', 'ダンガンロンパ', 5), ('学級裁判', 'ガッキュウサイバン', 5), ('サイコポップ', 'サイコポップ', 4), ('ずんだもち', 'ズンダモチ', 3), ('ドラえもん', 'ドラエモン', 0), ('枝豆アイス', 'エダマメアイス', 5)]
I = lambda d, n, c, cam='.5,.45,1.0>.5,.45,1.08': f'bg:img|{d}{n}.jpg|{c}|{cam}'
L = [
# ===== 0. 体験でつかむ =====
['A', '', 'これより、処刑を開始する。', 'bg:board|exp_a', 'pos:hide', 'se:doon@-0.05', 'hold:0.35'],
['B', '', 'さあ、おしおきの時間だよ〜！', 'bg:board|exp_b', 'se:pico@0', 'hold:0.45'],
['M', 'secret', '…いま、どっちが怖かった？', 'bg:board|which', 'pos:normal', 'bgm:mystery', 'o:scared'],
['Z', 'scared', '2番目のほうが、なんかイヤなのだ…。', 'z:shiver@0', 'ev:b@0.3'],
['M', 'point', 'でしょう？ 言葉は【やさしく】なったのに、《怖く》なってるの。', 'ev:swap@1.4', 'o:think'],
['M', 'explain', '実はこれ、あるゲームで本当に起きたことなのよ。', I(D1, 's4', C1, '.42,.42,1.25>.46,.42,1.02'), 'o:normal', 'se:scene@0'],
['M', 'normal', '学校に閉じこめられた高校生たちの、命がけの裁判をえがく、『ダンガンロンパ』。', I(D1, 's0', C1, '.5,.5,1.0>.5,.45,1.1'), 'o:normal'],
['M', 'serious', 'このゲーム、作っている途中の題名は…', 'bg:board|kikaku', 'o:think', 'se:drumroll@0.6@1.7', 'bgm:stop'],
['M', 'point', '《『処刑学園と絶望高校生』》。', 'ev:title@0', 'se:doon@0', 'o:shock', 'z:jump@0.4', 'hold:0.3'],
['Z', 'panic', 'そのまんますぎるのだ！', 'z:jump@0', 'o:normal'],
['M', 'explain', 'それが、《「処刑」》から【「おしおき」】に言いかえたら…', 'bg:board|flip', 'ev:flip@1.9', 'bgm:mystery', 'o:normal', 'se:hyun@1.9'],
['M', 'secret', 'なぜか、もっと怖くなった。', 'ev:dark@0', 'o:scared'],
['Z', 'think', 'やさしくしたのに、怖くなる…？ どうしてなのだ？', 'o:normal', 'se:question@1.5'],
['M', 'smile', '今日は、その謎を追いかけるわよ。犯人の名前や、物語のネタバレはないから、安心してね。', I(D2, 's0', C2, '.4,.5,1.12>.6,.48,1.12'), 'o:happy', 'hold:0.1'],
['T', '', '', 'bg:board|title', 'pos:hide', 'se:jajean@0.1', 'pause:2.6', 'bgm:stop'],

# ===== 寸劇の仕込み =====
['M', 'normal', 'ところで、ずんだもん。私のお気に入りのマグカップ、知らない？', 'bg:room|shelf', 'pos:normal', 'bgm:home', 'o:normal', 'se:question@2.6'],
['Z', 'lie', 'し、知らないのだ。ぜんぜん、割れてないのだ。', 'z:shiver@0', 'o:jito', 'ev:shard@2.0', 'se:peta@2.0'],
['M', 'jito', '…割れてるのね。', 'o:shock', 'z:jump@0.2', 'se:stupid@0.7', 'hold:0.35'],

# ===== 1. 怖いまま出して、落ちた =====
['M', 'explain', '話は、2009年。ゲーム会社スパイクの小高和剛さんが、新しいゲームの案を出したの。', 'bg:board|kaigi', 'bgm:talk', 'o:normal', 'se:scene@0'],
['M', 'serious', '高校生たちが、学校に閉じこめられる。出る方法は、ひとつだけ。', I(D1, 's8', C1, '.55,.5,1.05>.42,.5,1.3'), 'o:think'],
['M', 'serious', '《だれかの命をうばって、最後までバレないこと》。', I(D1, 's3', C1, '.7,.45,1.35>.55,.45,1.05'), 'o:shock', 'se:impact@0'],
['Z', 'scared', 'いきなり、重すぎるのだ…。', 'o:normal'],
['M', 'explain', '犯人は、みんなで話し合って当てる。これが、『学級裁判』。', I(D2, 's8', C2, '.4,.42,1.0>.5,.42,1.15'), 'o:normal', 'se:shakin@0.1'],
['M', 'point', '当たれば、犯人だけが罰を受ける。でも、もし、はずしたら…', 'bg:board|rule', 'ev:hit@0.2', 'o:think'],
['M', 'serious', '《犯人以外の、全員》。', 'ev:miss@0', 'se:horror@0', 'o:shock', 'z:jump@0.2'],
['Z', 'panic', '学級会なら、花瓶を割った犯人さがしで済むのだ！', 'o:smile', 'm:nod@1.5'],
['M', 'explain', 'ところが会社の会議では、1回目は不合格。「文章を読むゲームは、4万本までしか売れない」と言われたの。', 'bg:board|graph4', 'ev:bar@2.0', 'ev:line@4.2', 'o:normal', 'se:incorrect@2.3'],
['Z', 'jito', '夢がないのだ…。それで、あきらめたのだ？', 'o:normal'],
['M', 'point', 'いいえ。もっと目立たせることにしたの。それが、さっきの【『処刑学園』】。', 'bg:board|kikaku', 'ev:title@2.9', 'se:dec@2.9', 'o:normal'],
['M', 'explain', 'しかも、犯人が罰を受ける場面を、先に映像で作って見せた。', 'bg:board|screening', 'o:wow'],
['Z', 'banzai', '本気なのだ！ これは、合格まちがいなしなのだ！', 'z:jump@0', 'z:jump@0.5', 'o:trouble', 'ev:clap@0.3'],
['M', 'serious', '返ってきた言葉が、これ。', 'o:normal', 'bgm:stop'],
['Q', '', '生理的に、受けつけない。', 'bg:board|quote|生理的に^受けつけない|2回目の社内会議での声（2011年の開発者講演より・要旨）', 'pos:peek', 'o:shock', 'se:doon@0', 'hold:0.4'],
['Z', 'cry', '全力で、スベったのだー！', 'z:fall@0.2', 'o:trouble', 'se:falldown@0.3'],
['M', 'sad', '「いじめに見える」「グロはいらない」。前の会議より、きびしかったそうよ。', 'pos:normal', 'bg:board|voices', 'bgm:dark', 'o:sad', 'se:drop@0.1', 'se:drop@1.5'],
['M', 'serious', 'それでも2人は、会社の偉い人たちに直接うったえた。《会社をやめる覚悟》でね。', 'bg:board|door', 'o:normal', 'ev:open@3.0'],
['M', 'smile', 'それで、やっと、作っていいことになったの。', 'ev:go@0.9', 'se:correct@1.0', 'o:happy', 'bgm:talk'],
['Z', 'hip', 'あぶなかったのだ…。でも、わかったことがあるのだ。', 'o:normal'],
['Z', 'think', '怖いものを、怖いまま出すと、見てもらえないのだ。', 'bg:board|wrap', 'ev:spike@0.2', 'o:wow'],
['M', 'point', 'その通り。じゃあ、どうすれば見てもらえるのか。このゲームには、もう答えがあったの。', 'o:think', 'ev:q@2.6', 'hold:0.1'],

# ===== 2. 見た目 =====
['M', 'explain', '合言葉は、【『サイコポップ』】。怖いのに、ポップ。', 'bg:board|psycho', 'ev:pop@1.6', 'bgm:up', 'o:normal', 'se:kira@1.6'],
['M', 'smile', 'それを1人で…いえ、1ぴきで表しているのが、この子。モノクマよ。', I(D1, 's6', C1, '.5,.4,1.9>.5,.42,1.1'), 'o:shock', 'se:jajean@2.8'],
['Z', 'hip', '右と左で、ぜんぜんちがうのだ。半分かわいくて、半分こわいのだ！', I(D1, 's6', C1, '.44,.36,1.7>.56,.36,1.7'), 'o:normal'],
['M', 'secret', 'もとになったのは、理科室に立っている、《人体模型》よ。', 'bg:board|jintai', 'ev:show@1.8', 'o:shock', 'se:horror@2.0'],
['Z', 'scared', '半分だけ中身が見えてる、夜に走りそうな、あれなのだ！？', 'z:shiver@0', 'o:normal', 'ev:run@2.5', 'se:hyun@2.7'],
['M', 'explain', '最初の絵は、もっと人体模型に近くて、グロテスクだったそうよ。', 'o:think', 'ev:zoom@0', 'se:zoom@0.1'],
['M', 'point', 'そこから、【右と左でちがう】ところだけを残して、かわいいクマにした。', 'ev:morph@1.6', 'o:wow', 'se:nyu@1.7'],
['Z', 'happy', 'わかったのだ！ 中身は怖いまま、【包み紙】だけかわいくしたのだ！', 'bg:board|wrap', 'ev:wrap@1.7', 'o:wow', 'z:jump@0', 'se:correct@2.0'],
['M', 'smile', 'いい言いかたね。その「包み紙」が、今日のカギよ。', 'ev:key@1.2', 'o:smug', 'hold:0.15'],

# ===== 3. 声と、ひとこと =====
['M', 'normal', '見た目の次は、声。候補に最初にあがったのは、クールな役で人気の、石田彰さんだったの。', 'bg:board|cast', 'ev:first@3.2', 'bgm:talk', 'o:normal', 'se:scene@0'],
['Z', 'happy', 'かっこいい悪役にぴったりなのだ！', 'o:normal'],
['M', 'explain', 'でも、「もっとインパクトがほしい」。そこで、冗談半分に出た名前が…', 'ev:q@2.2', 'o:think', 'se:drumroll@2.6@2.0', 'bgm:stop', 'hold:0.2'],
['M', 'point', '【大山のぶ代さん】。『ドラえもん』の声を、26年つとめた人よ。', 'ev:second@0', 'se:jajean@0', 'o:shock', 'z:jump@1.8', 'bgm:up'],
['Z', 'panic', 'あの声で、《命がけの裁判》をさせるのだ！？', I(D1, 's4', C1, '.42,.42,1.2>.44,.38,1.7'), 'o:smile', 'm:nod@0.8'],
['M', 'normal', 'だれも、引き受けてもらえるとは思ってなかった。ところが、本人が、会社まで来てくれたの。', 'bg:board|visit', 'ev:come@3.6', 'bgm:warm', 'o:wow', 'se:landing@3.9'],
['M', 'explain', '大山さんは、5年ほど声の仕事を休んでいて、ちょうど戻りはじめたころだった。', 'o:normal', 'ev:yasumi@0'],
['M', 'smile', 'そして、その場で、モノクマのセリフを読んでくれたの。', 'ev:read@1.0', 'o:wow'],
['Q', '', 'ドラえもんだ…。', 'bg:board|quote|ドラえもんだ…|目の前で声を聞いた小高和剛さんの感想（2024年のインタビューより・要旨）', 'pos:peek', 'o:happy', 'se:recollect@0', 'hold:0.35'],
['Z', 'happy', '作った本人が、いちばん感動してるのだ！', 'o:smile'],
['M', 'serious', 'でも、台本の中に、大山さんがいやがった言葉があったの。', 'pos:normal', 'bg:board|daihon', 'ev:mark@1.4', 'o:think', 'bgm:stop', 'se:cur@1.5', 'hold:0.2'],
['S', '', '「処刑」という言葉は、いやだわ。', 'bg:board|quote|「処刑」という言葉は^いやだわ|大山のぶ代さんの言葉（小高和剛さんが語った話より・要旨）', 'pos:peek', 'o:sad', 'hold:0.5'],
['Z', 'sad', 'モノクマ役の人が、いちばんやさしかったのだ…。', 'o:smile', 'bgm:warm'],
['M', 'explain', 'まわりからも、「処刑は、そのまますぎる」という声が出ていた。もっと、やわらかい言葉はないか。', 'pos:normal', 'bg:board|words', 'ev:try@3.0', 'o:think'],
['M', 'point', 'そうして選ばれたのが…【「おしおき」】。', 'bg:board|flip', 'ev:flip@2.0', 'se:hyun@1.95', 'se:kira@2.3', 'o:wow', 'hold:0.35'],
['Z', 'hip', '急に、おうちの言葉になったのだ。', 'o:normal'],
['M', 'point', 'そう、そこなのよ！ ずんだもん、「処刑」されたことはある？', 'bg:board|tvhome', 'ev:tv@1.6', 'o:shock', 'bgm:talk'],
['Z', 'panic', 'あるわけないのだ！', 'z:jump@0'],
['M', 'secret', 'じゃあ、「おしおき」は？', 'ev:home@0.4', 'o:think', 'hold:0.5'],
['Z', 'scared', '…あるのだ。', 'z:shiver@0', 'o:smile', 'se:stupid@0.7', 'hold:0.3'],
['M', 'explain', 'だから、想像できてしまう。これは私の考えだけど、【知っている言葉】のほうが、《怖い》のよ。', 'ev:near@2.0', 'o:scared'],
['M', 'normal', 'プロデューサーの寺澤さんも、こう話しているわ。', 'o:normal', 'bgm:stop'],
['Q', '', '少しやわらかくしたほうが、怖くなる。', 'bg:board|quote|少しやわらかく^したほうが^怖くなる|プロデューサー・寺澤善徳さん（2011年のインタビューより・要旨）', 'pos:peek', 'o:shock', 'se:impact@0', 'hold:0.5'],

# ===== 4. 実験：めたんの怒りかた =====
['Z', 'think', 'うーん。でも、言葉ひとつで、本当にそんなに変わるのだ？', 'bg:room|shelf', 'pos:normal', 'bgm:home', 'o:normal'],
['M', 'smile', 'じゃあ、ためしてみましょうか。', 'o:hip', 'm:nod@0.3'],
['M', 'angry', '《ずんだもん！ マグカップを割ったわね！ 処刑よーっ！》', 'pos:mclose', 'fx:rage@0', 'se:bomb@0', 'se:tsukkomi@0.1', 'o:shock', 'm:jump@0', 'hold:0.2', 'bgm:stop', 'v:rage'],
['Z', 'laugh', 'わはは！ マンガみたいなのだ。ぜんぜん怖くないのだ！', 'pos:normal', 'bgm:home', 'z:jump@0', 'o:jito'],
['M', 'scary', '…怒ってないわよ。', 'pos:mstep', 'fx:cold@0', 'bgm:stop', 'o:normal', 'v:quiet', 'pre:0.7', 'hold:0.5'],
['Z', 'shock', '…え？', 'fx:cold@0', 'o:scary', 'hold:0.5'],
['M', 'scary2', '怒ってない。だいじょうぶ。…あとで、ゆっくり、【おしおき】、しましょうね？', 'pos:mclose', 'v:quiet', 'o:scared', 'z:shiver@1.5', 'hold:0.9', 'fx:clock@0'],
['Z', 'cry', 'ご、ごめんなさいなのだー！ ボクが割って、ずんだもちで、くっつけたのだー！', 'pos:normal', 'fx:mug@2.2', 'z:jump@0', 'o:normal', 'se:falldown@0.1', 'se:cutesad@1.4'],
['M', 'smile', 'ほらね。やさしいほうが、怖いでしょう？', 'bgm:home', 'o:cry', 'm:nod@0.4'],
['Z', 'sad', '体で、わかったのだ…。', 'o:smile', 'hold:0.15'],
['Z', 'jito', '先生に言われる、「やる気がないなら、帰っていいよ」と同じなのだ…。', 'o:smile'],
['M', 'explain', 'どなり声は、怖いけど、何をされるか《わかる》でしょう？', 'bg:board|kurabe', 'ev:l@1.2', 'bgm:mystery', 'o:normal', 'se:impact@1.2'],
['M', 'secret', 'でも、やさしい声だと、何をされるか【わからない】。だから、頭の中で、どんどん怖くなるの。', 'ev:r@1.6', 'ev:grow@3.9', 'o:scared', 'se:question@1.7'],
['Z', 'scared', 'たしかに、「おしおき」の中身を、ずーっと考えてたのだ…。', 'z:shiver@0', 'o:smile'],

# ===== 5. 音楽でも =====
['M', 'explain', '実は、音楽でも、同じことが起きていたの。', 'bg:board|music', 'bgm:talk', 'o:normal', 'se:scene@0'],
['M', 'normal', 'おしおきの場面の曲。最初にできたのは、《まじめで重い曲》だった。', 'ev:heavy@2.6', 'o:normal'],
['M', 'point', 'でも小高さんは、「もっと、【ふざけた感じ】にしてほしい」とお願いしたの。', 'ev:fun@2.2', 'o:think', 'se:pico@2.4'],
['Z', 'hip', 'それって、どれくらい変わるのだ？', 'o:smile'],
['M', 'smile', '聞きくらべてみましょう。まったく同じ映像で、曲だけを変えるわね。', 'o:hip', 'm:nod@0.3'],
['Z', 'panic', 'って、なんでボクが、しばられてるのだーっ！？', 'bg:board|press|hold', 'pos:monly', 'bgm:stop', 'ev:talk@0', 'ev:quiet@e', 'se:impact@0', 'o:smile', 'hold:0.15'],
['M', 'scary', 'マグカップの、【おしおき】よ。', 'v:quiet', 'ev:hush@0', 'hold:0.35'],
['M', 'point', 'まずは、《重い曲》から。', 'hold:0.2'],
['T', '', '', 'bg:board|press|run|heavy', 'pos:hide', 'bgm:heavy', 'pause:9.4', 'se:motor@0.4', 'se:press@2', 'se:motor@2.4', 'se:press@4', 'se:motor@4.4', 'se:press@6', 'se:motor@6.4', 'se:press@8'],
['Z', 'panic', 'も、もう終わりなのだ！？', 'bg:board|press|hold', 'pos:monly', 'bgm:stop', 'ev:talk@0', 'ev:quiet@e', 'o:smile'],
['M', 'smile', 'いいえ。次は、まったく同じ映像で、【楽しい曲】。', 'm:nod@0.2', 'hold:0.2'],
['T', '', '', 'bg:board|press|run|fun', 'pos:hide', 'bgm:fun', 'pause:9.4', 'se:motor@0.4', 'se:press@2', 'se:motor@2.4', 'se:press@4', 'se:motor@4.4', 'se:press@6', 'se:motor@6.4', 'se:press@8'],
['Z', 'scared', '同じ映像なのに…楽しい曲のほうが、逃げられない感じがするのだ…！', 'bg:board|music', 'pos:normal', 'bgm:stop', 'z:shiver@0', 'o:smile', 'ev:fun@0'],
['M', 'serious', '重い曲は、「ここは怖い場面ですよ」と教えてくれる。でも、楽しい曲だと…', I(D2, 's2', C2, '.5,.5,1.0>.5,.38,1.45'), 'o:think', 'hold:0.2'],
['M', 'secret', '楽しんでいるのは、《相手だけ》。', 'bg:board|aite', 'o:shock', 'z:jump@0.5', 'se:horror@0.6', 'hold:0.5'],
['M', 'smile', 'ちなみに、最初の重い曲も捨てずに、裁判の前の場面で使っているそうよ。', 'bg:board|music', 'ev:heavy@0.6', 'bgm:talk', 'o:hip'],
['M', 'point', 'これも、包み紙ね。見た目も、声も、言葉も、音楽も、ぜんぶ【やさしく包んで】いたの。', 'bg:board|four', 'ev:1@1.3', 'ev:2@1.9', 'ev:3@2.4', 'ev:4@2.9', 'ev:wrap@4.0', 'bgm:up', 'o:wow', 'se:pico@1.3', 'se:pico@1.9', 'se:pico@2.4', 'se:pico@2.9', 'se:kira@4.1'],

# ===== 6. その後 =====
['M', 'explain', '2010年11月25日、『ダンガンロンパ』発売。でも、最初の売れ行きは、いまひとつ。', I(D1, 's0', C1, '.5,.42,1.15>.5,.5,1.0'), 'o:sad', 'telop:2010.11.25 発売'],
['M', 'smile', 'それでも、遊んだ人たちが「すごい」と広めて、じわじわ売れ続けた。', I(D2, 's1', C2, '.6,.45,1.25>.45,.45,1.05'), 'o:hip'],
['M', 'point', '「4万本まで」と言われたゲームは、シリーズ全体で…', 'bg:board|count', 'o:think', 'se:drumroll@1.8@2.2', 'hold:0.6', 'bgm:stop'],
['M', 'wow', '【1,000万本】を、こえたの。', 'ev:go@0', 'se:fanfare@0.1', 'o:banzai', 'z:jump@0.2', 'z:jump@0.7', 'bgm:up', 'hold:0.3'],
['Z', 'smug', 'あの会議の人に、見せてあげたいのだ！', 'o:smile'],
['M', 'normal', 'モノクマの声は、大山さんから、TARAKOさんへ。そして、2027年1月14日に出る新作では…', 'bg:board|relay', 'ev:1@1.2', 'ev:2@2.6', 'bgm:warm', 'o:think'],
['M', 'smile', '【水田わさびさん】が、受けつぐのよ。', 'ev:3@0', 'se:kira@0.1', 'o:shock'],
['Z', 'banzai', '今の、『ドラえもん』の声の人なのだ！', 'z:jump@0', 'o:smile'],

# ===== 7. まとめ =====
['Z', 'think', 'つまり、怖いものは、【やさしく包む】と、《もっと怖くなる》のだ。', 'bg:board|wrap', 'ev:wrap@1.6', 'ev:dark@3.2', 'bgm:end', 'o:smile'],
['M', 'smile', 'ええ。だから『処刑学園』は、【「おしおき」のゲーム】になったのよ。', I(D3, 's2', C3, '.52,.42,1.55>.52,.45,1.05'), 'o:happy'],
['M', 'secret', 'ねえ、みんなが言われて、いちばん怖かった「やさしい言葉」は、なに？ コメントで教えてね。', 'bg:board|comment', 'o:normal', 'se:pico@4.6'],
['Z', 'hip', 'ボクは、「怒らないから、言ってごらん」なのだ！', 'ev:ex@0.6', 'o:smile'],
['M', 'scary2', '…怒らないから、言ってごらん？ 私の、枝豆アイス。', 'bg:room|night', 'pos:mstep', 'fx:cold@0', 'bgm:stop', 'v:quiet', 'o:shock', 'z:shiver@1.2', 'pre:0.5', 'hold:0.6'],
['Z', 'panic', 'ご視聴、ありがとうございましたなのだーっ！', 'pos:zrun', 'z:jump@0', 'o:scary2', 'se:hyun@1.3', 'bgm:end', 'hold:0.2'],
['T', '', '', 'bg:board|end', 'pos:end', 'zx:banzai', 'mx:smile', 'pause:7.0'],
]
