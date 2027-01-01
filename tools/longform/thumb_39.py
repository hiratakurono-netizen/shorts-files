# 長尺のサムネ：公式キービジュアル（青い光の前の3人）＋「結末だけ 夢で見た」
import os; os.environ.update(SCRIPT='script_39.py', WORK='work_39', BOARDS='boards_39', RANGE='0-0')
import render_hq as R, boards_39 as b
from boards_39 import *
C.FR = 80
k = cv2.imread('img/dt/w_key-art.png', -1); a = k[:, :, 3:] / 255.; k = (k[:, :, :3] * a + np.array((30, 8, 20)) * (1 - a)).astype(np.uint8)
g = view(k, W, H, .5, .78, 1.0); g = np.ascontiguousarray(g); sh = np.zeros((H, W, 3), np.uint8); m = np.clip((np.mgrid[:H, :W][0] - 0) / 700., 0, 1)[:, :, None]; g = (g * (.55 + .45 * m)).astype(np.uint8)
def T(s, x, y, px, col, st, sw, rot=-3, lim=1840): i = txt(s, 'gothic', px, col, st, sw, (0, 0, 0)); put(g, i, x, y, min(1, lim / i.shape[1]), rot)
T('結末だけ', 620, 190, 290, WHITE, (20, 20, 90), 44); T('夢で見た', 700, 500, 330, YEL, (190, 20, 70), 50)
T('デルタルーン 誕生の話', 560, 960, 104, WHITE, (0, 0, 0), 26, 0, 1100)
z = R.chara('Z', 'shock', 'h', 0); e = cv2.copyMakeBorder(z, 30, 30, 30, 30, cv2.BORDER_CONSTANT); al = cv2.dilate(e[:, :, 3], cv2.getStructuringElement(2, (37, 37))); o = np.dstack([np.full((*al.shape, 3), 255, np.uint8), al]); put(g, o, 1600, 60, 1.25, 0, ay=0.); put(g, e, 1600, 60, 1.25, 0, ay=0.)
cv2.imwrite('thumb_39.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
