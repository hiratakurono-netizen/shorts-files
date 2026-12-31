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
SP = {'iken': (6, 1.02, .035, 1.75, 1.2, .8), 'hanron': (3, 1.1, .02, 1.6, 1.1, .8), 'quiet': (0, .92, -.045, .72, 1.12, 1.35), 'rage': (6, 1.1, .035, 1.6, 1.22, .75)}
HEAD2 = re.compile('(^|[。！？…])(さあ|でも|しかも|ところが|ただし|ちなみに|じゃあ|そして|まず|[ABC])$')
def flow(t):  # FLOW=1：1文を一息で読む。長い文だけ、意味の切れ目の「、」を1つ（とても長ければ2つ）残す
    o = ''
    for sen in re.split('(?<=[。！？…])(?=[^。！？…」])', t):
        cm = [j for j, c in enumerate(sen) if c == '、']; keep = {j for j in cm if HEAD2.search(sen[:j])}; st = max(keep, default=-1) + 1; n = len(sen) - st; body = [j for j in cm if j not in keep]
        def sc_(j, mid):
            p = sen[:j]; q = p.count('「') > p.count('」')
            return abs((j - st) / n - mid) + (.6 if q else 0) + (.5 if re.search('(もっと|とつぜん|とうとう|思いっきり|いちばん|今日は|の|長い|だれが|ぜんぶ)$', p) else 0) - (.12 if re.search('(から|ら|ど|り|て|で|し|とき|のに|けど|は)$', p) else 0)
        want = [] if n <= 21 else [.5] if n <= 40 else [.34, .67]
        for m_ in want:
            c = [j for j in body if j not in keep and 5 <= j - st <= n - 6]
            if c:
                j = min(c, key=lambda j: sc_(j, m_))
                if sc_(j, m_) < .42: keep.add(j)
        o += ''.join(c for j, c in enumerate(sen) if c != '、' or j in keep)
    return o
def reading(t):
    t = re.sub(r'[【】《》^]', '', t)
    if getattr(sc, 'FLOW', 0): t = flow(t)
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
    v = (v[0], round(v[1] * getattr(sc, 'SPD', 1), 4), *v[2:5], v[5] * getattr(sc, 'PZ', 1)); spk, sp, pit, into, vol, pz = v; rd = reading(text); key = json.dumps([getattr(sc, 'FLOW', 0), v, rd, getattr(sc, 'KFIX', []) if 'モノクマ' in rd or getattr(sc, 'FLOW', 0) else 0], ensure_ascii=False); f = f'{OUT}/{i:03d}'
    if not (os.path.exists(f + '.wav') and os.path.exists(f + '.json') and json.load(open(f + '.json'))['key'] == key):
        q = json.loads(api('audio_query', {'text': rd, 'speaker': spk}))
        ka = q['kana']
        for a, b in getattr(sc, 'KFIX', []): ka = ka.replace(a, b)
        if ka != q['kana']: q['accent_phrases'] = json.loads(api('accent_phrases', {'text': ka, 'speaker': spk, 'is_kana': 'true'})); q['kana'] = ka
        q.update(speedScale=sp, pitchScale=pit, intonationScale=into, volumeScale=vol, outputSamplingRate=48000, prePhonemeLength=.05, postPhonemeLength=.1)
        FL = getattr(sc, 'FLOW', 0); mk = re.findall('[、。！？…]+', (flow(re.sub(r'[【】《》^]', '', text)) if FL else '').rstrip('。！？…')); ps = [ap for ap in q['accent_phrases'] if ap['pause_mora']]
        for k, ap in enumerate(ps):
            L_ = ap['pause_mora']['vowel_length'] * pz
            if FL: kind = mk[k] if len(mk) == len(ps) else '。'; z_ = getattr(sc, 'PZ', 1); L_ = min(L_, .20 * z_) if kind == '、' else min(max(L_, .30 * z_), .42 * z_)  # 、=息つぎ 。…=文の切れ目
            ap['pause_mora']['vowel_length'] = max(.12, L_)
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
