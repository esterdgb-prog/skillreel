"""render.py texto | prova <jpg> n n n | parte <k>   (coordenadas do corpo em 720x1280; saida 1080x1920)"""
import sys,cv2,numpy as np,subprocess,warnings;warnings.simplefilter('ignore');cv2.setNumThreads(1)
from scipy.signal import savgol_filter
F=np.load('F.npy',mmap_mode='r');N=len(F);A,B=250,412
C=[0,131,219,296,399,517,582,663,771,870,1000,N]; passo=lambda n:int(np.searchsorted(C,n,'right'))
VM,VD,AM,PT=(38,30,236),(70,190,25),(10,214,255),(13,11,11)
EL=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
# ---------- texto original: recorta uma vez por passo (mediana dos quadros) e reconstroi a parede atras ----------
def letra(f):
    w=(f.astype(int).min(2)>205).astype(np.uint8);hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);H=hsv[...,0]
    e=((hsv[...,1]>150)&(hsv[...,2]>45)&((H<6)|(H>172)|((H>45)&(H<80)))).astype(np.uint8);e=cv2.morphologyEx(e,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(e);em=np.zeros_like(e)
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        if ar<350 or not(90<x<640) or hh<25:continue
        if 40<np.median(H[lb==i])<90 and ww>35:
            r=11;x-=1;y-=1;ww+=2;hh+=2;cv2.rectangle(em,(x+r,y),(x+ww-r,y+hh),1,-1);cv2.rectangle(em,(x,y+r),(x+ww,y+hh-r),1,-1)
            for p in((x+r,y+r),(x+ww-r,y+r),(x+r,y+hh-r),(x+ww-r,y+hh-r)):cv2.circle(em,p,r,1,-1)
        else:em[lb==i]=1
    n,lb,st,_=cv2.connectedComponentsWithStats(w);o=np.zeros_like(w)
    for i in range(1,n):
        x,y,ww,hh,ar=st[i]
        if ar>25 and hh<62 and ww<90 and x>90 and x+ww<640 and y+hh<B-A-1:o[lb==i]=1
    return o,em
def texto():
    med=[np.median(F[np.linspace(C[s]+1,C[s+1]-2,15).astype(int),A-12:B+12],0).astype(np.uint8) for s in range(11)]
    ms=[letra(m[12:-12]) for m in med];gr=[cv2.dilate(o,EL(17))|cv2.dilate(e,np.ones((21,21),np.uint8)) for o,e in ms]
    st=np.stack([m[12:-12] for m in med]).astype(np.float32);st[np.stack(gr)>0]=np.nan;bg=np.nanmedian(st,0);fa=np.isnan(bg[...,0]).astype(np.uint8)
    bg=cv2.inpaint(np.nan_to_num(bg).astype(np.uint8),fa,5,cv2.INPAINT_TELEA);cam,alf=[],[]
    for (o,e),m in zip(ms,med):
        a=np.zeros(m.shape[:2],np.float32);a[12:-12]=cv2.GaussianBlur((cv2.dilate(o,EL(9))|cv2.dilate(e,np.ones((3,3),np.uint8))).astype(np.float32),(0,0),.9)
        t=(1080,int(m.shape[0]*1.5));cam.append(cv2.resize(m,t,interpolation=cv2.INTER_CUBIC));alf.append((cv2.resize(a,t,interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8))
        q=np.nonzero(alf[-1].max(1)>99)[0];print('passo',len(cam),'texto y',q[0]+int((A-12)*1.5),q[-1]+int((A-12)*1.5))
    np.savez('texto.npz',bg=bg,gr=np.stack(gr),cam=np.stack(cam),alf=np.stack(alf))
if sys.argv[1]=='texto':texto();sys.exit()
T=np.load('texto.npz');T={k:T[k] for k in T.files}
D=[np.load(f'd{k}.npz',mmap_mode='r') for k in range(4)];ini=np.cumsum([0]+[len(d['L']) for d in D]);PK=[None]*4
def seg(n):
    k=int(np.searchsorted(ini,n,'right'))-1
    if PK[k] is None:PK[k]=(D[k]['P'],D[k]['R'])
    o=[]
    for a in PK[k]:
        m=np.zeros((1280,720),np.float32);m[400:1120]=cv2.resize(a[n-ini[k]],(720,720),interpolation=cv2.INTER_LINEAR)/255.;o.append(m)
    return o
L=savgol_filter(np.concatenate([d['L'] for d in D]),5,2,axis=0).astype(np.float32);LS=savgol_filter(L,21,2,axis=0)
sv=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1));env=lambda n,a,b,i=8,o=10:float(sv((n-a)/i)*sv((b-n)/o))
# ---------- zoom por passo: (zoom, ancora x, ancora y) ----------
ZM=[(1.16,640,700),(1.16,560,740),(1.2,640,640),(1.2,640,740),(1.2,600,740),(1.2,600,740),(1.18,600,640),(1.2,560,700),(1.2,640,740),(1.13,600,470),(1.13,600,470)]
ZOOM=False   # v2: cliente pediu sem zoom
def cam(n):
    if not ZOOM:return 1.,0.,0.
    s=passo(n)-1;z,ax,ay=ZM[s];a,b=C[s],C[s+1];e=sv((n-a)/26)*(1 if s==10 else sv((b-1-n)/25));z=1+(z-1)*(e*(.93+.07*np.clip((n-a)/(b-a),0,1)));return z,-(z-1)*ax,-(z-1)*ay
yy,xx=np.mgrid[:1280,:720].astype(np.float32)
def dist(l,ix):
    d=np.full((1280,720),9e9,np.float32);h,k,c=[l[j] for j in ix]
    for p,q in((h,k),(k,c)):
        v=q-p;u=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1.05);d=np.minimum(d,np.hypot(xx-p[0]-u*v[0],yy-p[1]-u*v[1]))
    return d
def proj(p,q):v=q-p;return ((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v)
def semmao(l,raio):   # tira a mao que aponta (punho -> ponta do dedo) da pintura
    a,b=l[16],l[16]+(l[20]-l[16])*1.75;v=b-a;u=np.clip(proj(a,b),0,1);d=np.hypot(xx-a[0]-u*v[0],yy-a[1]-u*v[1]);d=np.minimum(d,np.hypot(xx-l[22,0],yy-l[22,1])+3);
    e=l[16]+(l[20]-l[16])*1.12;v=e-a;u=np.clip(proj(a,e),0,1);d3=np.hypot(xx-a[0]-u*v[0],yy-a[1]-u*v[1]);esq=np.clip((-(v[0]*(yy-a[1])-v[1]*(xx-a[0])))/np.hypot(*v)*-1/3+1,0,1)   # dedos dobrados: lado esquerdo da mao
    return np.clip((d-raio)/4,0,1)*(1-esq*np.clip((31-d3)/4,0,1))
DIR,ESQ=(24,26,28),(23,25,27);rest=np.median(L[775:805,28],0)
def pinta(f,src,m,cor,forca,ref=None):
    Y=f@np.array([.114,.587,.299],np.float32);r=ref or np.percentile(Y[m>.6],85) if (m>.6).sum()>200 else 150;LL=(Y/r)[...,None];cor=np.array(cor,np.float32)
    p=cor*np.clip(LL,0,1)**.85+(255-cor)*np.clip(LL-.82,0,.4)*.55;q=forca*m[...,None];return f*(1-q)+np.clip(p,0,255)*q
def corpo(n,f,src):
    l=L[n];s=passo(n)
    if s==4:
        k=env(n,296,396,7,14)
        if k<=0:return f
        g=sv((n-326)/3);cor=[a+(b-a)*g for a,b in zip(VM,VD)];P,_=seg(n);m=np.clip((P-.35)/.3,0,1);dl,dr=dist(l,ESQ),dist(l,DIR)
        h2,k2,c2=[L[n,j] for j in DIR]
        lado=np.clip((xx-np.interp(yy,[h2[1],k2[1],c2[1]],[h2[0],k2[0],c2[0]])-np.interp(yy,[800,900,1000],[8,17,15]))/5,0,1)   # perna de tras: so o que aparece a direita da perna da frente
        sep=sv((np.hypot(*(l[25]-l[26]))-28)/22);cap=np.clip((62-dl)/10,0,1)*np.clip((dr-dl+4)/6,0,1)
        m*=np.maximum(lado*np.clip((90-dl)/10,0,1)*(1-sep),cap*sep) if n<340 else cap
        ty=np.clip((yy-(min(l[23,1],l[24,1])+64))/8,0,1);tu=np.clip((proj(l[23],l[25])-.2)/.06,0,1)*np.clip((yy-l[25,1]+75)/8,0,1);m*=ty*(1-sep)+tu*sep
        m*=np.clip((.95-proj(l[25],l[27]))/.04,0,1);m*=1-sep+sep*semmao(l,13)
    elif s in(9,10,11):
        k=float(sv((np.hypot(*(l[28]-rest))-14)/60))*(1 if s<11 else 1-sv((n-1006)/12))
        if s==11:k=max(k,1-sv((n-1008)/14)) 
        if s==10 and n>985:k=1.
        if k<=0:return f
        cor=VM if s==9 else VD;P,_=seg(n);m=np.clip((P-.35)/.3,0,1);d,d2=dist(l,DIR),dist(l,ESQ);m*=np.clip((62-d)/10,0,1)*np.clip((d2-d+4)/6,0,1)*np.maximum(np.clip((yy-l[24,1]-38)/8,0,1),np.clip((proj(l[24],l[26])-.42)/.06,0,1))*np.clip((.96-proj(l[26],l[28]))/.04,0,1)
        for j in(16,18,20,22):m*=np.clip((np.hypot(xx-l[j,0],yy-l[j,1])-22)/5,0,1)
        if np.hypot(*(l[28]-rest))<90:m*=np.clip((np.interp(yy,l[[24,26,28],1],l[[24,26,28],0])+31-xx)/5,0,1)
    elif s==8:
        k=env(n,676,764,14,14)*(.78+.22*np.cos((n-690)/30*2*np.pi*1.1))
        if k<=0:return f
        q=LS[n];hp=(q[23]+q[24])/2;om=(q[11]+q[12])/2;c=hp+(om-hp)*.27;_,R=seg(n);r=np.hypot((xx-c[0])/64,(yy-c[1])/62);m=np.clip((R-.4)/.3,0,1)*np.clip((1.12-r)/.42,0,1);m*=(yy<hp[1]+22)
        return pinta(f,src,m,VD,.8*k,ref=95.)
    else:return f
    m=np.clip(cv2.ximgproc.guidedFilter(src,cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2),4,60),0,1);return pinta(f,src,m,cor,.84*k)
# ---------- desenhos ----------
def comp(z,camadas,op):
    if op<=0:return z
    for m,cor in camadas:
        y,x=np.nonzero(m[::4,::4].any(1))[0],np.nonzero(m[::4,::4].any(0))[0]
        if not len(y):continue
        a,b,c,d=max(0,y[0]*4-4),y[-1]*4+8,max(0,x[0]*4-4),x[-1]*4+8;q=m[a:b,c:d,None].astype(np.float32)/255*op;z[a:b,c:d]=z[a:b,c:d]*(1-q)+np.array(cor,np.float32)*q
    return z
I=lambda p:np.round(np.asarray(p)*16).astype(np.int32);nv=lambda:np.zeros((1920,1080),np.uint8)
def trilha(m,p,w,dash):
    if dash is None:cv2.polylines(m,[I(p)],False,255,w,cv2.LINE_AA,4);return
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];on=dash[0];a=0.
    while a<s[-1]:
        t=np.linspace(a,min(a+on,s[-1]),8);cv2.polylines(m,[I(np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])])],False,255,w,cv2.LINE_AA,4);a+=dash[0]+dash[1]
def seta(z,pts,prog,op,dash=None,e=1.):
    """pts: curva inteira (Nx2) em 1080p; cresce com prog"""
    if prog<=.12 or op<=0:return z
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];t=np.linspace(0,s[-1]*prog,60);p=np.c_[np.interp(t,s,pts[:,0]),np.interp(t,s,pts[:,1])];v=p[-1]-p[-6];v/=np.hypot(*v)+1e-6;q=np.array([-v[1],v[0]]);k=e*min(1,prog/.35)
    tri=np.array([p[-1]+q*38*k,p[-1]+v*50*k,p[-1]-q*38*k]);o=[]
    for w,j,cor in((31,17,PT),(18,4,AM)):
        m=nv();trilha(m,p,max(1,int(w*(.6+.4*k)*e)),dash);cv2.fillPoly(m,[I(tri)],255,cv2.LINE_AA,4);cv2.polylines(m,[I(tri)],True,255,j,cv2.LINE_AA,4);o.append((m,cor))
    return comp(z,o,op)
def bez(a,c,b,n=80):t=np.linspace(0,1,n)[:,None];a,c,b=map(lambda v:np.asarray(v,np.float32),(a,c,b));return (1-t)**2*a+2*t*(1-t)*c+t*t*b
def circulo(z,c,r,op):
    o=[]
    for w,cor in((24,PT),(13,AM)):m=nv();cv2.circle(m,tuple(I(c).tolist()),int(r*16),255,w,cv2.LINE_AA,4);o.append((m,cor))
    return comp(z,o,op)
def linha(z,a,b,op,cor,w=13,dash=None):
    o=[];p=np.linspace(a,b,60)
    for ww,c in((w+11,PT),(w,cor)):m=nv();trilha(m,p,ww,dash);o.append((m,c))
    return comp(z,o,op)
med=lambda a,b,j:np.median(L[a:b,j],0)
def desenha(n,z,X):
    s=passo(n);pr=lambda a,b:float(sv((n-a)/(b-a)));u=lambda p:X(np.atleast_2d(np.asarray(p,np.float32)))
    if s==1:z=seta(z,u(np.linspace((492,548),(572,548),40)),pr(58,74),env(n,56,127,6,8))
    if s==2:z=seta(z,u(bez((520,1112),(430,1136),(350,1112))),pr(143,163),env(n,142,212))
    if s==3:
        h=(LS[n,15]+LS[n,19])/2+np.array([12,0]);c=u(h)[0];k=env(n,236,288,8,10);z=circulo(z,c,70*(1.35-.35*sv((n-236)/9))+4*np.sin(n/4),k)
    if s==4:
        f,b=med(356,380,31),med(300,316,28);z=seta(z,u(bez((b[0]-34,f[1]+42),((b[0]+f[0])/2,f[1]+84),(f[0]+25,f[1]+40))),pr(324,350),env(n,323,392))
    if s==5:
        a,b=med(440,500,28),med(440,500,27);c=((a[0]+b[0])/2+22,b[1]+8);t=np.radians(np.linspace(8,128,80));z=seta(z,u(np.c_[c[0]+132*np.cos(t),c[1]+88*np.sin(t)]),pr(402,436),env(n,401,508,6,10))
    if s==6:
        k=env(n,520,575,8,9);z=circulo(z,u(LS[n,25])[0],80*(1.35-.35*sv((n-520)/9))+5*np.sin(n/4),k)
    if s==7:
        q=LS[n];hp=(q[23]+q[24])/2;om=(q[11]+q[12])/2;k=env(n,592,655,9,9);c=np.hypot(*(om-hp))
        z=linha(z,u(hp)[0],u(hp-[0,c])[0],k,(255,255,255),9,(26,24));z=linha(z,u(hp)[0],u(om)[0],k,AM)
        m=u(hp)[0];cv2.circle(z,(int(m[0]),int(m[1])),1,(0,0,0),-1) if k>1 else None
    if s==9:
        a,f=med(775,805,27),L[826:834,32].min(0);z=seta(z,u(bez((a[0]-42,a[1]+53),((a[0]+f[0])/2,a[1]+84),(max(f[0],138)+32,f[1]+96))),pr(809,829),env(n,808,866,6,12))
    if s==10:
        a,f=med(935,975,27),med(938,965,32);z=seta(z,u(bez((a[0]-42,a[1]+36),(f[0]+84,a[1]-8),(f[0]+18,f[1]+76))),pr(907,935),env(n,906,994))
    if s==11:
        z=seta(z,u(bez((200,1012),(275,1086),(352,1062))),pr(1001,1018),env(n,1000,1099,5,9),dash=(26,34))
    return z
gy=np.clip((np.arange(1920)-235)/135,0,1);TE=(.16+.84*gy*gy*(3-2*gy)).astype(np.float32)[:,None,None]
def quadro(n):
    src=np.ascontiguousarray(F[n]);f=src.astype(np.float32);s=passo(n)-1;g=cv2.GaussianBlur(T['gr'][s].astype(np.float32),(0,0),2)[...,None];f[A:B]=f[A:B]*(1-g)+T['bg']*g if ZOOM else f[A:B]
    f=corpo(n,f,src);z,tx,ty=cam(n);M=np.float32([[1.5*z,0,1.5*tx],[0,1.5*z,1.5*ty]]);o=cv2.warpAffine(f.astype(np.float32),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)
    b=cv2.GaussianBlur(o,(0,0),1.6);o=(o+.55*(o-b)).clip(0,255)*(TE if ZOOM else 1);o=desenha(n,o,lambda p:p*(1.5*z)+np.array([1.5*tx,1.5*ty],np.float32))
    y=int((A-12)*1.5);a=T['alf'][s][...,None].astype(np.float32)/255;h=a.shape[0];o[y:y+h]=o[y:y+h]*(1-a)+T['cam'][s]*a;return (o+.5).clip(0,255).astype(np.uint8)
if sys.argv[1]=='prova':
    v=[]
    for n in map(int,sys.argv[3:]):
        q=cv2.resize(quadro(n),(432,768),interpolation=cv2.INTER_AREA)[110:];cv2.putText(q,str(n),(6,28),0,.9,(0,255,255),2);v.append(q)
    c=6;v+=[v[0]*0]*(-len(v)%c);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(v[i:i+c]) for i in range(0,len(v),c)]))
elif sys.argv[1]=='parte':
    k=int(sys.argv[2]);I_=np.array_split(np.arange(N),4)[k]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-qp','6','-preset','ultrafast','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'p{k}.mp4'],stdin=subprocess.PIPE)
    for n in I_:p.stdin.write(quadro(n).tobytes())
    p.stdin.close();p.wait();print(k,len(I_))
elif sys.argv[1]=='lupa':   # lupa <jpg> x y w h n n ...
    x,y,w,h=map(int,sys.argv[3:7]);cv2.imwrite(sys.argv[2],np.hstack([quadro(int(n))[y:y+h,x:x+w] for n in sys.argv[7:]]))
