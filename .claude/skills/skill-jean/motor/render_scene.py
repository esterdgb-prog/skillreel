"""render_scene.py <index> -> segs/seg_<index>.mp4 (video only, 1080x1920@30)"""
import sys, subprocess, numpy as np
import scenes
from lib import S, W, H, FPS

i = int(sys.argv[1])
sc = scenes.SCENES[i]()
n = int(round(sc.dur * FPS))
out = f"{S}/segs/seg_{i}.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-crf", "10", "-preset", "medium", "-pix_fmt", "yuv420p", out],
                     stdin=subprocess.PIPE)
for k in range(n):
    fr = sc.render(k / FPS)
    p.stdin.write(np.ascontiguousarray(fr).tobytes())
p.stdin.close(); p.wait()
print("scene", i, type(sc).__name__, "frames", n)
