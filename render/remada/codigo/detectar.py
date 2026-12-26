"""corpo + classes por quadro, uma metade por processo. uso: detectar.py <seg 0|1> <metade 0|1>"""
import sys,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
s,k=int(sys.argv[1]),int(sys.argv[2]);M='../w/models/'
FR=[(0,80),(80,182)][s];a,b=[[(0,921),(921,1920)],[(17,939),(939,1920)]][s][k]
F=np.load('F.npy',mmap_mode='r')
pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path=M+'pose_landmarker_heavy.task'),running_mode=V.RunningMode.VIDEO,output_segmentation_masks=True))
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=M+'selfie_multiclass_256x256.tflite'),running_mode=V.RunningMode.VIDEO,output_category_mask=False,output_confidence_masks=True))
LL,C,P=[],[],[]
for i,n in enumerate(range(*FR)):
    h=np.ascontiguousarray(F[n,a:b]);H,W=h.shape[:2];im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(h,cv2.COLOR_BGR2RGB));t=int(i*1000/30)
    p=pose.detect_for_video(im,t);c=np.stack([x.numpy_view().squeeze() for x in seg.segment_for_video(im,t).confidence_masks])
    if p.pose_landmarks: LL.append([[q.x*W,q.y*H,q.visibility] for q in p.pose_landmarks[0]]);P.append((p.segmentation_masks[0].numpy_view().squeeze()*255).astype(np.uint8))
    else: LL.append(np.full((33,3),np.nan));P.append(np.zeros((H,W),np.uint8))
    C.append((np.stack([cv2.resize(x,(W//2,H//2)) for x in c])*255).astype(np.uint8))
np.savez(f'd{s}{k}.npz',L=np.array(LL),C=np.stack(C),P=np.stack(P));print(s,k,len(LL),'falhas',int(np.isnan(np.array(LL)[:,0,0]).sum()),flush=True)
