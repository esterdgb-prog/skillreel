import numpy as np, cv2
from lib import *
from ov import alpha
from farhand import POLY,HIDDEN
from forearm import D
SP={*range(77,85),*range(100,108),*range(119,126)}
yy,xx=np.mgrid[0:H//2,0:W//2].astype(np.float32); G=np.stack([xx*2,yy*2],-1)
def dseg(a,b):
    d=b-a; t=np.clip(((G-a)@d)/(d@d+1e-6),0,1)[...,None]
    return np.linalg.norm(G-(a+t*d),axis=-1)
class Arm:
    def __init__(s,k): s.k=k; s.c=Clip(f'C{k}'); s.o=cv2.VideoCapture(f'{S}/sdr/S{k}.avi'); s.p=-1
    def orig(s,f):
        if f!=s.p+1: s.o.set(1,f)
        s.p=f; return s.o.read()[1]
    def colour(s):
        """histograma de cor da pele do próprio clipe"""
        hp=np.zeros((30,16,8));hb=np.zeros_like(hp)
        for f in range(2,s.c.n,9):
            q=s.q(cv2.resize(s.c.frame(f),(540,960),interpolation=cv2.INTER_AREA)); pm=s.c.pm[f]
            fg=cv2.erode(((s.c.cls[f]==2)&(pm>200)).astype(np.uint8),np.ones((7,7),np.uint8))>0
            np.add.at(hp,tuple(q[:,fg]),1); np.add.at(hb,tuple(q[:,pm<20]),1)
        hp/=hp.sum(); hb/=hb.sum(); s.hist=hp/(hp+hb*1.0+1e-6)
    @staticmethod
    def q(fr):
        h=cv2.cvtColor(fr,cv2.COLOR_BGR2HSV); return np.stack([h[...,0]//6,h[...,1]//16,h[...,2]//32]).astype(np.intp)
    def coarse(s,f):
        """máscara 540x960 da pele dos braços (0..1)"""
        if not hasattr(s,'hist'): s.colour()
        f=int(np.clip(f,0,s.c.n-1)); P=lambda i:s.c.P(f,i)
        tl=np.linalg.norm((P(11)+P(12)-P(23)-P(24))/2); pm=s.c.pm[f]; cls=s.c.cls[f]
        fr=cv2.resize(s.c.frame(f),(540,960),interpolation=cv2.INTER_AREA)
        prob=cv2.GaussianBlur(s.hist[tuple(s.q(fr))].astype(np.float32),(0,0),1.5)
        sm=(P(11)+P(12))/2
        neck=dseg(P(0),P(0)*.25+sm*.75)<(.11 if s.k==2 else .17)*tl; V=cv2.GaussianBlur(fr,(0,0),1.5).max(2)
        leg=np.minimum(dseg(P(23)*.6+P(25)*.4,P(25)),dseg(P(24)*.6+P(26)*.4,P(26)))
        out=np.zeros((960,540),bool); face=(cls==3)|(cls==1)
        for a,b,c,i in((11,13,15,19),(12,14,16,20)):
            tip=P(i)+(P(i)-P(c))*(.35 if s.k==1 else .8)
            low=np.minimum(dseg(P(b),P(c)),dseg(P(c),tip)); up=dseg(P(a),P(b)); d=np.minimum(low,up)
            if s.k==1 and a==11: continue   # braço de trás: tratado abaixo pela cor
            sk=(cls==2)&(d<.45*tl)&(d<leg)
            if s.k==2:   # raio maior no pescoço: braço da esquerda sempre; braço da direita quando ele desce (187-193)
                F=f+134
                if a==12 and 142<=F<=151: sk&=~((xx*2>440)&(yy*2>800))
                if a==11 and 187<=F<=193: sk&=~((d>.10*tl)&(yy*2<905)&(xx*2<630))
                if a==11 and F==192: sk&=(yy*2>612)
                if a==11: sk&=~((low<up)&(dseg(P(c),tip)<=dseg(P(b),P(c)))&(dseg(P(c),P(i)+(P(i)-P(c))*.3)>.13*tl))
            sk&=~(neck&(d>(.15 if s.k==1 else .12)*tl))
            if s.k==1:
                sk&=~((low<up)&(low>.16*tl)); sk&=(yy*2>P(20)[1]-(52 if f+66 in SP else 200))
                chin=dseg(P(9),P(10))
                sk&=~((chin<.21*tl)&(d>.13*tl))
            if s.k!=1: sk|=(low<.15*tl)&(prob>.6)&(pm>110)&~face&((s.k==0)|(V<222))
            if s.k==2 and a==11: sk&=~(dseg(P(i),P(i)+(P(i)-P(c))*2)<.3*tl)|(dseg(P(b),P(i)+(P(i)-P(c))*.3)<.14*tl); sk|=(dseg(P(a)*.7+P(b)*.3,P(b))<.13*tl)&(prob>.55)&~face
            if s.k==2 and a==11 and f+134==192: sk&=(yy*2>612)
            if s.k==2 and a==11 and 180<=f+134<=188: sk&=~((V>=215)&(d>.085*tl)&(yy*2<880)&(yy*2>620))
            if s.k==2 and a==12: sk&=~((low<up)&((low>.2*tl)|((V>=222)&(low>.05*tl))))
            if s.k==0 and a==12 and f>=40:   # cotovelo atrás da legenda/luva
                sk|=(low<.2*tl)&(prob>.5)&(yy*2>940)
                sk|=(d<(.15 if f<48 else .115)*tl)&s.txt(f)
                po=s.hist[tuple(s.q(cv2.resize(s.orig(f),(540,960),interpolation=cv2.INTER_AREA)))].astype(np.float32)
                sk|=(d<.24*tl)&(cv2.GaussianBlur(po,(0,0),1.2)>.45)&(yy*2>960)
            sk=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
            # só o que está ligado ao antebraço (corta gola/pescoço separados pela alça da regata)
            n,l=cv2.connectedComponents(sk)
            seed=np.unique(l[(low<.06*tl)&(sk>0)]); cnt={k:((l==k)&(low<.06*tl)).sum() for k in seed if k}
            for k,v in cnt.items():
                if v>40: out|=l==k
        return out.astype(np.float32)
    def far(s,f):
        P=lambda i:s.c.P(f,i); cls=s.c.cls[f]; out=np.zeros((960,540),bool)
        fr=cv2.resize(s.c.frame(f),(540,960),interpolation=cv2.INTER_AREA)
        prob=cv2.GaussianBlur(s.hist[tuple(s.q(fr))].astype(np.float32),(0,0),1.5)
        if f in HIDDEN: return out
        if f in POLY:
            m=np.zeros((960,540),np.uint8); cv2.fillPoly(m,[np.round(POLY[f]*2).astype(np.int32)],1,shift=2)
            return (m>0)&(cv2.dilate((prob>.3).astype(np.uint8),np.ones((3,3)))>0)
        if 1:
            n0=P(0); fz=cv2.dilate((cls==3).astype(np.uint8),np.ones((5,5),np.uint8))>0
            far=(prob>.5)&(~fz|(yy*2<n0[1]-110))&(xx*2<n0[0]+70)&(xx*2>n0[0]-330)&(yy*2<n0[1]-70)&(yy*2>n0[1]-520)
            far=cv2.morphologyEx(far.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
            n,l,st,ce=cv2.connectedComponentsWithStats(far)
            if n>1:
                i=1+int(np.argmax(st[1:,4]))
                if st[i,4]>150 and st[i,1]*2<n0[1]-130: out|=l==i
        return out
    def fore(s,f):
        P=lambda i:s.c.P(f,i); tl=np.linalg.norm((P(11)+P(12)-P(23)-P(24))/2)
        fr=cv2.resize(s.c.frame(f),(540,960),interpolation=cv2.INTER_AREA)
        prob=cv2.GaussianBlur(s.hist[tuple(s.q(fr))].astype(np.float32),(0,0),1.5)
        e=np.zeros((960,540),np.uint8); cv2.ellipse(e,tuple(np.round(D[f][0]*2).astype(int)),(48,60),20,0,360,1,-1,shift=2)
        e&=(cv2.dilate((prob>.35).astype(np.uint8),np.ones((3,3)))>0).astype(np.uint8)
        m=e.copy(); q=D[f][1:].copy(); q[1:4,0]-=6; q[5:9,0]-=2; cv2.fillPoly(m,[np.round(q*2).astype(np.int32)],1,shift=2)
        low=np.minimum(dseg(P(14),P(16)),dseg(P(16),P(20)+(P(20)-P(16)))); up=dseg(P(12),P(14)); cls=s.c.cls[f]
        fz=cv2.dilate(((cls==3)|(cls==1)).astype(np.uint8),np.ones((9,9),np.uint8))>0
        add=(dseg(P(12)*.5+P(14)*.5,P(14))<.11*tl)&(prob>.6)&~fz&(np.linalg.norm(G-P(0),axis=-1)>.33*tl)
        z=(low<up)&(low<.45*tl)&(yy*2<D[f][5,1]-25)
        return m>0,z,add
    def txt(s,f):
        o=cv2.VideoCapture(f'{S}/sdr/S{s.k}.avi'); o.set(1,f); fr=o.read()[1]
        m=(alpha(fr,s.k)>.3).astype(np.uint8); m[:960]=0; m[1140:]=0
        m=cv2.dilate(m,np.ones((31,31),np.uint8)); return cv2.resize(m,(540,960),interpolation=cv2.INTER_NEAREST)>0
    def mask(s,f):
        fr=s.c.frame(f)
        if not hasattr(s,'cc'): s.cc={}
        def g(k):
            k=int(np.clip(k,0,s.c.n-1))
            if k not in s.cc: s.cc[k]=s.coarse(k)
            return s.cc[k]
        m=.25*g(f-1)+.5*g(f)+.25*g(f+1)
        if s.k==1: m=np.maximum(m,s.far(f).astype(np.float32))
        if s.k==2:
            if f in D:
                x,z,add=s.fore(f); m[z]=x[z]; m=np.maximum(m,(x|add).astype(np.float32))
        m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2)
        m=cv2.GaussianBlur(cv2.resize(m,(W,H)),(0,0),2)
        fr=s.c.frame(f)
        m=cv2.ximgproc.guidedFilter(fr,m.astype(np.float32),14,120)
        return np.clip((m-.38)/.27,0,1).astype(np.float32)
    def render(s,f):
        o=s.orig(f); m=s.mask(f)*(1-alpha(o,s.k)); ys,xs=np.where(m>.004)
        if len(ys)==0: return o
        a,b,c,d=max(ys.min()-12,0),ys.max()+12,max(xs.min()-12,0),xs.max()+12
        o=o.copy(); o[a:b,c:d]=paint(o[a:b,c:d],m[a:b,c:d],RED); return o
