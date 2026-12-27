from desenho import *
def leg(Y0,Y1,X0,X1,S=135,V=34,G=(2500,.06)):
    def f(q):
        b=cv2.GaussianBlur(np.clip(q,0,255).astype(np.uint8),(0,0),1.2);h=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);m=cv2.inRange(h,(99,S,V),(125,255,255));m[:Y0]=0;m[Y1:]=0;m[:,:X0]=0;m[:,X1:]=0
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8));k,c,t,_=cv2.connectedComponentsWithStats(m);v=np.zeros_like(m)
        for i in range(1,k):
            if t[i,4]>max(G[0],G[1]*t[1:,4].max()) and (t[i,4]>.06*t[1:,4].max() or h[...,2][c==i].mean()>(G[2:]+(95,))[0]):v[c==i]=1   # retalho pequeno só se for azul claro (a camiseta é azul-escura)
        return cv2.morphologyEx(v,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32)
    return f
def pinta(a,b,c,z,ref=70):return dict(em=(a,b),y=(0,1920),cor=c,propria=leg(*z),ref=ref)
def tronco(z,h,n,c,k):
    if k<=0:return z
    L=h.L[n-h.a];hp=(L[23]+L[24])/2;om=(L[11]+L[12])/2;R=np.hypot(*(om-hp))*1.1;z=linha(z,hp,hp-[0,R],k*.95,BR,6,(4,17));return linha(z,hp,om,k,(38,30,236) if c=='x' else (70,210,25))
