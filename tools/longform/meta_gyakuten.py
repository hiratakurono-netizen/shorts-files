from tl import tl
m,T,e=tl('script_gyakuten.py','work_gyakuten')
ch=[]
for r,(a,b) in zip(m.L,T):
    c=[x for x in r[3:] if x.startswith('chap:')]
    if c: n,ti=c[0][5:].split('|'); s=int(a-(0 if n=='0' else 1.3)); ch.append(f"{s//60}:{s%60:02d} "+(f'第{n}章 ' if n not in '06' else '')+ti)
B='''「弁護士は、やめたほうがええんちゃう？」。上司にそう止められた企画を、若手ばかりのたった7人で作ったのが『逆転裁判』でした。「チーム解散」の危機からシリーズ累計1,500万本、そして完全新作『逆転裁判：新章』へ。逆転裁判の25年を、ずんだもんと四国めたんで振り返ります。

※事件の真犯人など、物語の核心のネタバレはありません。
※公式発表・記事をもとに構成しています。発言は要旨です。
※ケーキ事件の裁判は創作です。
※新作が止まっていた理由については、公式の説明を確認できませんでした。
※ゲーム画像は、Steamの公式ストアページより、解説のために使用しています。昔の作品の場面には、移植版の画像を使っています。

%s

■参考
・ファミ通.com 巧舟氏インタビュー（2019年） https://www.famitsu.com/news/201902/23172333.html
・ファミ通.com 20周年 巧舟氏インタビュー（2021年） https://www.famitsu.com/news/202112/31240407.html
・ファミ通.com『逆転裁判4』巧舟氏インタビュー（2017年） https://www.famitsu.com/news/201712/04147243.html
・4Gamer 逆転裁判10周年 特別法廷レポート https://www.4gamer.net/games/146/G014688/20120129003/
・カプコン 完全新作 制作決定（プレスリリース） https://prtimes.com/main/html/rd/p/000006226.000013450.html
・Game*Spark 巧舟氏のメッセージ https://www.gamespark.jp/article/2026/12/11/176030.html
・Game*Spark 巧舟氏のX投稿 https://www.gamespark.jp/article/2026/12/11/176041.html
・Wikipedia 成歩堂龍一（声の担当） https://ja.wikipedia.org/wiki/成歩堂龍一
・逆転裁判シリーズ公式サイト https://www.ace-attorney.com/ja/

■著作権表記
©CAPCOM
ゲーム画像の権利は、株式会社カプコンに帰属します。

■クレジット
VOICEVOX:ずんだもん
VOICEVOX:四国めたん
VOICEVOX:玄野武宏
VOICEVOX:青山龍星
VOICEVOX:麒ヶ島宗麟
立ち絵：坂本アヒル様（ずんだもん・四国めたん立ち絵素材）
音楽：魔王魂
効果音：効果音ラボ

#逆転裁判 #逆転裁判新章 #ずんだもん'''%'\n'.join(ch)
open('desc_gyakuten.txt','w').write(B); print(B[:900]); print(len(B),e)
