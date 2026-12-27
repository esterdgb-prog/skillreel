import cv2,glob,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
Z=np.ones((1920,1080),bool);Z[211:1551,50:1028]=0;Z[1118:,920:]=1
def f(p):
    a=cv2.imread(p,-1)[...,3]>110;y,x=np.nonzero(a)
    return (p[-10:-4],int((a&Z).sum()),x.min(),y.min(),x.max(),y.max()) if len(x) else None
R=[r for r in ThreadPoolExecutor(2).map(f,sorted(glob.glob(sys.argv[1]))) if r];g=[]
for r in R:
    n=int(r[0][2:]) ;k=r[0][0]
    if g and g[-1][0]==k and n==g[-1][2]+1:q=g[-1];q[2]=n;q[3]=max(q[3],r[1]);q[4:]=[min(q[4],r[2]),min(q[5],r[3]),max(q[6],r[4]),max(q[7],r[5])]
    else:g.append([k,n,n,*map(int,r[1:])])
for q in g:print(q[0],q[1],q[2],'FORA px',q[3],'caixa',q[4:])
