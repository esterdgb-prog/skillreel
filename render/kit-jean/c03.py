from desenho import *
DIR='k03';BR_=[(12,14,118,88),(14,16,88,70),(16,20,70,66)]
PESC=lambda X,Y,L:np.clip((Y-(L[12][1]-58))/22,0,1)*(1-np.clip((X-L[12][0]-38)/14,0,1)*np.clip((L[12][1]-14-Y)/10,0,1))*(1-np.clip((X-L[12][0]-14)/10,0,1)*np.clip((L[12][1]-36-Y)/8,0,1))   # sem tinta no pescoço
CENAS=[[dict(det=('a0','a1'),y=(0,979),cor='v',ossos=BR_,corta=PESC),dict(det=('b0','b1'),y=(979,1920),cor='x',ossos=BR_,corta=PESC)]]
PK=88;SEQ=list(range(0,PK))+[PK]*28+list(range(PK,178))
TX=[('COTOVELO<br>PARADO',78,40,318,5,999),('COTOVELO<br>PRA FRENTE',74,34,1252,12,999)]
def desenha(z,i,n,h):
    k=min(sv((n-34)/16),1-sv((n-122)/12))
    if k>0:
        a,b=h;c=a.L[n][14]+[-4,6];z=circulo(z,c,58+4*np.sin(i/4),k)
        r=b.L[:6,14].mean(0);e=b.L[n][14];z=seta(z,bez(r+[30,40],(r+e)/2+[40,75],e+[-22,78]),float(sv((n-34)/34)),k)
    return z
