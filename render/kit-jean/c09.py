from desenho import *
DIR='k09';BR_=[(12,14,78,60),(14,16,60,46),(16,20,46,50),(11,13,78,60),(13,15,60,46),(15,19,46,50)]
# em cima = errado, embaixo = certo (confirmado pelo cliente). 3 erros / 3 acertos, um por vez
CENAS=[[dict(det=('a',),y=(0,1019),cor='x',ossos=BR_,ref=165,satmax=.62,nucleo=.55,cara=64),dict(det=('b',),y=(1021,1920),cor='v',ossos=BR_,ref=165,satmax=.62,nucleo=.55,cara=64)]]
SEQ=list(range(0,28))+[28]*38+list(range(28,60))+[60]*34+list(range(60,97))+[97]*38+list(range(97,138))
S1=28+38+10;S2=28+38+32+34+10;N=len(SEQ)
tx=lambda a,b,i,f:[(a,74,692,408,i,f,1),(b,62,646,1330,i+4,f,1)]
TX=tx('[x] TRONCO<br>MUITO<br>INCLINADO','[v] TRONCO<br>MAIS<br>ERETO',5,S1)+tx('[x] LONGE<br>DA POLIA','[v] PERTO<br>DA POLIA',S1+2,S2)+tx('[x] CORDA<br>PRA<br>FRENTE','[v] CORDA<br>PRA<br>CIMA',S2+2,N+9)
VM_,VD_=(38,30,236),(60,205,30)
def ponta(z,p,op,cor,r=15):
    y=z.copy()
    for w,c in((r+7,PT),(r+4,BR),(r-3,cor)):m=nv();cv2.circle(m,tuple(I(p).tolist()),int(w*16),255,-1,cv2.LINE_AA,4);y=comp(y,[(m,c)],1.)
    return z+(y-z)*op
def desenha(z,i,n,h):
    if i<S1:
        k=float(min(sv((i-16)/8),1-sv((i-S1+8)/8)))
        if k>0:
            for q,c in zip(h,(VM_,VD_)):
                L=q.L[n];hp=(L[23]+L[24])/2;om=(L[11]+L[12])/2;R=np.hypot(*(om-hp))*1.12;z=linha(z,hp,hp-[0,R],k*.95,BR,6,(4,17));z=linha(z,hp,hp+(om-hp)*float(sv((i-16)/12)),k,c,14)
    elif i<S2:
        k=float(min(sv((i-S1-4)/8),1-sv((i-S2+8)/8)));p=float(sv((i-S1-4)/14))
        if k>0:
            for q,c,x0,y,dx,t in((h[0],VM_,172,640,-52,(430,850)),(h[1],VD_,398,1440,-12,(1290,1540))):
                L=q.L[n];x1=min(L[11][0],L[12][0])+dx;z=linha(z,(x0,t[0]),(x0,t[1]),k*.95,BR,6,(4,17))
                z=linha(z,(x0,y),(x0+(x1-x0)*p,y),k,c,14);z=ponta(z,(x0,y),k,c,12);z=ponta(z,(x0+(x1-x0)*p,y),k,c,12)
    else:
        k=float(min(sv((i-S2-6)/8),1-sv((i-N+14)/10)));p=float(sv((n-68)/26))
        if k>0:z=seta(z,bez((575,415),(640,330),(790,250)),p,k);z=seta(z,np.linspace((735,1290),(735,1085),30),p,k)
    return z
