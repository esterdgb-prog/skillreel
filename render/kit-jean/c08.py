from desenho import *
DIR='k08';SEQ=list(range(0,60,2))+list(range(60,150))+[150]*14+list(range(150,228))+list(range(228,276))+[276]*12+list(range(276,457));GRAD=.5
O={}
for i,n in enumerate(SEQ):O.setdefault(n,i)
o=lambda n:O[n] if n in O else O[n+1]
AR=[(12,14,118,88),(14,16,88,66),(16,20,66,62)];AL=[(11,13,95,70),(13,15,70,52),(15,19,52,56)]
def d(k,a,b,c,**w):return dict(det=(k,),em=(a,b),y=(0,1920),cor=c,ref=185,**w)
CENAS=[[d('a',8,116,'x',ossos=AR,corta=lambda X,Y,L:np.clip((X-L[12][0]+66)/14,0,1)),d('a',122,176,'v',ossos=AR,corta=lambda X,Y,L:np.clip((X-L[12][0]+66)/14,0,1)),d('b',190,246,'x',zona=lambda X,Y,n:np.clip((X-330)/20,0,1)),d('b',256,300,'v',zona=lambda X,Y,n:np.clip((X-330)/20,0,1)),d('c',322,470,'v',ossos=AR+AL)]]
TX=[('<small>1. OMBROS</small>SOLTOS [x]',98,14,130,-7,o(118),1),('<small>1. OMBROS</small>ENCAIXADOS [v]',98,14,130,o(121),o(174),1),('<small>2. PÉS</small>LONGE DO BANCO [x]',98,14,130,o(186),o(248),1),('<small>2. PÉS</small>PERTO DO BANCO [v]',98,14,130,o(253),o(302),1),('EXECUÇÃO CERTA [v]<small></small>',98,14,150,o(313),999)]
TX[-1]=('<small></small>EXECUÇÃO CERTA [v]',98,14,150,o(313),999)
def desenha(z,i,n,h):
    a,b=o(130),o(176);k=float(min(sv((i-a)/8),1-sv((i-b+8)/8)))
    if k>0 and n<180:
        L=[m for m in h if m.h['det']==('a',)][-1:]
        if L:c=L[0].L[n-L[0].a][12];z=seta(z,bez(c+[150,-150],c+[185,-20],c+[125,75]),float(sv((i-a)/18)),k)
    a,b=o(246),o(300);k=float(min(sv((i-a)/8),1-sv((i-b+8)/8)))
    if k>0:z=seta(z,bez((960,1790),(850,1835),(730,1790)),float(sv((i-a)/16)),k)
    return z
