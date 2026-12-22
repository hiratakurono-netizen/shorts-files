# 演出の見本（ドラクエ風 → バイオ風）
from script_dqm import ACC, ACCD, CARD_BG, CARD_LN, CARD_BAND, NONE_BG, NONE_FG, BG_TOP, BG_BOT, BG_LINE, BADGES, BADGE_ICON, READ as R0
SERIES = '演出の見本'; NONE_BIG = 'DEMO'; NONE_SMALL = ''
COPYR = ''
BGMF = {'dq': 'bgm/bgm_fantasy07.mp3', 'bio': 'bgm/bgm_cyber34.mp3'}
READ = R0 + [('RE:2', 'アールイーツー')]
D = 'img/2175540/s4.jpg|『ドラゴンクエストモンスターズ3』Steamストアページより　© ARMOR PROJECT/BIRD STUDIO/SQUARE ENIX'
D0 = 'img/3681610/s0.jpg|『ドラゴンクエストモンスターズ4』Steamストアページより　© ARMOR PROJECT/BIRD STUDIO/SQUARE ENIX'
B = 'img/883710/s2.jpg|『BIOHAZARD RE:2』Steamストアページより　© CAPCOM'
L = [
['M','', 'ドラクエの世界って、遠くの町までどうやって行くの？', 'bgm:dq', 'chap:0|ドラクエ風の演出', f'img:{D0}'],
['Z','point', 'こうするのだ！ ルーラ！', 'fx:warp@e+0.05', 'seat:zoom@e+0.35', 'seat:bonk@e+0.65', 'seat:landing@e+1.8', 'fx:window@e+0.8@ずんだもんは/てんじょうに あたまを ぶつけた！', 'hold:2.7'],
['M','', '室内でやらない！', 'se:tsukkomi'],
['N','', 'おっと、スライムがあらわれた！', f'img:{D}', 'se:encount'],
['Z','point', 'くらえ、メラゾーマなのだ！', 'fx:fireball@e-0.6', 'seat:powerup@e-0.6', 'seat:fire@e+0.25', 'seat:bomb@e+0.7', 'fx:scorch@e+0.7', 'hold:1.9'],
['M','', '画面がこげたじゃない！', 'se:tsukkomi'],
['N','', '続いて、深夜のラクーンシティ。', 'bgm:bio', 'chap:0|バイオ風の演出', f'img:{B}'],
['M','', 'ねえ…！？ 後ろから、なにか来てない？', 'fx:zombies@0.2@4', 'seat:zombie1@0.4', 'seat:zombie2@1.9', 'hold:0.5'],
['Z','point', 'まかせるのだ！ 豆でっぽう、発射！', 'fx:gun@0.1', 'seat:gunready@0.1', 'fx:shot@e+0.1', 'seat:shot@e+0.1', 'fx:shot@e+0.6', 'seat:shot@e+0.6', 'fx:shot@e+1.1', 'seat:shot@e+1.1', 'seat:zombiedie@e+1.2', 'fx:pop@e+1.7@カチッ', 'seat:gunempty@e+1.7', 'hold:2.1'],
['Z','shock', '弾が…もうないのだ。', 'fx:gun_end@0'],
['M','', 'だから弾は残しなさいって言ったでしょ！', 'se:tsukkomi', 'fx:zombies_end@e+0.2', 'hold:0.6'],
]
