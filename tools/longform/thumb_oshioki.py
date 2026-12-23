from hqlib import *
import boards_os as b
a = cv2.imread('img/567640/s2.jpg'); h, w = a.shape[:2]
z = 1.5; M = np.float32([[z, 0, W * .515 - z * w * .527], [0, z, H * .44 - z * h * .40]]); g = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); L = np.clip((700 - xx - (yy - 540) * .12) / 260, 0, 1)[..., None]; R = np.clip((xx - 1330 + (yy - 540) * .12) / 260, 0, 1)[..., None]
g = g * (1 - .93 * L) + np.array([14, 4, 40], np.float32) * .93 * L; g = g * (1 - .9 * R) + b.soft_bg(0).astype(np.float32) * .9 * R; g = np.clip(g, 0, 255).astype(np.uint8)
g = np.where(yy[..., None] > 760, (g * np.clip(1 - (yy[..., None] - 760) / 260, .12, 1)).astype(np.uint8), g)
put(g, txt('処^刑', 'mincho', 330, (240, 24, 44), (24, 0, 4), 18, (0, 0, 0), 1.02), 300, 400, 1, -4)
put(g, txt('お^し^お^き', 'pop', 215, ROSE, WHITE, 28, (180, 60, 110), .9), 1650, 440, .97, 3)
ar = shape('tar', 260, 190, lambda c: (poly(c, [(8, 62), (140, 62), (140, 8), (250, 95), (140, 182), (140, 128), (8, 128)]), fill(c, YEL, 1, INK, 14))); put(g, ar, 610, 470, .8, -6)
put(g, txt('変えたら、【もっと怖くなった】', 'gothic', 128, WHITE, INK, 24, (0, 0, 0)), W / 2, 930)
cv2.imwrite('サムネ_おしおき.jpg', cv2.resize(g, (1280, 720), interpolation=cv2.INTER_AREA), [1, 92])
