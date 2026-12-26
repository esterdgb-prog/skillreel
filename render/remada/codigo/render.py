"""pinta o braço, encaixa as metades, cola os desenhos. uso: render.py <parte> <partes> <saida.mp4>  |  render.py prova saida.jpg q1 q2 ..."""
import sys,cv2,json,subprocess,numpy as np
cv2.setNumThreads(1)
M=json.load(open('plano.json'));F=np.load('F.npy',mmap_mode='r');CROP=[[(0,921),(921,1920)],[(17,939),(939,1920)]]
D=[[{q:v for q,v in np.load(f'd{s}{k}.npz').items() if q!='L'} for k in(0,1)] for s in(0,1)]
COR=[np.array([38,30,236],np.float32),np.array([70,190,25],np.float32)];LW=np.array([.114,.587,.299],np.float32)
yy,xx=np.mgrid[:1000,:1080].astype(np.float32);cache={}
def bruta(s,k,n,raw):
    """máscara do braço (0-1) e referência de luz do quadro n"""
    a,b=CROP[s][k];h=np.ascontiguousarray(F[n,a:b]);H,W=h.shape[:2];r=n-[0,80][s]
    c=D[s][k]['C'][r];pele=cv2.resize(c[2],(W,H)).astype(np.float32)/255
    Y,X=yy[:H],xx[:H];P=[np.array(raw[q],np.float32) for q in('omb','cot','pun','mao')];d=np.full((H,W),9e9,np.float32)
    for i,(p,q,e) in enumerate(((P[0],P[1],1.),(P[1],P[2],1.9),(P[2],P[3],1.9))):
        v=q-p;t=np.clip(((X-p[0])*v[0]+(Y-p[1])*v[1])/(v@v+1e-6),0,1);d=np.minimum(d,np.hypot(X-p[0]-t*v[0],Y-p[1]-t*v[1])*e)
    j,q=np.array(raw['joe'],np.float32),np.array(raw['qu'],np.float32);v=j-q;t=np.clip(((X-q[0])*v[0]+(Y-q[1])*v[1])/(v@v),0,1.1);dc=np.hypot(X-q[0]-t*v[0],Y-q[1]-t*v[1])   # coxa
    d=np.where((dc<78)&(d>78),9e9,d)
    m=np.clip((125-d)/25,0,1)*np.clip((pele-.35)/.3,0,1)*np.clip((Y-(P[0][1]-52+np.clip(P[0][0]-15-X,0,60)))/24,0,1)
    f=h.astype(np.float32);mx,mn=f.max(2),f.min(2);m*=np.clip((( mx-mn)/(mx+1)-.2)/.12,0,1)   # tecido branco (sem cor) fica de fora
    m=cv2.morphologyEx(cv2.GaussianBlur(m,(0,0),2),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    return np.clip(cv2.ximgproc.guidedFilter(h,m,6,60),0,1),f
def metade(s,k,n,mm):
    if (s,k,n) not in cache:
        m,f=bruta(s,k,n,mm['raw']);Y=f@LW
        # manchas roxas da compressão: suaviza só a COR das áreas escuras fora do corpo
        pes=cv2.resize(D[s][k]['P'][n-[0,80][s]],(f.shape[1],f.shape[0])).astype(np.float32)/255
        w=np.clip((75-Y)/25,0,1)*np.clip(1-3*cv2.GaussianBlur(pes,(0,0),5),0,1);dif=f-Y[...,None]
        b=cv2.GaussianBlur(dif*w[...,None],(0,0),14)/(cv2.GaussianBlur(w,(0,0),14)[...,None]+1e-3)
        f=f+(b-dif)*w[...,None]
        ref=REF[s][k];L=Y/ref;p=COR[k]*np.clip(L,0,1)[...,None]**.85+(255-COR[k])*np.clip(L-.82,0,.4)[...,None]*.55+255*np.clip(L-1,0,1)[...,None]*.5
        cache.clear() if len(cache)>4 else None;cache[(s,k,n)]=(m,f,np.clip(p,0,255))
    m,f,p=cache[(s,k,n)];x=np.clip((mm['p']-.18)/.34,0,1);q=(m*.84*x*x*(3-2*x))[...,None]
    o=f*(1-q)+p*q
    return cv2.warpAffine(o,np.float32(mm['A']),(1080,960),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
REF=[[0,0],[0,0]]
for s,pk in((0,36),(1,119)):
    it=next(q for q in M if q['n']==pk)
    for k in(0,1):
        m,f=bruta(s,k,pk,it['m'][k]['raw']);REF[s][k]=float(np.percentile((f@LW)[m>.6],85))
def quadro(i):
    it=M[i];o=np.clip(np.vstack([metade(it['s'],k,it['n'],it['m'][k]) for k in(0,1)]),0,255)
    v=cv2.imread(f'ov/{i:04d}.png',-1).astype(np.float32);a=v[...,3:]/255
    return (o*(1-a)+v[...,:3]*a+.5).clip(0,255).astype(np.uint8)
if sys.argv[1]=='prova':
    fs=[cv2.resize(quadro(int(i)),(540,960),interpolation=cv2.INTER_AREA) for i in sys.argv[3:]];c=5;fs+=[fs[0]*0]*(-len(fs)%c)
    cv2.imwrite(sys.argv[2],np.vstack([np.hstack(fs[j:j+c]) for j in range(0,len(fs),c)]))
else:
    p,P=int(sys.argv[1]),int(sys.argv[2]);I=np.array_split(np.arange(len(M)),P)[p]
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','1','-preset','fast','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[3]],stdin=subprocess.PIPE)
    for i in I:e.stdin.write(quadro(int(i)).tobytes())
    e.stdin.close();e.wait()
