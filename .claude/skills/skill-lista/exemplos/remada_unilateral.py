from desenho import *
import cv2
DIR='k07';BR_=[(12,14,112,84),(14,16,84,62),(16,20,62,66)]
AP=lambda X,Y,L:np.clip((760-X)/25,0,1)
CENAS=[[dict(det=('c0','c1'),y=(0,957),cor='x',ossos=BR_,altura=1,corta=lambda X,Y,L:np.clip((798-X)/12,0,1),satmax=.68),dict(det=('e0','e1'),y=(957,1920),cor='v',ossos=BR_,altura=1,corta=lambda X,Y,L:np.clip((798-X)/12,0,1),satmax=.68)]]
def mao(q):
    b=cv2.GaussianBlur(np.clip(q,0,255).astype(np.uint8),(0,0),3);l=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(np.float32);v=((l[...,1]-128-.62*(l[...,2]-128)>2.5)&(l[...,0]>90)).astype(np.uint8);v[:,:230]=0;v[:,840:]=0
    v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((15,15),np.uint8));k,c,t,_=cv2.connectedComponentsWithStats(v);v=(c==1+t[1:,4].argmax()).astype(np.uint8) if k>1 else v
    return cv2.GaussianBlur(cv2.morphologyEx(v,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(31,31))).astype(np.float32),(0,0),1.5)
RM=[(0,0),(14,0),(20,1),(70,1)];CENAS.append([dict(det=('h0',),y=(0,951),cor='x',p=RM,propria=mao,ref=165),dict(det=('h1',),y=(951,1920),cor='v',p=RM,propria=mao,ref=165)])
P1,P2=134,265
SEQ=list(range(0,56))+[56]*14+list(range(67,P1,2))+[P1]*24+list(range(P1,198,2))+list(range(198,P2))+[P2]*18+list(range(P2,328))
S2=70
TX=[('[x] HALTER<br>PRA FRENTE',62,62,800,4,S2),('[v] HALTER<br>PRO QUADRIL',62,62,1005,10,S2),('[x] PUXAR NO<br>PEITO E BRAÇO<br>FLEXIONANDO',47,60,217,S2+3,999),('[v] COTOVELADA<br>PRA TRÁS<br>ATIVANDO<br>A DORSAL',54,60,1003,S2+9,999)]
from scipy.ndimage import gaussian_filter1d as gf
LE=np.concatenate([np.load(f'k07/d{q}.npz')['L'] for q in('e0','e1')])[...,:2].astype(np.float32);LE=gf(LE,3,axis=0)
MAO0=LE[:,16,1].max();AMP=MAO0-LE[:,16,1].min()
def dorsal(z,n,op):
    """brilho verde na dorsal, só sobre a camiseta branca"""
    L=LE[n-67];a,b=L[12],L[24];c=a+(b-a)*.47;v=(b-a)/np.hypot(*(b-a));Y,X=np.mgrid[957:1920,0:1080].astype(np.float32);dx,dy=X-c[0],Y-c[1]-18
    u,w=dx*v[0]+dy*v[1],-dx*v[1]+dy*v[0];g=np.exp(-((u/195)**2+(w/92)**2)**1.6)
    f=z[957:];mx,mn=f.max(2),f.min(2);m=cv2.GaussianBlur((np.clip((mx-135)/40,0,1)*np.clip((.26-(mx-mn)/(mx+1))/.08,0,1)).astype(np.float32),(0,0),1.5)*g*op
    cor=np.float32([70,190,25]);t=(f@np.float32([.114,.587,.299])/205)[...,None];o=z.copy();q=m[...,None];o[957:]=f*(1-q)+np.clip(cor*np.clip(t,0,1.15),0,255)*q;return o
def desenha(z,i,n,h):
    if n<67:
        k=1-sv((i-64)/5);p=float(sv((n-8)/30));z=seta(z,bez((420,770),(620,800),(800,690))[::1],p,k);z=seta(z,bez((560,1722),(400,1740),(250,1610)),p,k);return z
    p=float(np.clip((MAO0-LE[n-67][16][1])/AMP,0,1));z=dorsal(z,n,.95*float(sv((p-.25)/.5)))
    r=67 if n<198 else 198;pk=P1 if n<198 else P2;k=min(sv((n-r-24)/12),1-sv((n-pk-22)/14))
    if k>0:
        p=float(sv((n-r-24)/(pk-r-26)));z=seta(z,bez((830,745),(835,600),(765,480)),p,k);z=seta(z,bez((600,1690),(470,1630),(425,1440)),p,k)
    return z
