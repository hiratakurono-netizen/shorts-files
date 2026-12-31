import os; os.environ.update(SCRIPT='script_31.py', WORK='work_31', BOARDS='boards_31', RANGE='0-0')
import render_hq as R, boards_31 as b
from boards_31 import *
C.FR = 80; g = np.empty((H, W, 3), np.uint8); a = S3.scene(W, H, [('r', 0)], 3., 0); p = S3.scene(W, H, [('p', 0)], 3., 0)
g[:, :960] = a[:, 480:1440]; g[:, 960:] = p[:, 480:1440]; m = cv2.convertScaleAbs(g[:, 960:], alpha=1.12); g[:, 960:] = m
cv2.line(g, (1000, -20), (920, 1100), INK[::-1], 44, cv2.LINE_AA); cv2.line(g, (1000, -20), (920, 1100), WHITE[::-1], 20, cv2.LINE_AA)
mk = cv2.resize(raw('mk3')[120:960, 200:1700], (700, 392)); quad(g, mk, [(1180, 640), (1930, 590), (1930, 1090), (1150, 1090)], PK, 18)
put(g, txt('赤', 'mincho', 420, WHITE, (90, 0, 10), 56, (0, 0, 0)), 430, 420, 1, -6)
put(g, cv2.resize(memo('bt', lambda: shape('btx', 520, 520, lambda c: (rgb(c, WHITE), c.set_line_width(104), c.move_to(70, 70), c.line_to(450, 450), c.move_to(450, 70), c.line_to(70, 450), c.stroke(), rgb(c, (255, 30, 50)), c.set_line_width(66), c.move_to(70, 70), c.line_to(450, 450), c.move_to(450, 70), c.line_to(70, 450), c.stroke()))), (300, 300)), 700, 590, 1)
put(g, txt('ピンク', 'gothic', 250, WHITE, (190, 0, 100), 46, (0, 0, 0)), 1440, 330, 1, -5)
band(g, 830, 1010, 40, BLK, .97, -10, 1180); stripes(g, 1010, 1040, 40, PK) if 0 else None; put(g, txt('血がピンクの 本当の理由', 'gothic', 84, YEL), 575, 898, 1, -1.2)
cv2.imwrite('thumb_31.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
