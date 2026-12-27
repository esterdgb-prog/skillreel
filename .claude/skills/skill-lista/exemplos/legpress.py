from legpress_base import *
from biceps import traco,junta,SUAVE
from scipy.interpolate import CubicSpline,PchipInterpolator
# linha coluna + glúteo: formas marcadas à mão; entre elas a linha dobra como uma corda (ângulo e comprimento interpolados, não os pontos)
N0=[(259,566),(352,653),(445,737),(535,808),(615,842),(692,818)]
C0=[(259,566),(384,713),(501,812),(611,804),(664,715),(658,628)];C1=[(259,566),(372,702),(484,797),(592,790),(652,705),(655,615)]
M0=[(259,566),(368,682),(470,782),(572,828),(648,788),(674,712)]
def corda(P):
    P=np.float32(P);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];p=CubicSpline(s,P)(np.linspace(0,s[-1],400));d=np.diff(p,axis=0);L=np.hypot(*d.T).sum();a=np.unwrap(np.arctan2(d[:,1],d[:,0]));return np.r_[a,L]
_n,_m,_a,_b=map(corda,(N0,M0,C0,C1));QS=PchipInterpolator([0,82,113,138,180,200,218,238,262,276],np.stack([_n,_n,_m,_a,_b,_b*.9+_a*.1,_a*.7+_m*.3,_m*.55+_n*.45,_n,_n]))
def linhaq(n,o=(259,566)):
    q=QS(n);d=np.stack([np.cos(q[:-1]),np.sin(q[:-1])],1)*q[-1]/399;return np.float32(np.r_[[[0,0]],np.cumsum(d,0)][::4]+o)
QR=linhaq(0,(238,1518))
JN=[276,310,330,350,370,394,420,440,460,480,512]
JX=dict(cj1=[(430,300),(470,322),(478,350),(488,377),(489,410),(480,443),(476,442),(488,376),(465,328),(434,302),(436,295)],cj2=[(690,305),(676,330),(660,352),(650,377),(642,412),(641,454),(637,446),(640,376),(682,330),(695,306),(700,303)],
ct1=[(425,-80),(430,-15),(443,50),(450,92),(452,122),(452,150),(450,155),(448,90),(434,10),(425,-60),(424,-90)],ct2=[(735,-80),(724,-15),(722,45),(722,88),(720,115),(716,140),(718,145),(722,80),(727,5),(738,-60),(738,-90)],
bj1=[(440,1240),(412,1285),(400,1322),(397,1358),(399,1398),(402,1425),(401,1428),(399,1376),(398,1322),(418,1284),(442,1255)],bj2=[(695,1245),(712,1285),(720,1318),(722,1355),(720,1400),(716,1440),(722,1436),(725,1380),(721,1326),(712,1284),(696,1262)],
bt1=[(425,880),(422,955),(430,1000),(432,1052),(434,1090),(436,1125),(432,1148),(430,1088),(428,1015),(422,940),(422,870)],bt2=[(735,880),(728,950),(728,995),(728,1050),(728,1085),(724,1130),(726,1142),(728,1082),(726,1010),(732,935),(735,870)])
JF={k:PchipInterpolator(JN,np.float32(v)) for k,v in JX.items()};QD=dict(c1=(447,560),c2=(702,560),b1=(430,1562),b2=(691,1562))
def curva(P):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return np.float32(CubicSpline(s,P)(np.linspace(0,s[-1],120)))
def faixa(z,p,cor,op):
    y=z.copy()
    for w,c,k in((34,PT,.45),(26,BR,1.),(13,cor,1.)):m=nv();trilha(m,p,w);y=comp(y,[(m,c)],k)
    for q in(p[0],p[-1]):
        for r,c in((21,BR),(13,cor)):m=nv();cv2.circle(m,tuple(I(q).tolist()),r*16,255,-1,cv2.LINE_AA,4);y=comp(y,[(m,c)],1.)
    return z+(y-z)*op
def pernas(z,P,op):
    y=z.copy()
    for a,b,c in P:
        y=traco(y,a,b);y=traco(y,b,c)
        for p in(a,b,c):y=junta(y,p,1.,16)
    return z+(y-z)*op*SUAVE
def metade(z,y0,y1,f):
    """desenha sem passar para a outra metade da tela"""
    y=f(z.copy());z=z.copy();z[y0:y1]=y[y0:y1];return z
def desenha(z,i,n,h):
    if n<276:
        k=float(min(sv((i-7)/8),1-sv((i-C+9)/8)))
        if k>0:z=faixa(z,linhaq(n),(38,30,236),k);z=faixa(z,QR,(60,205,30),k)
        k=min(sv((n-84)/12),1-sv((n-200)/12));return seta(z,bez((905,900),(905,770),(765,690)),float(sv((n-84)/40)),k)
    k=float(sv((i-C-5)/8));J={q:np.float32(f(n)) for q,f in JF.items()}
    if k>0:
        for m,a,b in(('c',0,969),('b',969,1920)):z=metade(z,a,b,lambda y:pernas(y,[(np.float32(QD[m+t]),J[m+'j'+t],J[m+'t'+t]) for t in '12'],k))
    k=min(sv((n-338)/12),1-sv((n-446)/12));p=float(sv((n-338)/40))
    for y,a,b in((430,(335,390),(790,735)),(1385,(545,480),(585,640))):
        for u,v in(a,b):z=seta(z,np.linspace((u,y),(v,y),30),p,k,.8)
    return z
