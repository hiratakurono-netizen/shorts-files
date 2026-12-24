from hqlib import *
import boards_yw as b
g = b.night(0).copy(); a = b.im('jiba'); M = np.zeros((H, W), np.uint8); cv2.circle(M, (1430, 560), 900, 255, -1, cv2.LINE_AA); g = np.where(M[:, :, None] > 0, b.warm(0), g); cv2.circle(g, (1430, 560), 900, (255, 255, 255), 16, cv2.LINE_AA)
k = 1.72; X, Y = 1395, 935; put(g, a, X, Y, k); h, w = a.shape[:2]; ex, ey = X + (.77 - .5) * w * k, Y + (.075 - .5) * h * k
cv2.circle(g, (int(ex), int(ey)), 170, INK[::-1], 44, cv2.LINE_AA); cv2.circle(g, (int(ex), int(ey)), 170, RED[::-1], 28, cv2.LINE_AA)
put(g, txt('この耳、', 'gothic', 200, WHITE, INK, 34, (0, 0, 0)), 470, 200, 1, -4); put(g, txt('なぜ', 'gothic', 250, YEL, INK, 38, (0, 0, 0)), 420, 480, 1, -4); put(g, txt('欠けてる？', 'gothic', 176, (255, 84, 92), WHITE, 28, (0, 0, 0)), 475, 755, 1, -4)
put(g, txt('最初は、【不気味なネコ】だった', 'gothic', 88, WHITE, INK, 22), 720, 985, 1, 0)
cv2.imwrite('サムネ_ジバニャン.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
