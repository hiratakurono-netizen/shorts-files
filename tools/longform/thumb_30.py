import os; os.environ.update(SCRIPT='script_30.py', WORK='work_30', BOARDS='boards_30', RANGE='0-0')
import render_hq as R, boards_30 as b
from boards_30 import *
C.FR = 80; g = furnace(.75); g = cv2.convertScaleAbs(g, alpha=.92)
blend(g, fire(2000, 1000), -40, 120)
for q in range(8): put(g, sheet(), 230 + 150 * q + 30 * math.sin(q * 3), 250 + 210 * math.sin(q * 2.2) * .8, 1.15, q * 47 + 12)
quad(g, cv2.resize(raw('mk3')[:, 200:1640], (900, 675)), [(1130, 60), (1960, -20), (1960, 1020), (1070, 960)], PK, 22)
put(g, txt('半年分', 'gothic', 330, YEL, INK, 50, (0, 0, 0)), 590, 330, 1, -5)
put(g, txt('捨てた', 'gothic', 330, WHITE, (190, 10, 40), 54, (0, 0, 0)), 640, 700, 1, -5)
put(g, txt('ダンガンロンパ誕生', 'gothic', 96, WHITE, INK, 22, (0, 0, 0)), 560, 965, 1, -3)
cv2.imwrite('thumb_30.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
