import cv2,numpy as np,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
M='../w/models/'
f=cv2.imread('q_09.png');g=f.astype(int).sum(2)
r=g.mean(1);print('topo',[int(x) for x in r[:30]])
d=np.abs(np.diff(f.astype(int),axis=0)).sum(2).mean(1);print('divisa',[(int(i),int(d[i])) for i in np.argsort(d[850:1000])[::-1][:6]+850])
print('linhas',[int(x) for x in r[925:950]], 'fim',[int(x) for x in r[-15:]])
pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path=M+'pose_landmarker_heavy.task'),output_segmentation_masks=True))
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=M+'selfie_multiclass_256x256.tflite'),output_category_mask=True,output_confidence_masks=True))
sp=int(np.argmax(d[850:1000])+851);out=[];sv={}
for k,(a,b) in enumerate([(18,sp),(sp,1920)]):
    h=f[a:b].copy();im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(h,cv2.COLOR_BGR2RGB))
    p=pose.detect(im);print(k,h.shape,len(p.pose_landmarks))
    c=np.stack([x.numpy_view().squeeze() for x in seg.segment(im).confidence_masks])
    v=h.copy()
    if p.pose_landmarks:
        L=np.array([[q.x*h.shape[1],q.y*h.shape[0],q.visibility] for q in p.pose_landmarks[0]]);sv[f'l{k}']=L
        sv[f'm{k}']=p.segmentation_masks[0].numpy_view().squeeze()
        for i in (0,7,8,11,12,13,14,15,16,23,24,25,26,27,28):
            cv2.circle(v,(int(L[i,0]),int(L[i,1])),7,(0,255,0),-1);cv2.putText(v,str(i),(int(L[i,0])+8,int(L[i,1])),0,.8,(0,255,255),2)
    sv[f'c{k}']=c;cl=c.argmax(0);col=np.array([[0,0,0],[255,0,255],[0,200,255],[255,255,0],[0,255,0],[0,0,255]],np.uint8)[cl]
    out.append(np.hstack([v,cv2.addWeighted(h,.4,cv2.resize(col,(h.shape[1],h.shape[0])),.6,0)]))
np.savez('an.npz',sp=sp,**sv);cv2.imwrite('an.jpg',cv2.resize(np.vstack(out),None,fx=.7,fy=.7))
