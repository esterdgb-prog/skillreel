"""preview.py <SceneClass> t1 t2 ... [--mode=shoulder] -> test/pv_<Scene>.jpg"""
import sys, numpy as np, cv2
import scenes
from lib import S
name = sys.argv[1]
args = [a for a in sys.argv[2:] if not a.startswith("--")]
opts = dict(a[2:].split("=") for a in sys.argv[2:] if a.startswith("--"))
cls = getattr(scenes, name)
if "mode" in opts:
    cls.mode = opts["mode"]
sc = cls()
tiles = []
for t in map(float, args):
    im = sc.render(t)
    cv2.putText(im, f"{t:.2f}", (30, 90), 0, 2.5, (255, 255, 255), 6)
    tiles.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
tag = opts.get("tag", "")
cv2.imwrite(f"{S}/test/pv_{name}{tag}.jpg", np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 90])
