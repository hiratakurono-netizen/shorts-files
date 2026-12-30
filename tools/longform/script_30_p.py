# -*- coding: utf-8 -*-
# ショート（1本で完結）：『ペルソナ4 ザ・ゴールデン』の商店街は、雨の日だけBGMがなく雨の音だけ。リバイバルでは新しい曲。出典は desc_30_p.txt
COPYR = '©ATLUS ©SEGA'
NOPUNC = 1; FLOW = 1; GAP = .16; SUB = (1030, 256, 0, 80); CTSUB = 1330
SOLOV = .14; BGV = .13; DUCK = .60; BGVS = {'rain': .052, 'song': .175, 'talk': .13}
BGMF = {'fun': 'bgm/own_sunny32_stop.wav', 'heavy': 'bgm/own_sunny32.wav', 'rain': 'bgm/own_rain32.wav', 'song': 'bgm/own_rainsong32.wav', 'talk': 'bgm/bgm_acoustic15.mp3'}
READ = [('雨と曲', 'あめと、きょく'), ('小塚', 'こづか'), ('肉丼', 'にくどん'), ('来年2月', 'らいねんにがつ')]
KFIX = [("テ'ンキナ/ノ'/ダアッ'", "テ'ンキナノダアッ"), ("ラ'イネンニ/ガツ'ノ", "ラ'イネン/ニガツ'ノ"), ("ニク'/ド'ンナ/ノ'/ダアッ'", "ニクドンナ'ノダアッ"), ("ア'メノ/ヒノ'/タメ'ニ", "ア'メノ/ヒノタメ'ニ")]
B = lambda s: 'bg:board|' + s
L = [
['Z', 'happy', '今日も、^いい天気なのだーっ！', B('ctwalk'), 'pos:hide', 'nosub:1', 'bgm:fun', 'top:　'],
['T', '', '', 'nosub:1', 'pause:1.55', 'ev:a@0.45', 'ev:b@0.95', 'se:own28_potsu@0.55', 'se:own28_potsu@1.05'],
['T', '', '', 'nosub:1', 'pause:1.35', 'bgm:rain', 'ev:c@0'],
['Z', 'shock', '…あれ？^曲が、【消えた】のだ！', 'nosub:1', 'se:question@0'],
['M', 'point', '『ペルソナ4』の商店街は、^【雨の日だけ】、曲が消えるの。', B('ctgame'), 'nosub:1', 'se:slide@0', 'ev:a@1.7', 'se:pico@1.7'],
['Z', 'jito', '曲を、かけわすれたのだ？', B('ctenshutsu'), 'nosub:1'],
['M', 'smile', 'いいえ。^【雨の音だけ】を聞かせる、演出なの。', 'nosub:1', 'ev:a@0.7', 'se:pico@0.7'],
['T', '', '', B('ctlisten'), 'nosub:1', 'pause:2.7'],
['Z', 'sad', 'しずかで、ちょっと、^【さみしい】のだ…。', 'nosub:1', 'hold:0.2'],
['M', 'explain', '来年2月の、リメイク。^作曲の小塚さんは、【すごく悩んだ】。', B('ctremake'), 'nosub:1', 'bgm:talk', 'se:slide@0', 'ev:a@e-1.2', 'se:shock@e-1.2'],
['M', 'serious', '静かなまま、残すか。^【曲】を、つけるか。', B('ctdocchi'), 'nosub:1', 'ev:a@0.1', 'ev:b@1.5', 'se:pico@0.1', 'se:pico@1.5'],
['Z', 'angry', 'どっちにしたのだ！？', 'nosub:1', 'ev:c@0', 'se:shakin@0', 'bgm:stop'],
['M', 'smile', '雨の日のために、^【新しい曲】を、つけたの！', B('ctnew'), 'nosub:1', 'bgm:talk', 'ev:a@1.15', 'se:jajean@1.15', 'hold:0.2'],
['M', 'point', 'じゃあ、聞きくらべ。^まずは、【雨の音だけ】。', B('ctab|A'), 'nosub:1', 'bgm:rain'],
['T', '', '', 'nosub:1', 'pause:2.6'],
['M', 'smile', '次は、【曲つき】。', B('ctab|B'), 'nosub:1', 'bgm:song', 'se:pico@0'],
['T', '', '', 'nosub:1', 'pause:4.6'],
['M', 'point', 'あなたは、どっちが好き？', B('ctwhich'), 'nosub:1', 'bgm:rain', 'se:shakin@0', 'hold:0.35'],
['Z', 'smug', 'ぼくは…', B('ctniku'), 'nosub:1', 'bgm:stop', 'hold:0.1'],
['Z', 'happy', '【肉丼】なのだーっ！', 'nosub:1', 'bgm:heavy', 'ev:a@0', 'se:slam@0.12', 'hold:0.2'],
['M', 'smile', '雨の日だけ、^食べられるものね。', 'nosub:1', 'ev:b@0.1', 'se:peta@0.1', 'hold:0.9'],
]
MASTER = 'acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=6dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
