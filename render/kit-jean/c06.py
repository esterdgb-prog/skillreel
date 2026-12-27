from desenho import *
DIR='k06';z1=lambda X,Y,n:np.clip((X-262)/15,0,1);z2=lambda y:(lambda X,Y,n:np.clip((y-Y)/15,0,1)*np.clip((X-330)/20,0,1)*np.clip((860-X)/20,0,1))
R1=[(0,0),(48,0),(56,1),(236,1),(244,0),(275,0)];R2=[(276,0),(318,0),(326,1),(470,1),(478,0),(511,0)]
CENAS=[[dict(det=('a0',),y=(0,983),cor='x',zona=z1,p=R1,fecha=95,ref=185),dict(det=('b0',),y=(983,1920),cor='v',zona=z1,p=R1,fecha=95,ref=185)],
[dict(det=('a1',),y=(0,969),cor='x',zona=z2(600),p=R2,fecha=15,ref=185),dict(det=('b1',),y=(969,1920),cor='v',zona=z2(1585),p=R2,fecha=15,ref=185)]]
P1,P2=138,394
SEQ=list(range(0,P1,2))+[P1]*28+list(range(P1,276,2))+list(range(276,P2,2))+[P2]*28+list(range(P2,512,2))
C=SEQ.index(276)
TX=[('QUADRIL SAI<br>DO BANCO',74,62,318,5,C),('QUADRIL APOIADO',74,358,1088,12,C),('JOELHOS<br>PRA<br>DENTRO',78,62,318,C+4,999),('JOELHOS<br>NA LINHA<br>DO PÉ',78,62,1276,C+10,999)]
def desenha(z,i,n,h):
    if n<276:
        k=min(sv((n-84)/12),1-sv((n-200)/12));z=seta(z,bez((800,905),(790,800),(672,745)),float(sv((n-84)/40)),k)
    else:
        k=min(sv((n-338)/12),1-sv((n-446)/12));p=float(sv((n-338)/40))
        for y,a,b in((420,(395,455),(765,705)),(1395,(525,455),(610,680))):
            for u,v in(a,b):z=seta(z,np.linspace((u,y),(v,y),30),p,k,.8)
    return z
