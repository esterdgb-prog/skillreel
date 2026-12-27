import numpy as np,cv2,mediapipe as mp
from mediapipe.tasks import python as T
from mediapipe.tasks.python import vision as V
F=np.load('F.npy',mmap_mode='r');VM,VD,AM=(38,30,236),(70,190,25),(10,214,255);yy,xx=np.mgrid[:1920,:1080].astype(np.float32)
seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path='../w/models/selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
def sg(f,x0,y0,s):
    c=np.ascontiguousarray(f[y0:y0+s,x0:x0+s]);m=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB))).confidence_masks;o=np.zeros((6,1920,1080),np.float32)
    for k in range(6):o[k,y0:y0+s,x0:x0+s]=cv2.resize(m[k].numpy_view().squeeze(),(s,s))
    return o
def pinta(f,m,cor,ref,forca=.84):
    m=np.clip(cv2.ximgproc.guidedFilter(f,m.astype(np.float32),6,60),0,1);g=f.astype(np.float32);L=(g@np.array([.114,.587,.299],np.float32)/ref)[...,None];c=np.array(cor,np.float32);p=c*np.clip(L,0,1)**.85+(255-c)*np.clip(L-.82,0,.4)*.55;q=forca*m[...,None];return (g*(1-q)+np.clip(p,0,255)*q).clip(0,255).astype(np.uint8)
def texto(f,i,y):t=cv2.imread(f't{i}.png',-1).astype(np.float32);a=t[...,3:]/255;d=.5*np.clip(1-np.abs(yy-y-130)/330,0,1)**.8*(1 if y<500 else 0);f=(f*(1-d[...,None])).astype(np.uint8);f[y:y+260]=(f[y:y+260]*(1-a)+t[...,:3]*a).astype(np.uint8);return f
def pes(f,cor):   # visto de cima: tenis + canela, sem a bermuda
    m=sg(f,0,540,1080);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(int);corpo=np.clip((m[2]+m[4]+m[5]-.35)/.3,0,1);pele=(((h[...,0]<17)|(h[...,0]>170))&(h[...,1]>75)&(h[...,2]>90)).astype(np.float32);pele=cv2.morphologyEx(cv2.morphologyEx(pele,cv2.MORPH_OPEN,np.ones((7,7))),cv2.MORPH_CLOSE,np.ones((25,25)))
    lim=1.0*(yy<1330);k=corpo*pele*lim*(yy>850);y_ank=float(np.min(np.where((k>.5).sum(1)>30)[0]));tenis=corpo*(1-pele)*(yy<1130)
    L=cv2.GaussianBlur(f.max(2).astype(np.float32),(0,0),2);tn=tenis*(L<72);tn=cv2.morphologyEx(cv2.morphologyEx(tn,cv2.MORPH_OPEN,np.ones((9,9))),cv2.MORPH_CLOSE,np.ones((21,21)))
    f=pinta(f,k,cor,175.);return pinta(f,tn*(1-(k>.5)),cor,70.)
def pernas(f,x0,y0,s,cor):
    m=sg(f,x0,y0,s);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(int);fg=np.clip((m[2]+m[4]-.35)/.3,0,1);cam=((h[...,1]>120)&((h[...,0]<8)|(h[...,0]>170)));return m,h,fg,cam
def seta(f,a,b,op=1):
    for w,cor,j in((31,(12,12,14),17),(18,AM,4)):
        a_,b_=np.array(a,float),np.array(b,float);v=(b_-a_)/np.hypot(*(b_-a_));q=np.array([-v[1],v[0]]);cv2.line(f,tuple(a),tuple(b),cor,w,cv2.LINE_AA);t=np.array([b_+q*38,b_+v*50,b_-q*38]).astype(np.int32);cv2.fillPoly(f,[t],cor,cv2.LINE_AA);cv2.polylines(f,[t],True,cor,j,cv2.LINE_AA)
    return f
g=lambda n:np.ascontiguousarray(F[n]).copy();Y=130
A=[texto(g(48),0,Y),texto(g(70),1,Y),texto(g(100),2,Y),texto(g(150),3,Y),texto(g(200),4,Y),texto(g(245),5,Y),texto(g(308),6,1400),texto(g(455),7,Y),texto(g(490),8,Y)]
P=[texto(pes(g(512),VM),9,Y),texto(pes(g(560),VD),10,Y),texto(pes(g(595),VD),11,Y)]
f=g(655);m,h,fg,cam=pernas(f,200,1000,700,VD)
sh=np.clip((m[4]-.35)/.3,0,1)*(~cam)*(h[...,1]<70)*(yy>1180)*(yy<1500);sh=cv2.morphologyEx(sh.astype(np.float32),cv2.MORPH_OPEN,np.ones((9,9)));sh=cv2.morphologyEx(sh,cv2.MORPH_CLOSE,np.ones((15,15)));k,lb,st,_=cv2.connectedComponentsWithStats((sh>.5).astype(np.uint8));print(st[:5]);sh*=lb==1+np.argmax(st[1:,4])
pl=np.clip((m[2]-.35)/.3,0,1)*(yy>1190);n_,lb,st,_=cv2.connectedComponentsWithStats((pl>.5).astype(np.uint8));print(st);pl*=np.isin(lb,[i for i in range(1,n_) if st[i,1]>1205 and st[i,4]>1500] or [0])
f1=pinta(pinta(f,pl,VD,175.),sh,VD,105.);f1=texto(f1,12,Y);P.append(f1)
np.savez('pr.npz',A=np.stack(A),P=np.stack(P))
def b(i,w):return cv2.copyMakeBorder(cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA),8,8,8,8,cv2.BORDER_CONSTANT,value=(255,255,255))
cv2.imwrite('pintura.png',np.vstack([np.hstack([b(i,700) for i in P[k:k+2]]) for k in(0,2)]))
A=[A[1]]+A[2:];cv2.imwrite('textos.png',np.vstack([np.hstack([b(i,460) for i in A[k:k+4]]) for k in(0,4)]))
cv2.imwrite('z.jpg',np.hstack([i[600:1400,150:950] for i in P[:3]]))
