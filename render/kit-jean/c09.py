from desenho import *
import os
INV=os.environ.get('INV')      # INV=1: versão com o certo trocado
DIR='k09';BR_=[(12,14,78,60),(14,16,60,46),(16,20,46,50),(11,13,78,60),(13,15,60,46),(15,19,46,50)]
a,b=('x','v') if INV else ('v','x')
CENAS=[[dict(det=('a',),y=(0,1019),cor=a,ossos=BR_,ref=165,satmax=.62,nucleo=.55,cara=64),dict(det=('b',),y=(1021,1920),cor=b,ossos=BR_,ref=165,satmax=.62,nucleo=.55,cara=64)]]
SEQ=list(range(0,28))+[28]*26+list(range(28,97))+[97]*12+list(range(97,138))
TX=[(f'[{a}] TRONCO<br>INCLINADO',80,692,420,5,999),(f'[{b}] TRONCO<br>RETO',80,692,1390,12,999)]
def desenha(z,i,n,h):
    k=min(sv((i-16)/8),1-sv((i-58)/8))
    if k>0:
        for q,c in zip(h,(a,b)):
            L=q.L[n];hp=(L[23]+L[24])/2;om=(L[11]+L[12])/2;R=np.hypot(*(om-hp))*1.12;z=linha(z,hp,hp-[0,R],k*.95,BR,6,(4,17));z=linha(z,hp,hp+(om-hp)*float(sv((i-16)/12)),k,(38,30,236) if c=='x' else (70,210,25))
    return z
