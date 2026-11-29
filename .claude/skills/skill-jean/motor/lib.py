"""Shared engine: clip loading, smoothed landmarks, refined masks, painting, vector overlays, camera."""
import os
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d

S = os.environ.get("JEAN_WORK", os.path.abspath("jean-trabalho"))  # pasta de trabalho: raw/ sdr/ det/ models/ segs/ test/
W, H = 1080, 1920
FPS = 30

# BGR colors
RED = np.array([88, 52, 255], np.float32)  # hot pinkish red: pops on the red shirt
YEL = np.array([40, 225, 235], np.float32)
GRN = np.array([60, 255, 40], np.float32)
ARROW = (0, 225, 255)  # yellow BGR


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):  # smoothstep
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def ease_out(t):
    t = np.clip(t, 0, 1)
    return 1 - (1 - t) ** 3


def state_color(t, t_red_end, t_yel, t_grn):
    """red until t_red_end, blend to yellow at t_yel, to green at t_grn."""
    if t <= t_red_end:
        return RED.copy(), 0.0
    if t <= t_yel:
        k = ease((t - t_red_end) / (t_yel - t_red_end))
        return lerp(RED, YEL, k), 0.5 * k
    if t <= t_grn:
        k = ease((t - t_yel) / (t_grn - t_yel))
        return lerp(YEL, GRN, k), 0.5 + 0.5 * k
    return GRN.copy(), 1.0


class Clip:
    def __init__(self, name):
        self.name = name
        d = np.load(f"{S}/det/{name}.npz")
        lm = d["lm"].astype(np.float64)
        self.pm = d["pmask"]
        self.cls = d["cls"]
        self.n = len(lm)
        # interpolate missing, then gaussian smooth over time
        for k in range(33):
            for c in range(4):
                v = lm[:, k, c]
                ok = ~np.isnan(v)
                if ok.sum() == 0:
                    continue
                if (~ok).any():
                    v[~ok] = np.interp(np.flatnonzero(~ok), np.flatnonzero(ok), v[ok])
                lm[:, k, c] = gaussian_filter1d(v, 1.6, mode="nearest")
        self.lm = lm
        self.cap = cv2.VideoCapture(f"{S}/sdr/{name}.mp4")
        self._pos = -1

    def frame(self, f):
        f = int(np.clip(f, 0, self.n - 1))
        if f != self._pos + 1:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, f)
        ok, fr = self.cap.read()
        self._pos = f
        if not ok:
            raise RuntimeError(f"read fail {self.name} {f}")
        return fr

    def P(self, f, k):
        """landmark k at frame f in source pixels (float subframe allowed)."""
        f0 = int(np.clip(np.floor(f), 0, self.n - 1)); f1 = min(f0 + 1, self.n - 1); a = f - np.floor(f)
        p = self.lm[f0, k, :2] * (1 - a) + self.lm[f1, k, :2] * a
        return np.array([p[0] * W, p[1] * H])

    def person_mask(self, f, frame):
        """refined full-res soft person mask (float 0..1), temporally smoothed."""
        f = int(f)
        acc = np.zeros(self.pm.shape[1:], np.float32); ws = 0
        for df, w in ((-1, .25), (0, .5), (1, .25)):
            g = int(np.clip(f + df, 0, self.n - 1))
            acc += self.pm[g].astype(np.float32) * w; ws += w
        m = cv2.resize(acc / ws / 255.0, (W, H), interpolation=cv2.INTER_LINEAR)
        # kill spills onto background using the multiclass segmenter (non-background), slightly dilated
        nb = (self.cls[f] > 0).astype(np.uint8)
        nb = cv2.dilate(nb, np.ones((5, 5), np.uint8))
        nb = cv2.resize(nb.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
        nb = cv2.GaussianBlur(nb, (0, 0), 4)
        gate = np.clip(nb * 1.5, 0, 1)
        m = m * np.maximum(gate, np.clip((m - 0.75) / 0.15, 0, 1))  # confident pose-mask pixels are kept
        m = cv2.ximgproc.guidedFilter(frame, m.astype(np.float32), 6, 60)
        return np.clip((m - 0.45) / 0.25, 0, 1).astype(np.float32)

    def skin_mask(self, f):
        f = int(f)
        acc = np.zeros(self.cls.shape[1:], np.float32)
        for df, w in ((-1, .25), (0, .5), (1, .25)):
            g = int(np.clip(f + df, 0, self.n - 1))
            acc += (self.cls[g] == 2).astype(np.float32) * w
        m = cv2.resize(acc, (W, H), interpolation=cv2.INTER_LINEAR)
        return cv2.GaussianBlur(m, (0, 0), 2.0)


# ---------- region builders (source px, float masks) ----------

def capsule(pts, width, blur=6):
    m = np.zeros((H, W), np.uint8)
    pts = [tuple(np.round(p * 4).astype(int)) for p in pts]
    for a, b in zip(pts[:-1], pts[1:]):
        cv2.line(m, a, b, 255, int(width), cv2.LINE_AA, shift=2)
    for p in pts:
        cv2.circle(m, p, int(width * 2), 255, -1, cv2.LINE_AA, shift=2)
    m = m.astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), blur) if blur else m


def ellipse(center, axes, angle_deg, blur=10):
    m = np.zeros((H, W), np.uint8)
    c = tuple(np.round(np.asarray(center) * 4).astype(int)); ax = tuple(np.round(np.asarray(axes) * 4).astype(int))
    cv2.ellipse(m, c, ax, angle_deg, 0, 360, 255, -1, cv2.LINE_AA, shift=2)
    m = m.astype(np.float32) / 255
    return cv2.GaussianBlur(m, (0, 0), blur) if blur else m


# ---------- painting ----------

def paint(frame, mask, color, alpha=0.9, rim=True):
    """Recolor region keeping its shading (like the reference: saturated colour with muscle/fold shading)."""
    if mask.max() < 0.01:
        return frame
    fr = frame.astype(np.float32)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    sel = mask > 0.5
    mean = float(gray[sel].mean()) if sel.any() else 0.5
    g = gray / max(mean, 0.05)
    g = cv2.GaussianBlur(g, (0, 0), 1.0)
    shade = np.clip(0.80 * g ** 0.85, 0.25, 1.35)
    col = color[None, None, :] * shade[..., None]
    col += np.clip(shade - 1.0, 0, None)[..., None] * 160  # highlights go toward white
    col = np.clip(col, 0, 255)
    a = (mask * alpha)[..., None]
    out = fr * (1 - a) + col * a
    # light rim along the painted shape's edge so it reads even over a same-coloured shirt
    mb = (mask > 0.5).astype(np.uint8)
    if rim and mb.any():
        er = cv2.erode(mb, np.ones((5, 5), np.uint8))
        edge = cv2.GaussianBlur((mb - er).astype(np.float32), (0, 0), 1.6) * mask
        edge = np.clip(edge * 1.4, 0, 1)[..., None] * 0.5
        rc = np.clip(color * 0.45 + 255 * 0.55, 0, 255)[None, None, :]
        out = out * (1 - edge) + rc * edge
    return np.clip(out, 0, 255).astype(np.uint8)


# ---------- camera ----------

def crop_affine(cx, cy, z):
    cw, ch = W / z, H / z
    x0 = np.clip(cx - cw / 2, 0, W - cw); y0 = np.clip(cy - ch / 2, 0, H - ch)
    M = np.array([[z, 0, -x0 * z], [0, z, -y0 * z]], np.float32)
    return M


def apply_cam(img, M):
    if abs(M[0, 0] - 1) < 1e-4 and abs(M[0, 2]) < 1e-3 and abs(M[1, 2]) < 1e-3:
        return img
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def tp(M, p):
    p = np.asarray(p, np.float64)
    return np.array([M[0, 0] * p[0] + M[0, 2], M[1, 1] * p[1] + M[1, 2]])


# ---------- vector overlays (output px) ----------
SS = 4  # subpixel shift factor (shift=2)


def _ip(p):
    return tuple(np.round(np.asarray(p) * SS).astype(int))


def polyline(img, pts, color, thick, shadow=True):
    pts = [np.asarray(p) for p in pts]
    if shadow:
        for a, b in zip(pts[:-1], pts[1:]):
            cv2.line(img, _ip(a + 3), _ip(b + 3), (0, 0, 0), int(thick + 2), cv2.LINE_AA, shift=2)
    for a, b in zip(pts[:-1], pts[1:]):
        cv2.line(img, _ip(a), _ip(b), tuple(int(c) for c in color), int(thick), cv2.LINE_AA, shift=2)
    for p in pts:
        cv2.circle(img, _ip(p), int(thick * SS / 2), tuple(int(c) for c in color), -1, cv2.LINE_AA, shift=2)


def bezier(p0, p1, p2, n=40):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2


def arrow(img, path, progress, color=ARROW, thick=12, head=34, alpha=1.0):
    """Draw path (Nx2) up to `progress` (0..1) with arrowhead at the tip. Soft drop shadow."""
    if progress <= 0.02 or alpha <= 0:
        return img
    path = np.asarray(path, np.float64)
    seg = np.linalg.norm(np.diff(path, axis=0), axis=1); L = np.concatenate([[0], np.cumsum(seg)])
    tgt = L[-1] * min(progress, 1)
    k = np.searchsorted(L, tgt)
    pts = path[:k].tolist()
    if k < len(path) and k > 0:
        a = (tgt - L[k - 1]) / max(seg[k - 1], 1e-6)
        pts.append((path[k - 1] + (path[k] - path[k - 1]) * a).tolist())
    pts = np.array(pts)
    if len(pts) < 2:
        return img
    tip = pts[-1]; back = pts[max(0, len(pts) - 4)]
    d = tip - back; d = d / (np.linalg.norm(d) + 1e-6); nrm = np.array([-d[1], d[0]])
    hd = head * min(1, progress * 2.5)
    base = tip - d * hd * 0.9
    tri = np.array([tip + d * hd * 0.25, base + nrm * hd * 0.6, base - nrm * hd * 0.6])
    body = pts.copy(); body[-1] = base  # stop shaft under the head
    layer = img.copy()
    # shadow
    sh = np.zeros(img.shape[:2], np.uint8)
    cv2.polylines(sh, [np.round((body + 4) * SS).astype(np.int32)], False, 255, int(thick + 4), cv2.LINE_AA, shift=2)
    cv2.fillPoly(sh, [np.round((tri + 4) * SS).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
    sh = cv2.GaussianBlur(sh, (0, 0), 4).astype(np.float32) / 255 * 0.45
    layer = (layer.astype(np.float32) * (1 - sh[..., None])).astype(np.uint8)
    cv2.polylines(layer, [np.round(body * SS).astype(np.int32)], False, color, int(thick), cv2.LINE_AA, shift=2)
    cv2.circle(layer, _ip(body[0]), int(thick * SS / 2), color, -1, cv2.LINE_AA, shift=2)
    cv2.fillPoly(layer, [np.round(tri * SS).astype(np.int32)], color, cv2.LINE_AA, shift=2)
    if alpha >= 1:
        return layer
    return cv2.addWeighted(layer, alpha, img, 1 - alpha, 0)


def darker(color, k=0.72):
    return np.clip(np.asarray(color) * k, 0, 255)
