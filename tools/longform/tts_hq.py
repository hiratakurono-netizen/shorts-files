# 高品質版の音声合成：表情ごとに声の種類・速さ・高さ・抑揚を変える。句読点の間も調整
import json, os, re, sys, urllib.request, urllib.parse, wave, importlib.util
spec = importlib.util.spec_from_file_location('sc', sys.argv[1]); sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
WK = os.environ['WORK']; OUT = f'{WK}/voice'; os.makedirs(OUT, exist_ok=True)
# (話者ID, 速さ, 高さ, 抑揚, 音量, 間の倍率)
V = {'A': (13, .92, -.04, .75, 1.15, 1.1), 'B': (8, 1.0, .03, 1.45, 1.0, .9), 'Q': (13, 1.0, -.01, 1.1, 1.05, 1.1), 'S': (16, .95, -.02, 1.0, 1.05, 1.1), 'N': (11, 1.1, 0, 1.1, 1, 1), 'E': (8, .9, -.035, .85, 1.05, 1.25),
     'Z': (3, 1.16, 0, 1.2, 1.0, .9), 'M': (2, 1.12, 0, 1.18, 1.05, .9)}
ZE = {'scared': (76, 1.08, -.01, 1.15, 1.15, 1.0), 'cry': (76, 1.14, 0, 1.4, 1.1, .9), 'sad': (3, 1.02, -.03, .95, 1.0, 1.1), 'panic': (3, 1.22, .02, 1.5, 1.05, .8), 'happy': (3, 1.18, .015, 1.4, 1.0, .85),
      'banzai': (3, 1.2, .02, 1.5, 1.05, .8), 'think': (3, 1.08, -.01, 1.1, 1.0, 1.0), 'smug': (3, 1.12, -.01, 1.3, 1.0, .9), 'laugh': (3, 1.2, .02, 1.5, 1.05, .8), 'jito': (7, 1.1, -.01, 1.0, 1.0, 1.0),
      'lie': (3, 1.2, .03, 1.4, 1.0, 1.0), 'shock': (3, 1.0, .02, 1.2, 1.0, 1.0), 'hip': (3, 1.14, 0, 1.25, 1.0, .9)}
ME = {'secret': (2, 1.05, -.02, 1.1, 1.05, 1.0), 'serious': (2, 1.06, -.035, 1.05, 1.05, 1.0), 'wow': (2, 1.14, .02, 1.4, 1.05, .85), 'angry': (6, 1.12, .02, 1.5, 1.2, .8), 'jito': (6, 1.0, -.03, .9, 1.05, 1.1),
      'sad': (2, 1.05, -.03, 1.0, 1.05, 1.0), 'smile': (2, 1.1, .01, 1.25, 1.05, .9), 'point': (2, 1.12, .005, 1.3, 1.07, .9)}
SP = {'quiet': (0, .92, -.045, .72, 1.12, 1.35), 'rage': (6, 1.1, .035, 1.6, 1.22, .75)}
def reading(t):
    t = re.sub(r'[【】《》^]', '', t)
    for a, b in sc.READ: t = t.replace(a, b)
    return re.sub(r'[「」『』]', '', t)
def api(path, q, body=None):
    r = urllib.request.Request('http://127.0.0.1:50021/%s?%s' % (path, urllib.parse.urlencode(q)), data=body, method='POST', headers={'Content-Type': 'application/json'})
    return urllib.request.urlopen(r).read()
have = {w['surface'].translate(str.maketrans({chr(0xFF01 + k): chr(0x21 + k) for k in range(94)})): 1 for w in json.loads(urllib.request.urlopen('http://127.0.0.1:50021/user_dict').read()).values()}
for su, pr, ac in getattr(sc, 'DICT', []):
    if su not in have: api('user_dict_word', {'surface': su, 'pronunciation': pr, 'accent_type': ac, 'priority': 9})
durs, rep = [], []
for i, row in enumerate(sc.L):
    who, ex, text = row[:3]
    pause = next((float(c[6:]) for c in row[3:] if c.startswith('pause:')), None)
    if who == 'T' or not text: durs.append({'i': i, 'who': who, 'dur': pause or 1.0, 'mora': []}); continue
    st = next((c[2:] for c in row[3:] if c.startswith('v:')), None)
    v = SP[st] if st else (ZE.get(ex) if who == 'Z' else ME.get(ex) if who == 'M' else None) or V[who]
    spk, sp, pit, into, vol, pz = v; rd = reading(text); key = json.dumps([v, rd, getattr(sc, 'KFIX', []) if 'モノクマ' in rd else 0], ensure_ascii=False); f = f'{OUT}/{i:03d}'
    if not (os.path.exists(f + '.wav') and os.path.exists(f + '.json') and json.load(open(f + '.json'))['key'] == key):
        q = json.loads(api('audio_query', {'text': rd, 'speaker': spk}))
        ka = q['kana']
        for a, b in getattr(sc, 'KFIX', []): ka = ka.replace(a, b)
        if ka != q['kana']: q['accent_phrases'] = json.loads(api('accent_phrases', {'text': ka, 'speaker': spk, 'is_kana': 'true'})); q['kana'] = ka
        q.update(speedScale=sp, pitchScale=pit, intonationScale=into, volumeScale=vol, outputSamplingRate=48000, prePhonemeLength=.05, postPhonemeLength=.1)
        for ap in q['accent_phrases']:
            if ap['pause_mora']: ap['pause_mora']['vowel_length'] = max(.12, ap['pause_mora']['vowel_length'] * pz)
        open(f + '.wav', 'wb').write(api('synthesis', {'speaker': spk}, json.dumps(q).encode()))
        t = .05; mora = []
        for ap in q['accent_phrases']:
            for m in ap['moras'] + ([ap['pause_mora']] if ap['pause_mora'] else []):
                c = m['consonant_length'] or 0; mora.append([round((t + c) / 1, 3), m['vowel'], m['text']]); t += c + m['vowel_length']
        json.dump({'key': key, 'kana': q['kana'], 'mora': [[round(a / sp, 3), b, c] for a, b, c in mora]}, open(f + '.json', 'w'), ensure_ascii=False)
    j = json.load(open(f + '.json'))
    with wave.open(f + '.wav') as w: d = w.getnframes() / w.getframerate()
    durs.append({'i': i, 'who': who, 'dur': d, 'mora': j['mora']}); rep.append(f"{i:3d} {who} {d:5.2f} {j['kana']}")
json.dump(durs, open(f'{WK}/durs.json', 'w'), ensure_ascii=False)
print('\n'.join(rep)); print('voice total', round(sum(x['dur'] for x in durs), 1))
