from falado import *
DIR='k05';SEQ=list(range(693));GRAD=.6;CORTES=(186,375,486,600)
A=(900,1500,60,760);B=(1000,1640,420,960);C=(1080,1800,140,760,120,28,(250,.002,38))
CENAS=[[pinta(3,64,'x',A),pinta(80,186,'v',A),pinta(190,252,'x',B),pinta(262,375,'v',B),pinta(379,486,'x',C,58),pinta(488,600,'v',C,58)]]
s1,s2,s3='<small>1. HACK</small>','<small>2. AGACHAMENTO NO STEP</small>','<small>3. AGACHAMENTO NO SMITH</small>'
TX=[(s1+'DESCER POUCO [x]',98,14,221,-7,66,1),(s1+'DESCER TUDO [v]',98,14,221,78,186),(s2+'DESCER POUCO [x]',98,14,221,188,253,1),(s2+'DESCER TUDO [v]',98,14,221,260,375),(s3+'PÉS MUITO À FRENTE [x]',94,14,221,377,486),(s3+'UM POUCO À FRENTE [v]',94,14,221,488,600),
('<small></small>PRA PARAR DE PAGAR<br>MICO NA ACADEMIA',94,-12,1290,606,655,1),('<small></small>SEGUE O PERFIL<b>@jeanoliveiratreinador</b>',112,14,1290,658,999)]
def desenha(z,i,n,h):return z
