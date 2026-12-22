# 四国めたん立ち絵PSD（坂本アヒル様）から表情差分（口開き o / 閉じ c）を書き出す
from psd_tools import PSDImage
P = PSDImage.open('met_zip/四国めたん立ち絵素材2.1/四国めたん立ち絵素材2.1.psd')
def find(path):
    cur = P
    for n in path.split('/'): cur = [x for x in cur if x.name == n][0]
    return cur
def radio(g, name):
    for x in find(g):
        if x.name.startswith('*'): x.visible = (x.name == name)
BASE = {'*白ロリ服/!右腕': '*普通', '*白ロリ服/!左腕': '*普通', '!顔色': '*普通2', '!眉': '*ごきげん',
        '!目': '*目セット', '!目/*目セット': '*普通白目', '!目/*目セット/!黒目': '*カメラ目線'}
EXPR = {  # name: (設定, 口開き, 口閉じ, 記号)
    'normal': ({}, '*▽', '*ほほえみ', None),
    'angry': ({'!眉': '*おこ', '*白ロリ服/!右腕': '*指差す'}, '*わあー', '*む', None),
    'shock': ({'!眉': '*こまり', '!目/*目セット': '*見開き白目'}, '*お', '*んー', '汗'),
    'trouble': ({'!眉': '*こまり', '*白ロリ服/!左腕': '*口元に指', '!目/*目セット/!黒目': '*目そらし'}, '*△', '*んー', None),
    'smile': ({'!目': '*目閉じ', '!眉': '*ごきげん'}, '*▽', '*ほほえみ', None),
}
for n, (cfg, mo, mc, mark) in EXPR.items():
    for m, mouth in (('o', mo), ('c', mc)):
        for x in find('記号など'): x.visible = False
        c = dict(BASE); c.update(cfg); c['!口'] = mouth
        # 目セットを使わない表情は、先に目セットの中身を戻してから切り替える
        for k in ['*白ロリ服/!右腕', '*白ロリ服/!左腕', '!顔色', '!眉', '!口', '!目/*目セット', '!目/*目セット/!黒目', '!目']:
            radio(k, c[k])
        if mark: find('記号など/' + mark).visible = True
        im = P.composite(force=True)
        im.save(f'met/{n}_{m}.png'); print(n, m, im.getbbox())
