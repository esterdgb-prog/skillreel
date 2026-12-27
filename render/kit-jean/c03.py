from desenho import *
DIR='k03';BR_=[(12,14,118,88),(14,16,88,70),(16,20,70,66)]
def PESC(X,Y,L):   # corta acima do ombro e tira a tinta do pescoço (faixa curta, para não pegar o antebraço erguido)
    x,y=L[12];d=X-x;c=lambda v:np.clip(v,0,1);perto=c((100-d)/10)
    return (1-(1-c((Y-(y-58))/22))*c((190-d)/12))*(1-c((d-38)/14)*c((y-14-Y)/10)*perto)*(1-c((d-14)/10)*c((y-36-Y)/8)*perto)
CENAS=[[dict(det=('a0','a1'),y=(0,979),cor='v',ossos=BR_,corta=PESC),dict(det=('b0','b1'),y=(979,1920),cor='x',ossos=BR_,corta=PESC)]]
PK=88;SEQ=list(range(0,PK))+[PK]*28+list(range(PK,178))
TX=[('COTOVELO<br>PARADO',78,40,318,5,999),('COTOVELO<br>PRA FRENTE',74,34,1252,12,999)]
def desenha(z,i,n,h):
    k=min(sv((n-34)/16),1-sv((n-122)/12))
    if k>0:
        a,b=h;c=a.L[n][14]+[-4,6];z=circulo(z,c,58+4*np.sin(i/4),k)
        r=b.L[:6,14].mean(0);e=b.L[n][14];z=seta(z,bez(r+[30,40],(r+e)/2+[40,75],e+[-22,78]),float(sv((n-34)/34)),k)
    return z
