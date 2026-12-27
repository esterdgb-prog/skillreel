"""render.py prova <jpg> n n | lupa <jpg> x y w h n n | parte <k>   (n = quadro do video original)"""
import sys,subprocess,cv2,numpy as np;cv2.setNumThreads(1)
F=np.load('F.npy',mmap_mode='r');N=len(F);VM,VD=(38,30,236),(70,190,25)
PAUSA={275:16,334:20,388:20}   # segura o "certo" para dar tempo de ler
SEQ=[n for n in range(N) for _ in range(1+PAUSA.get(n,0))]
TX=[(0,92,133),(1,134,169),(2,192,258),(3,259,282),(4,287,329),(5,330,339),(6,344,383),(7,384,397),(8,408,486)]   # texto, entra, sai (quadros do original)
POS={}   # quadro de saida em que cada texto entra e sai
for i,a,b in TX:POS[i]=(SEQ.index(a),len(SEQ)-1-SEQ[::-1].index(b))
T=[cv2.imread(f't{i}.png',-1).astype(np.float32) for i in range(9)];Y0=130
M=[np.load(f'm{k}.npz') for k in range(4)];MM={int(n):(d['M'][i],int(d['y0'])) for d in ({k:z[k] for k in z.files} for z in M) for i,n in enumerate(d['I'])}
yy,xx=np.mgrid[:1920,:1080].astype(np.float32);sv=lambda x:(lambda x:x*x*(3-2*x))(float(np.clip(x,0,1)));env=lambda n,a,b,i=5,o=5:sv((n-a)/i)*sv((b-n)/o)
def classe(n):q,y=MM[n];m=np.zeros((1920,1080),np.float32);m[y:y+1080]=cv2.resize(q,(1080,1080),interpolation=cv2.INTER_LINEAR)/255.;return np.clip((m-.35)/.3,0,1)
def pinta(f,m,cor,forca,ref):
    m=np.clip(cv2.ximgproc.guidedFilter(f,cv2.GaussianBlur(m.astype(np.float32),(0,0),2),6,60),0,1);y,x=np.nonzero(m>.01)
    if not len(y):return f
    a,b,c,d=y.min(),y.max()+1,x.min(),x.max()+1;g=f[a:b,c:d].astype(np.float32);L=(g@np.array([.114,.587,.299],np.float32)/ref)[...,None];k=np.array(cor,np.float32);p=k*np.clip(L,0,1)**.85+(255-k)*np.clip(L-.82,0,.4)*.55;q=forca*m[a:b,c:d,None];o=f.copy();o[a:b,c:d]=(g*(1-q)+np.clip(p,0,255)*q).clip(0,255).astype(np.uint8);return o
def tracos(f):b,g,r=[f[...,i].astype(np.int16) for i in range(3)];return ((g>225)&(r<70)&(b<70)).astype(np.uint8),((r>212)&(g<22)&(b<24)).astype(np.uint8)
def borda(f,f0,ver):   # contorno branco em volta do traco que ja existe no video
    m=tracos(f0)[0 if ver else 1];m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));n,lb,st,_=cv2.connectedComponentsWithStats(m)
    if n<2:return f
    j=1+int(np.argmax(st[1:,2]))
    if st[j,2]<60:return f
    m=(lb==j).astype(np.uint8);e=lambda k:cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))).astype(np.float32),(0,0),1)[...,None];o=f*(1-e(23))+255*e(23);c=np.array((40,255,30) if ver else (20,10,235),np.float32);return (o*(1-e(7))+c*e(7)).clip(0,255).astype(np.uint8)
def corpo(n):
    f0=np.ascontiguousarray(F[n]);f=f0;mix=lambda a,b:[p+(q-p)*sv((n-a)/(b-a)) for p,q in zip(VM,VD)]
    if 91<=n<=170:   # pernas
        k=env(n,91,170,6,6);m=classe(n);h=cv2.cvtColor(f0,cv2.COLOR_BGR2HSV);v=tracos(f0)[0]
        if v.sum()>200:
            cp=(((h[...,0]<16)|(h[...,0]>172))&(h[...,1]>70)&(h[...,2]>95)&(yy>1060)&(yy<1330)&(xx>450)&(xx<650)).astype(np.uint8);cp=cv2.morphologyEx(cp,cv2.MORPH_OPEN,np.ones((7,7),np.uint8));m=np.maximum(m,cv2.morphologyEx(cp,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)))
        m=m*np.clip((yy-1060)/8,0,1)*(xx>300)*(xx<800);t=cv2.dilate(v,np.ones((3,3),np.uint8));f=pinta(f0,m*(1-t),mix(134,137),.84*k,170.);f[t>0]=f0[t>0]
    if 288<=n<=340:   # bermuda
        L=cv2.GaussianBlur(f0.max(2).astype(np.float32),(0,0),3);m=classe(n)*(L<120)*(yy>480)*(xx<760);c,lb,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8))
        if c>1:m=m*cv2.dilate((lb==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((9,9),np.uint8));f=pinta(f0,m,mix(328,331),.86*env(n,288,340,5,4),62.)
    if 295<=n<=337:f=borda(f,f0,n>=330)
    if 346<=n<=394:f=borda(f,f0,n>=384)
    return f
_c={}
def quadro(i):
    n=SEQ[i]
    if n not in _c:_c.clear();_c[n]=corpo(n)
    o=_c[n]
    for t,(a,b) in POS.items():
        if a<=i<=b:
            e=sv((i-a+1)/5);op=e*sv((b-i+1)/4);s=.86+.14*e+.03*np.sin(np.pi*min(1,(i-a)/8));m=T[t]
            if abs(s-1)>.002:m=cv2.warpAffine(m,np.float32([[s,0,540*(1-s)],[0,s,140*(1-s)]]),(1080,260),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
            q=m[...,3:]/255*op;o=o.copy();o[Y0:Y0+260]=(o[Y0:Y0+260]*(1-q)+m[...,:3]*q+.5).clip(0,255).astype(np.uint8)
    return o
if sys.argv[1]=='prova':
    v=[]
    for n in map(int,sys.argv[3:]):q=cv2.resize(quadro(SEQ.index(n)),(432,768),interpolation=cv2.INTER_AREA);cv2.putText(q,str(n),(6,28),0,.9,(0,255,255),2);v.append(q)
    c=6;v+=[v[0]*0]*(-len(v)%c);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(v[i:i+c]) for i in range(0,len(v),c)]))
elif sys.argv[1]=='lupa':
    x,y,w,h=map(int,sys.argv[3:7]);cv2.imwrite(sys.argv[2],np.hstack([quadro(SEQ.index(int(n)))[y:y+h,x:x+w] for n in sys.argv[7:]]))
elif sys.argv[1]=='parte':
    k=int(sys.argv[2]);I=np.array_split(np.arange(len(SEQ)),4)[k];p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-qp','6','-preset','ultrafast','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'p{k}.mp4'],stdin=subprocess.PIPE)
    for i in I:p.stdin.write(quadro(int(i)).tobytes())
    p.stdin.close();p.wait();print(k,len(I))
