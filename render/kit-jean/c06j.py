from c06 import *
from c03j import traco,junta,SUAVE
from scipy.interpolate import CubicSpline
# quadril (metade de cima: curva em C | metade de baixo: reta) e joelhos (quadril, joelho, tornozelo); pontos por quadro do original
QC={138:np.float32([(120,262),(178,330),(232,376),(283,372),(309,328),(301,280)])*2.16}
QR={138:np.float32([(110,703),(258,833)])*2.16}
JO={394:np.float32([[[447,560],[480,443],[452,150]],[[702,560],[641,454],[716,140]],[[430,1562],[402,1425],[436,1125]],[[691,1562],[716,1440],[724,1130]]])}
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
def desenha(z,i,n,h):
    if n in QC:
        z=faixa(z,curva(QC[n]),(38,30,236),1.);z=faixa(z,np.linspace(*QR[n],60),(60,205,30),1.)
        return seta(z,bez((905,900),(905,770),(765,690)),1.,1.)
    if n in JO:
        z=pernas(z,JO[n],1.)
        for y,a,b in((430,(335,390),(790,735)),(1385,(545,480),(585,640))):
            for u,v in(a,b):z=seta(z,np.linspace((u,y),(v,y),30),1.,1.,.8)
    return z
