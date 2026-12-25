from hqlib import *
import boards_zero as b
g = b.scr('ban1', 0, .5, (.1, .5, 1.0, 1.0), blur=8)
f = b.panel('ban1', (.655, 0, .985, 1), 1130, 1080, b.REDZ, 0); g[:, W - 1130:] = f[:, :, :3]
sh = shape('shd', W, H, lambda c: (poly(c, [(0, 0), (1010, 0), (800, 1080), (0, 1080)]), fill(c, (10, 16, 44), .93), c.move_to(1010, -10), c.line_to(800, 1090), rgb(c, YEL), c.set_line_width(20), c.stroke())); blend(g, sh, 0, 0)
put(g, b.panel('ban1', (.42, 0, .68, 1), 330, 300, b.BLUE, 10), 640, 185, 1, -3)
put(g, txt('主人公', 'gothic', 92, WHITE, b.BLUE, 18), 240, 175, 1, -3)
put(g, txt('主人公に', 'gothic', 196, YEL, INK, 36, (0, 0, 0)), 480, 470, 1, -4)
put(g, txt('したかった', 'gothic', 176, (255, 70, 78), WHITE, 30, (0, 0, 0)), 495, 720, 1, -4)
put(g, txt('でも、会社に止められる', 'gothic', 74, WHITE, INK, 22), 470, 965, 1, 0)
put(g, txt('脇役', 'gothic', 120, WHITE, b.REDZ, 22, (0, 0, 0)), 1700, 130, 1, 5)
cv2.imwrite('サムネ_ゼロ.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
