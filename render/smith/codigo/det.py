import sys,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
k=int(sys.argv[1]);F=np.load('F.npy',mmap_mode='r');I=[np.arange(505,555),np.arange(555,606),np.arange(600,652),np.arange(652,704)][k];x0,y0,s=(0,540,1080) if k<2 else (200,1000,700)
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path='../w/models/selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
o=[]
for n in I:
    m=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(np.ascontiguousarray(F[n,y0:y0+s,x0:x0+s]),cv2.COLOR_BGR2RGB))).confidence_masks;o.append([(cv2.resize(m[j].numpy_view().squeeze(),(540,540))*255).astype(np.uint8) for j in(2,4,5)])
np.savez(f'm{k}.npz',I=I,M=np.array(o),b=(x0,y0,s));print(k,len(o))
