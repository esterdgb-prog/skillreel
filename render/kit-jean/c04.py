from falado import *
DIR='k04';SEQ=list(range(630));GRAD=.72;CORTES=(183,360,546)
A=(900,1700,150,960,135,34,(500,.004));B=(850,1560,500,900,165,60);C=(850,1700,150,800)
T=[dict(det=(k,),em=(a,b),y=(0,1920),cor='x',propria=lambda q:np.zeros(q.shape[:2],np.float32)) for k,a,b in(('a',0,183),('c',360,546))]
CENAS=[[pinta(4,80,'x',A),pinta(84,183,'v',A),pinta(187,244,'x',B),pinta(264,360,'v',B),pinta(364,442,'x',C),pinta(449,546,'v',C)],T]
s1,s2,s3='<small>1. AFUNDO</small>','<small>2. STIFF</small>','<small>3. BÚLGARO</small>'
TX=[(s1+'TRONCO RETO [x]',84,-96,228,-7,80,1),(s1+'TRONCO INCLINADO [v]',84,-96,228,84,183),(s2+'BARRA LONGE [x]',84,14,228,185,246,1),(s2+'BARRA PERTO DA PERNA [v]',84,14,228,262,360),(s3+'TRONCO RETO [x]',84,-96,228,362,443,1),(s3+'TRONCO INCLINADO [v]',84,-96,228,448,546),
('<small></small>PRA PARAR DE<br>ERRAR NOS TREINOS',98,14,1290,552,591,1),('<small></small>SEGUE O PERFIL<b>@jeanoliveiratreinador</b>',112,14,1290,594,999)]
def desenha(z,i,n,h):
    for q in h:
        if q.h.get('det')==('a',):
            z=tronco(z,q,n,'x',min(sv((n-20)/8),1-sv((n-66)/8)));z=tronco(z,q,n,'v',min(sv((n-92)/8),1-sv((n-172)/8)))
        if q.h.get('det')==('c',):
            z=tronco(z,q,n,'x',min(sv((n-366)/8),1-sv((n-432)/8)));z=tronco(z,q,n,'v',min(sv((n-456)/8),1-sv((n-534)/8)))
    return z
