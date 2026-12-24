# ショート版（縦）：腹巻きの3択 → 欠けた耳の謎 → 長尺へ
from script_yw import *
THEME = ((22, 38, 74), (10, 14, 30), (240, 128, 40))
COPYR = '©2019 LEVEL-5 Inc.　公式の動画投稿用素材より'
READ = READ + [('A！', 'エイ！')]
QC = 'cam:960,440,1230>960,440,1230'
L = [
['M', 'point', 'ジバニャンの【腹巻き】。正体は、どれ？', 'bg:board|jiba|plain', 'cam:960,440,1000>960,610,560', 'pos:normal', 'bgm:up', 'o:hip', 'se:question@0', 'top:【腹巻き】の正体^わかる？'],
['M', 'explain', 'A、《タイヤのあと》。B、のろいの《お札》。C、ただの【腹巻き】。', 'bg:board|quiz', QC, 'ev:a@0', 'ev:b@1.4', 'ev:c@3.0', 'o:think', 'se:pico@0', 'se:pico@1.4', 'se:pico@3.0'],
['T', '', '', 'pause:3.05', 'cam:960,540,1350>960,540,1350', 'ev:count@0', 'se:pico@0', 'se:pico@1', 'se:pico@2', 'top:3秒で^えらんで！'],
['Z', 'smug', '交差点の幽霊だから、Aのタイヤのあとなのだ！', QC, 'o:hip', 'ev:pa@0.8', 'top:【腹巻き】の正体^わかる？'],
['M', 'normal', '《はずれ》。よく見かける、うわさなの。', 'ev:xa@0', 'se:incorrect@0', 'o:shock', 'z:jump@0.1'],
['Z', 'think', 'じゃあ、Bのお札なのだ！', 'ev:pb@0.4', 'o:smug'],
['M', 'secret', 'おしい！ 社長が提案したけど、《使われなかった》の。', 'bg:board|ofuda', 'cam:1240,420,900>1240,420,840', 'ev:idea@0.3', 'ev:ng@2.4', 'se:doon@2.4', 'o:shock', 'top:【お札】の案は^本当にあった！'],
['M', 'wow', '正解はC！ 【ただの、腹巻き】！', 'bg:board|quiz', QC, 'ev:a@-9', 'ev:b@-9', 'ev:c@-9', 'ev:xa@-9', 'ev:xb@0', 'ev:ok@0.5', 'se:correct@0.5', 'o:shock', 'top:正解は^【ただの腹巻き】！'],
['M', 'explain', 'デザイナーさんが想像していたのは、腹巻きに手をつっこむ、【おじさん】。', 'bg:board|jiba|hara', 'cam:1010,450,1350>1005,450,1330', 'o:wow', 'top:かわいいネコの^中身は【おじさん】'],
['Z', 'laugh', '中身、おじさんだったのだ！', 'z:jump@0', 'o:smile'],
['M', 'serious', 'でもね。この《欠けた耳》には、もっと大事な理由があるの。', 'bg:board|jiba|ear', 'cam:960,430,1350>940,380,980', 'bgm:mystery', 'o:shock', 'se:shock@0.6', 'top:じゃあ、この^《欠けた耳》は？'],
['Z', 'think', '描きまちがいじゃ、なかったのだ…？', 'o:secret', 'z:shiver@0.2'],
['M', 'smile', '知ると、ジバニャンが、ちがって見えるわよ。続きは、【長い動画】で！', 'bg:board|jiba|ear2', 'cam:960,440,1350>960,440,1250', 'o:wow', 'hold:0.6', 'top:続きは^【長い動画】で！', 'link:1'],
]
