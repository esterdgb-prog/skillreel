import cv2,numpy as np,json
Q=np.load('q4.npz');O=np.load('q.npz');ts=list(Q['ts']);fs=list(Q['fs']);L=json.load(open('L4.json'));VD,VM=(70,190,25),(38,30,236);A,B=250,412
def letra(f):
    b=f[A:B].astype(int);w=((b.min(2)>205)).astype(np.uint8)
    hsv=cv2.cvtColor(f[A:B],cv2.COLOR_BGR2HSV);emo=((hsv[...,1]>150)&(hsv[...,2]>45)&((hsv[...,0]<6)|(hsv[...,0]>172)|((hsv[...,0]>45)&(hsv[...,0]<80)))).astype(np.uint8)
    emo=cv2.morphologyEx(emo,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,lb,st,_=cv2.connectedComponentsWithStats(emo);em=np.zeros_like(emo)
    for i in range(1,n):
        x,y,ww,hh=st[i,:4]
        if st[i,4]<350 or not(90<x<640) or hh<25: continue
        if np.median(hsv[...,0][lb==i])>40 and np.median(hsv[...,0][lb==i])<90 and ww>35: # emoji quadrado: recorta o quadrado de cantos redondos inteiro
            r=11;x-=1;y-=1;ww+=2;hh+=2;cv2.rectangle(em,(x+r,y),(x+ww-r,y+hh),1,-1);cv2.rectangle(em,(x,y+r),(x+ww,y+hh-r),1,-1)
            for cx,cy in((x+r,y+r),(x+ww-r,y+r),(x+r,y+hh-r),(x+ww-r,y+hh-r)):cv2.circle(em,(cx,cy),r,1,-1)
            print('emoji',x,y+A,ww,hh)
        else: em[lb==i]=1
    n,lb,st,_=cv2.connectedComponentsWithStats(w);o=np.zeros_like(w)
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        if ar>25 and hh<62 and ww<90 and 60<x<700 and y+hh<B-A-1: o[lb==i]=1
    return o,em
ms=[letra(f) for f in fs]
gr=[cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))|cv2.dilate(e,np.ones((21,21),np.uint8)) for o,e in ms]
ofs=list(O['fs']);oms=[letra(f) for f in ofs];ogr=[cv2.dilate(o|e,np.ones((19,19),np.uint8)) for o,e in oms];st_=np.stack([f[A:B] for f in ofs]).astype(np.float32);mk=np.stack(ogr)>0;st_[mk]=np.nan
import warnings;warnings.simplefilter('ignore');bg=np.nanmedian(st_,0);falta=np.isnan(bg[...,0]).astype(np.uint8)
bg=cv2.inpaint(np.nan_to_num(bg).astype(np.uint8),falta,5,cv2.INPAINT_TELEA);print('sem fundo',falta.mean())
Z,TX,TY=1.2,-128,-148;P=lambda p:[1.5*(Z*p[0]+TX),1.5*(Z*p[1]+TY)]
BORDA=lambda y:np.interp(y,[800,900,1000],[8,17,15])
COR={27.27:(38,30,236),31.6:(70,190,25),11.5:(0,196,255)};PER={27.27:(24,26,28),31.6:(24,26,28),11.5:(23,25,27)}
yy,xx=np.mgrid[:1280,:720].astype(np.float32);meta={}
for t,nome,CC in((10.75,'A1',VD),(11.5,'A2',VD),(10.75,'B1',VM),(11.5,'B2',VD)):
    i=ts.index(t);f=fs[i].copy().astype(np.float32);l=np.array(L[str(t)]);o,e=ms[i]
    # texto original (letra + contorno), ampliado só para 1080p, no mesmo lugar
    a=cv2.dilate(o,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))|cv2.dilate(e,np.ones((3,3),np.uint8));al=np.zeros((1280,720),np.float32);al[A:B]=cv2.GaussianBlur(a.astype(np.float32),(0,0),.9)
    orig=cv2.resize(fs[i],(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32);AL=cv2.resize(al,(1080,1920),interpolation=cv2.INTER_CUBIC).clip(0,1)[...,None]
    g=cv2.GaussianBlur(gr[i].astype(np.float32),(0,0),2)[...,None];f[A:B]=f[A:B]*(1-g)+bg*g
    if 1:
        m=np.zeros((1280,720),np.float32);m[400:1120]=np.load(f'm{t}.npy')[2];h,k,c=[l[j].astype(np.float32) for j in (23,25,27)];d=np.full(m.shape,9e9,np.float32)
        for p,q in((h,k),(k,c)):
            v=q-p;u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1.05);d=np.minimum(d,np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]))
        lim=h[1]+33 if t==11.5 else h[1]+64
        m=np.clip((m-.35)/.3,0,1)*np.clip((62-d)/10,0,1)*np.clip((yy-lim)/8,0,1)
        h2,k2,c2=[l[j].astype(np.float32) for j in(24,26,28)];d2=np.full(m.shape,9e9,np.float32)
        for p,q in((h2,k2),(k2,c2)):
            v=q-p;u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1.05);d2=np.minimum(d2,np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]))
        for j in(18,20,22): m*=np.clip((np.hypot(xx-l[j,0],yy-l[j,1])-(15 if t==11.5 else 5))/5,0,1)
        if t==10.75: m*=(xx-np.interp(yy,[h2[1],k2[1],c2[1]],[h2[0],k2[0],c2[0]])>BORDA(yy)).astype(np.float32)
        if t==11.5: m*=np.clip((xx-(l[24,0]+l[23,0])/2-26)/8,0,1)
        m=np.clip(cv2.ximgproc.guidedFilter(fs[i],cv2.GaussianBlur(m,(0,0),1.2),4,60),0,1)
        Y=f@np.array([.114,.587,.299],np.float32);ref=np.percentile(Y[m>.6],85);LL=(Y/ref)[...,None];cor=np.array(CC,np.float32)
        p=cor*np.clip(LL,0,1)**.85+(255-cor)*np.clip(LL-.82,0,.4)*.55;q=.84*m[...,None];f=f*(1-q)+np.clip(p,0,255)*q
    M=np.float32([[1.5*Z,0,1.5*TX],[0,1.5*Z,1.5*TY]]);z=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_LANCZOS4).clip(0,255)
    s=cv2.GaussianBlur(z,(0,0),1.6);z=(z+.55*(z-s)).clip(0,255)                      # nitidez leve
    gy=np.clip((np.arange(1920)-235)/135,0,1);z=z*(.16+.84*gy*gy*(3-2*gy))[:,None,None]   # teto escuro atras do texto
    cv2.imwrite(f'b{nome}.png',z.astype(np.uint8));cv2.imwrite(f't{nome}.png',np.dstack([orig,AL*255]).clip(0,255).astype(np.uint8));cv2.imwrite(f'o{nome}.png',orig.astype(np.uint8))
    meta[nome]=[P(p) for p in l]
json.dump(meta,open('meta4.json','w'))
