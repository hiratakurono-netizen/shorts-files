# VOICEVOX（ローカル）で全セリフを合成し、work/voice/NNN.wav と work/timeline.json を作る
import json, os, re, sys, urllib.request, urllib.parse, wave, importlib.util
import numpy as np

spec = importlib.util.spec_from_file_location('sc', sys.argv[1] if len(sys.argv) > 1 else 'script_re.py')
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
L = sc.L
WK = os.environ.get('WORK', 'work')
OUT = f'{WK}/voice'; os.makedirs(OUT, exist_ok=True)
SPK = {'N': (11, 1.12), 'Z': (3, 1.18), 'M': (2, 1.15), 'Q': (13, 1.05), 'X': (7, 1.05), 'J': (53, 1.05)}
READ = [
    ('RE:ベロニカ', 'アールイー ベロニカ'), ('RE:2', 'アールイーツー'), ('RE:3', 'アールイースリー'), ('RE:4', 'アールイーフォー'),
    ('コード:ベロニカ', 'コード ベロニカ'), ('Xbox Series X|S', 'エックスボックス シリーズ エックス エス'),
    ('Xbox 360', 'エックスボックス サンロクマル'), ('Steam', 'スチーム'), ('HD版', 'エイチディーばん'),
    ('LAST ESCAPE', 'ラストエスケープ'), ('VGC', 'ブイジーシー'), ('EGM', 'イージーエム'),
    ('1億8300万本', 'いちおく はっせんさんびゃくまんぼん'), ('2027年秋', 'にせんにじゅうななねん あき'),
    ('ニンテンドースイッチ2', 'ニンテンドースイッチツー'), ('プレイステーション5', 'プレイステーションファイブ'),
    ('プレイステーション2', 'プレイステーションツー'), ('プレイステーション3', 'プレイステーションスリー'),
    ('『4』', 'フォー'), ('「4」', 'フォー'), ('「3」', 'スリー'), ('3が', 'スリーが'), ('3は', 'スリーは'),
    ('3として', 'スリーとして'), ('3。', 'スリー。'), ('3じゃないの', 'スリーじゃないの'), ('「3」は', 'スリーは'),
    ('バイオハザード3', 'バイオハザードスリー'), ('バイオハザード2', 'バイオハザードツー'), ('2のクレア', 'ツーのクレア'),
    ('2の続き', 'ツーの続き'), ('1から3まで', 'いちからさんまで'), ('2、3、4', 'ツー、スリー、フォー'),
    ('1、2、3、そして', 'ワン、ツー、スリー、そして'), ('4から入った', 'フォーから入った'),
    ('3発', 'さんぱつ'), ('3か月', 'さんかげつ'), ('3時間', 'さんじかん'), ('5時間', 'ごじかん'),
    ('26年', 'にじゅうろくねん'), ('ずんだもん', 'ずんだもん'), ('三上真司', 'みかみしんじ'), ('平林良章', 'ひらばやしよしあき'),
    ('愛憎', 'あいぞう'), ('上書き', 'うわがき'), ('資源', 'しげん'), ('詰み', 'つみ'), ('詰んだ', 'つんだ'),
]
def reading(t):
    t = re.sub(r'[【】《》^]', '', t)
    for a, b in getattr(sc, 'READ', []) + READ: t = t.replace(a, b)
    return t

def tts(text, spk, speed):
    q = urllib.request.urlopen(urllib.request.Request(
        'http://127.0.0.1:50021/audio_query?' + urllib.parse.urlencode({'text': text, 'speaker': spk}), method='POST')).read()
    j = json.loads(q); j['speedScale'] = speed; j['outputSamplingRate'] = 48000
    j['prePhonemeLength'] = 0.05; j['postPhonemeLength'] = 0.08
    if spk == 13: j['intonationScale'] = 1.1
    r = urllib.request.Request('http://127.0.0.1:50021/synthesis?speaker=%d' % spk, data=json.dumps(j).encode(),
                               headers={'Content-Type': 'application/json'})
    return urllib.request.urlopen(r).read()

tl = []
for i, row in enumerate(L):
    who, expr, text = row[0], row[1], row[2]
    f = f'{OUT}/{i:03d}.wav'
    rd = reading(text)
    key = f'{OUT}/{i:03d}.txt'
    if not (os.path.exists(f) and os.path.exists(key) and open(key).read() == f'{who}|{rd}'):
        open(f, 'wb').write(tts(rd, *SPK[who])); open(key, 'w').write(f'{who}|{rd}')
    with wave.open(f) as w: dur = w.getnframes() / w.getframerate()
    tl.append({'i': i, 'who': who, 'dur': dur})
    print(i, who, round(dur, 2), rd[:40], flush=True)
json.dump(tl, open(f'{WK}/voice_durs.json', 'w'), ensure_ascii=False)
print('total', round(sum(x['dur'] for x in tl), 1))
