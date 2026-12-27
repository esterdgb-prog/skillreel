"""limpar.py <dir> q q ...: quadros-chave com manchas de cor; puxa a cor dos vizinhos, brilho intacto"""
import sys,numpy as np,cv2
F=np.load(sys.argv[1]+'/F.npy',mmap_mode='r+');Y=lambda n:cv2.cvtColor(np.ascontiguousarray(F[n]),cv2.COLOR_BGR2YCrCb).astype(np.float32)
for n in map(int,sys.argv[2:]):
    L=Y(n);dc=(Y(n-1)[...,1:]+Y(n+1)[...,1:])/2-L[...,1:];L[...,1:]+=cv2.GaussianBlur(dc,(0,0),2.5);F[n]=cv2.cvtColor(L.clip(0,255).astype(np.uint8),cv2.COLOR_YCrCb2BGR)
F.flush()
