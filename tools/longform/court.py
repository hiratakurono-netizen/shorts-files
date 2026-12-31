# 学級裁判ふうの法廷（自作の3D描画）。円い証言台・カメラ移動・飛ぶ言葉・証拠の弾・カットイン。横 SZ=(1920,1080) と縦 (1080,1920) の両方で使う
from hqlib import *
SZ = [1920, 1080]; RM = None; FR = 0
PKN, LIM, GOLD, DEEP = (255, 60, 150), (150, 240, 70), (255, 206, 90), (22, 10, 34)
RS, RW, HW = 3.55, 9.2, 8.0
por = lambda: SZ[1] > SZ[0]
# ---------- カメラ ----------
class Cam:
    def __init__(s, pos, tgt, roll=0., zoom=1.):
        p = np.array(pos, float); z = np.array(tgt, float) - p; z /= np.linalg.norm(z); x = np.cross((0, 1, 0), z); x /= np.linalg.norm(x); y = np.cross(z, x)
        a = math.radians(roll); x, y = x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)
        s.p = p; s.R = np.array([x, -y, z]); s.W, s.H = SZ; s.f = (1000 if not por() else 1120) * zoom; s.roll = roll; s.yaw = math.atan2(z[0], z[2])
    def to(s, q): return s.R @ (np.asarray(q, float) - s.p)
    def pr(s, q):
        v = s.to(q); return s.W / 2 + s.f * v[0] / v[2], s.H / 2 + s.f * v[1] / v[2], v[2]
def warpquad(g, spr, pts, a=1.):  # 4点（左上から時計まわり）へ貼る
    q = np.float32(pts); X0, Y0 = np.floor(q.min(0)).astype(int); X1, Y1 = np.ceil(q.max(0)).astype(int); X0, Y0 = max(X0, 0), max(Y0, 0); X1, Y1 = min(X1, g.shape[1]), min(Y1, g.shape[0])
    if X1 - X0 < 2 or Y1 - Y0 < 2: return
    h, w = spr.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q - np.float32([X0, Y0])); s = spr if spr.shape[2] == 4 else np.dstack([spr, np.full((h, w), 255, np.uint8)])
    small = max(np.ptp(q[:, 0]) / w, np.ptp(q[:, 1]) / h) < .5
    if small: s = cv2.resize(s, (w // 2, h // 2), interpolation=cv2.INTER_AREA); M = M @ np.diag([w / (w // 2), h / (h // 2), 1])
    blend(g, cv2.warpPerspective(s, M, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR), X0, Y0, a)
# ---------- 部屋の絵 ----------
def scales(c, cx, cy, s, col, lw=10):  # 枝豆の天秤（自作の紋章）
    c.save(); c.translate(cx, cy); c.scale(s, s); rgb(c, col); c.set_line_width(lw); c.set_line_cap(1); c.move_to(0, -90); c.line_to(0, 80); c.move_to(-50, 86); c.line_to(50, 86); c.move_to(-90, -62); c.line_to(90, -62); c.stroke()
    for sg in (-1, 1): c.move_to(sg * 90, -62); c.line_to(sg * 90 - 34, 10); c.move_to(sg * 90, -62); c.line_to(sg * 90 + 34, 10); c.set_line_width(lw * .5); c.stroke(); c.arc(sg * 90, 8, 40, 0, math.pi); c.fill(); [(c.arc(sg * 90 + d, 2, 13, 0, 7), rgb(c, LIM), c.fill(), rgb(c, col)) for d in (-22, 0, 22)]
    c.arc(0, -96, 13, 0, 7); c.fill(); c.restore()
FT = 1536
def floor_tex():
    def mk():
        s, c = surf(FT, FT); rgb(c, (26, 12, 34)); c.paint(); c.translate(FT / 2, FT / 2); k = FT / 2 / RW; r_ = lambda m: m * k
        for ri, (a, b) in enumerate(((7.4, 9.2), (5.9, 7.4), (4.75, 5.9))):
            n = 48
            for i in range(n):
                a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; c.new_path(); c.arc(0, 0, r_(b), a0, a1); c.arc_negative(0, 0, r_(a), a1, a0); c.close_path(); rgb(c, (74, 22, 62) if (i + ri) % 2 else (24, 12, 32)); c.fill()
        c.arc(0, 0, r_(4.75), 0, 7); fill(c, (54, 26, 66), 1, GOLD, 5); c.arc(0, 0, r_(2.95), 0, 7); fill(c, (34, 14, 44), 1, PKN, 6)
        for i in range(16):
            a0 = math.pi * 2 * (i - .5) / 16; c.move_to(r_(2.95) * math.cos(a0), r_(2.95) * math.sin(a0)); c.line_to(r_(4.75) * math.cos(a0), r_(4.75) * math.sin(a0)); rgb(c, (20, 8, 28)); c.set_line_width(5); c.stroke()
        for i in range(32):
            if i % 2: a0, a1 = 2 * math.pi * i / 32, 2 * math.pi * (i + 1) / 32; c.new_path(); c.arc(0, 0, r_(2.8), a0, a1); c.arc_negative(0, 0, r_(1.7), a1, a0); c.close_path(); fill(c, (92, 24, 72))
        c.arc(0, 0, r_(1.6), 0, 7); fill(c, (24, 10, 32), 1, GOLD, 5); scales(c, 0, 0, 1.05, GOLD)
        a = arr(s)[:, :, :3]; y, x = np.mgrid[0:FT, 0:FT]; d = np.hypot(x - FT / 2, y - FT / 2) / k; l = np.clip(1.5 - d / 7.5, .22, 1.35)[:, :, None]; n = cv2.GaussianBlur(np.random.default_rng(3).normal(0, 1, (FT, FT)).astype(np.float32), (0, 0), 1.2)[:, :, None] * 5; return np.clip(a * l + n, 0, 255).astype(np.uint8)
    return memo('ctfloor', mk)
WTX, WTY = 3072, 640
def wall_tex():
    def mk():
        seg = WTX // 12; s, c = surf(seg, WTY); q = lambda m: WTY - m / HW * WTY  # 高さm→y
        rgb(c, (40, 16, 48)); c.paint()
        for i in range(0, seg, 32): c.rectangle(i, 0, 3, WTY); fill(c, (26, 8, 34))
        # 窓（ピンクの光）
        x0, x1 = 66, seg - 66; c.move_to(x0, q(1.7)); c.line_to(x0, q(5.0)); c.curve_to(x0, q(6.4), x1, q(6.4), x1, q(5.0)); c.line_to(x1, q(1.7)); c.close_path(); gr = cairo.LinearGradient(0, q(6.2), 0, q(1.7)); gr.add_color_stop_rgb(0, 1, .42, .72); gr.add_color_stop_rgb(1, .46, .06, .34); c.set_source(gr); c.fill_preserve(); rgb(c, GOLD); c.set_line_width(7); c.stroke()
        for x in (seg / 2 - 22, seg / 2 + 22): c.rectangle(x - 2, q(5.9), 4, q(1.7) - q(5.9)); fill(c, (60, 14, 52))
        for m in (2.7, 3.7, 4.7): c.rectangle(x0, q(m), x1 - x0, 4); fill(c, (60, 14, 52))
        scales(c, seg / 2, q(4.05), .34, (60, 14, 52), 12)
        # 赤いカーテン
        for sg, x in ((1, 40), (-1, seg - 40)):
            c.move_to(x - sg * 14, q(6.7)); c.line_to(x + sg * 66, q(6.7)); c.curve_to(x + sg * 60, q(4), x + sg * 10, q(3.2), x + sg * 16, q(1.4)); c.line_to(x - sg * 14, q(1.4)); c.close_path(); fill(c, (156, 18, 44), 1, (70, 6, 24), 4)
            for d in (4, 20, 38): c.move_to(x + sg * d, q(6.7)); c.curve_to(x + sg * d, q(4.4), x + sg * (d * .3), q(3.2), x + sg * (d * .25), q(1.5)); rgb(c, (92, 8, 30)); c.set_line_width(4); c.stroke()
        c.rectangle(0, q(6.95), seg, q(6.6) - q(6.95)); fill(c, (128, 14, 40)); [(c.arc(i * seg / 6 + seg / 12, q(6.6), seg / 12, 0, math.pi), fill(c, (170, 24, 52), 1, GOLD, 3)) for i in range(6)]
        # 柱と腰板
        for x in (0, seg): c.rectangle(x - 24, 0, 48, WTY); fill(c, (78, 40, 84)); c.rectangle(x - 9, 0, 6, WTY); fill(c, (124, 78, 128)); c.rectangle(x - 32, q(6.95), 64, 16); fill(c, GOLD); c.rectangle(x - 32, q(1.15), 64, 14); fill(c, GOLD)
        c.rectangle(0, q(1.05), seg, WTY); fill(c, (30, 12, 38)); c.rectangle(0, q(1.12), seg, 6); fill(c, GOLD)
        for i in range(4): rrect(c, 14 + i * seg / 4, q(.9), seg / 4 - 28, q(.15) - q(.9), 6); fill(c, (50, 22, 60), 1, (110, 50, 96), 3)
        a = arr(s)[:, :, :3]; a = np.tile(a, (1, 24, 1)); k = np.interp(np.linspace(HW, 0, WTY), [0, 1, 3, 5, 6.6, 8], [.5, .72, 1., 1.05, .6, .06])[:, None, None]; return np.clip(a * k, 0, 255).astype(np.uint8)
    return memo('ctwall', mk)
def room3d(cam):
    w, h = SZ; n = 8; gw, gh = w // n, h // n
    u, v = np.meshgrid((np.arange(gw) + .5) * n - .5 - w / 2, (np.arange(gh) + .5) * n - .5 - h / 2); d = np.stack([u / cam.f, v / cam.f, np.ones_like(u)], -1) @ cam.R; ox, oy, oz = cam.p
    A = d[..., 0] ** 2 + d[..., 2] ** 2 + 1e-9; B = ox * d[..., 0] + oz * d[..., 2]; C = ox * ox + oz * oz - RW * RW; t = (-B + np.sqrt(np.maximum(B * B - A * C, 0))) / A
    yw = np.clip(oy + t * d[..., 1], -60, 60); th = np.arctan2(ox + t * d[..., 0], oz + t * d[..., 2]); y0 = cam.yaw % (2 * math.pi); rel = (th - cam.yaw + math.pi) % (2 * math.pi) - math.pi
    mx = ((y0 + rel + math.pi) / (2 * math.pi) * WTX).astype(np.float32); my = ((1 - yw / HW) * WTY).astype(np.float32); mx, my = cv2.resize(mx, (w, h)), cv2.resize(my, (w, h))
    g = cv2.remap(wall_tex(), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(20, 4, 12))
    k = FT / 2 / RW; T2 = np.array([[1 / k, 0, -RW], [0, 0, 0], [0, 1 / k, -RW], [0, 0, 1]]); K = np.array([[cam.f, 0, w / 2], [0, cam.f, h / 2], [0, 0, 1.]]); Hm = K @ np.hstack([cam.R, (-cam.R @ cam.p)[:, None]]) @ T2
    fl = cv2.warpPerspective(floor_tex(), Hm, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(20, 8, 14)); m = np.clip((my - WTY) * 1.2 + .5, 0, 1); m8 = (m * 255).astype(np.uint8); m3 = cv2.merge([m8] * 3); return cv2.add(cv2.multiply(fl, m3, scale=1 / 255.), cv2.multiply(g, 255 - m3, scale=1 / 255.))
# ---------- 証言台 ----------
def front_tex(kind):
    def f(c):
        rgb(c, (76, 24, 44)); c.paint(); gr = cairo.LinearGradient(0, 0, 0, 420); gr.add_color_stop_rgba(0, 1, .8, .9, .20); gr.add_color_stop_rgba(1, 0, 0, 0, .5); c.set_source(gr); c.paint(); c.rectangle(6, 6, 408, 408); rgb(c, (22, 6, 20)); c.set_line_width(12); c.stroke(); c.rectangle(0, 0, 420, 40); fill(c, (118, 44, 66)); c.rectangle(0, 38, 420, 7); fill(c, GOLD)
        rrect(c, 46, 82, 328, 296, 18); fill(c, (44, 12, 34), 1, GOLD, 7)
        if kind == 'Z':  # 枝豆
            c.save(); c.translate(210, 230); c.rotate(-.5); c.scale(1.25, 1.25); c.move_to(-110, 0); c.curve_to(-70, -58, 70, -58, 110, 0); c.curve_to(70, 58, -70, 58, -110, 0); fill(c, (96, 170, 50), 1, (30, 60, 20), 8); [(c.arc(x, 0, 26, 0, 7), fill(c, LIM, 1, (60, 120, 30), 5)) for x in (-54, 0, 54)]; c.restore()
        elif kind == 'M':  # リボン
            c.save(); c.translate(210, 226)
            for sg in (-1, 1): c.move_to(0, 0); c.curve_to(sg * 40, -90, sg * 130, -90, sg * 124, 0); c.curve_to(sg * 130, 80, sg * 40, 80, 0, 0); fill(c, (240, 90, 170), 1, (90, 14, 60), 8)
            c.arc(0, 0, 28, 0, 7); fill(c, (255, 150, 210), 1, (90, 14, 60), 8); c.restore()
        else: scales(c, 210, 236, 1.0, (150, 96, 92), 11)
    return shape(('ctf', kind), 420, 420, f)[:, :, :3]
def quadfill(g, cam, P4, col, ol=(16, 4, 16)):
    v = [cam.to(p) for p in P4]
    if min(q[2] for q in v) < .12: return
    q = np.int32([[(cam.W / 2 + cam.f * a / c) * 16, (cam.H / 2 + cam.f * b / c) * 16] for a, b, c in v]); cv2.fillConvexPoly(g, q, col[::-1], cv2.LINE_AA, 4); cv2.polylines(g, [q], True, ol[::-1], 2, cv2.LINE_AA, 4)
def stand(g, cam, i, kind):
    a = 2 * math.pi * i / 16; n = np.array([math.sin(a), 0, math.cos(a)]); s = np.array([math.cos(a), 0, -math.sin(a)]); up = np.array([0, 1., 0]); h0, h1 = 0, 1.02; r0, r1 = RS - .28, RS + .12; w0, w1 = .5, .56
    A, B, C, D = n * r0 - s * w0, n * r0 + s * w0, n * r1 + s * w1, n * r1 - s * w1; T = lambda p, h: p + up * h; face = np.dot(cam.p - n * r0, -n)
    if np.dot(cam.p - D, -s) > 0: quadfill(g, cam, [T(A, h1), T(D, h1), T(D, h0), T(A, h0)], (60, 16, 36))
    if np.dot(cam.p - C, s) > 0: quadfill(g, cam, [T(B, h1), T(C, h1), T(C, h0), T(B, h0)], (52, 14, 32))
    if cam.p[1] > h1: quadfill(g, cam, [T(A, h1), T(B, h1), T(C, h1), T(D, h1)], (150, 62, 84), GOLD)
    if face > 0:
        v = [cam.to(p) for p in (T(A, h1), T(B, h1), T(B, h0), T(A, h0))]
        if min(q[2] for q in v) > .12: warpquad(g, front_tex(kind), [(cam.W / 2 + cam.f * x / z, cam.H / 2 + cam.f * y / z) for x, y, z in v])
    else: quadfill(g, cam, [T(D, h1), T(C, h1), T(C, h0), T(D, h0)], (44, 12, 28))
# ---------- 人 ----------
def shadow_spr(k):  # ほかの席は、2人の影
    def mk():
        w, e = (('Z', 'normal'), ('M', 'secret'), ('Z', 'think'), ('M', 'normal'), ('Z', 'hip'))[k % 5]; a = RM.chara(w, e, 'c', 0); a = cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA); al = np.zeros_like(a[:, :, 3]); cv2.drawContours(al, cv2.findContours((a[:, :, 3] > 100).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 255, -1, cv2.LINE_AA); er = cv2.erode(al, np.ones((7, 7), np.uint8)); ed = cv2.subtract(al, er)[:, :, None] / 255.; b = np.empty_like(a); b[:, :, 3] = al; b[:, :, :3] = (np.array((46, 14, 30)) * (1 - ed) + np.array((190, 60, 230)) * ed).astype(np.uint8); return b
    return memo(('ctsh', k % 5), mk)
PZ, PM = 0, 8
def seat(i, r=RS + .42): a = 2 * math.pi * i / 16; return np.array([math.sin(a) * r, 0, math.cos(a) * r])
def person3d(g, cam, i, spr, hgt, dy=0., dx=0., rot=0., sy=1.):
    p = seat(i); a = 2 * math.pi * i / 16; p = p + np.array([math.cos(a), 0, -math.sin(a)]) * dx + np.array([0, .22 + dy, 0]); v = cam.to(p); 
    if v[2] < .3: return
    x, y, z = cam.pr(p); s = cam.f * hgt / z / spr.shape[0]
    if abs(x - cam.W / 2) > cam.W and z > 1: return
    put(g, spr, x, y, s, cam.roll + rot, 1, 1, sy, ay=1.)
def speaker(w, e, ts, talk=1):
    m = RM.mouth[FR] if talk and RM.its[RM.idx[FR]]['who'] == w and RM.its[RM.idx[FR]]['vs'] <= ts < RM.its[RM.idx[FR]]['vs'] + RM.its[RM.idx[FR]]['dur'] else ('h' if e in ('panic', 'shock', 'scared') else 'c')
    b = int((RM.blinkZ if w == 'Z' else RM.blinkM)[FR]) if e != 'panic' else 0
    if m == 'c' or e in ('shock', 'scared'): pass
    bob = .018 * abs(math.sin(ts * 8.2)) if talk and m != 'c' else 0; return RM.chara(w, e, m, b), bob, 1 + .006 * math.sin(ts * 2.3)
def beam(g, cam, i, col, a):
    p = seat(i, RS + .3); top = cam.to(p * .75 + np.array([0, 7.6, 0])); lo = cam.to(p)
    if lo[2] < .4 or top[2] < .4: return
    q = lambda v: (cam.W / 2 + cam.f * v[0] / v[2], cam.H / 2 + cam.f * v[1] / v[2]); (x0, y0), (x1, y1) = q(top), q(lo); r = cam.f * .85 / lo[2]; r0 = cam.f * .22 / top[2]; k = 6; m = np.zeros((cam.H // k, cam.W // k, 3), np.uint8)
    cv2.fillConvexPoly(m, np.int32(np.array([[x0 - r0, y0], [x0 + r0, y0], [x1 + r, y1 + .2 * r], [x1 - r, y1 + .2 * r]]) / k), [int(c * a) for c in col[::-1]]); m = cv2.GaussianBlur(m, (0, 0), 14); m = cv2.multiply(m, memo(('ctbg', m.shape), lambda: cv2.merge([np.repeat(np.linspace(70, 255, m.shape[0]).astype(np.uint8)[:, None], m.shape[1], 1)] * 3)), scale=1 / 255.); g[:] = cv2.add(g, cv2.resize(m, (cam.W, cam.H)))
def dust(g, cam, ts):
    r = memo('ctdust', lambda: np.random.default_rng(8).uniform((-4, .3, -4, 0), (4, 4.5, 4, 6.28), (70, 4)))
    for x, y, z, p in r:
        v = cam.to((x + .15 * math.sin(ts * .5 + p), .3 + (y + ts * .12) % 4.2, z))
        if v[2] > .5: X, Y = cam.W / 2 + cam.f * v[0] / v[2], cam.H / 2 + cam.f * v[1] / v[2]; cv2.circle(g, (int(X * 8), int(Y * 8)), int(cam.f * .009 / v[2] * 8), (214, 170, 255), -1, cv2.LINE_AA, 3)
def court(cam, ts, ez='normal', em='normal', spot='Z', zk={}, mk_={}, light=1.):
    g = room3d(cam); it = []
    for i in range(16): d = np.linalg.norm(cam.p - seat(i, RS)); it.append((d, 1, i)); it.append((np.linalg.norm(cam.p - seat(i, RS + .42)), 0, i))
    beams = {'Z': (PZ, (90, 150, 60)), 'M': (PM, (170, 60, 130))}
    for d, k, i in sorted(it, reverse=True):
        kind = 'Z' if i == PZ else 'M' if i == PM else ''
        if not k and kind and kind == spot: beam(g, cam, i, beams[spot][1], .55 * light)
        if k: stand(g, cam, i, kind); continue
        if kind == 'Z': s, bob, sy = speaker('Z', ez, ts); person3d(g, cam, i, s, 1.62, zk.get('dy', 0) + bob, zk.get('dx', 0), zk.get('rot', 0), sy)
        elif kind == 'M': s, bob, sy = speaker('M', em, ts); person3d(g, cam, i, s, 1.74, mk_.get('dy', 0) + bob, mk_.get('dx', 0), mk_.get('rot', 0), sy)
        else: person3d(g, cam, i, shadow_spr(i), 1.62 if i % 5 in (0, 2, 4) else 1.72, .012 * math.sin(ts * 1.7 + i))
    dust(g, cam, ts); return g
def around(yaw, dist, h, look_h, lx=0., roll=0., zoom=1., orbit=0.):  # 席(yaw=角度)を、内側から見る
    a = yaw; n = np.array([math.sin(a), 0, math.cos(a)]); s = np.array([math.cos(a), 0, -math.sin(a)]); t = n * (RS + .42); o = math.radians(orbit); d = -n * math.cos(o) + s * math.sin(o); return Cam(t + d * dist + np.array([0, h, 0]) + s * lx * 0, t + np.array([0, look_h, 0]) + s * lx, roll, zoom)
# ---------- 飛ぶ言葉 ----------
def ptxt(g, s, cx, cy, sc, yaw=0., pitch=0., roll=0., a=1.):
    if a <= .01 or sc <= .01: return
    h, w = s.shape[:2]; ya, pi_, ro = map(math.radians, (yaw, pitch, roll)); F_ = 1700.; o = []
    for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        x, y = x * sc, y * sc; x, y = x * math.cos(ro) - y * math.sin(ro), x * math.sin(ro) + y * math.cos(ro); z = x * math.sin(ya); x = x * math.cos(ya); z += y * math.sin(pi_); y = y * math.cos(pi_); k = F_ / max(F_ + z, 200); o.append((cx + x * k, cy + y * k))
    warpquad(g, s, o, a)
def word(s, px, col=WHITE, st=(24, 6, 34), glow=None, fn='gothic'):
    def mk():
        t = txt(s, fn, px, col, st, int(px * .11), (0, 0, 0))
        if not glow: return t
        p = 50; o = cv2.copyMakeBorder(t, p, p, p, p, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); al = cv2.GaussianBlur(o[:, :, 3], (0, 0), 18); b = np.empty_like(o); b[:, :, :3] = glow[::-1]; b[:, :, 3] = cv2.convertScaleAbs(al, alpha=1.3); f = o[:, :, 3:].astype(np.float32) / 255; b[:, :, :3] = (o[:, :, :3] * f + b[:, :, :3] * (1 - f)).astype(np.uint8); b[:, :, 3] = np.maximum(b[:, :, 3], o[:, :, 3]); return b
    return memo(('ctw', s, px, col, st, glow, fn), mk)
def shards(key, spr, n=34):  # 文字を割った破片
    def mk():
        h, w = spr.shape[:2]; r = np.random.default_rng(4); c = r.uniform((0, 0), (w, h), (n, 2)).astype(np.float32); y, x = np.mgrid[0:h, 0:w]; lab = np.argmin((x[..., None] - c[:, 0]) ** 2 + (y[..., None] - c[:, 1]) ** 2, -1); o = []
        for i in range(n):
            m = lab == i; ys, xs = np.where(m & (spr[:, :, 3] > 8))
            if len(xs) < 40: continue
            a, b, u, v = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; q = spr[u:v, a:b].copy(); q[:, :, 3] = np.where(m[u:v, a:b], q[:, :, 3], 0); dx, dy = (a + b) / 2 - w / 2, (u + v) / 2 - h / 2; o.append((q, dx, dy, dx * 3.2 + r.uniform(-260, 260), dy * 3.4 + r.uniform(-420, 60), r.uniform(-420, 420), r.uniform(.8, 1.9)))
        return o
    return memo(('ctsd', key), mk)
def burst(g, sh, cx, cy, sc, t, roll=0):
    if t < 0 or t > 1.1: return
    for q, dx, dy, vx, vy, w, z in sh: put(g, q, cx + (dx + vx * t) * sc, cy + (dy + vy * t + 900 * t * t) * sc, sc * (1 + z * t * .9), roll + w * t, 1 - P(t, .7, .4))
# ---------- 弾・照準・カットイン ----------
def bullet():  # 証拠の弾（自作：枝豆色）
    def mk():
        def f(c):
            gr = cairo.LinearGradient(0, 20, 0, 280); [gr.add_color_stop_rgb(p, *[v / 255 for v in q]) for p, q in ((0, (60, 110, 30)), (.28, (226, 255, 170)), (.55, (120, 200, 60)), (1, (26, 60, 16)))]; c.rectangle(170, 24, 760, 252); c.set_source(gr); c.fill_preserve(); rgb(c, (16, 34, 10)); c.set_line_width(12); c.stroke()
            c.move_to(930, 24); c.curve_to(1120, 30, 1240, 100, 1286, 150); c.curve_to(1240, 200, 1120, 270, 930, 276); c.close_path(); gr = cairo.LinearGradient(0, 20, 0, 280); [gr.add_color_stop_rgb(p, *[v / 255 for v in q]) for p, q in ((0, (150, 110, 30)), (.3, (255, 246, 190)), (.6, (240, 186, 60)), (1, (96, 56, 10)))]; c.set_source(gr); c.fill_preserve(); rgb(c, (40, 22, 4)); c.set_line_width(12); c.stroke()
            for x in (130, 196): c.rectangle(x, 14, 34, 272); fill(c, (240, 186, 60), 1, (40, 22, 4), 9)
            rrect(c, 262, 74, 620, 152, 24); fill(c, (18, 40, 12), .92, (226, 255, 170), 6)
        a = shape('ctbul', 1310, 300, f).copy(); q = a[:, :, :3].copy(); put(q, txt('証拠', 'gothic', 50, LIM), 350, 146); put(q, txt('1月14日 発売', 'gothic', 72, WHITE), 640, 146); a[:, :, :3] = q; return a
    return memo('ctbullet', mk)
def reticle(g, x, y, s, t, k):
    def f(c):
        c.translate(200, 200)
        for i in range(3): a = i * 2.094; c.new_path(); c.arc(0, 0, 160, a, a + 1.4); rgb(c, INK); c.set_line_width(28); c.stroke_preserve(); rgb(c, LIM); c.set_line_width(15); c.stroke()
        for i in range(4): a = i * math.pi / 2; c.move_to(70 * math.cos(a), 70 * math.sin(a)); c.line_to(118 * math.cos(a), 118 * math.sin(a)); rgb(c, INK); c.set_line_width(20); c.stroke_preserve(); rgb(c, WHITE); c.set_line_width(9); c.stroke()
    put(g, shape('ctret', 400, 400, f), x, y, s * (2.6 - 1.6 * eo(k)), 240 * (1 - eo(k)) + 30 * t, cl(k * 3))
def speed(g, ts, col, a, cx=.5, cy=.5, n=110):
    def mk(s):
        r = np.random.default_rng(s + 40); w, h = SZ[0] // 2, SZ[1] // 2; su, c = surf(w, h); c.translate(w * cx, h * cy); L = math.hypot(w, h)
        for i in range(n): q = r.uniform(0, 6.283); r0 = r.uniform(.30, .62) * L * .62; d = r.uniform(.004, .018); poly(c, [(r0 * math.cos(q), r0 * math.sin(q)), (L * math.cos(q - d), L * math.sin(q - d)), (L * math.cos(q + d), L * math.sin(q + d))]); fill(c, col)
        return cv2.resize(arr(su), (SZ[0], SZ[1]))
    s = 0 if CALM else int(ts * 15) % 4; blend(g, memo(('ctspd', s, col, cx, cy, n, tuple(SZ)), lambda: mk(s)), 0, 0, a * (.5 if CALM else 1))
def cutface(who, m):
    def mk():
        a = cv2.imread(f"hq/cut/{who}_{m}.png", -1); a = a[:900]; a = a[:, ::-1].copy() if who == 'met' else a; al = a[:, :, 3:] / 255.; c = np.dstack([(a[:, :, :3] * al).astype(np.uint8), a[:, :, 3]]); k = 2.1
        b = cv2.resize(c, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); bl = cv2.GaussianBlur(b, (0, 0), 2.2); b = cv2.addWeighted(b, 1.9, bl, -.9, 0); f = np.maximum(b[:, :, 3:].astype(np.float32), 1) / 255; b[:, :, :3] = np.clip(b[:, :, :3] / f, 0, 255); return b
    return memo(('ctcf', who, m), mk)
def cutin(t, ts, who, wds, c1, c2, tw, W0=None):  # 全画面カットイン。wds=[(文字, px, x, y, 時刻)]
    w, h = SZ; g = np.empty((h, w, 3), np.uint8); k = np.linspace(0, 1, h)[:, None, None]; g[:] = (np.array(c2[::-1]) * (1 - k) + np.array(DEEP[::-1]) * k).astype(np.uint8)
    speed(g, ts, c1, .85, .5, .42, 150); z = 1.22 - .16 * eo(P(t, 0, .22)) + .035 * t; e = eo(P(t, 0, .16)); m = RM.mouth[FR]; sp = cutface('met' if who == 'M' else 'zun', m); sg = -1 if who == 'M' else 1
    band = np.zeros((h, w), np.uint8); sl = (150 if not por() else 90) * -sg; hh = (.40 if not por() else .235) * h * e; cy = (.40 if not por() else .40) * h; cv2.fillConvexPoly(band, np.int32([[0, cy - hh + sl], [w, cy - hh - sl], [w, cy + hh - sl], [0, cy + hh + sl]]), 255, cv2.LINE_AA)
    f = np.empty_like(g); kk = np.linspace(0, 1, w)[None, :, None]; f[:] = (np.array(c1[::-1]) * (1 - .55 * kk) + np.array(c2[::-1]) * .55 * kk).astype(np.uint8); speed(f, ts + .5, WHITE, .5, .5, .5, 70)
    fx, fy = (.5, .30) if who == 'Z' else (.47, .26); sc = (.86 if not por() else .74) * z; off = sg * (1 - e) * 900; put(f, sp, w * (.40 if who == 'M' and not por() else .60 if not por() else .5) + off, cy - (90 if not por() else 20), sc, -3 * sg, 1, ax=.5, ay=(.33 if who == 'M' else .45))
    b3 = cv2.merge([band] * 3); g = cv2.add(cv2.multiply(f, b3, scale=1 / 255.), cv2.multiply(g, 255 - b3, scale=1 / 255.))
    for s_ in (-1, 1): cv2.line(g, (0, int(cy + s_ * hh + sl)), (w, int(cy + s_ * hh - sl)), WHITE[::-1], 16, cv2.LINE_AA); cv2.line(g, (0, int(cy + s_ * (hh + 26) + sl)), (w, int(cy + s_ * (hh + 26) - sl)), c1[::-1], 10, cv2.LINE_AA)
    sh = 0
    for s, px, x, y, a in wds:
        p = P(t, a, .13)
        if p > 0: j = (0 if CALM else 7) * math.exp(-5 * (t - a)) * math.sin(t * 90); slam(g, word(s, px, WHITE, (20, 4, 24), tw), x * w + j, y * h, p, -7 * (1 if who == 'M' else -1), 1.); sh += 26 * math.exp(-9 * (t - a - .1)) if t > a + .1 else 0
    sh *= .2 if CALM else 1
    if sh > .6: g = cv2.warpAffine(g, np.float32([[1.03, 0, -.015 * w + sh * math.sin(ts * 77)], [0, 1.03, -.015 * h + sh * .7 * math.sin(ts * 91)]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
    return g
def white(g, a): return g if a <= .01 else cv2.addWeighted(g, 1 - a, np.full_like(g, 255), a, 0)
def hud(g, ts, gidai='議題：『ダンガンロンパ2』の新作は、本当？'):
    w, h = SZ; s = 1 if not por() else .92
    def f(c): poly(c, [(0, 0), (430, 0), (390, 92), (0, 92)]); fill(c, (200, 16, 60)); poly(c, [(402, 0), (446, 0), (406, 92), (362, 92)]); fill(c, GOLD)
    y0 = 26 if not por() else 150; blend(g, shape('cthud', 460, 96, f), 0, y0); put(g, txt('学級裁判', 'mincho', 70, WHITE, (90, 0, 24), 5), 190, y0 + 46)
    put(g, txt(gidai, 'round', 34 if not por() else 40, WHITE, INK, 8), 474 if not por() else 16, y0 + 48 if not por() else y0 + 140, ax=0)
def mblur(fn, ts, spd, n=8):  # 速い動きは、とちゅうの絵を重ねる
    if spd < .5: return fn(ts)
    o = None
    for i in range(n): a = fn(ts - i / n / FPS * .8); o = a.astype(np.uint16) if o is None else o + a
    return (o // n).astype(np.uint8)
