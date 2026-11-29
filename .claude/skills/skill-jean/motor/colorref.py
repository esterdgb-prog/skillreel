"""Per-clip colour model (hue/sat/val histogram ratio) to clean person-mask spills onto background."""
import numpy as np, cv2
from lib import S, W, H

class ColorRefine:
    def __init__(self, clip, train_frames):
        hp = np.zeros((30, 16, 8), np.float64); hb = np.zeros_like(hp)
        for f in train_frames:
            fr = cv2.resize(clip.frame(f), (540, 960), interpolation=cv2.INTER_AREA)
            q = self.quant(fr)
            m = clip.pm[f]
            fg = cv2.erode((m > 220).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
            bg = cv2.erode((m < 20).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
            np.add.at(hp, tuple(q[:, fg]), 1); np.add.at(hb, tuple(q[:, bg]), 1)
        hp = cv2.GaussianBlur((hp / hp.sum()).astype(np.float32).reshape(30, -1), (3, 3), 0).reshape(hp.shape)
        hb = cv2.GaussianBlur((hb / hb.sum()).astype(np.float32).reshape(30, -1), (3, 3), 0).reshape(hb.shape)
        self.p = hp / (hp + hb + 1e-7)

    @staticmethod
    def quant(fr):
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
        return np.stack([hsv[..., 0] // 6, hsv[..., 1] // 16, hsv[..., 2] // 32]).astype(np.intp)

    def prob(self, fr_small):
        q = self.quant(fr_small)
        p = self.p[q[0], q[1], q[2]].astype(np.float32)
        return cv2.GaussianBlur(p, (0, 0), 2)
