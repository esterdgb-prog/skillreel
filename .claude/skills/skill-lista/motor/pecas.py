"""Peças prontas da lista: textos, tempo e desenhos já aprovados. `from pecas import *` traz também tudo de desenho.py."""
from desenho import *
from scipy.interpolate import CubicSpline,PchipInterpolator
VM_,VD_=(38,30,236),(60,205,30)            # vermelho e verde das linhas (BGR)
AS=(66,240,255);SUAVE=.8                   # articulações: amarelo claro, um pouco transparente
FIM=9999
# ---------- tempo ----------
def sequencia(a,b,pausas={},passo=1):
    """quadros do original na ordem de saída; pausas={quadro: quantos quadros fica parado}; passo=2 para bruto em 60 fps"""
    r=[]
    for n in range(a,b,passo):r+=[n]*(1+max([v for q,v in pausas.items() if n<=q<n+passo]+[0]))
    return r
def saida(SEQ,n):
    """primeiro quadro de saída que mostra o quadro n do original (ou o seguinte)"""
    return next(i for i,q in enumerate(SEQ) if q>=n)
def janela(i,a,b,e=8):return float(min(sv((i-a)/e),1-sv((i-b+e)/e)))   # 0..1: entra em a, sai até b
# ---------- textos (tupla: html, tamanho, x, y, entra, sai, some_suave) ----------
def titulo(num,nome,texto,i,f,marca='',tam=84,y=228):
    """título numerado no topo, centralizado. marca 'x' (errado) ou 'v' (certo). num=None tira a linha pequena"""
    p=f'<small>{num}. {nome}</small>' if num else '<small></small>';return (p+texto+(f' [{marca}]' if marca else ''),tam,14,y,i,f,1)
def lista(marca,itens,x,y,tam=50,passo=140):
    """todos os itens escritos do primeiro ao último quadro; cada item = (linha de cima, linha de baixo)"""
    h=lambda a,b:f'<span style="display:inline-flex;align-items:center;line-height:1.08"><i style="font-size:1.45em;line-height:0;margin-right:.02em">[{marca}]</i><span>{a}<br>{b}</span></span>'
    return [(h(a,b),tam,x,y+k*passo,-30,FIM,1) for k,(a,b) in enumerate(itens)]
# ---------- desenhos ----------
def traco(z,a,b):
    p=np.linspace(a,b,60)
    for w,c,k in((10,PT,.4),(5,AS,1.)):m=nv();trilha(m,p,w);z=comp(z,[(m,c)],k)
    return z
def junta(z,p,op=1.,r=15):
    for w,c,k in((r+3,PT,.4),(r,AS,1.)):m=nv();cv2.circle(m,tuple(I(p).tolist()),int(w*16),255,-1,cv2.LINE_AA,4);z=comp(z,[(m,c)],k)
    return z
def articulacoes(z,cadeias,op):
    """cadeias=[(ombro,cotovelo,mão),(quadril,joelho,tornozelo)...]: pontos amarelos suaves ligados por linha"""
    if op<=0:return z
    y=z.copy()
    for c in cadeias:
        for a,b in zip(c,c[1:]):y=traco(y,a,b)
        for p in c:y=junta(y,p)
    return z+(y-z)*(op*SUAVE)
def curva(P):
    P=np.float32(P);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];return np.float32(CubicSpline(s,P)(np.linspace(0,s[-1],120)))
def faixa(z,p,cor,op):
    """linha grossa com borda branca e pontas redondas (coluna, quadril em C)"""
    if op<=0:return z
    y=z.copy()
    for w,c,k in((34,PT,.45),(26,BR,1.),(13,cor,1.)):m=nv();trilha(m,p,w);y=comp(y,[(m,c)],k)
    for q in(p[0],p[-1]):
        for r,c in((21,BR),(13,cor)):m=nv();cv2.circle(m,tuple(I(q).tolist()),r*16,255,-1,cv2.LINE_AA,4);y=comp(y,[(m,c)],1.)
    return z+(y-z)*op
def tronco(z,L,cor,op,cresce=1.):
    """linha quadril-ombro com uma pontilhada em pé ao lado, para comparar a inclinação. L = articulações do quadro"""
    if op<=0:return z
    hp=(L[23]+L[24])/2;om=(L[11]+L[12])/2;R=np.hypot(*(om-hp))*1.12;z=linha(z,hp,hp-[0,R],op*.95,BR,6,(4,17));return linha(z,hp,hp+(om-hp)*cresce,op,cor,14)
def distancia(z,x0,x1,y,topo,base,cor,op,cresce=1.):
    """pontilhada em pé em x0 e barra até x1 (perto/longe da polia)"""
    if op<=0:return z
    f=np.float32([(x0,y),(x0+(x1-x0)*cresce,y)]);z=linha(z,(x0,topo),(x0,base),op*.95,BR,6,(4,17));return faixa(z,f,cor,op)
def metade(z,y0,y1,f):
    """tela dividida: desenha com f(z) sem passar para a outra metade"""
    y=f(z.copy());z=z.copy();z[y0:y1]=y[y0:y1];return z
# ---------- limites da pintura (usar em zona=) ----------
def marcado(pontos):
    """pontos à mão {quadro: [(x,y),(x,y)...]} -> função do quadro, interpolada sem passar do ponto"""
    f=PchipInterpolator(list(pontos),np.float32(list(pontos.values())));a,b=min(pontos),max(pontos);return lambda n:np.float32(f(min(max(n,a),b)))
def so_a_direita(ys,bordas,topo,base,suave=7):
    """não pinta à esquerda da borda do braço (rosto, pescoço). ys = alturas; bordas={quadro: (x em cada altura)}; vale de topo a base"""
    f=PchipInterpolator(list(bordas),np.float32(list(bordas.values())));a,b=min(bordas),max(bordas)
    def z(X,Y,n):e=np.interp(Y[:,0],ys,f(min(max(n,a),b))).astype(np.float32);e[(Y[:,0]<topo)|(Y[:,0]>base)]=-99;return np.clip((X-e[:,None]+4)/suave,0,1)
    return z
