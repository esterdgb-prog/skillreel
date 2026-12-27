"""MODELO de configuração: copie para <video>.py, troque DIR e os números. Quadros `n` são do original (F.npy); quadros `i` são de saída."""
from pecas import *
DIR='video'                     # pasta com F.npy e d*.npz
FORCA=.47                       # força da cor (.47 suave, pedido do cliente; .86 forte)
GRAD=.5                         # escurece o topo atrás do título (0 = desligado)
BRACO=[(12,14,118,88),(14,16,88,68),(16,20,68,64)]      # (articulação, articulação, raio no começo, raio no fim); 12-14-16-20 e 11-13-15-19 são os braços
PERNA=[(24,26,95,72),(26,28,72,58)]                      # 24-26-28 e 23-25-27 são as pernas
CORTE=60;FINAL=120              # em que quadro o errado vira certo e onde o vídeo acaba
SEQ=sequencia(0,FINAL,{40:16,95:16})                     # pausas curtas no ponto máximo do errado e do certo
# uma cena por detecção. cor 'x' vermelho / 'v' verde; em=(a,b) quadros em que pinta; y=(0,960) limita a metade de cima
pinta=lambda k,a,b,cor,ossos,**w:dict(det=(k,),em=(a,b),y=(0,1920),cor=cor,ref=185,ossos=ossos,**w)
CENAS=[[pinta('a',4,CORTE-4,'x',BRACO),pinta('a',CORTE+4,FINAL,'v',BRACO)]]
o=lambda n:saida(SEQ,n)
TX=[titulo(1,'COTOVELO','PRA TRÁS',-7,o(CORTE-2),'x'),titulo(1,'COTOVELO','PRA FRENTE',o(CORTE+2),FIM,'v')]     # -7 = já escrito no primeiro quadro
def desenha(z,i,n,h):
    """h = detecções ativas; h[0].L[n-h[0].a] = articulações do quadro n"""
    k=janela(i,o(CORTE+6),len(SEQ)-6)
    if k>0:c=h[0].L[n-h[0].a][14];z=seta(z,bez(c+[80,0],c+[150,-40],c+[230,10]),float(sv((i-o(CORTE+6))/16)),k)
    return z
