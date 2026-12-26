import sys,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
k=int(sys.argv[1]);F=np.load('F.npy',mmap_mode='r');I=np.array_split(np.arange(len(F)),4)[k];M='../w/models/'
pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path=M+'pose_landmarker_heavy.task'),running_mode=V.RunningMode.VIDEO))
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=M+'selfie_multiclass_256x256.tflite'),running_mode=V.RunningMode.VIDEO,output_confidence_masks=True))
L,P,R=[],[],[]
for j,n in enumerate(I):
    im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(np.ascontiguousarray(F[n,400:1120]),cv2.COLOR_BGR2RGB));t=int(j*1000/30)
    p=pose.detect_for_video(im,t).pose_landmarks;c=seg.segment_for_video(im,t).confidence_masks
    L.append([[a.x*720,a.y*720+400] for a in p[0]] if p else np.full((33,2),np.nan))
    q=lambda i:(cv2.resize(c[i].numpy_view().squeeze(),(360,360),interpolation=cv2.INTER_AREA)*255).astype(np.uint8);P.append(q(2));R.append(q(4))
np.savez(f'd{k}.npz',L=np.array(L),P=np.stack(P),R=np.stack(R));print(k,len(I),int(np.isnan(np.array(L)[:,0,0]).sum()))
