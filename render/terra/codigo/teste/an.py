import subprocess,numpy as np,cv2,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
N=[110,152,230,263,300,331,348,386,36]
sel='+'.join(f'eq(n,{n})' for n in N)
r=subprocess.run(['ffmpeg','-v','error','-i','../vid4/v.bin','-an','-vf',f"select='{sel}',scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=bgr24",'-fps_mode','vfr','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,1920,1080,3);F=dict(zip(sorted(N),F))
M='../w/models/';import glob
pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path=M+'pose_landmarker_heavy.task'),min_pose_detection_confidence=.2))
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=M+'selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
o=[];sv={}
for n in N:
    f=np.ascontiguousarray(F[n]);y0=420 if n<300 else 150;c=f[y0:y0+1080] if n!=230 and n!=263 else f[0:1080]
    y0=0 if n in(230,263) else y0
    im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(np.ascontiguousarray(c),cv2.COLOR_BGR2RGB));p=pose.detect(im).pose_landmarks;m=seg.segment(im).confidence_masks
    pele=cv2.resize(m[2].numpy_view().squeeze(),(1080,1080));rou=cv2.resize(m[4].numpy_view().squeeze(),(1080,1080))
    sv[f'f{n}']=f;sv[f'p{n}']=pele;sv[f'r{n}']=rou;sv[f'y{n}']=y0;L=np.array([[a.x*1080,a.y*1080+y0] for a in p[0]]) if p else np.zeros((33,2));sv[f'l{n}']=L
    v=f.astype(float);v[y0:y0+1080]=v[y0:y0+1080]*(1-.5*pele[...,None])+np.array([0,255,255])*.5*pele[...,None];v[y0:y0+1080]=v[y0:y0+1080]*(1-.4*rou[...,None])+np.array([255,0,0])*.4*rou[...,None];v=v.astype(np.uint8)
    for j in(11,12,13,14,15,16,23,24,25,26,27,28):cv2.circle(v,tuple(L[j].astype(int)),9,(0,255,0),-1);cv2.putText(v,str(j),tuple(L[j].astype(int)+10),0,1.1,(255,255,255),3)
    cv2.putText(v,str(n),(20,60),0,2,(0,255,255),5);o.append(cv2.resize(v,None,fx=.27,fy=.27,interpolation=cv2.INTER_AREA))
np.savez('q.npz',**sv);cv2.imwrite('an.jpg',np.hstack(o))
