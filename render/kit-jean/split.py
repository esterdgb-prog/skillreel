"""split.py textos <cfg> | prova <cfg> <jpg> q q.. (quadros de saída) | parte <cfg> <k 0-3>"""
import os
import sys,cv2,subprocess,importlib,numpy as np
from scipy.ndimage import gaussian_filter1d as gf
from desenho import *
cv2.setNumThreads(1);LW=np.array([.114,.587,.299],np.float32);VM=np.array([38,30,236],np.float32);VD=np.array([70,190,25],np.float32)
modo,nome=sys.argv[1:3];G=importlib.import_module(nome);D=G.DIR
if modo=='textos':textos(D,[dict(h=t[0],s=t[1],c=t[0][:6]=='<small') for t in G.TX]);sys.exit()
F=np.load(D+'/F.npy',mmap_mode='r');Z={}
class M:
    def __init__(s,h):
        if 'det' not in h:s.h=h;s.a,s.b=s.lo,s.hi=h['em'];s.C=s.L=None;s.cor=VM if h['cor']=='x' else VD;s.ref=h['ref'];s.p=lambda n:1.;return
        zs=[np.load(f'{D}/d{k}.npz') for k in h['det']];s.h=h;s.C=np.concatenate([z['C'][:,0] for z in zs]);s.x0,s.y0,s.s,s.a,_=zs[0]['b'];s.b=s.a+len(s.C);L=np.concatenate([z['L'] for z in zs])[...,:2].astype(np.float32)
        ru=np.isnan(L[:,0,0]) if L.ndim==3 else np.zeros(len(L),bool);ok=np.nonzero(~ru)[0]
        if len(ok) and ru.any():L[ru]=L[ok[np.abs(np.nonzero(ru)[0][:,None]-ok[None]).argmin(1)]]
        s.lo,s.hi=h.get('em',(s.a,s.b))
        s.L=gf(L,1.6,axis=0) if len(L) and not np.isnan(L).any() else L;s.cor=VM if h['cor']=='x' else VD;s.ref=h.get('ref',172)
        if 'em' in h:s.p=lambda n:1.
        elif 'p' in h:s.p=lambda n:float(np.interp(n,*zip(*h['p'])))
        else:
            w=s.L[:,h.get('mao',16)];d=np.hypot(*(w-w[:3].mean(0)).T);d=np.clip(np.percentile(w[:,1],95)-w[:,1],0,None) if h.get('altura') else d;d/=np.percentile(d,97);s.p=lambda n:float(d[n-s.a])
    def mask(s,n,f):
        h=s.h;y0,y1=h['y'];x0=getattr(s,'x0',0);m=np.zeros((1920,1080),np.float32)
        if 'propria' in h:m=h['propria'](f[y0:y1]);m=cv2.ximgproc.guidedFilter(np.clip(f[y0:y1],0,255).astype(np.uint8),m,5,40);return np.clip((m-.06)*1.12,0,1)
        c=cv2.resize(s.C[n-s.a],(s.s,s.s),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255;b=min(s.y0+s.s,y1);r=min(1080,x0+s.s);m[s.y0:b,x0:r]=c[:b-s.y0,:r-x0]
        m=m[y0:y1];q=f[y0:y1];mx,mn=q.max(2),q.min(2);sat=np.clip((( mx-mn)/(mx+1)-.13)/.1,0,1)*(q[...,2]>=mx-3)*np.clip((h.get('satmax',9)-(mx-mn)/(mx+1))/.05,0,1)
        g=cv2.morphologyEx(np.clip((m-.12)/.3,0,1),cv2.MORPH_CLOSE,np.ones((h.get('fecha',25),)*2,np.uint8));m1=np.clip((m-.3)/.35,0,1);m=np.maximum(np.clip((m-.3)/.35,0,1),g*sat)*np.clip(sat*1.5,0,1)
        Y,X=np.mgrid[y0:y1,0:1080].astype(np.float32)
        if 'ossos' in h:
            d=np.full(m.shape,9e9,np.float32);P=s.L[n-s.a]
            for i,j,r0,r1 in h['ossos']:v=P[j]-P[i];t=((X-P[i,0])*v[0]+(Y-P[i,1])*v[1])/(v@v+1);u=np.clip(t,0,1);d=np.minimum(d,np.hypot(X-P[i,0]-u*v[0],Y-P[i,1]-u*v[1])/(r0+(r1-r0)*u))
            m=m*np.clip((1-d)/.12,0,1)
            if 'nucleo' in h:m=np.maximum(m,np.clip((h['nucleo']-d)/.15,0,1)*np.clip((mx-45)/20,0,1)*sat*np.clip((h.get('satmax',9)-(mx-mn)/(mx+1))/.05,0,1))
        if 'fora' in h:
            d=np.full(m.shape,9e9,np.float32)
            for i,j,r0 in h['fora']:v=P[j]-P[i];t=((X-P[i,0])*v[0]+(Y-P[i,1])*v[1])/(v@v+1);u=np.clip(t,0,1.15);d=np.minimum(d,np.hypot(X-P[i,0]-u*v[0],Y-P[i,1]-u*v[1])/r0)
            m=m*np.clip((d-1)/.15,0,1)
        if 'cara' in h:c=P[[0,7,8]].mean(0);m=m*np.clip((np.hypot(X-c[0],Y-c[1])-h['cara'])/14,0,1)
        if 'claro' in h:  # braço acima do cotovelo: vale só a detecção (sem núcleo, saturação nem recorte do rosto)
            P=s.L[n-s.a]
            fr=1.
            for c,r in((P[[0,7,8]].mean(0),46),(P[[9,10]].mean(0)+[-4,20],44)):fr=fr*np.clip((np.hypot(X-c[0],Y-c[1])-r)/7,0,1).astype(np.float32)
            for o,e,d in h['claro']:w=np.clip((Y-P[e,1]+25)/40,0,1)*np.clip((P[o,1]+90-Y)/30,0,1)*np.clip(d*(X-P[o,0])/20+(2.5 if d>0 else 1.2),0,1);m=(m*(1-w)+m1*fr*w).astype(np.float32)
        if 'zona' in h:m=m*h['zona'](X,Y,n)
        if 'corta' in h:m=m*h['corta'](X,Y,s.L[n-s.a])
        m=cv2.ximgproc.guidedFilter(np.clip(q,0,255).astype(np.uint8),cv2.GaussianBlur(m,(0,0),1.2),5,40);return np.clip((m-.06)*1.12,0,1)
MS=[[M(h) for h in s] for s in G.CENAS]
def base(n):
    if n not in Z:
        f=F[n].astype(np.float32);o=[]
        for s in MS:
            for h in s:
                if h.lo<=n<h.hi:o.append((h,h.mask(n,f)))
        if len(Z)>2:Z.clear()
        Z[n]=(f,o)
    return Z[n]
GR=np.clip(1-np.abs(np.arange(600)-290)/310,0,1)[:,None,None].astype(np.float32)**.7;SEQ=G.SEQ;OUT={}
for i,n in enumerate(SEQ):OUT.setdefault(n,i)
PNG=[cv2.imread(f'{D}/t{i}.png',-1).astype(np.float32) for i in range(len(G.TX))] if modo!='textos' else []
ALF={}
for s in MS:
    for h in s:
        a=0.;v=[]
        for n in SEQ:a=float(np.clip(a+(.3 if h.lo<=n<h.hi-(0 if h.hi in getattr(G,'CORTES',()) else 3) and h.p(n)>h.h.get('lim',.3) else -.3),0,1)) if h.lo<=n<h.hi else 0.;v.append(a)
        ALF[id(h)]=v
def quadro(i):
    n=SEQ[i];f,ms=base(n);z=f.copy()
    for h,m in ms:
        a=ALF[id(h)][i];y0,y1=h.h['y']
        if a>0:
            q=z[y0:y1];L=(q@LW/h.ref)[...,None];p=np.clip(h.cor*np.clip(L,0,1)**.85+(255-h.cor)*np.clip(L-.82,0,.4)*.55,0,255);w=(m*a*getattr(G,'FORCA',.86))[...,None];z[y0:y1]=q*(1-w)+p*w
    if getattr(G,'GRAD',0):
        g=max([min(1,(i-t[4]+1)/6,(t[5]-i)/4) for t in G.TX if t[3]<300 and t[4]<=i<t[5]]+[0]);z[:600]*=1-G.GRAD*g*GR
    z=G.desenha(z,i,n,[h for h,_ in ms])
    for t,png in zip(G.TX,PNG):
        a,b=t[4],t[5]
        if a<=i<b:z=cola(z,png,t[2]-14,t[3]-14,min(1,(i-a+1)/7)*(min(1,(b-i)/4) if t[6:] else 1))
    if modo=='prova' and os.environ.get('ZONA'):q=cv2.imread('zona.png',-1).astype(np.float32);k=q[...,3:]/255;z=z*(1-k)+q[...,:3]*k   # zona segura do Instagram
    return np.clip(z+.5,0,255).astype(np.uint8)
if modo=='prova':
    TM=(1080,1920) if os.environ.get('GRANDE') else (400,711);r=[cv2.resize(quadro(int(k)),TM,interpolation=cv2.INTER_AREA) for k in sys.argv[4:]];c=6;r+=[r[0]*0]*(-len(r)%c);cv2.imwrite(sys.argv[3],np.vstack([np.hstack(r[j:j+c]) for j in range(0,len(r),c)]));print(len(SEQ))
else:
    k=int(sys.argv[3]);e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','1','-preset','ultrafast','-qp','6',f'{D}/p{k}.mp4'],stdin=subprocess.PIPE);u=v=None
    for i in np.array_split(np.arange(len(SEQ)),4)[k]:e.stdin.write(quadro(int(i)).tobytes())
    e.stdin.close();e.wait();print(D,k,'ok')
