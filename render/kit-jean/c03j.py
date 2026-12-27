from c03 import *
JP=dict(a=[(-6,6),(-2,4),(0,0)],b=[(-6,6),(0,0),(0,0)])
def junta(z,p,op,r=21):
    o=[]
    for w,k in((r+7,PT),(r,AM),(r//3,PT)):m=nv();cv2.circle(m,tuple(I(p).tolist()),int(w*16),255,-1,cv2.LINE_AA,4);o.append((m,k))
    return comp(z,o,op)
def pontos(m,n,q):
    L=m.L[n-m.a];return [L[12]+JP[q][0],L[14]+JP[q][1],(L[16]+L[18]+L[20])/3+JP[q][2]]
def desenha(z,i,n,h):
    k=float(sv((i-3)/8))
    for q,m in zip('ab',h):
        s,c,w=pontos(m,n,q);z=linha(z,s,c,k,AM,9);z=linha(z,c,w,k,AM,9)
        for p in(s,c,w):z=junta(z,p,k)
    a,b=h;k=min(sv((n-34)/16),1-sv((n-122)/12))
    if k>0:r=b.L[:6,14].mean(0);e=b.L[n][14];z=seta(z,bez(r+[30,40],(r+e)/2+[40,75],e+[-22,78]),float(sv((n-34)/34)),k)
    return z
