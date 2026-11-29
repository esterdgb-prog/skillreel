"""Run pose landmarks + person mask + multiclass (skin/clothes) segmentation on a clip.
Saves npz: lm (N,33,5) normalized x,y,z,vis,pres (nan if missing), pmask (N,H,W) uint8, cls (N,H,W) uint8
Usage: detect.py <video.mp4> <out.npz>
"""
import os
import sys, numpy as np, cv2, mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

S = os.environ.get("JEAN_WORK", os.path.abspath("jean-trabalho"))  # pasta de trabalho: raw/ sdr/ det/ models/ segs/ test/
src, out = sys.argv[1], sys.argv[2]
W, H = 540, 960

pose = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
    base_options=mpt.BaseOptions(model_asset_path=f"{S}/models/pose_landmarker_heavy.task"),
    running_mode=vision.RunningMode.VIDEO, output_segmentation_masks=True,
    min_pose_detection_confidence=0.3, min_pose_presence_confidence=0.3, min_tracking_confidence=0.3))
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=mpt.BaseOptions(model_asset_path=f"{S}/models/selfie_multiclass_256x256.tflite"),
    running_mode=vision.RunningMode.VIDEO, output_category_mask=True, output_confidence_masks=False))

cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS) or 30
lms, pms, cls = [], [], []
i = 0
while True:
    ok, fr = cap.read()
    if not ok:
        break
    small = cv2.resize(fr, (W, H), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
    img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    ts = int(i * 1000 / fps)
    r = pose.detect_for_video(img, ts)
    if r.pose_landmarks:
        lm = np.array([[p.x, p.y, p.z, p.visibility, p.presence] for p in r.pose_landmarks[0]], np.float32)
        m = r.segmentation_masks[0].numpy_view()
        m = (np.clip(m.squeeze(), 0, 1) * 255).astype(np.uint8)
        if m.shape != (H, W):
            m = cv2.resize(m, (W, H))
    else:
        lm = np.full((33, 5), np.nan, np.float32)
        m = np.zeros((H, W), np.uint8)
    s = seg.segment_for_video(img, ts)
    c = s.category_mask.numpy_view().squeeze().astype(np.uint8)
    if c.shape != (H, W):
        c = cv2.resize(c, (W, H), interpolation=cv2.INTER_NEAREST)
    lms.append(lm); pms.append(m); cls.append(c)
    i += 1
np.savez_compressed(out, lm=np.stack(lms), pmask=np.stack(pms), cls=np.stack(cls), fps=fps)
det = np.mean([not np.isnan(l[0, 0]) for l in lms])
print(src, "frames", i, "pose detected %.0f%%" % (det * 100))
