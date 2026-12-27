from desenho import *
DIR='k10';BR_=[(12,14,125,92),(14,16,92,72),(16,20,72,70)]
PESC=lambda X,Y,L:np.clip((Y-(L[12][1]-62+.45*np.maximum(0,X-L[12][0]-20)*-1))/22,0,1)
CENAS=[[dict(det=('a',),y=(0,961),cor='x',ossos=BR_,corta=PESC,satmax=.47,fecha=95,nucleo=.6,ref=150),dict(det=('b',),y=(961,1920),cor='v',ossos=BR_,corta=PESC,satmax=.47,fecha=95,nucleo=.6,ref=150)]]
PK=28;SEQ=list(range(0,PK))+[PK]*14+list(range(PK,81))+list(range(0,PK))+[PK]*28+list(range(PK,81))
TX=[('COTOVELO<br>SE MEXE',78,60,322,5,999),('COTOVELO<br>PARADO',78,60,1272,12,999)]
def desenha(z,i,n,h):
    k=min(sv((n-9)/9),1-sv((n-48)/8))
    if k>0:
        a,b=h;c=b.L[n][14]+[0,0];z=circulo(z,c,64+4*np.sin(i/4),k)
        r=a.L[:4,14].mean(0);e=a.L[n][14];z=seta(z,bez(r+[45,95],(r+e)/2+[40,150],e+[70,95]),float(sv((n-9)/19)),k)
    return z
