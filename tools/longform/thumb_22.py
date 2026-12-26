from hqlib import *
import boards_22 as b, boards_os as o
g = b.panel('2/s0', (.0, .10, 1, 1), W, H, b.PK, 0)[:, :, :3].copy()
L_ = cv2.addWeighted(cv2.cvtColor(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR), .75, g, .1, 0); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(0, 0), (1130, 0), (930, H), (0, H)])], 255); g = np.where(m[:, :, None] > 0, dark(L_, .5), g); cv2.line(g, (1130, -10), (930, H + 10), YEL[::-1], 20, cv2.LINE_AA)
put(g, txt('作者が「おしまい」', 'gothic', 98, WHITE, INK, 26, (0, 0, 0)), 520, 130, 1, -3)
put(g, txt('と言ったのに', 'gothic', 98, WHITE, INK, 26, (0, 0, 0)), 470, 265, 1, -3)
put(g, txt('なぜまた', 'gothic', 170, YEL, INK, 36, (0, 0, 0)), 450, 510, 1, -4)
put(g, txt('『2』？', 'gothic', 330, (255, 70, 78), WHITE, 34, (0, 0, 0)), 500, 815, 1, -4)
put(g, txt('ダンガンロンパ', 'gothic', 104, WHITE, b.PK, 24, (0, 0, 0)), 1490, 110, 1, 3)
cv2.imwrite('サムネ_なぜまた2.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
