# -*- coding: utf-8 -*-
# 狛枝凪斗は、苗木誠なのか？（1キャラずつ解説・人気投票1位）　答え：本人ではない。一歩まちがえた「もう1人の苗木誠」
P_ = {'1': 'img/413410/', '2': 'img/413420/', 'k': 'img/dr2k/'}
COPYR = '©Spike Chunsoft Co., Ltd. All Rights Reserved.　※個人の非公式チャンネルです'
SMALLCAP = 1; NOPUNC = 1; FLOW = 1; GAP = .4; TAGY = 48; SUB = (1290, 146, 882, 52)
PS = {'normal': dict(Z=(1764, 672, .80, 1), M=(160, 652, .80, 1)), 'monly': dict(Z=(1764, 1120, .8, 0), M=(160, 652, .80, 1)), 'peek': dict(Z=(1764, 760, .72, 1), M=(160, 745, .72, 1)), 'end': dict(Z=(1690, 470, 1.05, 1), M=(236, 440, 1.05, 1))}
BGMF = {'warm': 'bgm/bgm_piano24.mp3', 'talk': 'bgm/bgm_acoustic11.mp3', 'mystery': 'bgm/bgm_cyber19.mp3', 'dark': 'bgm/bgm_cyber34.mp3', 'ana': 'bgm/bgm_cyber29.mp3', 'up': 'bgm/bgm_cyber08.mp3', 'sad': 'bgm/bgm_piano22.mp3', 'end': 'bgm/bgm_piano31.mp3'}
READ = [('はくえだなぎと', 'ハクエダ、ナギト'), ('はくえだ、なぎと', 'ハクエダ、ナギト'), ('集団絶望', '集団、絶望'), ('丈夫？」は', '丈夫」は'), ('『2』', 'ツー'), ('『1』', 'ワン'), ('ナエギ、マコト、ダ', 'ナエギ、マコト、ダ'), ('1人', 'ひとり'), ('2人', 'ふたり'), ('3つ', 'みっつ'), ('2つ', 'ふたつ'), ('3億円', 'さんおくえん'), ('3か月', 'さんかげつ'), ('2015年', 'にせんじゅうごねん'), ('その中', 'そのなか'), ('お金', 'おかね'), ('…', '、'), ('〜', 'ー')]
KFIX = [("サ'ン/オク'エンノ", "サンオ'クエンノ"), ("ジュウ'/ロク'ニンノ", "ジュウロ'クニンノ"), ("ニ'/センジュウ'/ゴネ'ンノ", "ニセ'ン/ジュウゴ'ネンノ"), ("サ'ン/カゲツ'ゴ", "サンカゲツ'ゴ"), ("ダレ'？", "ダ'レ？"), ("ダレ'ガ", "ダ'レガ"), ("ダレ'カガ", "ダ'レカガ"), ("ナ'/エギマコト'ダ", "ナエギ'、マコト'、ダ'"), ("ミンナ'テキダッタノ", "ミンナ'/テキダ'ッタノ")]
DICT = [('狛枝凪斗', 'コマエダナギト', 5), ('狛枝くん', 'コマエダクン', 0), ('苗木誠', 'ナエギマコト', 4), ('苗木くん', 'ナエギクン', 0), ('小高和剛', 'コダカカズタカ', 5), ('小高さん', 'コダカサン', 0), ('七海千秋', 'ナナミチアキ', 4), ('ダンガンロンパ', 'ダンガンロンパ', 5), ('超高校級', 'チョウコウコウキュウ', 0), ('学級裁判', 'ガッキュウサイバン', 5), ('残党', 'ザントウ', 0), ('抽選', 'チュウセン', 0)]
def I(n, cam='.5,.45,1.0>.5,.45,1.08', c='『スーパーダンガンロンパ2』公式の画像より'): k, f = n.split('/'); return f'bg:img|{P_[k]}{f}.jpg|{c}|{cam}'
B = lambda s: 'bg:board|' + s
L = [
# ===== 0. 目ざめ（はじめての出会いのパロディ）→ ならべかえ =====
['T', '', '', B('wake'), 'pos:hide', 'bgm:warm', 'se:recollect@0.75', 'pause:2.0'],
['Z', 'normal', 'ねぇ…大丈夫なのだ？', 'ev:near@1.2', 'hold:0.1'],
['M', 'jito', '…顔が、近いわ。', 'bgm:stop', 'se:stupid@0', 'hold:0.1'],
['T', '', '', I('k/wake', '.5,.5,1.0>.5,.5,1.06'), 'bgm:warm', 'se:scene@0', 'pause:1.7'],
['M', 'explain', '『2』の物語は、この男の子の、【やさしい一言】から始まるの。', 'pos:normal', 'o:happy'],
['Z', 'happy', 'すごく、いい人そうなのだ！', 'o:secret'],
['M', 'secret', 'ところが、最初の学級裁判で…', 'bgm:stop', 'o:think'],
['T', '', '', B('face'), 'pos:hide', 'se:impact@0', 'se:horror@0.15@1.5', 'pause:1.5'],
['Z', 'panic', 'ぜんぜん、違う人なのだーっ！？', B('face|plain'), 'pos:normal', 'o:serious', 'z:jump@0'],
['M', 'serious', '名前は、狛枝凪斗。じつは、この名前には、【秘密】があるの。', I('k/card', '.45,.5,1.0>.4,.5,1.1'), 'bgm:mystery', 'o:scared'],
['M', 'point', 'カタカナにして、ならべかえると…', B('ana'), 'pos:hide', 'bgm:stop', 'se:zoom@0@0.6'],
['T', '', '', 'ev:go@0', 'bgm:ana', 'pause:3.35', 'se:gunready@0.2@0.5', *[f'se:shot@{.75 + .34 * k:.2f}@0.3' for k in range(7)]],
['T', '', '', 'ev:end@0', 'se:doon@0.05', 'se:correct@0.35', 'pause:1.0'],
['Z', 'shock', 'ナエギ、マコト、ダ…？', 'nosub:1', 'hold:0.1'],
['M', 'serious', '苗木誠は、『1』の【主人公】。つまり…', I('k/na', '.6,.5,1.0>.72,.3,1.12', '『ダンガンロンパ』公式の画像より'), 'pos:normal', 'bgm:mystery', 'o:shock'],
['M', 'point', '狛枝くんの【正体】は、苗木くんなのか。その答えを、出すわよ！', I('k/ko', '.7,.2,1.0>.72,.22,1.12'), 'o:wow'],
['Z', 'happy', '『1』と『2』の、最後までのネタバレがあるから、気をつけるのだ！', 'o:smile', 'telop2:x'],
['T', '', '', B('title'), 'pos:hide', 'se:jajean@0.1', 'pause:2.9', 'bgm:stop'],

# ===== 1. そっくりすぎる2人 =====
['T', '', '', B('card|1'), 'se:hyun@0.05', 'se:slam@0.4', 'pause:2.7'],
['M', 'explain', '苗木くんは、どこにでもいる、ふつうの高校生。', B('pair'), 'pos:normal', 'bgm:talk', 'ev:na@0', 'o:normal'],
['M', 'normal', '抽選に当たって、すごい学園に入った。だから才能は、【超高校級の幸運】。', 'ev:l1@3.6', 'se:pico@3.6', 'o:happy'],
['Z', 'think', 'じゃあ、狛枝くんは、どうなのだ？', 'o:hip'],
['M', 'point', '狛枝くんの才能も…【超高校級の幸運】。', 'ev:ko@0.2', 'ev:l2@1.7', 'se:slide@0.2', 'se:doon@1.7', 'o:shock'],
['Z', 'shock', 'まったく、同じなのだ！', 'o:secret'],
['M', 'secret', 'それだけじゃないわ。ここを、よく見て。', 'ev:cv@1.9', 'se:pico@1.9', 'o:think'],
['Z', 'wow', '【声の人】まで、同じなのだーっ！', 'o:smile', 'z:jump@0'],
['M', 'smile', 'だから、発売前のファンは、こう考えたの。「これ、服を変えただけの、苗木くんでは？」', B('fans'), 'o:happy', 'se:pico@0.9', 'se:pico@1.4'],
['Z', 'smug', 'ボクも、最初から、あやしいと思ってたのだ！', 'o:jito'],
['M', 'jito', '…名前、なんて読んでた？', 'bgm:stop', 'o:lie'],
['Z', 'lie', '…はくえだ、なぎと。', 'o:jito', 'se:stupid@0.9', 'hold:0.3'],
['M', 'explain', '作者の小高和剛さんは、ファンの予想を見て、チームのみんなと、【笑っていた】そうよ。', 'ev:lol@3.4', 'bgm:talk', 'se:pico@3.4', 'o:wow'],
['Z', 'think', '当たりだからなのだ？ ハズレだからなのだ？', 'o:hip'],

# ===== 2. 最初の夜 =====
['T', '', '', B('card|2'), 'pos:hide', 'bgm:stop', 'se:motor@0.4@0.5', 'se:horror@1.0@1.6', 'pause:3.2'],
['M', 'explain', '島に来て、最初の夜。みんなで、パーティーをしていた、その時。', B('black'), 'pos:normal', 'bgm:talk', 'o:happy'],
['T', '', '', 'ev:off@0', 'bgm:stop', 'se:falldown@0@0.5', 'o:scared', 'pause:1.3'],
['M', 'serious', '明かりがついたら、仲間が1人、いなくなっていた。', 'ev:on@0.1', 'bgm:mystery', 'se:impact@0.15', 'o:shock'],
['M', 'point', '停電の原因は、これ。倉庫に置かれた、【アイロン】。', B('irons'), 'o:think', 'se:pico@0.7'],
['Z', 'think', 'アイロンで、停電するのだ？', 'o:explain'],
['M', 'explain', '何台も、いっぺんに使うと、電気を使いすぎて…', 'ev:many@0.1', 'se:fire@0.2@2.2', 'o:scared'],
['Z', 'shock', 'バチン！ なのだ！', 'ev:off@0', 'se:shock@0', 'o:serious', 'hold:0.2'],
['M', 'serious', 'しかけたのは…【狛枝くん】。', 'ev:him@0.75', 'se:spotlight@0.75', 'bgm:dark', 'o:shock', 'hold:0.3'],
['Z', 'angry', '犯人、決まりなのだ！', 'o:serious'],
['M', 'serious', 'それが、違うの。犯人は、別の人。', I('k/red', '.5,.5,1.0>.5,.45,1.15'), 'se:incorrect@0', 'o:shock'],
['M', 'secret', 'でも、狛枝くんは、事件が起きることを、《のぞんでいた》。', I('k/trial', '.6,.4,1.0>.62,.35,1.3'), 'o:scared'],
['Z', 'shock', 'な、なんでなのだ！？', 'o:serious'],
['M', 'explain', '狛枝くんは、こう信じているの。', B('hope'), 'bgm:mystery', 'o:think'],
['M', 'serious', '絶望が、大きければ、大きいほど…', 'ev:a@0.2', 'se:slowend@0.2@1.4'],
['M', 'wow', 'それに打ち勝つ希望は、【もっと大きくなる】！', 'ev:b@0.1', 'se:levelup@0.4', 'o:shock'],
['Z', 'think', 'ピンチなほど、ヒーローが、かっこよく見えるやつなのだ。', 'o:smile'],
['M', 'serious', 'そう。だから、わざとピンチを作る。《仲間を、まきこんでもね》。', I('k/trial', '.6,.38,1.35>.62,.36,1.05'), 'o:scared'],
['Z', 'scared', 'いちばん、やっちゃダメなやつなのだ…。', 'z:shiver@0', 'o:serious'],

# ===== 3. 運はいい、それなのに =====
['T', '', '', B('card|3'), 'pos:hide', 'bgm:stop', 'se:hyun@0', 'se:kira@1.6', 'pause:3.3'],
['M', 'explain', 'どうして、そんな考えになったのか。ヒントは、彼の【幸運】。', I('k/ko', '.45,.12,1.5>.42,.1,1.8'), 'pos:normal', 'bgm:sad', 'o:think'],
['Z', 'happy', '運がいいなら、いいことだらけなのだ！', 'o:serious'],
['M', 'serious', 'それが、違うの。悪いことと、いつも【セット】なのよ。', B('seesaw'), 'o:think'],
['M', 'explain', '子どものころ、乗っていた飛行機が、ハイジャックされた。', 'ev:d1@2.2', 'se:landing@2.4', 'o:shock'],
['M', 'serious', 'そこへ、空から隕石が落ちてきて、事件は終わった。でも、《両親も失った》。', 'ev:d1b@4.6', 'se:landing@4.8', 'o:sad'],
['M', 'normal', 'そして、1人になった狛枝くんに、【ばくだいな財産】が残ったの。', 'ev:u1@2.3', 'se:zoom@2.4@0.5', 'o:sad'],
['Z', 'sad', 'ぜんぜん、うれしくないのだ…。', 'o:sad'],
['M', 'explain', 'ゆうかいされて、ゴミ袋に入れられたこともある。でも、その袋の中に…', 'ev:d2@0.2', 'se:landing@0.4', 'se:landing@1.6', 'o:think'],
['M', 'wow', '【3億円】の、当たりくじ！', 'ev:u2@0', 'se:kira@0.2', 'o:shock', 'z:jump@0.3'],
['Z', 'trouble', '運がいいのか、悪いのか、わからないのだーっ！', 'o:sad'],
['M', 'secret', 'ここからは、私の考えだけど…。', I('k/ko', '.75,.3,1.35>.74,.28,1.12'), 'o:normal'],
['M', 'sad', 'ひどいことのあとに、いつも、いいことが来た。だから…', B('seesaw'), 'ev:flip@0', 'se:recollect@0', 'o:sad'],
['M', 'serious', '《絶望》のあとには、【希望】が来る。そう信じないと、生きてこられなかったのかも。', 'hold:0.2'],
['Z', 'sad', '…ちょっとだけ、見え方が、変わったのだ。', 'o:smile'],

# ===== 4. 知ってはいけない秘密 =====
['T', '', '', B('card|4'), 'pos:hide', 'bgm:stop', 'se:jammer@0.6@0.8', 'se:doon@1.3', 'pause:2.9'],
['M', 'explain', '物語の後半。命がけのゲームに、狛枝くんは、運だけで勝ってしまう。', B('neo'), 'pos:normal', 'bgm:mystery', 'o:shock'],
['M', 'secret', 'そこで、読んでしまったの。【16人の秘密】を。', 'ev:read@1.1', 'se:peta@1.6', 'o:think'],
['M', 'serious', '島のみんなの正体は、世界をこわした集団、《絶望の残党》だった。', B('reveal'), 'ev:a@3.1', 'se:impact@3.15', 'bgm:dark', 'o:shock'],
['Z', 'panic', 'みんな、敵だったのだーっ！？', 'o:serious', 'z:jump@0'],
['M', 'secret', 'しかも、その中には…【狛枝くん自身】も、入っていた。', 'ev:self@1.5', 'se:spotlight@1.6', 'bgm:stop', 'o:shock', 'hold:0.3'],
['Z', 'sad', '希望が、いちばん好きな人が…', I('k/card', '.42,.4,1.1>.42,.36,1.35'), 'bgm:sad', 'o:sad'],
['M', 'sad', 'いちばん、きらいな、《絶望》だったのよ。', 'hold:0.4'],

# ===== 5. 犯人も知らない事件 =====
['T', '', '', B('card|5'), 'pos:hide', 'bgm:stop', 'se:slide@0.1', 'se:doon@1.45', 'pause:2.9'],
['M', 'serious', 'そして狛枝くんは、命をかけて、【最後の事件】をしかける。', I('k/trial', '.6,.4,1.4>.6,.4,1.08'), 'pos:normal', 'bgm:dark', 'o:scared'],
['M', 'point', 'それが、シリーズでも、とくに変わった、《犯人も、自分が犯人だと知らない事件》。', B('cards'), 'o:shock'],
['Z', 'think', '…どういうことなのだ？', 'ev:q@0', 'se:question@0', 'o:explain'],
['M', 'explain', 'みんなの中のだれかが、知らないうちに、《犯人にさせられる》の。', B('cards'), 'o:shock'],
['Z', 'panic', '本人も知らないなら、だれも、推理できないのだ！', 'o:hip'],
['M', 'secret', 'だれが犯人になるか。それを、決めたのは…', 'bgm:stop', 'o:think'],
['M', 'point', '狛枝くんの、【幸運】。', 'ev:luck@0.6', 'se:drumroll@0.6@3.0', 'o:shock'],
['M', 'serious', '16人の中にかくれた、《裏切り者》。その人が当たるほうに、かけたの。'],
['T', '', '', 'ev:hit@0', 'se:impact@0', 'se:shock@0.6', 'pause:1.3', 'zx:shock'],
['M', 'wow', 'そして、本当に、当たった。', 'bgm:up', 'o:shock'],
['Z', 'panic', '運が、強すぎるのだーっ！', 'z:jump@0', 'o:smile'],
['M', 'smile', 'この事件、じつは、別のトリックで、作っていたの。', B('trick'), 'bgm:talk', 'o:normal'],
['M', 'explain', 'でも、3か月後。小高さんが、今のトリックを思いついて、【全部ひっくり返した】。', 'ev:flip@2.9', 'se:tear@2.9@0.6', 'se:doon@3.4', 'o:shock'],
['Z', 'cry', '作っていた人の、3か月が、《絶望》なのだーっ！', 'o:smile', 'z:jump@0'],

# ===== 6. 本当の正体 =====
['T', '', '', B('card|6'), 'pos:hide', 'bgm:stop', 'se:type@0.1@0.9', 'se:kira@1.4', 'pause:3.2'],
['M', 'point', 'さあ、最初の謎よ。狛枝くんの正体は、苗木くんなのか？', B('pair|all'), 'pos:normal', 'bgm:mystery', 'o:hip', 'se:pico@0.6', 'se:pico@0.95', 'se:pico@1.3'],
['Z', 'smug', '才能も、声も、名前も同じ。これはもう、決まりなのだ！', 'o:secret'],
['M', 'serious', 'でも、『2』の最後に、苗木くん【本人】が、出てくるの。', 'ev:ali@3.2', 'se:slam@3.2', 'o:shock'],
['Z', 'trouble', '別人なのだ！？ じゃあ、あの名前は、なんなのだ？', 'o:think'],
['M', 'explain', '小高さんの答えは、なぜか、2つある。', B('docs'), 'o:think'],
['M', 'normal', '設定資料集では、名前を考えていたら、【たまたま】そうなった。', 'ev:a@2.9', 'se:pico@2.9', 'o:normal'],
['M', 'secret', 'でも、2015年のインタビューでは、《わざと》。ファンに、うたがってほしかった、って。', 'ev:b@3.2', 'se:doon@3.2', 'o:shock'],
['Z', 'jito', 'どっちなのだ…。', 'o:smile', 'hold:0.1'],
['M', 'point', 'でもね。たしかな証拠が、もう1つあるの。狛枝くんの、【いちばん最初の設定】よ。', I('k/gal', '.4,.5,1.0>.35,.5,1.2'), 'o:think'],
['M', 'secret', 'それは…《闇に落ちた、苗木誠》。', B('draft'), 'ev:a@1.0', 'se:impact@1.0', 'bgm:stop', 'o:shock', 'hold:0.3'],
['Z', 'panic', 'ほとんど、正解なのだーっ！', 'z:jump@0', 'bgm:up', 'o:smile'],
['M', 'explain', 'はじめは、背が低くて、メガネをかけて、《黒い悪魔のパーカー》だったの。', 'ev:h1@0.6', 'ev:h2@1.7', 'ev:h3@2.6', 'se:pico@0.6', 'se:pico@1.7', 'se:pico@2.6', 'o:wow'],
['M', 'normal', 'そこから、背がのびて、今の姿に。でも、【しっぽ】だけは、残った。', 'ev:grow@0.7', 'se:powerup@0.7', 'o:think'],
['Z', 'think', 'しっぽなのだ？', 'o:point'],
['M', 'point', '上着の、この、ギザギザ。悪魔の、しっぽの名残なのよ。', B('hem'), 'o:wow', 'se:kira@0.8'],
['Z', 'wow', 'ずーっと、見えてたのだ！', 'o:smile', 'z:jump@0'],

# ===== 7. メビウスの輪 =====
['T', '', '', B('card|7'), 'pos:hide', 'bgm:stop', 'se:zoom@0@0.8', 'se:doon@1.2', 'pause:3.0'],
['M', 'explain', '小高さんは、苗木くんと狛枝くんを、【メビウスの輪】に、たとえているわ。', B('mobius'), 'pos:normal', 'bgm:sad', 'o:think'],
['M', 'serious', '希望の面を、まっすぐ歩いていたはずなのに…', 'ev:walk@0', 'o:think'],
['M', 'secret', 'いつのまにか、裏がわの、《絶望》に着いてしまう。', 'o:sad', 'hold:0.3'],
['Z', 'sad', 'どこも、曲がってないのに、なのだ…。', 'hold:0.2', 'o:normal'],
['M', 'explain', '苗木くんは、人より【少しだけ】、前向きな人。', B('step'), 'o:normal'],
['M', 'serious', '狛枝くんは、希望が好きすぎて、《少しだけ》では、止まれなかった。', 'ev:b@0.2', 'o:sad'],
['M', 'point', 'だから、狛枝くんの正体は…', B('matome'), 'bgm:stop', 'o:think', 'hold:0.2'],
['M', 'smile', '一歩だけ、道をまちがえた、【もう1人の苗木誠】。', 'ev:a@0', 'se:doon@0.72', 'se:kira@1.2', 'bgm:warm', 'o:wow', 'hold:0.4'],
['Z', 'sad', 'だから、こわいのに、きらいになれないのだ…。', I('k/ko', '.75,.32,1.0>.74,.28,1.25'), 'o:smile'],
['M', 'smile', '最初の「大丈夫？」は、きっと、本当の、やさしさだったのよ。', I('k/wake', '.5,.45,1.15>.5,.5,1.0'), 'o:happy', 'hold:0.5'],

# ===== おわり =====
['M', 'point', 'あなたは、狛枝くんの、【味方】？ それとも、《敵》？ コメントで教えてね。', B('comment'), 'bgm:up', 'o:hip'],
['Z', 'smug', 'ボクの名前にも、きっと、正体が、かくれているのだ！', B('zana'), 'o:think'],
['T', '', '', 'ev:go@0', 'pause:2.7', *[f'se:shot@{.75 + .34 * k:.2f}@0.3' for k in range(5)]],
['Z', 'banzai', 'モンダズン！', 'nosub:1', 'se:correct@0', 'o:jito', 'z:jump@0'],
['M', 'jito', '…だれ？', 'bgm:stop', 'o:shock', 'se:stupid@0.3', 'hold:0.4'],
['M', 'smile', '明日は、狛枝くんの事件で、名乗り出た女の子。【七海千秋】の話よ。', B('nxt'), 'bgm:end', 'o:happy'],
['T', '', '', B('end'), 'pos:end', 'bgm:end', 'zx:happy', 'mx:smile', 'pause:7.5'],
]
