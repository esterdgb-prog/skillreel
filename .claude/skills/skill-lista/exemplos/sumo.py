from desenho import *
DIR='k02';SEQ=list(range(1007));GRAD=.62
P=[(23,25,95,72),(25,27,72,58),(24,26,95,72),(26,28,72,58)]
q=lambda k,a,b,c:dict(det=(k,),em=(a,b),y=(0,1920),cor=c,ossos=P,fora=[(11,13,60),(13,15,52),(15,19,50),(12,14,60),(14,16,52),(16,20,50)],satmax=.75,ref=175,corta=lambda X,Y,L:np.clip((Y-(L[23][1]+L[24][1])/2+10)/20,0,1))
CENAS=[[q('a',284,350,'v'),q('c',525,650,'v'),q('e',650,652,'v'),q('e',690,778,'x'),q('e',780,800,'v'),q('f',800,814,'v'),q('f',826,928,'v')],
[dict(det=('b',),em=(420,488),y=(0,1920),cor='v',propria=lambda q:np.zeros(q.shape[:2],np.float32))]]
s=lambda k:f'<small>PASSO {k}</small>'
TX=[(s(1)+'AFASTA OS STEPS',84,14,228,124,252,1),(s(2)+'PONTA DO PÉ PRA FORA',84,14,228,268,353),(s(3)+'INCLINA O TRONCO',84,14,228,357,486,1),(s(4)+'DESCE ABAIXO DO STEP',84,14,228,490,650,1),(s(5)+'JOELHO PRA DENTRO [x]',84,14,228,657,779),(s(5)+'JOELHO PRA FORA [v]',84,14,228,779,816,1),('<small></small>EXECUÇÃO PERFEITA [v]',84,14,228,820,930),(s(6)+'SEGUIR O PERFIL',112,14,1150,934,9999)]
E_=lambda n,a,b,k=8:float(min(sv((n-a)/k),1-sv((n-b+k)/k)))
def desenha(z,i,n,h):
    k=E_(n,205,252);p=float(sv((n-205)/16))
    if k>0:z=seta(z,np.linspace((500,1455),(330,1455),30),p,k);z=seta(z,np.linspace((560,1455),(730,1455),30),p,k)
    k=E_(n,292,350);p=float(sv((n-292)/18))
    if k>0:z=seta(z,bez((330,1475),(250,1470),(185,1415)),p,k);z=seta(z,bez((700,1475),(790,1470),(860,1415)),p,k)
    k=E_(n,436,486)
    for m in h:
        if m.h['det']==('b',) and k>0:
            L=m.L[n-m.a];hp=(L[23]+L[24])/2;om=(L[11]+L[12])/2;R=np.hypot(*(om-hp))*1.1;z=linha(z,hp,hp-[0,R],k*.95,BR,6,(4,17));z=linha(z,hp,om,k,(70,210,25))
    k=E_(n,528,606);z=seta(z,np.linspace((905,1080),(905,1400),30),float(sv((n-528)/30)),k)
    k=E_(n,708,776);z=seta(z,np.linspace((800,1190),(668,1190),30),float(sv((n-708)/16)),k)
    k=E_(n,782,815);z=seta(z,np.linspace((590,1190),(735,1190),30),float(sv((n-782)/14)),k)
    return z
