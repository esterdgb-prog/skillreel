from biceps_base import *
JP=dict(a=[(-6,6),(-2,4),(0,0)],b=[(-6,6),(0,0),(0,0)])
AS=(66,240,255);SUAVE=.8   # opacidade das articulações (pedido do cliente: mais leve)
def traco(z,a,b):
    p=np.linspace(a,b,60)
    for w,c,k in((10,PT,.4),(5,AS,1.)):m=nv();trilha(m,p,w);z=comp(z,[(m,c)],k)
    return z
def junta(z,p,op,r=15):
    for w,c,k in((r+3,PT,.4),(r,AS,1.)):m=nv();cv2.circle(m,tuple(I(p).tolist()),int(w*16),255,-1,cv2.LINE_AA,4);z=comp(z,[(m,c)],k)
    return z
def pontos(m,n,q):
    L=m.L[n-m.a];return [L[12]+JP[q][0],L[14]+JP[q][1],(L[16]+L[18]+L[20])/3+JP[q][2]]
def desenha(z,i,n,h):
    k=float(sv((i-3)/8))
    y=z.copy()
    for q,m in zip('ab',h):
        s,c,w=pontos(m,n,q);y=traco(y,s,c);y=traco(y,c,w)
        for p in(s,c,w):y=junta(y,p,1.)
    z=z+(y-z)*(k*SUAVE)
    a,b=h;k=min(sv((n-34)/16),1-sv((n-122)/12))
    if k>0:r=b.L[:6,14].mean(0);e=b.L[n][14];z=seta(z,bez(r+[30,40],(r+e)/2+[40,75],e+[-22,78]),float(sv((n-34)/34)),k)
    return z
