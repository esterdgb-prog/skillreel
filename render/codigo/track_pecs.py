"""Frame-by-frame tracking of the hand-drawn pec outlines on IMG_4828.
Tracks shirt features (logo, printed stripe, fabric folds, collar) with pyramidal Lucas-Kanade from the keyframe
forward and backward, fits one homography per pec (RANSAC) per frame, and saves the outlines for every frame.
-> det/IMG_4828_pecs.npz  (far: (N,K,2), near: (N,K,2))
"""
import numpy as np, cv2
from scipy.ndimage import gaussian_filter1d
from lib import S, W, H
from scenes import chaikin
from pecs_key import FAR, NEAR, KEY_FRAME

cap = cv2.VideoCapture(f"{S}/sdr/IMG_4828.mp4")
frames = []
while True:
    ok, fr = cap.read()
    if not ok:
        break
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY)
    g = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8)).apply(g)  # lift the faint fabric texture
    frames.append(g)
N = len(frames)
pm_small = np.load(f"{S}/det/IMG_4828.npz")["pmask"]

polys = {"far": chaikin(FAR), "near": chaikin(NEAR)}


def region_mask(poly, grow):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(poly).astype(np.int32)], 255)
    return cv2.dilate(m, np.ones((grow, grow), np.uint8))


def person(f):
    m = cv2.resize(pm_small[f], (W, H)) > 200
    return cv2.erode(m.astype(np.uint8) * 255, np.ones((25, 25), np.uint8))


LK = dict(winSize=(31, 31), maxLevel=4, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 0.01))


def detect(f, mask, n=300):
    p = cv2.goodFeaturesToTrack(frames[f], n, 0.003, 7, mask=mask, blockSize=7)
    return np.zeros((0, 2), np.float32) if p is None else p.reshape(-1, 2)


def track_one(name):
    poly = polys[name]
    key_mask = cv2.bitwise_and(region_mask(poly, 61), person(KEY_FRAME))
    out = {KEY_FRAME: np.eye(3)}
    for step in (1, -1):
        kp = detect(KEY_FRAME, key_mask)
        cp = kp.copy()
        Hc = np.eye(3)
        f = KEY_FRAME
        while 0 <= f + step < N:
            g = f + step
            nxt, st, _ = cv2.calcOpticalFlowPyrLK(frames[f], frames[g], cp.reshape(-1, 1, 2), None, **LK)
            back, st2, _ = cv2.calcOpticalFlowPyrLK(frames[g], frames[f], nxt, None, **LK)
            fb = np.linalg.norm(back.reshape(-1, 2) - cp, axis=1)
            ok = (st.ravel() == 1) & (st2.ravel() == 1) & (fb < 0.8)
            kp, cp = kp[ok], nxt.reshape(-1, 2)[ok]
            if len(kp) >= 8:
                Hn, inl = cv2.findHomography(kp, cp, cv2.RANSAC, 2.5)
                if Hn is not None:
                    Hc = Hn
                    inl = inl.ravel().astype(bool)
                    kp, cp = kp[inl], cp[inl]
            out[g] = Hc
            # re-seed: new features in the current frame inside the tracked region, mapped back to key coords
            if len(kp) < 120:
                wm = cv2.warpPerspective(key_mask, Hc, (W, H), flags=cv2.INTER_NEAREST)
                wm = cv2.bitwise_and(wm, person(g))
                newp = detect(g, wm, 250)
                if len(newp):
                    back_k = cv2.perspectiveTransform(newp.reshape(-1, 1, 2).astype(np.float64), np.linalg.inv(Hc)).reshape(-1, 2)
                    kp = np.vstack([kp, back_k.astype(np.float32)]); cp = np.vstack([cp, newp])
            f = g
    pts = np.stack([cv2.perspectiveTransform(poly.reshape(-1, 1, 2), out[f]).reshape(-1, 2) for f in range(N)])
    return gaussian_filter1d(pts, 0.8, axis=0, mode="nearest")


far = track_one("far"); near = track_one("near")
np.savez(f"{S}/det/IMG_4828_pecs.npz", far=far, near=near)
print("tracked", N, "frames")
