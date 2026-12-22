import json,importlib.util
sp=importlib.util.spec_from_file_location('s','script_persona.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
D=json.load(open('work_persona/voice_durs.json'));t=0;ch=[]
for r,d in zip(m.L,D):
    c=[x for x in r[3:] if x.startswith('chap:')]
    if c:
        n,ti=c[0][5:].split('|'); s=int(t); ch.append(f"{s//60}:{s%60:02d} "+(f'第{n}章 ' if n not in '06' else '')+ti)
    t+=(1.3 if c and not c[0].startswith('chap:0|') else 0)+d['dur']+.32+sum(float(x[5:]) for x in r[3:] if x.startswith('hold:'))
B='''# タイトル
「これがダメなら、もう開発できない」“ラスト1本”から3,000万本へ　ペルソナの30年

# 概要欄
「これがダメなら、もう開発はできない」。そう言われて作られた『ペルソナ3』。崖っぷちの“ラスト1本”から、シリーズ累計3,000万本、そして新作『ペルソナ6』へ。ペルソナシリーズの30年を、ずんだもんと四国めたんで振り返ります。

※物語の核心のネタバレはありません（作品の設定や序盤の紹介はあります）。
※公式発表・記事をもとに構成しています。発言は要旨です。
※プリン事件と「もうひとりのずんだもん」の話は創作です。
※ゲーム画像は、Steamの公式ストアページ、アトラス公式サイト、4Gamer.net掲載の公式画面を、解説のために使用しています。昔の作品の場面には、移植版・リメイク版の画像を使っている箇所があります。

%s

■参考
・電ファミニコゲーマー 橋野桂×副島成記×目黒将司 鼎談 https://news.denfaminicogamer.jp/kikakuthetower/261005y
・ゲームのはなし『ペルソナ3』と当時のアトラス（週刊ファミ通の座談会を紹介） https://gamestalk.net/persona3-atlus-game-development-crisis/
・電ファミニコゲーマー シリーズ30年の歩み https://news.denfaminicogamer.jp/news/260929f
・電ファミニコゲーマー シリーズ累計3,000万本 https://news.denfaminicogamer.jp/news/2606083l
・電ファミニコゲーマー『ペルソナ6』発表 https://news.denfaminicogamer.jp/news/260608d
・AUTOMATON『ペルソナ6』発表 https://automaton-media.com/articles/newsjp/20260608-448122/
・セガ『ペルソナ4 リバイバル』『ペルソナ6』Switch 2版 https://www.sega.co.jp/release/260910_1.html
・Saiga NAK The Game Awards 2026の映像 https://saiganak.com/ja/news/persona6-latest-trailer-dec2026/amp/
・AUTOMATON『ペルソナ3 リロード』100万本 https://automaton-media.com/articles/newsjp/20240208-281907/
・電ファミニコゲーマー『ペルソナ3 リロード』300万本 https://news.denfaminicogamer.jp/news/2606262m
・ファミ通『ペルソナ5』320万本・シリーズ1,110万本 https://www.famitsu.com/news/201912/03188234.html
・AUTOMATON『ペルソナ5』シリーズ1,000万本 https://automaton-media.com/articles/newsjp/20231215-276201/
・ファミ通『ペルソナ5』発表（2013年） https://www.famitsu.com/news/201311/24043696.html
・4Gamer シリーズ一覧 https://www.4gamer.net/games/272/G027222/20210916096/
・GAME Watch シリーズ30年 https://game.watch.impress.co.jp/docs/kikaku/2141189.html

■著作権表記
©ATLUS ©SEGA
ゲーム画像の権利は、株式会社アトラス・株式会社セガに帰属します。

■クレジット
VOICEVOX:ずんだもん
VOICEVOX:四国めたん
VOICEVOX:玄野武宏
VOICEVOX:青山龍星
立ち絵：坂本アヒル様（ずんだもん・四国めたん立ち絵素材）
音楽：魔王魂
効果音：効果音ラボ

#ペルソナ #ペルソナ6 #ずんだもん

# タグ
ペルソナ,ペルソナ6,P6,ペルソナ3,ペルソナ3 リロード,ペルソナ4,ペルソナ4 リバイバル,ペルソナ5,ペルソナ2,女神異聞録ペルソナ,アトラス,橋野桂,ゲーム史,ゲーム解説,ずんだもん,四国めたん,VOICEVOX
'''
open('ペルソナ_タイトル_概要欄_タグ.md','w').write(B%'\n'.join(ch)); print('\n'.join(ch),t+2)
