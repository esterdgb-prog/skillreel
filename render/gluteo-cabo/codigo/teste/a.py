import cv2,numpy as np,mediapipe as mp,subprocess,json
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
def q(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','../vid3/v.bin','-frames:v','1','-vf','scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int:sws_dither=none,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(1280,720,3).copy()
Y0,Y1=245,400
def txt(f):   # letra branca + contorno preto + emoji
    b=f[Y0:Y1].astype(int);w=(b.min(2)>225).astype(np.uint8);w[118:]=0 if False else w[118:]
    return w
# fundo limpo: mediana das etapas ignorando letra e contorno
ts=[1,5.4,8.2,11.5,15,18,20.9,24,27.27,31.6,34.3];fs=[q(t) for t in ts]
st=np.stack([f[Y0:Y1] for f in fs]).astype(np.float32)
np.savez('q.npz',ts=ts,fs=np.stack(fs))
print('camera fixa? dif media canto', [round(float(np.abs(f[600:900,20:120].astype(int)-fs[0][600:900,20:120]).mean()),1) for f in fs])
opt=V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path='../w/models/pose_landmarker_heavy.task'),output_segmentation_masks=True)
pose=V.PoseLandmarker.create_from_options(opt)
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path='../w/models/selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
L={};out=[]
for t,f in zip(ts,fs):
    if t not in(8.2,11.5,20.9,27.27,31.6):continue
    c=np.ascontiguousarray(f[400:1120,0:720]);im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
    p=pose.detect(im);l=np.array([[a.x*720,a.y*720+400] for a in p.pose_landmarks[0]]);L[str(t)]=l.tolist()
    m=np.stack([x.numpy_view().squeeze() for x in seg.segment(im).confidence_masks]);np.save(f'm{t}.npy',m)
    v=f.copy();s=m[2]>.5;v[400:1120][s]=v[400:1120][s]//2+np.array([0,100,120],np.uint8)
    for i in(11,12,13,14,15,16,23,24,25,26,27,28,31,32):cv2.circle(v,tuple(int(x) for x in l[i]),5,(0,255,0),-1);cv2.putText(v,str(i),tuple(int(x)+5 for x in l[i]),0,.6,(255,255,0),2)
    out.append(v[240:1120])
json.dump(L,open('L.json','w'));cv2.imwrite('a.jpg',cv2.resize(np.hstack(out),None,fx=.65,fy=.65))
