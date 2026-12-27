"""quadros-chave do arquivo com manchas de cor: puxa a cor (baixa frequencia) dos vizinhos, brilho intacto"""
import numpy as np,cv2
F=np.load('F.npy',mmap_mode='r+');lab=lambda n,s=4:cv2.cvtColor(np.ascontiguousarray(F[n,::s,::s]),cv2.COLOR_BGR2LAB)[...,1:].astype(np.float32)
C=[cv2.GaussianBlur(lab(n),(0,0),2) for n in range(len(F))];d=np.array([0]+[np.median(np.abs(C[n]-(C[n-1]+C[n+1])/2)) + np.percentile(np.abs(C[n]-(C[n-1]+C[n+1])/2),75) for n in range(1,len(F)-1)]+[0])
alvo=[120,240,360,480]   # um por GOP; os outros picos sao movimento de camera
for n in alvo:
    a=np.ascontiguousarray(F[n]);L=cv2.cvtColor(a,cv2.COLOR_BGR2YCrCb).astype(np.float32);v=[cv2.cvtColor(np.ascontiguousarray(F[m]),cv2.COLOR_BGR2YCrCb).astype(np.float32)[...,1:] for m in(n-1,n+1)];dc=(v[0]+v[1])/2-L[...,1:];L[...,1:]+=cv2.GaussianBlur(dc,(0,0),7);F[n]=cv2.cvtColor(L.clip(0,255).astype(np.uint8),cv2.COLOR_YCrCb2BGR)
F.flush()
