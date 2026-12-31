import os; os.environ.update(SCRIPT='script_37.py', WORK='work_37', BOARDS='boards_37', RANGE='0-0')
import render_hq as R, boards_37 as b
from boards_37 import *
C.FR = 80; a = cv2.imread('img/ut2/nin_00001253_10.jpg'); c = a[60:400, 340:600]; m = (c.max(2) < 60).astype(np.uint8); ff = np.zeros((c.shape[0] + 2, c.shape[1] + 2), np.uint8); q = (m * 255).copy()
cv2.floodFill(q, ff, (2, 2), 128); out = q == 128; lb, n = None, None
al = np.where(out, 0, 255).astype(np.uint8); al = cv2.morphologyEx(al, cv2.MORPH_CLOSE, cv2.getStructuringElement(2, (13, 13))); k, lab, st, _ = cv2.connectedComponentsWithStats(al); j = 1 + np.argmax(st[1:, 4]); al = np.where(lab == j, 255, 0).astype(np.uint8); x, y, w, h = st[j, :4]; c = c[y:y + h, x:x + w]; al = al[y:y + h, x:x + w]; print(w, h)
z = 940 / h; c = cv2.resize(c, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC); al = cv2.GaussianBlur(cv2.resize(al, None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC), (0, 0), 1.6); al = np.where(al > 128, 255, 0).astype(np.uint8); P_ = 50; c = cv2.copyMakeBorder(c, P_, P_, P_, P_, cv2.BORDER_CONSTANT); al = cv2.copyMakeBorder(al, P_, P_, P_, P_, cv2.BORDER_CONSTANT)
E1 = cv2.dilate(al, cv2.getStructuringElement(2, (17, 17))); E2 = cv2.dilate(al, cv2.getStructuringElement(2, (49, 49))); fl = lambda M: cv2.drawContours(np.zeros_like(M), cv2.findContours(M, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 255, -1); E1, E2 = fl(E1), fl(E2); o = np.zeros((*al.shape, 4), np.uint8); o[E2 > 0] = (*YL[::-1], 255); o[E1 > 0] = (0, 0, 0, 255); o[al > 0] = np.dstack([c, al])[al > 0]
bg = view(cv2.convertScaleAbs(cv2.imread('img/ut/391540_3.jpg'), alpha=1.0), W, H, .3, .25, 1.5); bg = cv2.GaussianBlur(bg, (0, 0), 14); g = cv2.addWeighted(bg, .75, np.full_like(bg, (150, 40, 120)), .45, 0); g = vig(g, .5)
put(g, o, 1500, 560, 1.)
def T(s, x, y, px, col, st, sw, rot=-3): put(g, txt(s, 'gothic', px, col, st, sw, (0, 0, 0)), x, y, 1, rot)
T('最初は…', 380, 130, 150, WHITE, (0, 0, 0), 30); T('倒すしか', 590, 370, 250, WHITE, (200, 10, 40), 46); T('なかった', 590, 640, 250, YEL, (0, 0, 0), 46)
def btn(s, x, y, sel, dead=0):
    w_, h_ = 540, 170; im = win(w_, h_, YL if sel else WHITE, 14, YL if sel else (0, 0, 0)).copy(); t_ = dtx(s, 98 if sel else 112, (24, 18, 10) if sel else ((214, 214, 226) if dead else WHITE), 6); over(im, t_, w_ / 2 - t_.shape[1] / 2 + (30 if sel else 0), h_ / 2 - t_.shape[0] / 2)
    if sel: m_ = mame(7); over(im, m_, 14, h_ / 2 - m_.shape[0] / 2)
    put(g, im, x, y)
btn('たたかう', 310, 920, 1); btn('にがす', 880, 920, 0, 1)
for col, lw in (((255, 255, 255), 34), ((40, 20, 235), 20)): cv2.line(g, (660, 985), (1100, 855), col, lw, cv2.LINE_AA)
cv2.imwrite('thumb_37.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
