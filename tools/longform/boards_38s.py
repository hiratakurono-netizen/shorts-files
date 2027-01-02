# ダンガンロンパ「モノクマは、最初 人体模型だった」ショート（1/2）。ずんだもんで、2つの案をためす。モノクマは公式画像だけを使い、自分では描かない
from boards_28s import *
import boards_28s as b8
SX = 320; CRD = '画像：©Spike Chunsoft Co., Ltd.　※個人の非公式チャンネルです'; OWN = '※ずんだもんの改造は このチャンネルの自作です'
def note(g, s): put(g, txt(s, 'round', 26, (230, 230, 240), INK, 6), 20, 1885, ax=0)
def lab(t, col=(255, 222, 236), c2=(255, 196, 220)):  # 明るい背景（放射の帯）
    def mk():
        g = np.zeros((VH, VW, 3), np.uint8); g[:] = col[::-1]; yy, xx = np.mgrid[:VH, :VW]; a = np.arctan2(yy - 900, xx - 540); m = (np.floor((a + np.pi) / (np.pi / 12)) % 2 == 0); g[m] = c2[::-1]; return g
    return memo(('lab38', col, c2), mk).copy()
def insides():  # 開いた体の中：もちとえだまめ（自作・かわいく）
    def f(c):
        c.move_to(8, 20); c.line_to(150, 20); c.curve_to(196, 60, 206, 220, 176, 372); c.line_to(8, 372); c.close_path(); c.clip_preserve(); rgb(c, (255, 150, 176)); c.fill_preserve(); rgb(c, INK); c.set_line_width(14); c.stroke()
        c.move_to(16, 32); c.line_to(140, 32); c.curve_to(178, 70, 188, 220, 162, 360); c.line_to(16, 360); c.close_path(); fill(c, (255, 244, 224), 1, (226, 96, 130), 7)
        for y, w in ((110, 62), (186, 74), (262, 82)):  # ずんだもち
            c.save(); c.translate(90, y); c.scale(1, .52); c.arc(0, 0, w, 0, 7); c.restore(); fill(c, (252, 250, 240), 1, INK, 6); c.save(); c.translate(90, y - 12); c.scale(1, .46); c.arc(0, 0, w * .84, 0, 7); c.restore(); fill(c, (140, 206, 70), 1, (70, 120, 30), 4); [(c.arc(90 + dx * w, y - 14 + dy, 4, 0, 7), fill(c, (96, 156, 40))) for dx, dy in ((-.4, 2), (.1, -7), (.45, 4))]
        for x, y, r in ((40, 326, -.3), (128, 330, .25)): c.save(); c.translate(x, y); c.rotate(r); rrect(c, -34, -13, 68, 26, 13); fill(c, (120, 190, 56), 1, (50, 90, 20), 5); [(c.arc(q, 0, 8, 0, 7), fill(c, (176, 232, 100))) for q in (-18, 0, 18)]; c.restore()
    return shape('inside38', 212, 386, f)
def model(e, op):  # 右半分が開いた、ずんだもん模型
    a = spr('Z', e).copy()
    if op <= 0: return a
    w = insides(); k = min(1, op); hh, ww = w.shape[:2]; s = cv2.resize(w, (max(2, int(ww * .62 * k)), int(hh * .80)), interpolation=cv2.INTER_AREA); y0, x0 = 392, SX - 6; r = a[y0:y0 + s.shape[0], x0:x0 + s.shape[1]]; al = s[:, :, 3:] / 255.; r[:, :, :3] = (s[:, :, :3] * al + r[:, :, :3] * (1 - al)).astype(np.uint8); r[:, :, 3] = np.maximum(r[:, :, 3], s[:, :, 3]); return a
def split(eL, eR, k=1.):  # 左＝かわいい、右＝残酷（色を暗く。目だけ光らせる）
    L_, R_ = spr('Z', eL), C.RM.chara('Z', eR, 'c', 0); o = L_.copy(); r = R_[:, SX:].copy(); c = r[:, :, :3].astype(np.float32); lum = c.mean(2, keepdims=True); d = lum * np.array((.50, .20, .34)) + c * .10; hsv = cv2.cvtColor(r[:, :, :3], cv2.COLOR_BGR2HSV); eye = ((hsv[:, :, 0] > 18) & (hsv[:, :, 0] < 32) & (hsv[:, :, 1] > 150) & (hsv[:, :, 2] > 180)); eye[:225] = 0; eye[290:] = 0; eye = cv2.GaussianBlur(eye.astype(np.float32), (0, 0), 1)[:, :, None]; d = d * (1 - eye) + np.array((60, 220, 255)) * eye; r[:, :, :3] = np.clip(c * (1 - k) + d * k, 0, 255).astype(np.uint8); o[:, SX:] = r; cv2.line(o, (SX, 40), (SX, 1000), (30, 10, 20, 255), 4); return o
def tagl(g, s, x, y, q, col, px=76, rot=-3): im = txt(s, 'gothic', px, WHITE); w = im.shape[1] + 50; q > 0 and (put(g, shape(('tg', w, col), w, px + 44, lambda c: (poly(c, [(14, 6), (w - 4, 2), (w - 16, px + 38), (4, px + 42)]), fill(c, col, 1, INK, 8))), x, y, q, rot), put(g, im, x, y, q, rot))
def ctmae(t, ev, arg):  # つかみ
    a = E(ev, 'a'); g = court(t, .6, .6); speed(g, TS(), PK, .4, .5, .45); quad(g, cut('mk3', (.14, 0, .86, 1), 900, 760), [(70, 500), (1030, 420), (1000, 1210), (110, 1270)]); hdr(g, 'モノクマは 最初…', 1, WHITE, 116)
    if a >= 0: slam(g, txt('人体模型', 'gothic', 262, WHITE, (200, 10, 60), 40, (0, 0, 0)), VW / 2, 1080, P(a, 0, .22), -6)
    note(g, CRD); return g
def ctjin(t, ev, arg):  # ずんだもん模型
    o, b = E(ev, 'o'), E(ev, 'b'); it = cur(); g = lab(t); z = it['who'] == 'Z'; e = it['ex'] if z else ('normal' if o < 0 else 'shock'); p = back(P(o, 0, .3)) if o >= 0 else 0
    im = model(e, p); x, y, s = 560, 275, 1.06; put(g, im, x, y, s, 0, ay=0.)
    if o >= 0:
        bx, by = x + (SX + 70 - 342.5) * s, y
        for i, (tx, ty, gx, gy, w_) in enumerate(((845, 560, 96, 470, 'ずんだ'), (868, 800, 96, 560, 'もち'), (800, 1030, 90, 655, 'えだまめ'))): q = back(P(o, .45 + .3 * i, .22)); q > 0 and (cv2.line(g, (int(tx - 60), int(ty)), (int(x + (SX + gx - 342.5) * s), int(y + gy * s)), INK[::-1], 16, cv2.LINE_AA), cv2.line(g, (int(tx - 60), int(ty)), (int(x + (SX + gx - 342.5) * s), int(y + gy * s)), (255, 255, 255), 7, cv2.LINE_AA), tagl(g, w_, tx, ty, q, (90, 160, 40), 64, 0))
    stand(g, 'M', it['ex'] if not z else it['em'], 175, 900, .55)
    hdr(g, '最初の案 人体模型', 1, WHITE, 112)
    if b >= 0: cv2.convertScaleAbs(g, g, alpha=.72); slam(g, txt('ボツ！', 'gothic', 330, WHITE, (210, 16, 40), 54, (0, 0, 0)), VW / 2, 760, P(b, 0, .22), -12)
    note(g, OWN); return g
def ctkuro(t, ev, arg):  # クロとシロ
    a, b = E(ev, 'a'), E(ev, 'b'); g = np.zeros((VH, VW, 3), np.uint8); g[:] = (236, 236, 240); cv2.fillPoly(g, [np.int32([(600, 0), (VW, 0), (VW, VH), (480, VH)])], (30, 18, 24)); hdr(g, 'このゲームの 言葉', 1, YEL, 104)
    for e, x, sg, col, st, s1, s2 in ((a, 800, 0, WHITE, INK, 'クロ', '犯人'), (b, 285, 1, INK, WHITE, 'シロ', 'ほかの人')):
        if e < 0: continue
        q = back(P(e, 0, .25)); im = C.RM.chara('Z' if not sg else 'M', 'smug' if not sg else 'normal', 'c', 0).copy(); fl = cv2.findContours((im[:, :, 3] > 100).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]; al_ = im[:, :, 3].copy(); cv2.drawContours(al_, fl, -1, 255, -1); im[:, :, 3] = al_; sil = memo(('sil', sg), lambda: (lambda m: np.dstack([np.full((*m.shape, 3), 20 if not sg else 250, np.uint8), m]))(im[:, :, 3])); ed = memo(('sile', sg), lambda: (lambda m: np.dstack([np.full((*m.shape, 3), 240 if not sg else 30, np.uint8), cv2.dilate(m, np.ones((17, 17), np.uint8))]))(im[:, :, 3])); put(g, ed, x, 560, .62 * q, 0, ay=0.); put(g, sil, x, 560, .62 * q, 0, ay=0.); put(g, txt(s1, 'gothic', 230, col, st, 10), x, 410, q, -4); put(g, txt(s2, 'gothic', 84, (255, 70, 110) if not sg else (20, 110, 200), WHITE, 12), x, 1215, q, -3)
    return g
def ctchumon(t, ev, arg):  # 注文書
    a, b, c_ = (E(ev, k) for k in 'abc'); g = court(t, 1.6, .5); hdr(g, '作者の 注文', 1, YEL, 116)
    put(g, shape('kami', 900, 900, lambda c: (poly(c, [(14, 20), (886, 8), (880, 890), (22, 880)]), fill(c, (255, 252, 240), 1, INK, 12), [(c.move_to(70, y), c.line_to(830, y), rgb(c, (226, 210, 196)), c.set_line_width(4), c.stroke()) for y in range(280, 860, 140)], c.rectangle(330, 0, 240, 54), fill(c, PK, 1, INK, 8))), VW / 2, 800, 1, -2)
    put(g, txt('ご注文：クマ 1ぴき', 'round', 82, INK), VW / 2, 480, 1, -2)
    a >= 0 and put(g, txt('半分 白　半分 黒', 'gothic', 104, INK), VW / 2 + 6, 640, back(P(a, 0, .25)), -2)
    b >= 0 and tagl(g, '片方は かわいく', 500, 840, back(P(b, 0, .25)), (255, 120, 170), 92); c_ >= 0 and tagl(g, '片方は 残酷に', 580, 1030, back(P(c_, 0, .25)), (60, 20, 80), 92); note(g, '小高和剛さんの発言より・要旨（電ファミニコゲーマー 2026年10月）'); return g
def cthan(t, ev, arg):  # 半分ずつ
    h = E(ev, 'h'); ts = TS(); it = cur(); z = it['who'] == 'Z'; k = eo(P(h, 0, .5)) if h >= 0 else 0; g = lab(t)
    if k > 0: d = lab(t, (58, 20, 74), (84, 26, 92)); x0 = int(lerp(VW, 545, k)); g[:, x0:] = d[:, x0:]; cv2.line(g, (x0, 0), (x0, VH), INK[::-1], 14)
    x, y, s = 569, 285, 1.10; im = split(it['ex'] if z else 'happy', 'smug', 1.) if k > .6 else spr('Z', it['ex'] if z else 'normal'); put(g, im, x - .5, y, s, 0, ay=0.)
    if h >= 0: tagl(g, 'かわいい', 205, 1160, back(P(h, .55, .22)), (255, 120, 170), 84); tagl(g, 'ざんこく', 880, 1160, back(P(h, .8, .22)), (120, 20, 60), 84)
    hdr(g, '半分ずつに すると…', 1, WHITE, 112); note(g, OWN); return g
def ct5(t, ev, arg):  # 5分後
    a = E(ev, 'a'); g = court(t, 2.2, .5)
    if a < 0:
        v = max(0, 300 - int(300 * eio(P(t, .1, 1.3)))); hdr(g, '注文から…', 1, WHITE, 116); ptxt(g, word(f'{v // 60}:{v % 60:02d}', 320, YEL, (24, 6, 34), (255, 30, 90)), VW / 2, 760, 1, 0, 0, -4)
    else: speed(g, TS(), PK, .4, .5, .4); quad(g, cut('c16', (.46, .0, 1, .62), 980, 800), [(60, 360), (1030, 290), (1010, 1180), (90, 1240)]); hdr(g, '5分後に 完成！', back(P(a, 0, .22)), YEL, 124); note(g, '画像：©Spike Chunsoft Co., Ltd.　※しっぽなど 小さな直しは あとから')
    return g
def udon():
    return shape('udon', 460, 430, lambda c: (poly(c, [(40, 110), (420, 110), (370, 410), (90, 410)]), fill(c, (250, 250, 250), 1, INK, 13), poly(c, [(56, 180), (404, 180), (384, 320), (76, 320)]), fill(c, (226, 60, 50), 1, INK, 8), c.save(), c.translate(230, 110), c.scale(1, .26), c.arc(0, 0, 192, 0, 7), c.restore(), fill(c, (248, 236, 200), 1, INK, 12), [(c.move_to(90 + i * 46, 100), c.curve_to(120 + i * 46, 84, 130 + i * 40, 130, 160 + i * 42, 108), rgb(c, (255, 252, 240)), c.set_line_width(13), c.stroke()) for i in range(5)], c.save(), c.translate(250, 96), c.scale(1, .42), c.rectangle(-66, -52, 132, 104), c.restore(), fill(c, (226, 170, 90), 1, (140, 90, 30), 7)))
def ctudon(t, ev, arg):
    g = lab(t, (255, 240, 190), (255, 226, 150)); hdr(g, 'カップうどんと 同じ', back(P(t + .1, 0, .2)), YEL, 100); stand(g, 'Z', cur()['ex'] if cur()['who'] == 'Z' else 'happy', 690, 330, .98); u = udon(); put(g, u, 300, 1020, back(P(t, .1, .25)), -4); big(g, '5分', 300, 1068, back(P(t, .25, .22)), 130, WHITE, 'gothic', -4, (200, 30, 30), 16)
    for i in range(3): y = 790 - ((TS() * 70 + i * 60) % 180); cv2.ellipse(g, (int(230 + i * 70 + 12 * math.sin(TS() * 2 + i)), int(y)), (13, 34), 10, 0, 360, (255, 255, 255), -1, cv2.LINE_AA)
    note(g, '※うどんは自作の絵です'); return g
def ctq(t, ev, arg):
    g = lab(t); x0 = 540; g[:, x0:] = court(t, 2.6, .5)[:, x0:]; put(g, model('happy', 1), 262, 400, .78, 0, ay=0.); quad(g, cut('mk1', (.355, .17, .645, .97), 560, 860), [(572, 390), (1054, 370), (1054, 1120), (572, 1140)]); cv2.line(g, (540, 0), (540, VH), INK[::-1], 24); cv2.line(g, (540, 0), (540, VH), (255, 255, 255), 9); hdr(g, 'どっちが 好き？', back(P(t + .1, 0, .2)), YEL, 124)
    tagl(g, '人体模型', 268, 1230, back(P(t, .3, .25)), (210, 40, 90), 92); tagl(g, '白と黒', 812, 1230, back(P(t, .6, .25)), (40, 30, 50), 92); note(g, CRD); return g
def subk(g):  # 声の前の間も、字幕の帯は出したままにする
    it = cur()
    if it['text'] and TS() < it['vs'] - .1: band(g, 1395, 1657, 36, BLK, .95); stripes(g, 1657, 1685, 36, PK); band(g, 1329, 1395, 36, (110, 180, 60) if it['who'] == 'Z' else (225, 60, 140))
    sub(g)
def wrapb(f): return lambda t, ev, arg: (lambda g: (subk(g), g)[1])(np.ascontiguousarray(f(t, ev, arg)))
B = {k: wrapb(v) for k, v in list(globals().items()) if k[:2] == 'ct' and callable(v) and k in ('ctmae', 'ctjin', 'ctkuro', 'ctchumon', 'cthan', 'ct5', 'ctudon', 'ctq')}
