import cv2,numpy as np
Q=np.load('q.npz');VM,VD=(38,30,236),(70,190,25);yy,xx=np.mgrid[:1920,:1080].astype(np.float32)
def cheio(n,k):m=np.zeros((1920,1080),np.float32);y=int(Q[f'y{n}']);m[y:y+1080]=Q[f'{k}{n}'];return np.clip((m-.35)/.3,0,1)
def pinta(f,m,cor,forca=.84,ref=None):
    m=np.clip(cv2.ximgproc.guidedFilter(f,cv2.GaussianBlur(m.astype(np.float32),(0,0),2),6,60),0,1);g=f.astype(np.float32);Y=g@np.array([.114,.587,.299],np.float32);r=ref or np.percentile(Y[m>.6],85);L=(Y/r)[...,None];c=np.array(cor,np.float32)
    p=c*np.clip(L,0,1)**.85+(255-c)*np.clip(L-.82,0,.4)*.55;q=forca*m[...,None];return (g*(1-q)+np.clip(p,0,255)*q).clip(0,255).astype(np.uint8)
def linha(f0):   # traco que ja existe no video: vivo e fino
    b,g,r=[f0[...,i].astype(int) for i in range(3)];return ((g>225)&(r<70)&(b<70)).astype(np.uint8),((r>212)&(g<22)&(b<24)).astype(np.uint8)
def borda(f,f0,ver):
    m=linha(f0)[0 if ver else 1];m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));n,lb,st,_=cv2.connectedComponentsWithStats(m)
    if n<2:print('sem linha');return f
    m=(lb==1+np.argmax(st[1:,2])).astype(np.uint8);print('linha',st[1+np.argmax(st[1:,2])]);e=lambda k:cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))).astype(np.float32),(0,0),1)[...,None]
    o=f*(1-e(23))+255*e(23);cor=np.array((40,255,30) if ver else (20,10,235),np.float32);return (o*(1-e(7))+cor*e(7)).clip(0,255).astype(np.uint8)
for n,cor in((110,VM),(152,VD),(230,None),(263,None),(300,VM),(331,VD),(348,VM),(386,VD)):
    f0=Q[f'f{n}'];f=f0.copy()
    if n in(110,152):
        h=cv2.cvtColor(f0,cv2.COLOR_BGR2HSV);cp=((h[...,0]<16)|(h[...,0]>172))&(h[...,1]>70)&(h[...,2]>95)&(yy>1085)&(yy<1330)&(xx>450)&(xx<650)   # pele pela cor, onde o traco verde atrapalha a separacao
        cp=cv2.morphologyEx(cp.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8));cp=cv2.morphologyEx(cp,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
        m=np.maximum(cheio(n,'p'),cp if n==152 else 0)*np.clip((yy-1085)/8,0,1);t=cv2.dilate(linha(f0)[0],np.ones((3,3),np.uint8));f=pinta(f0,m*(1-t),cor);f[t>0]=f0[t>0]
    if n in(300,331):
        L=f0.max(2).astype(np.float32);m=cheio(n,'r')*(cv2.GaussianBlur(L,(0,0),3)<120)*(yy>560)*(xx<760);k,lb,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));m=m*cv2.dilate((lb==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((9,9),np.uint8));f=pinta(f0,m,cor,.86,ref=62.);f=borda(f,f0,cor==VD)
    if n in(348,386):f=borda(f,f0,cor==VD)
    cv2.imwrite(f'b{n}.png',f)
