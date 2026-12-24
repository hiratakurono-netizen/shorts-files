# -*- coding: utf-8 -*-
# 【高品質版の型】ジバニャンの左耳は、なぜ欠けているのか（妖怪ウォッチ）
# 答え（1文）：きれいなだけだと忘れられる。欠けた所があるから、忘れられない。
Y = 'yw/img/'
C1 = '『妖怪ウォッチ1 for Nintendo Switch』公式サイトより'
CS = '『妖怪ウォッチ1 スマホ』公式素材'
C4 = '『妖怪ウォッチ4 ぼくらは同じ空を見上げている』公式素材'
COPYR = '©2019 LEVEL-5 Inc.　※当チャンネルは個人の非公式チャンネルです'
BGMF = {'talk': 'bgm/bgm_acoustic11.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'warm': 'bgm/bgm_piano24.mp3',
        'home': 'bgm/bgm_acoustic30.mp3', 'up': 'bgm/bgm_cyber08.mp3', 'end': 'bgm/bgm_piano31.mp3', 'cute': 'bgm/bgm_acoustic15.mp3'}
READ = [('「あれ？」と', 'あれっ、と'), ('ゲーム『妖怪ウォッチ』の人気者', 'ゲーム、妖怪ウォッチの、人気者'), ('『妖怪ウォッチ』発売', '妖怪ウォッチ、発売'), ('新作『妖怪ウォッチ2 覇道』', '新作、妖怪ウォッチ、ツー、覇道'), ('5万4,000本', '5万4000本'), ('…', '、'), ('〜', 'ー'), ('お札', 'おふだ'), ('2本', 'にほん'), ('3つも', 'みっつも'), ('4つ', 'よっつ'), ('3つ', 'みっつ'), ('1つ', 'ひとつ'), ('怖い', 'こわい'), ('30年後', '30ねんご'), ('」「', '、')]
KFIX = []
DICT = [('ジバニャン', 'ジバニャン', 2), ('長野拓造', 'ナガノタクゾウ', 5), ('長野さん', 'ナガノサン', 1), ('日野晃博', 'ヒノアキヒロ', 4), ('日野さん', 'ヒノサン', 1), ('アカマル', 'アカマル', 0), ('エミちゃん', 'エミチャン', 1), ('地縛霊', 'ジバクレイ', 3),
        ('猫又', 'ネコマタ', 0), ('妖怪ウォッチ', 'ヨウカイウォッチ', 5), ('シャドウサイド', 'シャドウサイド', 5), ('腹巻き', 'ハラマキ', 2), ('執念深さ', 'シュウネンブカサ', 6), ('覇道', 'ハドウ', 1), ('寅さん', 'トラサン', 1), ('ダサっ', 'ダサッ', 2), ('ずんだもん', 'ズンダモン', 1)]
I = lambda n, c=C1, cam='.5,.45,1.0>.5,.45,1.08': f'bg:img|{Y}{n}.jpg|{c}|{cam}'
L = [
# ===== 0. 体験でつかむ =====
['M', 'point', 'この子の絵を、【3秒だけ】見てね。', 'bg:board|jiba|look', 'pos:hide', 'se:scene@0', 'bgm:cute'],
['T', '', '', 'pause:3.1', 'ev:count@0', 'se:pico@0', 'se:pico@1', 'se:pico@2'],
['M', 'secret', '…いま、《おかしな所》が、4つあったの。気づいた？', 'pos:normal', 'ev:q@0.4', 'bgm:mystery', 'o:hip'],
['Z', 'think', 'えっ…？ ただの、かわいいネコだったのだ。', 'o:smug'],
['M', 'point', '片方の耳、2本のしっぽ、顔の白いもよう、そして、腹巻き。', 'bg:board|jiba|mark', 'ev:1@0.3', 'ev:2@1.3', 'ev:3@2.4', 'ev:4@4.2', 'se:shakin@0.3', 'se:shakin@1.3', 'se:shakin@2.4', 'se:shakin@4.2', 'o:shock'],
['Z', 'panic', '耳が…《欠けてる》のだ！？', 'bg:board|jiba|ear', 'z:jump@0', 'se:shock@0.2', 'o:normal'],
['M', 'serious', '描きまちがいじゃないわ。4つとも、【意味があって】ついている印なの。', 'o:shock'],
['M', 'normal', 'ゲーム『妖怪ウォッチ』の人気者、ジバニャン。', I('s1-05', cam='.72,.62,1.5>.6,.55,1.05'), 'pos:monly', 'se:scene@0'],
['M', 'serious', 'でも、いちばん最初の絵は、こんなにかわいくなかった。', 'bg:board|proto', 'pos:normal', 'o:think', 'bgm:stop', 'se:drumroll@0.9@1.8'],
['M', 'secret', '体が大きくて、《黒い雰囲気の、不気味なネコ》だったの。', 'ev:show@0.1', 'se:horror@0.1', 'o:scared', 'z:shiver@0.6', 'hold:0.2'],
['M', 'explain', 'そこから、丸くてかわいい姿に変わった。それなのに、【4つの印】は残っている。', 'ev:cute@1.0', 'ev:marks@4.2', 'se:nyu@1.1', 'bgm:mystery', 'o:wow'],
['Z', 'think', 'かわいくしたいなら、傷なんて、消せばいいのだ。…なんで残したのだ？', 'o:smug', 'se:question@2.8'],
['M', 'smile', '今日は、その謎を追いかけるわよ。物語の《ネタバレ》が少しあるから、気をつけてね。', I('p_01', CS, '.35,.5,1.25>.6,.5,1.05'), 'o:happy', 'telop:※ネタバレあり', 'hold:0.1'],
['T', '', '', 'bg:board|title', 'pos:hide', 'se:jajean@0.1', 'pause:2.9', 'bgm:stop'],

# ===== 寸劇の仕込み =====
['M', 'normal', 'ところで、ずんだもん。その箱、なあに？', 'bg:board|xmas|box', 'pos:normal', 'bgm:home', 'o:lie', 'se:question@1.8'],
['Z', 'lie', 'ク、クリスマスのケーキなのだ。まだ、開けなくていいのだ。', 'z:shiver@0', 'o:jito'],
['M', 'jito', '…はしっこが、《欠けてる》わね。', 'ev:open@0', 'se:pico@0', 'o:shock', 'z:jump@0.3'],
['Z', 'panic', 'よ、【妖怪のせい】なのだーっ！', 'o:jito', 'se:stupid@1.5', 'hold:0.35'],

# ===== 1. 耳 =====
['M', 'explain', 'まずは、耳の謎。ジバニャンは、ネコの《地縛霊》なの。その場所から、はなれられない幽霊ね。', I('s1-03', cam='.7,.45,1.5>.62,.5,1.1'), 'bgm:talk', 'o:normal', 'se:scene@0'],
['Z', 'hip', '幽霊なのに、腹巻きしてるのだ？', 'o:smile'],
['M', 'normal', 'ゲームでは、交差点に立って、走ってくる車に、必殺技でいどんでいるの。', I('s1-03', cam='.45,.5,1.05>.3,.6,1.6'), 'o:normal'],
['M', 'explain', 'でも、毎回…こうなる。', I('s1-04', cam='.6,.4,1.0>.68,.42,1.5'), 'o:shock', 'se:blow@1.2', 'z:jump@1.3', 'hold:0.3'],
['Z', 'laugh', 'わははっ、勝てるわけないのだ！', 'o:sad'],
['M', 'serious', '…ジバニャンはね。車の事故で、命を落としたネコなのよ。', 'bg:board|jiba|ear2', 'bgm:stop', 'o:shock', 'hold:0.3'],
['Z', 'sad', '…笑って、ごめんなのだ。', 'o:smile', 'bgm:warm'],
['M', 'normal', 'デザインしたのは、レベルファイブの長野拓造さん。欠けた耳のことを、こう話しているわ。', 'bg:board|designer', 'o:normal'],
['Q', '', '事故にあったことを表すために、耳を欠けさせた。', 'bg:board|say|事故にあったことを^表すために^【耳を欠けさせた】|長野拓造さん（2014年のインタビューより・要旨）', 'pos:peek', 'o:sad', 'se:recollect@0', 'hold:0.35'],
['Z', 'sad', 'かわいい顔に、《事故のあと》が残ってたのだ…。', 'pos:normal', 'bg:board|jiba|ear', 'o:normal'],

# ===== 2. しっぽと顔 =====
['M', 'point', 'じゃあ、次。しっぽが2本なのは、どうしてだと思う？', 'bg:board|jiba|tail', 'bgm:talk', 'o:think', 'se:scene@0'],
['Z', 'happy', '2倍、かわいいからなのだ！', 'z:jump@0', 'o:jito', 'se:incorrect@1.3'],
['M', 'explain', 'これは、《ネコの執念深さ》。昔話の化けネコ、猫又も、しっぽが2本なのよ。', 'bg:board|mata', 'o:wow', 'ev:hi@2.4'],
['Z', 'jito', '根に持つタイプなのだ…。', 'o:smile'],
['M', 'secret', '顔の白いもようは、もっとすごいの。よーく見て。これ、何かの形に見えない？', 'bg:board|jiba|face', 'o:think', 'hold:0.5'],
['Z', 'think', 'うーん…。寝ぐせ？', 'o:jito', 'se:stupid@1.2'],
['M', 'point', '【火の玉】よ。この世に残していった、《うらみ》のしるし。', 'ev:fire@0', 'se:fire@0', 'o:shock', 'z:jump@0.3'],
['M', 'serious', '事故のあと。執念。うらみ。…このかわいい見た目に、怖い話が、3つも描いてあるの。', 'bg:board|jiba|three', 'ev:1@0.2', 'ev:2@1.1', 'ev:3@1.9', 'o:scared', 'se:drop@0.2', 'se:drop@1.1', 'se:drop@1.9'],
['Z', 'scared', 'お母さんの「怒ってないよ」くらい、見ぬけなかったのだ…。', 'z:shiver@0', 'o:smile'],

# ===== 3. 腹巻きクイズ =====
['M', 'point', 'そして、最後の謎が、腹巻き。ここで問題！ この腹巻きの正体は、どれ？', 'bg:board|quiz', 'bgm:up', 'o:hip', 'se:question@4.2'],
['M', 'explain', 'A、車の《タイヤのあと》。B、のろいの《お札》。C、ただの【腹巻き】。', 'ev:a@0', 'ev:b@1.9', 'ev:c@3.6', 'o:think', 'se:pico@0', 'se:pico@1.9', 'se:pico@3.6'],
['T', '', '', 'pause:3.1', 'ev:count@0', 'se:pico@0', 'se:pico@1', 'se:pico@2'],
['Z', 'smug', 'これまでの流れなら、ぜったい、Aのタイヤのあとなのだ！', 'o:hip', 'ev:pa@0.8'],
['M', 'normal', 'ネットでも、よく見かけるうわさね。…でも、《はずれ》。', 'ev:xa@2.6', 'se:incorrect@2.6', 'o:shock'],
['Z', 'think', 'じゃあ、怖いから、Bのお札なのだ！', 'ev:pb@0.8', 'o:smug'],
['M', 'secret', 'おしい！ 実は、社長の日野晃博さんが、こう提案したの。', 'bg:board|ofuda', 'o:hip'],
['Q', '', '腹巻きに見せかけて、実はお札だった！ というのは、どう？', 'ev:idea@0', 'pos:peek', 'o:happy', 'se:kira@0.2'],
['Z', 'banzai', 'ほら！ やっぱり、お札なのだ！', 'pos:normal', 'z:jump@0', 'o:trouble'],
['M', 'point', 'でも、その案は、《使われなかった》。', 'ev:ng@1.3', 'se:doon@1.3', 'o:shock', 'z:jump@1.4', 'hold:0.2'],
['M', 'wow', 'だから、正解はC！ 【ただの、腹巻き】！', 'bg:board|quiz', 'ev:a@-9', 'ev:b@-9', 'ev:c@-9', 'ev:xa@-9', 'ev:xb@0', 'ev:ok@1.1', 'se:correct@1.1', 'o:shock'],
['Z', 'panic', 'いちばん、ふつうなのが、正解なのだ！？', 'z:jump@0', 'o:smile'],
['M', 'explain', '長野さんは、映画『男はつらいよ』の、寅さんが好きでね。昭和の感じを出したかったの。', 'bg:board|showa', 'bgm:talk', 'o:wow', 'ev:tv@1.0'],
['Q', '', '腹巻きに手をつっこむ、おじさんを想像していた。', 'bg:board|say|腹巻きに手をつっこむ^【おじさん】を^想像していた|長野拓造さん（2014年のインタビューより・要旨）', 'pos:peek', 'o:shock', 'se:stupid@1.2', 'hold:0.3'],
['Z', 'laugh', 'あははっ！ かわいいネコの中身が、【おじさん】だったのだ！', 'pos:normal', 'bg:board|jiba|hara', 'z:jump@0', 'o:smile'],
['M', 'smile', '怖い印が、3つ。おかしな印が、1つ。これで、4つそろったわね。', 'bg:board|jiba|four', 'ev:1@0.2', 'ev:2@0.5', 'ev:3@0.8', 'ev:4@2.4', 'o:happy', 'se:pico@0.2', 'se:pico@0.5', 'se:pico@0.8', 'se:kira@2.4', 'hold:0.1'],

# ===== 4. エミちゃん（山場） =====
['M', 'serious', 'でもね。欠けた耳には、もうひとつ、大事な話があるの。ここから、《ネタバレ》よ。', 'bg:board|aka|sun', 'bgm:stop', 'o:normal', 'se:scene@0', 'telop:※ここから物語のネタバレ', 'hold:0.2'],
['M', 'normal', '生きていたころの名前は、アカマル。エミちゃんという女の子に、かわいがられていた。', 'bgm:warm', 'o:happy', 'ev:name@1.4'],
['M', 'serious', 'ある日、エミちゃんに向かって、車がつっこんできた。', 'ev:car@1.6', 'o:shock', 'se:hyun@2.2'],
['M', 'sad', 'アカマルは、飛び出して、【エミちゃんを助けた】の。', 'ev:jump@0.6', 'o:sad', 'bgm:stop', 'hold:0.4'],
['Z', 'sad', '…それで、耳が、欠けたのだ…。', 'bg:board|jiba|ear2', 'o:normal'],
['M', 'serious', 'そのとき、最後に聞こえた、エミちゃんの言葉が、これ。', 'o:think', 'hold:0.2'],
['E', '', '車にひかれたくらいで、死んじゃうなんて…。ダサっ。', 'bg:board|say|車にひかれたくらいで^死んじゃうなんて…^《ダサっ》|作中のエミちゃんの言葉（要旨）', 'pos:peek', 'o:shock', 'hold:0.6'],
['Z', 'cry', 'ひどいのだ！ 助けてもらったのに、ひどすぎるのだーっ！', 'pos:normal', 'z:jump@0', 'o:sad'],
['M', 'normal', 'だからジバニャンは、車に勝とうとしていたの。「ダサくない」って、見せたくて。', I('s1-03', cam='.55,.5,1.1>.72,.42,1.6'), 'bgm:warm', 'o:sad'],
['M', 'secret', 'でも、アニメの第25話で、《つづき》がえがかれた。', 'bg:board|aka|cry', 'o:normal', 'telop:第25話「ジバニャンの秘密」'],
['M', 'sad', 'エミちゃんは、【泣いていた】の。', 'ev:tear@0.4', 'o:shock', 'hold:0.2'],
['M', 'sad', '大切な友だちを、失ってしまった、くやしさ。それが、あの「ダサっ」だったのよ。', 'hold:0.4'],
['Z', 'cry', '…そんなの、先に言ってほしかったのだぁ…！', 'o:smile', 'z:shiver@0', 'se:cutesad@1.0'],
['M', 'smile', 'そう思うと、この耳も、ちがって見えるでしょう？', 'bg:board|jiba|ear', 'o:cry', 'ev:heart@1.2'],
['Z', 'sad', '傷じゃなくて…【エミちゃんを守ったしるし】、なのだ。', 'o:smile', 'hold:0.35', 'se:kira@1.6'],

# ===== 5. 実験：去年のケーキ =====
['Z', 'think', 'でも、子どものゲームなら、やっぱり、きれいなネコのほうが、よくないのだ？', 'bg:board|xmas|open', 'bgm:home', 'o:normal'],
['M', 'smile', 'じゃあ、ためしてみましょう。去年のクリスマスケーキ、どんなのだった？', 'o:hip', 'm:nod@0.2', 'ev:last@2.0'],
['Z', 'think', 'えーと…。白くて…丸くて…。……《忘れた》のだ。', 'o:smile', 'ev:fade@2.6', 'se:stupid@3.4', 'hold:0.2'],
['M', 'point', 'じゃあ、今年のは？', 'o:hip', 'ev:now@0.2'],
['Z', 'happy', '帰り道でころんで、はしっこが欠けて、枝豆でかくして、めたんに一瞬でバレた、ケーキなのだ！', 'o:jito', 'z:jump@0', 'ev:mame@2.0'],
['M', 'smile', '…ずいぶん、くわしいわね。', 'o:hip', 'hold:0.2'],
['Z', 'shock', '…あっ。', 'bgm:stop', 'o:smile', 'hold:0.4'],
['Z', 'wow', '【欠けてるから、忘れない】のだーっ！', 'zx:banzai', 'z:jump@0', 'z:jump@0.5', 'bg:board|kizami', 'ev:go@0', 'se:correct@0.1', 'o:smile', 'bgm:up'],
['M', 'explain', 'これは私の考えだけど、きれいなだけのものは、通りすぎてしまう。', 'o:think'],
['M', 'point', 'でも、「あれ？」と思う所があると、【心に引っかかる】の。', 'ev:hook@2.2', 'se:pico@2.5', 'o:wow'],
['Z', 'hip', '卒業アルバムも、《半目の写真》だけ、一生忘れないのだ。', 'o:jito', 'z:jump@0.3'],

# ===== 6. 見くらべ =====
['M', 'point', 'じゃあ、証拠を見せるわね。2017年の映画で、ジバニャンは…【この姿】になったの。', 'bg:board|shadow|hide', 'bgm:stop', 'o:normal', 'se:drumroll@2.2@2.4', 'ev:show@4.6', 'se:horror@4.6'],
['Z', 'panic', 'だ、だれなのだーっ！？', 'z:jump@0', 'o:smug'],
['M', 'normal', '30年後の世界をえがいた、『シャドウサイド』のジバニャン。', 'bg:board|shadow|two', 'bgm:mystery', 'o:scared'],
['M', 'point', 'さて、【4つの印】は残ってるかしら？ 5秒で探して！', 'ev:sagase@1.0', 'o:think', 'se:question@1.0'],
['T', '', '', 'pause:5.1', 'ev:count@0', 'se:pico@0', 'se:pico@1', 'se:pico@2', 'se:pico@3', 'se:pico@4'],
['M', 'point', '耳は…欠けてる。火のついたしっぽも、2本。顔の、火の玉も。そして…', 'ev:1@0.9', 'ev:2@2.7', 'ev:3@4.2', 'se:shakin@0.9', 'se:shakin@2.7', 'se:shakin@4.2', 'o:shock'],
['Z', 'banzai', '【腹巻きも、してる】のだーっ！', 'ev:4@0', 'se:correct@0', 'z:jump@0', 'z:jump@0.5', 'o:smile', 'bgm:up'],
['M', 'explain', '体も、顔つきも、ぜんぶ変わった。でも、4つの印は、ちゃんと【残っている】。', 'o:wow'],
['Z', 'happy', 'だから、こんなに怖くても、【ジバニャンだ】って、わかるのだ！', 'o:smile'],
['M', 'secret', 'しかも、思い出して。いちばん最初の絵は、どんなネコだった？', 'o:think', 'bgm:stop'],
['Z', 'shock', '体が大きくて…不気味な…。……あーっ！', 'bg:board|kuraberu', 'z:jump@1.9', 'o:smug', 'se:shock@2.6', 'hold:0.2'],
['M', 'smile', '日野さんは、この映画の「怖さ」を、「原点」という言葉で話しているわ。', 'ev:link@1.6', 'bgm:mystery', 'o:scared', 'se:doon@2.3'],
['M', 'secret', '【かわいい顔の下】には、ずっと、あのネコがいたのかもね。', 'o:wow', 'hold:0.2'],

# ===== 7. その後 =====
['M', 'explain', '2013年7月、『妖怪ウォッチ』発売。最初の週に売れたのは、およそ5万4,000本。', I('s1-06', cam='.6,.45,1.25>.45,.5,1.02'), 'bgm:talk', 'o:normal', 'telop:2013.7.11 発売'],
['M', 'point', 'ところが、次の年の1月に、アニメが始まると…', 'bg:board|count', 'o:think', 'se:drumroll@1.6@2.0', 'bgm:stop', 'hold:0.4'],
['M', 'wow', '発売から46週で、【100万本】をこえたの！', 'ev:go@0', 'se:fanfare@0.5', 'o:banzai', 'z:jump@0.4', 'z:jump@0.9', 'bgm:up', 'hold:0.2'],
['M', 'smile', 'ジバニャンは、2014年のファミ通アワードで、「最優秀キャラクター賞」。', 'bg:board|award', 'o:happy', 'se:kira@2.4'],
['Z', 'smug', '傷があっても、《大スター》なのだ！', 'o:smile'],
['M', 'normal', 'そして今は、新作『妖怪ウォッチ2 覇道』が発表されているわ。発売日は、まだ決まっていないの。', I('p_01', CS, '.6,.5,1.05>.4,.55,1.3'), 'o:happy', 'bgm:talk'],

# ===== 8. まとめ =====
['M', 'point', 'じゃあ、今日のまとめ。ずんだもん、答えは？', 'bg:board|matome', 'bgm:warm', 'o:hip'],
['Z', 'happy', 'きれいなだけだと、忘れられる。【欠けた所があるから、忘れられない】のだ！', 'ev:a@0.2', 'ev:b@2.4', 'o:smile', 'se:pico@0.2', 'se:kira@2.4', 'hold:0.35'],
['M', 'smile', 'みんなが、【いちばん忘れられない妖怪】は、だれ？ コメントで教えてね。', 'bg:board|comment', 'bgm:cute', 'o:happy'],
['Z', 'hip', 'ボクは、めたんなのだ。', 'ev:ex@0', 'o:shock'],
['M', 'jito', '…だれが、《妖怪》ですって？', 'fx:cold@0', 'bgm:stop', 'o:scared', 'z:shiver@0', 'hold:0.3'],
['M', 'smile', 'もう。ほら、ケーキ、食べましょう。来年も、欠けてていいわよ。', 'bg:board|xmas|eat', 'bgm:home', 'o:wow'],
['Z', 'banzai', 'じゃあ来年は、半分食べてから、持ってくるのだ！', 'z:jump@0', 'z:jump@0.5', 'o:jito', 'ev:half@1.0'],
['M', 'jito', 'それは、妖怪じゃなくて、【あなたのせい】よ。', 'o:lie', 'z:jump@1.8', 'se:tsukkomi@1.7', 'hold:0.5'],
['T', '', '', 'bg:board|end', 'pos:end', 'bgm:end', 'zx:happy', 'mx:smile', 'pause:7.5'],
]
