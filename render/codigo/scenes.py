"""Scene definitions: each scene maps local time -> rendered 1080x1920 BGR frame."""
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
from lib import *

L_SH, R_SH, L_EL, R_EL, L_WR, R_WR = 11, 12, 13, 14, 15, 16
L_HIP, R_HIP, L_KN, R_KN, L_AN, R_AN = 23, 24, 25, 26, 27, 28

_clips = {}


def clip(name):
    if name not in _clips:
        _clips[name] = Clip(name)
    return _clips[name]


class Scene:
    src = None; t_in = 0.0; dur = 1.0; speed = 1.0
    sfx = []  # list of (local_time, sound_name)

    def __init__(self):
        self.c = clip(self.src)

    def fidx(self, t):
        return (self.t_in + t * self.speed) * FPS

    def cam(self, t, f):
        return crop_affine(W / 2, H / 2, 1.0)

    def render(self, t):
        f = self.fidx(t)
        fi = int(round(f))
        fr = self.c.frame(fi)
        fr = self.paint(t, f, fr)
        M = self.cam(t, f)
        out = apply_cam(fr, M)
        return self.overlay(t, f, out, M)

    def paint(self, t, f, fr):
        return fr

    def overlay(self, t, f, out, M):
        return out

    # helpers
    def mid(self, f, a, b):
        return (self.c.P(f, a) + self.c.P(f, b)) / 2

    def torso(self, f):
        sm = self.mid(f, L_SH, R_SH); hm = self.mid(f, L_HIP, R_HIP)
        return sm, hm, np.linalg.norm(hm - sm)

    def smooth_center(self, fn, sigma=8):
        """precompute a heavily smoothed per-frame camera target over the scene's range."""
        f0 = int(self.fidx(0)); f1 = int(self.fidx(self.dur)) + 2
        pts = np.array([fn(f) for f in range(f0, f1)])
        pts = gaussian_filter1d(pts, sigma, axis=0, mode="nearest")
        self._cc = (f0, pts)

    def cc(self, f):
        f0, pts = self._cc
        i = int(np.clip(round(f) - f0, 0, len(pts) - 1))
        return pts[i]


PEC = np.array([(0.05, 0.06), (0.35, 0.03), (0.70, 0.04), (0.95, 0.10), (1.00, 0.20),
                (0.88, 0.31), (0.62, 0.37), (0.30, 0.37), (0.06, 0.32)])


STERNUM_K = 0.55


def chaikin(pts, it=3):
    for _ in range(it):
        q = 0.75 * pts + 0.25 * np.roll(pts, -1, 0)
        r = 0.25 * pts + 0.75 * np.roll(pts, -1, 0)
        pts = np.stack([q, r], 1).reshape(-1, 2)
    return pts


def pec_mask(sc, f, pm, scale=1.0):
    """two pectoral shapes laid out in torso coordinates (u: sternum->shoulder, v: down the torso)."""
    c = sc.c
    ls, rs = c.P(f, L_SH), c.P(f, R_SH)
    sm, hm, tl = sc.torso(f)
    down = (hm - sm) / (tl + 1e-6)
    # sternum: in a 3/4 view the shoulder midpoint lies off the real chest centre, so pull it along the
    # shoulder axis toward the mouth (no effect when facing the camera, where mouth ~ shoulder midpoint)
    axis = (rs - ls) / (np.linalg.norm(rs - ls) + 1e-6)
    mouth = (c.P(f, 9) + c.P(f, 10)) / 2
    st = sm + axis * np.dot(mouth - sm, axis) * STERNUM_K
    m = np.zeros((H, W), np.uint8)
    lens = [np.linalg.norm(ls - st), np.linalg.norm(rs - st)]
    for s, ln in zip((ls, rs), lens):
        u = (s - st) * 1.12 * (min(lens) / max(ln, 1e-6)) ** 0.25  # near-side pec doesn't stretch into the sleeve
        poly = np.array([st + u * x * scale + down * tl * (y * 0.80 * scale - 0.01) for x, y in PEC])
        poly = chaikin(poly)
        cv2.fillPoly(m, [np.round(poly * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
    m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 5)
    # keep forearms / hands / face off the chest paint
    occ = np.zeros((H, W), np.float32)
    for e, w_, i_ in ((L_EL, L_WR, 19), (R_EL, R_WR, 20)):
        occ = np.maximum(occ, capsule([c.P(f, e), c.P(f, w_), c.P(f, i_)], 0.17 * tl, blur=6))
    nose = c.P(f, 0)
    occ = np.maximum(occ, ellipse(nose, (0.16 * tl, 0.21 * tl), 0, blur=8))
    return m * pm * (1 - occ)


# ---------------------------------------------------------------- 1. side: upright -> lean
class S1Side(Scene):
    src = "IMG_4822"; t_in = 0.0; dur = 2.4
    T = (0.80, 1.20, 1.55)

    def __init__(self):
        super().__init__()
        c = self.c; fe = self.fidx(2.2)
        # front leg = ankle further forward (smaller x: he faces left)
        self.front = (L_HIP, L_KN, L_AN) if c.P(fe, L_AN)[0] < c.P(fe, R_AN)[0] else (R_HIP, R_KN, R_AN)
        self.rear_an = R_AN if self.front[2] == L_AN else L_AN
        self.smooth_center(lambda f: self.torso(f)[0] * 0.5 + self.torso(f)[1] * 0.5, 10)

    def cam(self, t, f):
        cx, cy = self.cc(f)
        return crop_affine(cx, cy + 120, lerp(1.10, 1.18, t / self.dur))

    def paint(self, t, f, fr):
        c = self.c
        pm = c.person_mask(f, fr)
        col, _ = state_color(t, *self.T)
        _, _, tl = self.torso(f)
        hp, kn, an = [c.P(f, k) for k in self.front]
        leg = capsule([hp + (kn - hp) * 0.22, kn, an], 0.46 * tl, blur=8) * pm
        leg *= np.clip(c.skin_mask(f) * 1.4, 0, 1)
        return paint(fr, leg, col)

    def overlay(self, t, f, out, M):
        c = self.c
        col, _ = state_color(t, *self.T)
        head = (c.P(f, 7) + c.P(f, 8)) / 2
        an = c.P(f, self.rear_an)
        d = an - head; head2 = head - d * 0.06
        polyline(out, [tp(M, head2), tp(M, an + d * 0.02)], darker(col, 0.9), 9, shadow=False)
        # curved arrow above the head pointing forward (left)
        hp = tp(M, c.P(f, 0))
        a = ease_out((t - 0.45) / 0.35)
        alpha = 1 - ease((t - 1.75) / 0.25)
        path = bezier(hp + [150, -150], hp + [10, -300], hp + [-150, -150])
        return arrow(out, path, a, alpha=alpha)


# ---------------------------------------------------------------- 2. back: shoulders up -> down
class S2Back(Scene):
    src = "IMG_4824"; t_in = 1.55; dur = 1.8
    T = (0.95, 1.08, 1.22)

    def __init__(self):
        super().__init__()
        self.smooth_center(lambda f: self.mid(f, L_SH, R_SH), 10)

    def cam(self, t, f):
        cx, cy = self.cc(f)
        return crop_affine(cx, cy + 260, lerp(1.06, 1.12, t / self.dur))

    def regions(self, f, pm):
        c = self.c
        ls, rs = c.P(f, L_SH), c.P(f, R_SH)
        sw = np.linalg.norm(ls - rs); sm = (ls + rs) / 2
        neck = sm + np.array([0, -0.06 * sw])
        m = np.zeros((H, W), np.float32)
        for s, e in ((ls, c.P(f, L_EL)), (rs, c.P(f, R_EL))):
            a = s + (neck - s) * 0.26
            b = s + (e - s) * 0.20
            m = np.maximum(m, capsule([a, s, b], 0.29 * sw, blur=10))
        pm = cv2.erode(pm, np.ones((7, 7), np.uint8))  # keep paint off the wall right above the shoulders
        return m * pm

    def paint(self, t, f, fr):
        pm = self.c.person_mask(f, fr)
        col, _ = state_color(t, *self.T)
        return paint(fr, self.regions(f, pm), col)

    def overlay(self, t, f, out, M):
        c = self.c
        sw = np.linalg.norm(c.P(f, L_SH) - c.P(f, R_SH)) * M[0, 0]
        a = ease_out((t - 0.12) / 0.25)
        bob = np.sin(t * 2 * np.pi * 2.2) * 6
        for s in (L_SH, R_SH):
            p = tp(M, c.P(f, s))
            top = p + [0, -0.40 * sw + bob]; bot = p + [0, -0.16 * sw + bob]
            out = arrow(out, np.array([top, bot]), a, thick=11, head=32)
        return out


# ---------------------------------------------------------------- 3. arm close-up: straight -> bent elbow
class S3Arm(Scene):
    src = "IMG_4827"; t_in = 0.0; dur = 2.2
    T = (0.65, 0.85, 1.05)

    def __init__(self):
        super().__init__()
        from colorref import ColorRefine
        self.cr = ColorRefine(self.c, [3, 15, 40, 60, 63])
        f0 = int(self.fidx(0)); f1 = int(self.fidx(self.dur)) + 2
        self.masks = {}
        geo = np.array([self.arm_geom(f) for f in range(f0, f1)])
        geo = gaussian_filter1d(geo, 1.8, axis=0, mode="nearest")
        self.geo = (f0, geo)

    def small_mask(self, f):
        fi = int(np.clip(round(f), 0, self.c.n - 1))
        if fi not in self.masks:
            fr = cv2.resize(self.c.frame(fi), (540, 960), interpolation=cv2.INTER_AREA)
            p = self.cr.prob(fr)
            gi = fi
            if self.c.pm[gi].astype(np.int32).sum() < 30000 * 255:  # pose missed: borrow nearest good frame's mask
                good = [g for g in range(self.c.n) if self.c.pm[g].astype(np.int32).sum() >= 30000 * 255]
                gi = min(good, key=lambda g: abs(g - fi))
            pmd = cv2.dilate((self.c.pm[gi] > 60).astype(np.uint8), np.ones((31, 31), np.uint8)).astype(np.float32)
            pmd = cv2.GaussianBlur(pmd, (0, 0), 5)
            self.masks[fi] = (np.clip((p - 0.35) / 0.3, 0, 1), np.clip((p - 0.35) / 0.3, 0, 1) * pmd)
        return self.masks[fi]

    def arm_geom(self, f):
        pcol, m = self.small_mask(f)
        h, w = m.shape
        hts = (pcol > 0.5).sum(0)
        torso_cols = np.flatnonzero(hts[: w // 2] > 0.30 * h)
        xt = int(torso_cols.max()) if len(torso_cols) else 60
        mb = cv2.morphologyEx((m > 0.5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
        cols = np.flatnonzero(mb.sum(0) > 0)
        xe = int(cols.max())
        xs = np.arange(xt + 6, xe - 2, 4)[::-1]
        tops, lens = [], []
        prev = None
        for x in xs:
            r = np.flatnonzero(mb[:, x])
            if len(r) == 0:
                tops.append(np.nan); lens.append(np.nan); continue
            runs = np.split(r, np.flatnonzero(np.diff(r) > 3) + 1)
            run = runs[0] if prev is None else min(runs, key=lambda q: abs(q[0] - prev))
            prev = run[0]; tops.append(run[0]); lens.append(len(run))
        xs = xs[::-1]; tops = np.array(tops[::-1], float); lens = np.array(lens[::-1], float)
        ok = ~np.isnan(tops)
        xs, tops, lens = xs[ok], tops[ok], lens[ok]
        n = len(xs)
        thick = float(np.median(lens[n // 3: 2 * n // 3])) if n > 6 else float(np.median(lens))
        ys = tops + np.minimum(lens, thick) / 2
        pts = np.stack([xs, ys], 1).astype(np.float64)
        pts[:, 1] = gaussian_filter1d(pts[:, 1], 2, mode="nearest")
        sh = pts[0]
        hand_len = 0.07 * w
        wr_i = int(np.clip(np.searchsorted(pts[:, 0], xe - hand_len), 1, len(pts) - 1))
        wr = pts[wr_i]
        seg = pts[: wr_i + 1]
        d = wr - sh; nn = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        dev = (seg - sh) @ nn
        k = int(np.argmax(np.abs(dev)))
        el = seg[k] if abs(dev[k]) > 0.022 * w else (sh + wr) / 2
        sx = W / w
        return np.concatenate([sh * sx, el * sx, wr * sx, [xt * sx, thick * sx]])

    def g(self, f):
        f0, geo = self.geo
        return geo[int(np.clip(round(f) - f0, 0, len(geo) - 1))]

    def cam(self, t, f):
        return crop_affine(W, H / 2 - 120, lerp(1.0, 1.12, ease(t / self.dur)))

    def paint(self, t, f, fr):
        _, m = self.small_mask(f)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
        m = cv2.ximgproc.guidedFilter(fr, m.astype(np.float32), 6, 60)
        m = np.clip((m - 0.4) / 0.3, 0, 1)
        g = self.g(f)
        ramp = np.clip((np.arange(W, dtype=np.float32) - (g[6] - 10)) / 22, 0, 1)[None, :]
        col, _ = state_color(t, *self.T)
        return paint(fr, m * ramp, col)

    def overlay(self, t, f, out, M):
        g = self.g(f)
        col, _ = state_color(t, *self.T)
        sh, el, wr = g[0:2], g[2:4], g[4:6]
        polyline(out, [tp(M, sh), tp(M, el), tp(M, wr)], darker(col, 0.62), 10, shadow=False)
        return out


# ---------------------------------------------------------------- 4. chest punch-in: slumped -> chest up, shoulders back
class S4Chest(Scene):
    src = "IMG_4828"; t_in = 0.0; dur = 2.3
    T = (0.90, 1.10, 1.35)
    mode = "chest"  # or "shoulder"

    def __init__(self):
        super().__init__()
        self.smooth_center(lambda f: self.mid(f, L_SH, R_SH) * 0.7 + self.torso(f)[1] * 0.3, 14)

    def cam(self, t, f):
        cx, cy = self.cc(f)
        return crop_affine(cx, cy, lerp(1.0, 1.08, ease(t / self.dur)))

    # ---- v4: chest painted as a full band ("top faixa") from one side of the torso to the other ----
    BAND_TOP, BAND_BOT = 0.10, 0.42   # in torso lengths below the shoulder line
    MEAS = (0.44, 0.60)               # rows (torso lengths below shoulders) used to read the torso's side edges

    def band_params(self, f):
        c = self.c
        fi = int(np.clip(round(f), 0, c.n - 1))
        pm = c.pm[fi] > 128
        h, w = pm.shape; sx = W / w
        ls, rs = c.P(f, L_SH) / sx, c.P(f, R_SH) / sx
        sm, hm = (ls + rs) / 2, (c.P(f, L_HIP) + c.P(f, R_HIP)) / 2 / sx
        tl = np.linalg.norm(hm - sm)
        ctr_x = lambda y: sm[0] + (hm[0] - sm[0]) * (y - sm[1]) / max(hm[1] - sm[1], 1e-6)
        ys, xl, xr = [], [], []
        for y in np.linspace(sm[1] + self.MEAS[0] * tl, sm[1] + self.MEAS[1] * tl, 14):
            yi = int(np.clip(y, 0, h - 1)); row = pm[yi]
            cx = int(np.clip(ctr_x(y), 0, w - 1))
            if not row[cx]:
                continue
            l = cx
            while l > 0 and row[l - 1]: l -= 1
            r = cx
            while r < w - 1 and row[r + 1]: r += 1
            ys.append(y); xl.append(l); xr.append(r)
        ys, xl, xr = map(np.array, (ys, xl, xr))
        al = np.polyfit(ys, xl, 1) if len(ys) > 3 else np.array([0, np.median(xl)])
        ar = np.polyfit(ys, xr, 1) if len(ys) > 3 else np.array([0, np.median(xr)])
        ang = np.arctan2(rs[1] - ls[1], rs[0] - ls[0])
        if abs(ang) > np.pi / 2:
            ang = ang - np.sign(ang) * np.pi
        ang = float(np.clip(ang, -np.radians(12), np.radians(12)))
        slope = np.tan(ang)
        y_top = sm[1] + self.BAND_TOP * tl; y_bot = sm[1] + self.BAND_BOT * tl
        flare = 0.015 * (np.polyval(ar, y_top) - np.polyval(al, y_top))
        pts = []
        for yc, side in ((y_top, "l"), (y_top, "r"), (y_bot, "r"), (y_bot, "l")):
            a = al if side == "l" else ar
            x = np.polyval(a, yc) + (-flare if side == "l" else flare)
            y = yc + (x - sm[0]) * slope
            pts += [x * sx, y * sx]
        return np.array(pts)

    def bp(self, f):
        if not hasattr(self, "_bp"):
            f0 = int(self.fidx(0)); f1 = int(self.fidx(self.dur)) + 2
            arr = np.array([self.band_params(g) for g in range(f0, f1)])
            self._bp = (f0, gaussian_filter1d(arr, 1.5, axis=0, mode="nearest"))
        f0, arr = self._bp
        return arr[int(np.clip(round(f) - f0, 0, len(arr) - 1))].reshape(4, 2)

    def region(self, f, fr):
        c = self.c
        pm = c.person_mask(f, fr)
        q = self.bp(f)
        m = np.zeros((H, W), np.uint8)
        cv2.fillPoly(m, [np.round(q * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
        m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 4)
        _, _, tl = self.torso(f)
        occ = ellipse(c.P(f, 0), (0.16 * tl, 0.21 * tl), 0, blur=8)  # beard never gets paint
        return m * pm * (1 - occ)

    def paint(self, t, f, fr):
        col, _ = state_color(t, *self.T)
        return paint(fr, self.region(f, fr), col)

    def overlay(self, t, f, out, M):
        c = self.c
        ls, rs = c.P(f, L_SH), c.P(f, R_SH)
        # he faces camera-left: the arrow rides over the far (camera-right) shoulder, front -> back
        s = rs if rs[0] > ls[0] else ls
        p = tp(M, s)
        a = ease_out((t - 0.55) / 0.45)
        alpha = 1 - ease((t - 1.95) / 0.3)
        path = bezier(p + [-210, 50], p + [-60, -250], p + [130, -110])
        return arrow(out, path, a, thick=14, head=40, alpha=alpha)


# ---------------------------------------------------------------- 5. 3/4 view: bent elbows -> extended (red/yellow/green)
class S5Front(Scene):
    src = "IMG_4831"; t_in = 0.95; dur = 2.6
    T = (0.95, 1.20, 1.45)

    def __init__(self):
        super().__init__()
        self.smooth_center(lambda f: self.torso(f)[1], 12)

    def cam(self, t, f):
        cx, cy = self.cc(f)
        return crop_affine(cx, cy - 40, lerp(1.06, 1.12, t / self.dur))

    def paint(self, t, f, fr):
        c = self.c
        pm = c.person_mask(f, fr)
        col, _ = state_color(t, *self.T)
        m = np.clip(c.skin_mask(f) * 1.3, 0, 1) * pm
        # nothing above the shoulder line (neck / face)
        ls, rs = c.P(f, L_SH), c.P(f, R_SH)
        sm, hm, tl = self.torso(f)
        d = rs - ls; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        if np.dot(hm - sm, n) < 0:
            n = -n
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        sd = (xx - ls[0]) * n[0] + (yy - ls[1]) * n[1]
        keep = np.clip((sd + 0.02 * tl) / 25, 0, 1)
        return paint(fr, m * keep, col)

    def overlay(self, t, f, out, M):
        c = self.c
        col, _ = state_color(t, *self.T)
        for a, b, d in ((L_SH, L_EL, L_WR), (R_SH, R_EL, R_WR)):
            polyline(out, [tp(M, c.P(f, a)), tp(M, c.P(f, b)), tp(M, c.P(f, d))], darker(col, 0.62), 9, shadow=False)
        return out


# ---------------------------------------------------------------- 6. front: chest working (green)
class S6Chest(Scene):
    src = "IMG_4832"; t_in = 0.0; dur = 2.6

    def __init__(self):
        super().__init__()
        self.smooth_center(lambda f: self.torso(f)[1], 14)

    def cam(self, t, f):
        cx, cy = self.cc(f)
        return crop_affine(cx, cy - 60, lerp(1.05, 1.12, t / self.dur))

    def paint(self, t, f, fr):
        return fr  # v2: this scene is shown clean, without paint


# ---------------------------------------------------------------- 7. pointing down + profile print page-flip
class S7Point(Scene):
    src = "IMG_4833"; t_in = 0.25; dur = 2.4
    FLIP_T = 0.30; FLIP_D = 0.32

    def __init__(self):
        super().__init__()
        img = cv2.imread(f"{S}/raw/IMG_4849.PNG")
        cw = 860
        ch = int(round(img.shape[0] * cw / img.shape[1]))
        card = cv2.resize(img, (cw, ch), interpolation=cv2.INTER_AREA)
        r = 34
        a = np.zeros((ch, cw), np.uint8)
        cv2.rectangle(a, (r, 0), (cw - r, ch), 255, -1); cv2.rectangle(a, (0, r), (cw, ch - r), 255, -1)
        for cx, cy in ((r, r), (cw - r, r), (r, ch - r), (cw - r, ch - r)):
            cv2.circle(a, (cx, cy), r, 255, -1, cv2.LINE_AA)
        self.card, self.ca = card, a
        self.cw, self.ch = cw, ch
        # Instagram reels safe zone: keep clear of top ~250px, bottom ~420px, right ~150px
        self.x0 = 70; self.y0 = 790

    def overlay(self, t, f, out, M):
        k = (t - self.FLIP_T) / self.FLIP_D
        if k <= 0:
            return out
        k = min(k, 1.0)
        e = ease_out(k)
        th = np.radians(88 * (1 - e))  # 88deg (edge-on) -> 0 (flat)
        fl = 1500.0
        cw, ch = self.cw, self.ch
        def proj(x, y):
            X = x * np.cos(th); Z = x * np.sin(th)
            s = fl / (fl + Z)
            return [self.x0 + X * s, self.y0 + ch / 2 + (y - ch / 2) * s]
        src = np.float32([[0, 0], [cw, 0], [cw, ch], [0, ch]])
        dst = np.float32([proj(0, 0), proj(cw, 0), proj(cw, ch), proj(0, ch)])
        Hm = cv2.getPerspectiveTransform(src, dst)
        shade = 0.55 + 0.45 * np.cos(th)
        card = np.clip(self.card.astype(np.float32) * shade, 0, 255).astype(np.uint8)
        warped = cv2.warpPerspective(card, Hm, (W, H), flags=cv2.INTER_LINEAR)
        wa = cv2.warpPerspective(self.ca, Hm, (W, H), flags=cv2.INTER_LINEAR).astype(np.float32) / 255
        # drop shadow grows as the page lands
        sh = cv2.GaussianBlur(wa, (0, 0), 18)
        sh = np.roll(sh, (14, 10), (0, 1)) * 0.45 * e
        o = out.astype(np.float32) * (1 - sh[..., None])
        o = o * (1 - wa[..., None]) + warped.astype(np.float32) * wa[..., None]
        return np.clip(o, 0, 255).astype(np.uint8)


SCENES = [S1Side, S2Back, S3Arm, S4Chest, S5Front, S6Chest, S7Point]
