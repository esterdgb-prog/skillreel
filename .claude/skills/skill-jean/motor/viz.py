"""Debug viz: skeleton + person mask (cyan) + skin class (magenta) on sampled frames. viz.py clip t1 t2 ..."""
import os
import sys, numpy as np, cv2
S = os.environ.get("JEAN_WORK", os.path.abspath("jean-trabalho"))  # pasta de trabalho: raw/ sdr/ det/ models/ segs/ test/
b = sys.argv[1]; ts = [float(x) for x in sys.argv[2:]]
d = np.load(f"{S}/det/{b}.npz")
lm, pm, cl = d["lm"], d["pmask"], d["cls"]
cap = cv2.VideoCapture(f"{S}/sdr/{b}.mp4")
E = [(11,12),(11,13),(13,15),(12,14),(14,16),(11,23),(12,24),(23,24),(23,25),(25,27),(24,26),(26,28),(0,11),(0,12)]
tiles = []
for t in ts:
    f = int(round(t * 30)); cap.set(cv2.CAP_PROP_POS_FRAMES, f); ok, fr = cap.read()
    fr = cv2.resize(fr, (540, 960))
    ov = fr.copy()
    ov[pm[f] > 128] = (ov[pm[f] > 128] * 0.5 + np.array([255, 255, 0]) * 0.5).astype(np.uint8)
    sk = cl[f] == 2
    ov[sk] = (ov[sk] * 0.4 + np.array([255, 0, 255]) * 0.6).astype(np.uint8)
    L = lm[f]
    for a, c in E:
        if not np.isnan(L[a, 0]):
            pa = (int(L[a, 0] * 540), int(L[a, 1] * 960)); pc = (int(L[c, 0] * 540), int(L[c, 1] * 960))
            cv2.line(ov, pa, pc, (0, 255, 0) if a % 2 else (0, 0, 255), 3)
    for k in range(33):
        if not np.isnan(L[k, 0]):
            cv2.circle(ov, (int(L[k, 0] * 540), int(L[k, 1] * 960)), 4, (0, 255, 255), -1)
    cv2.putText(ov, f"{t:.2f}", (10, 40), 0, 1.2, (255, 255, 255), 3)
    tiles.append(ov)
img = np.hstack(tiles)
cv2.imwrite(f"{S}/test/viz_{b}.jpg", cv2.resize(img, (img.shape[1] // 2, img.shape[0] // 2)))
