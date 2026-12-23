# ショート版（縦）：プレス機の聞きくらべ → 『処刑学園』の謎 → 長尺へ
from script_oshioki import *
BGMF = dict(BGMF, heavy='bgm/own_press_heavy_s.wav', fun='bgm/own_press_fun_s.wav')
RUN = ['se:press@0', 'se:motor@0.4', 'se:press@2', 'se:motor@2.4', 'se:press@4', 'se:motor@4.4', 'se:press@6']
L = [
['Z', 'panic', 'なんでボクが、しばられてるのだーっ！？', 'bg:board|press|hold', 'cam:850,470,620>880,480,760', 'pos:monly', 'ev:talk@0', 'ev:quiet@e', 'se:impact@0', 'o:smile', 'top:【曲だけ】変えると^どっちが怖い？'],
['M', 'secret', '同じ映像で、曲だけ変えるわね。【どっちが怖い？】', 'cam:1060,540,1350>1060,540,1350', 'hold:0.05'],
['T', '', '', 'bg:board|press|run|heavy|2', 'cam:1072,540,1350>960,520,1240', 'pos:hide', 'bgm:heavy', 'pause:6.7', 'lab:重い曲', *RUN],
['M', 'smile', '次は、楽しい曲。', 'bg:board|press|hold', 'cam:1060,540,1350>1060,540,1350', 'pos:monly', 'bgm:stop'],
['T', '', '', 'bg:board|press|run|fun|2', 'cam:1072,540,1350>960,520,1240', 'pos:hide', 'bgm:fun', 'pause:6.7', 'lab:楽しい曲', *RUN],
['Z', 'scared', '楽しい曲のほうが、ぞっとするのだ…！', 'bg:board|music', 'ev:fun@0', 'pos:normal', 'bgm:mystery', 'z:shiver@0', 'o:smile', 'top:どっちが怖かった？^【コメント】で教えて！'],
['M', 'point', '実はこれ、『ダンガンロンパ』で本当に起きたことなの。', I(D2, 's2', C2, '.5,.42,1.25>.5,.38,1.5'), 'o:shock', 'se:scene@0', 'top:『ダンガンロンパ』^【おしおき】のひみつ'],
['M', 'explain', '「おしおき」の曲は、最初は重かった。それを、【ふざけた曲】に変えたのよ。', 'bg:board|music', 'ev:heavy@1.2', 'ev:fun@3.6', 'o:think', 'se:pico@3.7'],
['M', 'serious', 'しかも、このゲームの、作っている途中の題名は…', 'bg:board|kikaku', 'o:think', 'se:drumroll@0.8@1.9', 'bgm:stop', 'top:作っている途中の^題名は…'],
['M', 'point', '《『処刑学園と絶望高校生』》。', 'ev:title@0', 'se:doon@0', 'o:shock', 'z:jump@0.4', 'hold:0.2', 'top:元の題名は^《処刑学園》'],
['Z', 'panic', 'そのまんますぎるのだ！', 'z:jump@0', 'o:smile', 'bgm:up'],
['M', 'smile', '《「処刑」》が【「おしおき」】に変わった理由は、長い動画で！', 'bg:board|flip', 'ev:flip@1.3', 'se:hyun@1.3', 'o:banzai', 'z:jump@0.6', 'hold:0.7', 'top:続きは^【長い動画】で！', 'link:1'],
]
