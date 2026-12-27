import sys,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
k=int(sys.argv[1]);F=np.load('F.npy',mmap_mode='r');I=[np.arange(85,130),np.arange(130,178),np.arange(276,312),np.arange(312,350)][k];y0=420 if k<2 else 150
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path='../w/models/selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
o=[]
for n in I:
    m=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(np.ascontiguousarray(F[n,y0:y0+1080]),cv2.COLOR_BGR2RGB))).confidence_masks[2 if k<2 else 4].numpy_view().squeeze();o.append((cv2.resize(m,(540,540))*255).astype(np.uint8))
np.savez(f'm{k}.npz',I=I,M=np.stack(o),y0=y0)
