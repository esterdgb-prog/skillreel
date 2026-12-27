"""render.py prova <jpg> n n | lupa <jpg> x y w h n n | parte <k>   (n = quadro do video original)"""
import os,sys,subprocess,cv2,numpy as np;cv2.setNumThreads(1)
F=np.load('F.npy',mmap_mode='r');N=len(F);VM,VD=(38,30,236),(70,190,25)
PAUSA={77:14,503:14,570:12,598:16}   # segura o "certo" para dar tempo de ler
SEQ=[n for n in range(N) for _ in range(1+PAUSA.get(n,0))]
TX=[(0,2,55,189),(1,57,79,189),(2,84,125,189),(3,127,178,189),(4,184,226,189),(5,228,274,189),(6,285,425,1340),(7,436,477,189),(8,479,505,189),(9,509,540,189),(10,543,574,189),(11,577,601,189),(12,606,720,189)]   # texto, entra, sai, altura
ESC=[(1,80),(82,180),(182,277),(434,506),(508,602),(604,720)]   # topo escurecido de leve
POS={i:(SEQ.index(a),len(SEQ)-1-SEQ[::-1].index(b) if b<N else 10**6,y) for i,a,b,y in TX}
T=[cv2.imread(f't{i}.png',-1).astype(np.float32) for i in range(13)]
M=[np.load(f'm{k}.npz') for k in range(4)];MM={int(n):(z['M'][i],z['b'].tolist()) for z in [{k:w[k] for k in w.files} for w in M] for i,n in enumerate(z['I']) if (int(n)<603)==(z['b'][2]==1080)}
yy,xx=np.mgrid[:1920,:1080].astype(np.float32);G=(.5*np.clip(1-np.abs(yy-300)/300,0,1)**.8)[:600,:,None];sv=lambda x:(lambda x:x*x*(3-2*x))(float(np.clip(x,0,1)));env=lambda n,a,b,i=5,o=5:sv((n-a)/i)*sv((b-n)/o);K=lambda k:np.ones((k,k),np.uint8)
def classe(n):q,(x,y,s)=MM[n];m=np.zeros((3,1920,1080),np.float32);[m.__setitem__((j,slice(y,y+s),slice(x,x+s)),cv2.resize(q[j],(s,s))/255.) for j in range(3)];return m
def pinta(f,m,cor,forca,ref):
    m=np.clip(cv2.ximgproc.guidedFilter(f,m.astype(np.float32),6,60),0,1);y,x=np.nonzero(m>.01)
    if not len(y):return f
    a,b,c,d=y.min(),y.max()+1,x.min(),x.max()+1;g=f[a:b,c:d].astype(np.float32);L=(g@np.array([.114,.587,.299],np.float32)/ref)[...,None];k=np.array(cor,np.float32);p=k*np.clip(L,0,1)**.85+(255-k)*np.clip(L-.82,0,.4)*.55;q=forca*m[a:b,c:d,None];o=f.copy();o[a:b,c:d]=(g*(1-q)+np.clip(p,0,255)*q).clip(0,255).astype(np.uint8);return o
def maior(m,mn):   # tira ilhas pequenas
    n,lb,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8));return m*cv2.dilate(np.isin(lb,[i for i in range(1,n) if st[i,4]>mn] or [-1]).astype(np.uint8),K(7))
def corpo(n):
    f=np.ascontiguousarray(F[n])
    if 508<=n<=602:   # pes vistos de cima: tenis + canela
        m=classe(n);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);c=np.clip((m.sum(0)-.35)/.3,0,1);pl=(((h[...,0]<17)|(h[...,0]>170))&(h[...,1]>75)&(h[...,2]>90)).astype(np.uint8);pl=cv2.morphologyEx(cv2.morphologyEx(pl,cv2.MORPH_OPEN,K(7)),cv2.MORPH_CLOSE,K(25)).astype(np.float32)
        L=cv2.GaussianBlur(f.max(2).astype(np.float32),(0,0),2);k=maior(c*pl*(yy<1330)*(yy>850),2500);t=(c*(1-pl)*(yy<1130)*(L<72)).astype(np.float32)
        if n in(*range(514,520),*range(542,551),*range(571,579)):   # tenis borrado no passo: mancha escura inteira ligada ao pe
            q,lb=cv2.connectedComponents(((L<98)&(yy>560)&(yy<1130)&(pl<1)).astype(np.uint8));t=np.maximum(t,np.isin(lb,[j for j in np.unique(lb[t>0]) if j]).astype(np.float32))
        t=maior(cv2.morphologyEx(cv2.morphologyEx(t,cv2.MORPH_OPEN,K(9)),cv2.MORPH_CLOSE,K(21))*(1-(k>.5)),3000)
        s=sv((n-541)/3);cor=[p+(q-p)*s for p,q in zip(VM,VD)];e=.84*sv((n-507)/6);f=pinta(f,k,cor,e,175.);f=f if os.environ.get('TENIS')=='0' else pinta(f,t,cor,e,70.)   # TENIS=0: passo 6 sem pintar o tenis
    if n>=608:   # pernas no agachamento final
        m=classe(n);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(np.int16);v=(h[...,1]>120)&((h[...,0]<8)|(h[...,0]>170));e=.84*sv((n-612)/4)
        m1=np.maximum.reduce([classe(j)[1] for j in(n-1,n,min(n+1,N-1))]);sh=(np.clip((m1-.35)/.3,0,1)*(~v)*(h[...,1]<85)*((f[...,0].astype(np.int16)-f[...,2])<8)*(cv2.GaussianBlur(f.max(2),(0,0),2)<150)*(yy>1080)*(yy<1500)).astype(np.float32);sh=cv2.morphologyEx(cv2.morphologyEx(sh,cv2.MORPH_OPEN,K(9)),cv2.MORPH_CLOSE,K(15));sh=maior(sh*(xx<700),900)
        y0=np.nonzero((sh>.5).sum(1)>20)[0];y0=int(y0[0]) if len(y0) else 1200;pl=np.clip((m[0]-.35)/.3,0,1);c,lb,st,ce=cv2.connectedComponentsWithStats((pl>.5).astype(np.uint8));ok=[i for i in range(1,c) if st[i,4]>1200 and st[i,1]>y0-10 and ce[i][0]<680];pl=pl*cv2.dilate(np.isin(lb,ok or [-1]).astype(np.uint8),K(5))
        f=pinta(f,pl,VD,e,175.)   # so a pele: bermuda e tenis sem cor (pedido do cliente); sh serve so para achar a perna
    return f
_c={}
def quadro(i):
    n=SEQ[i]
    if n not in _c:_c.clear();_c[n]=corpo(n)
    o=_c[n].copy()
    for a,b in ESC:
        if a<=n<=b:o[:600]=(o[:600]*(1-G*env(n,a-1,b+1,5,4))+.5).astype(np.uint8)
    for t,(a,b,y) in POS.items():
        if a<=i<=b:
            e=sv((i-a+1)/5);op=e*sv((b-i+1)/4);s=.86+.14*e+.03*np.sin(np.pi*min(1,(i-a)/8));m=T[t]
            if abs(s-1)>.002:m=cv2.warpAffine(m,np.float32([[s,0,540*(1-s)],[0,s,140*(1-s)]]),(1080,260),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
            q=m[...,3:]/255*op;o[y:y+260]=(o[y:y+260]*(1-q)+m[...,:3]*q+.5).clip(0,255).astype(np.uint8)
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
