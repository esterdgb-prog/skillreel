"""mancha.py <dir>: quadros do original com mancha de cor (depois: limpar.py <dir> n n)"""
import sys,numpy as np,cv2
d=sys.argv[1];F=np.load(d+'/F.npy',mmap_mode='r');v=[]
for n in range(len(F)):
    q=F[n,::4,::4].astype(np.float32);c=(q[...,0]+q[...,2])/2-q[...,1];v.append(np.abs(c-cv2.blur(c,(5,5))).mean())
v=np.array(v);m=np.array([np.median(v[max(0,i-4):i+5]) for i in range(len(v))]);r=v/m;print(d,[(int(i),round(float(r[i]),2)) for i in np.nonzero(r>1.12)[0]])
