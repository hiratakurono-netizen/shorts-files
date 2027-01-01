# -*- coding: utf-8 -*-
# ショート（1本で完結）：同じ曲を、おそくするだけで怖くなる？ → アンダーテールで本当に起きること。曲も町も自作。出典は desc_37_u.txt
COPYR = 'UNDERTALE © Toby Fox 2015-2018'
NOPUNC = 1; FLOW = 1; GAP = .38; SPD = .89; PZ = 1.35; SUB = (1030, 256, 0, 80)
SOLOV = .2; BGV = .13; DUCK = .60; BGVS = {'town': .13, 'u1': .15, 'u2': .17, 'fast': .12, 'sad': .135, 'home': .135}
BGMF = {'town': 'bgm/own_town37.wav', 'u1': 'bgm/own_town37_u1.wav', 'u2': 'bgm/own_town37_u2.wav', 'fast': 'bgm/own_town37_f.wav', 'sad': 'bgm/own_sad37.wav', 'home': 'bgm/own_home37.wav'}
READ = [('8分の1', 'はちぶんのいち'), ('何倍', 'なんばい'), ('滝', 'たき')]
KFIX = [("コレアンダアテエルデ'", "コレ'/アンダアテ'エルデ"), ("ダレ'モ/イナイ'/ノ'/ダアッ'", "ダレモ'/イナイ'ノダアッ"), ("キョクナ'/ノダ'", "キョクナ'ノダ"), ("サミシ'イ/ノダ'", "サミシ'イノダ"), ("タノシ'クナル/ノダ'", "タノ'シク/ナ'ルノダ"), ("イソガ_シスギ'ル/ノダアアッ'", "イソガ_シスギ'ルノダアアッ"), ("タキノ'キョクワ", "タキノ'/キョクワ'")]; DICT = [('アンダーテール', 'アンダーテール', 5)]
B = lambda s: 'bg:board|' + s
L = [
['M', 'point', 'この曲を、【おそくする】だけで、^どうなると思う？', B('ctm|hook'), 'pos:hide', 'bgm:town', 'top:　', 'o:happy', 'hold:0.3'],
['Z', 'happy', 'たのしい、^【雪の町】の曲なのだ！', 'o:smile', 'hold:1.6'],
['M', 'secret', 'じゃあ、レバーを、^【ひとつ】、下げるわね。', 'o:normal', 'hold:0.1'],
['T', '', '', 'bgm:u1', 'ev:s1@0', 'se:cur@0', 'mx:serious', 'zx:trouble', 'pause:4.6'],
['Z', 'sad', 'あれ…？^なんだか、【さみしい】のだ。', 'o:serious', 'hold:0.4'],
['M', 'serious', '同じ曲よ。^変えたのは、【速さだけ】。', 'o:scared', 'hold:0.4'],
['M', 'secret', 'もう【ひとつ】、^下げると…。', 'o:scared', 'hold:0.1'],
['T', '', '', 'bgm:u2', 'ev:s2@0', 'se:cur@0', 'mx:sad', 'zx:scared', 'pause:4.8'],
['Z', 'cry', '【だれも、いない】のだーっ！', 'o:sad', 'hold:0.5'],
['M', 'explain', 'これ、『アンダーテール』で、^【本当に、起きる】ことなの。', B('ctfact'), 'bgm:sad', 'pre:0.3', 'hold:0.4'],
['M', 'serious', 'モンスターを、倒しつづけると、^雪の森の曲が、【0.4倍】。', 'ev:a@1.6', 'se:pico@1.6', 'hold:0.5'],
['M', 'sad', 'その先の、滝の曲は…^【8分の1】くらいに。', 'ev:b@1.0', 'se:pico@1.0', 'hold:0.8'],
['Z', 'think', 'じゃあ…【速くすれば】、^楽しくなるのだ！？', B('ctm|end'), 'bgm:town', 'o:jito', 'hold:0.1'],
['T', '', '', 'bgm:fast', 'ev:f@0', 'se:cur@0', 'mx:shock', 'zx:panic', 'pause:3.0'],
['Z', 'panic', '【いそがし】^【すぎる】のだーーっ！', 'o:jito', 'hold:0.6'],
['M', 'point', 'あなたは、何倍で、^【ゾッと】した？', B('ctq3'), 'bgm:home', 'hold:1.3'],
['M', 'smile', 'くわしい話は、^【長い動画】でね。', B('ctend'), 'o:happy', 'hold:0.8'],
]
for r in L: r.append('nosub:1')
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
