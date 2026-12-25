# -*- coding: utf-8 -*-
# ショート：ロックマンX「ゼロを会社に通した方法、どれ？」（答えは出しきり、続きの謎で長尺へ）
from script_zero import *
import boards_zero; boards_zero.SHORT = 1
SUB = (1030, 176, 866, 56); TAGY = 34; SMALLCAP = 0; GAP = .3; PS = {}
THEME = ((20, 34, 84), (8, 10, 30), (240, 60, 70))
READ = READ + [('A、頼み', 'エー、頼み')]
L = [
['M', 'point', '作った人が【本当の主人公】だと思っていたのは、真ん中の青いほうじゃ、ないの。', B('cover'), 'cam:960,500,1010>960,500,990', 'top:本当の主人公は^どっち？', 'ev:x@2.60', 'se:pico@2.60', 'bgm:mystery', 'o:think', 'pos:normal'],
['Z', 'panic', 'えっ！？ 後ろの、赤いやつなのだ！？', B('cover'), 'cam:960,500,1300>960,500,1250', 'top:後ろの赤い^【ゼロ】！', 'ev:z@-0.2', 'se:doon@0.20', 'o:smile', 'z:jump@0.00', 'bgm:up'],
['M', 'serious', 'でも、髪も長いし、青くない。そのまま見せたら、《会社に止められる》。', B('duo'), 'ev:ng@1.34', 'se:question@1.34', 'o:trouble', 'top:でも、このままでは^《会社NG》'],
['M', 'point', 'どうやって通した？ A、頼みつづけた。^B、だまっていた。C、「脇役です」と言った。', B('quiz'), 'top:会社に通した方法^【どれ？】', 'ev:a@1.19', 'ev:b@2.05', 'ev:c@3.16', 'se:pico@1.19', 'se:pico@2.05', 'se:pico@3.16', 'o:think'],
['T', '', '', 'pause:2.1', 'ev:count@-1', 'se:pico@0', 'se:pico@1'],
['Z', 'smug', 'Bなのだ！ だまってれば、バレないのだ！', 'o:jito'],
['M', 'wow', '正解は、C！ 青いエックスを主人公として見せて、^ゼロは「サブキャラです」と出したの。', 'ev:ok@0.49', 'se:correct@0.49', 'top:正解は^【脇役です】', 'o:shock'],
['Z', 'banzai', '本命を、おまけみたいに出したのだ！', B('plan'), 'ev:k@0.00', 'ev:z@0.30', 'ev:ok@0.73', 'se:kira@0.73', 'o:smile', 'z:jump@0.00'],
['M', 'secret', 'そのゼロが、自分のゲームで最後に戦う相手は…^もともと、《エックス本人》だったのよ。', B('last'), 'top:最後の相手は^【まさかの…】', 'ev:show@4.09', 'ev:x@4.38', 'se:doon@4.09', 'bgm:mystery', 'o:think'],
['Z', 'panic', '親友なのだ！？ なんで、そうなるのだ！？', 'o:smile', 'z:jump@0.00', 'se:shock@0.00'],
['M', 'smile', 'そのわけは、【長い動画】で話してるわ。', B('cover'), 'cam:960,500,1300>960,500,1250', 'top:続きは^【長い動画】で', 'ev:z@-1', 'link:1', 'o:happy', 'bgm:up', 'hold:0.9'],
]
