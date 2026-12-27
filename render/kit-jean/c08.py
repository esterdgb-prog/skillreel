from desenho import *
import cv2
DIR='k08';GRAD=.5
SEQ=list(range(0,6))+[5]*34+list(range(6,48))+[48]*16+list(range(48,84,2))+list(range(84,112))+[112]*16+list(range(112,150))+[150]*16+list(range(150,228))+list(range(228,276))+[276]*12+list(range(276,457))
O={}
for i,n in enumerate(SEQ):O.setdefault(n,i)
o=lambda n:O[n] if n in O else O[n+1]
AR=[(12,14,118,88),(14,16,88,66),(16,20,66,62)];AL=[(11,13,95,70),(13,15,70,52),(15,19,52,56)]
VM_,VD_=(38,30,236),(60,205,30)
def d(k,a,b,c,**w):return dict(det=(k,),em=(a,b),y=(0,1920),cor=c,ref=185,**w)
def peito(q):
    """parte de cima da camiseta branca (peito)"""
    f=cv2.GaussianBlur(np.clip(q,0,255).astype(np.uint8),(0,0),2).astype(np.float32);mx,mn=f.max(2),f.min(2);v=((mx>135)&((mx-mn)/(mx+1)<.2)).astype(np.uint8);v[:640]=0;v[1160:]=0;v[:,:330]=0
    v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((13,13),np.uint8));k,c,t,_=cv2.connectedComponentsWithStats(v)
    if k<2:return v.astype(np.float32)
    v=cv2.morphologyEx((c==1+t[1:,4].argmax()).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8));Y,X=np.nonzero(v);s=X*.86+Y*.5;a,b=np.percentile(s,1),np.percentile(s,99);G,H=np.mgrid[:v.shape[0],:1080].astype(np.float32);u=(H*.86+G*.5-a)/(b-a)
    return (cv2.GaussianBlur(v.astype(np.float32),(0,0),1.5)*np.clip((.60-u)/.16,0,1)).astype(np.float32)
CT=lambda X,Y,L:np.clip((X-L[12][0]+66)/14,0,1)
# cena final: borda do braço que passa na frente do rosto, marcada à mão (x em y=850,900,950,1000,1050); à esquerda dela não pinta
from scipy.interpolate import PchipInterpolator
FORCA=.47
BB={318:(288,285,298,312,336),326:(275,272,283,302,329),334:(271,266,272,295,327),342:(278,263,258,262,299),348:(287,278,262,253,253),354:(282,280,273,255,242),360:(332,298,292,277,250),366:(325,310,290,277,246),372:(325,318,310,268,245),378:(312,287,274,263,241),384:(248,242,234,222,211),390:(219,215,223,236,240),396:(252,263,262,261,259),402:(293,302,302,292,287),410:(295,295,303,306,306),418:(349,338,330,324,313),424:(373,370,359,342,317),430:(432,386,380,365,319),436:(444,444,394,382,311),442:(356,350,333,317,298),448:(272,277,281,285,282),456:(266,274,277,268,260)}
BF=PchipInterpolator(list(BB),np.float32(list(BB.values())))
def pescoco(X,Y,n):
    """passo 2: nada de cor à esquerda da alça da camiseta"""
    dy=np.interp(n,(99,106,112,160,168,175),(0,14,4,0,10,6));e=np.interp(Y[:,0]-dy,(700,830,850,875,890,910,935),(418,424,430,427,416,404,398)).astype(np.float32)
    return np.clip((X-e[:,None]+1)/6,0,1)
def rosto(X,Y,n):
    v=BF(min(n,456));e=np.interp(Y[:,0],(850,900,950,1000,1050,1100,1125),(*v,v[-1]-18,-99.)).astype(np.float32);e[Y[:,0]<780]=-99
    return np.clip((X-e[:,None]+4)/7,0,1)
CENAS=[[dict(em=(0,15),y=(0,1920),cor='x',ref=205,propria=peito),dict(em=(24,92),y=(0,1920),cor='v',ref=205,propria=peito),d('a',98,122,'x',ossos=AR,corta=CT,zona=pescoco),d('a',126,176,'v',ossos=[(12,14,185,170),(14,16,170,150),(16,20,120,100)],corta=CT,zona=pescoco),d('b',190,246,'x',zona=lambda X,Y,n:np.clip((X-330)/20,0,1)),d('b',256,300,'v',zona=lambda X,Y,n:np.clip((X-330)/20,0,1)),d('c',322,470,'v',ossos=AR+AL,zona=rosto)]]
A1,A2,B1,B2=o(14),o(24),o(90),o(98);C1,C2=o(122),o(126)
TX=[('<small>1. PEITO</small>SEM ESTUFAR [x]',84,14,228,-7,A1,1),('<small>1. PEITO</small>ESTUFADO [v]',84,14,228,A2,B1,1),('<small>2. COTOVELOS</small>ABERTOS [x]',84,14,228,B2,C1,1),('<small>2. COTOVELOS</small>PRA FRENTE [v]',84,14,228,C2,o(174),1),('<small>3. PÉS</small>LONGE DO BANCO [x]',84,14,228,o(186),o(248),1),('<small>3. PÉS</small>PERTO DO BANCO [v]',84,14,228,o(253),o(302),1),('<small></small>EXECUÇÃO PERFEITA [v]',84,14,228,o(313),999),
('<small></small>COLUNA RETA [x]',68,-55,1330,-7,A1,1),('<small></small>COLUNA LEVEMENTE CURVADA [v]',68,-55,1330,A2+4,B1,1)]
def faixa(z,p,cor,op):
    y=z.copy()
    for w,c,k in((32,PT,.45),(24,BR,1.),(12,cor,1.)):m=nv();trilha(m,p,w);y=comp(y,[(m,c)],k)
    for q in(p[0],p[-1]):
        for r,c in((19,BR),(12,cor)):m=nv();cv2.circle(m,tuple(I(q).tolist()),r*16,255,-1,cv2.LINE_AA,4);y=comp(y,[(m,c)],1.)
    return z+(y-z)*op
import json,os
LA=np.load('k08/da.npz')['L'][...,:2].astype(np.float32)
from scipy.ndimage import gaussian_filter1d as gf
LA=gf(LA,3,axis=0)
def coluna(z,n,i):
    L=LA[n];a,b=L[12]+[-5,45],L[24]+[-10,15];v=b-a;q=np.array([v[1],-v[0]])/np.hypot(*v)      # q aponta para o peito
    if i<A1:return faixa(z,np.linspace(a,b,60),VM_,float(min(sv((i-4)/8),1-sv((i-A1+8)/8))))
    k=float(min(sv((i-A2)/8),1-sv((i-B1+8)/8)));c=float(sv((n-14)/26))
    z=faixa(z,bez(a,(a+b)/2+q*100*c,b),VD_,k);m=a+v*.42+q*170;return seta(z,np.linspace(m,m+q*110,30),float(sv((i-A2-4)/16)),k)
def desenha(z,i,n,h):
    if i<A1 or A2<=i<B1:return coluna(z,n,i)
    if C2+4<=i<o(174):
        k=float(min(sv((i-C2-4)/8),1-sv((i-o(174)+8)/8)));e=LA[150][14]+[95,-10];return seta(z,bez(e,e+[75,-35],e+[160,10]),float(sv((i-C2-4)/18)),k)
    a,b=o(246),o(300);k=float(min(sv((i-a)/8),1-sv((i-b+8)/8)))
    if k>0:z=seta(z,bez((960,1790),(850,1835),(730,1790)),float(sv((i-a)/16)),k)
    return z
