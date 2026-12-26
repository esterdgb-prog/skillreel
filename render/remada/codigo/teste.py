import cv2,numpy as np,json
f=cv2.imread('q_09.png').astype(np.float32);z=np.load('an.npz');sp=int(z['sp'])
RED=np.array([38,30,236],np.float32);GRN=np.array([70,190,25],np.float32)
def liso(m,g,r=6,e=60): return np.clip(cv2.ximgproc.guidedFilter(g.astype(np.uint8),m.astype(np.float32),r,e),0,1)
def pinta(h,m,cor,ref,a,gam=1.0):
    L=(h@np.array([.114,.587,.299],np.float32))/ref; L=L[...,None]
    p=cor*np.clip(L,0,1)**gam+255*np.clip(L-1,0,1)*.8+cor*0
    p=p+(255-cor)*np.clip(L-.82,0,.4)*.55      # brilho do tecido
    k=(m*a)[...,None]; return h*(1-k)+np.clip(p,0,255)*k
meta=[];saida=[]
for k,(a,b,cor) in enumerate([(18,sp,RED),(sp,1920,GRN)]):
    h=f[a:b].copy();H,W=h.shape[:2];c=z[f'c{k}'];L=z[f'l{k}'];cl=c.argmax(0)
    Y=h@np.array([.114,.587,.299],np.float32)
    # blusa = roupa clara; fecha as listras; o short é a roupa escura
    pes=np.clip(z[f'm{k}'],0,1);mx,mn=h.max(2),h.min(2);sat=(mx-mn)/(mx+1)
    dk=((Y<62)&(c[4]>.3)).astype(np.uint8)
    core=cv2.morphologyEx(dk,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27)))
    short=(cv2.dilate(core,np.ones((17,17),np.uint8))&dk)>0
    X=np.arange(W)[None];YY=np.arange(H)[:,None]
    branco=(Y>95)&(sat<.33)&(pes>.4)&(X>L[23,0]-125)&(YY<L[23,1]+120)&(YY>L[11,1]-75)&(cl!=3)&(cl!=1)
    m=(((cl==4)&~short)|branco).astype(np.uint8)
    m[:, :int(L[23,0]-125)]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lb,st,_=cv2.connectedComponentsWithStats(m);m=np.isin(lb,[i for i in range(1,n) if st[i,4]>250]).astype(np.float32)
    ms=liso(cv2.GaussianBlur(m,(0,0),1.5),h)
    # braço: pele perto de ombro-cotovelo-punho
    yy,xx=np.mgrid[:H,:W].astype(np.float32);d=np.full((H,W),9e9,np.float32)
    s=L[11,:2];e=L[13,:2];w=L[15,:2]*1.0
    for p,q,r in((s,e,1.),(e,w,1.25)):
        v=q-p;t=np.clip(((xx-p[0])*v[0]+(yy-p[1])*v[1])/(v@v),0,1);d=np.minimum(d,np.hypot(xx-p[0]-t*v[0],yy-p[1]-t*v[1])*r)
    br=np.clip((125-d)/30,0,1)*(cl==2)*np.clip((yy-(L[11,1]-52))/24,0,1)
    mb=liso(cv2.GaussianBlur(br.astype(np.float32),(0,0),2),h)*(1-ms)
    ref=np.percentile(Y[m>0],80);pass  # blusa fica branca (pedido do cliente)
    h=pinta(h,mb,cor,np.percentile(Y[br>.5],85),.82,.85)
    if k==0: s_=960/H;A=np.float32([[s_,0,W*(1-s_)],[0,s_,0]])
    else: A=np.float32([[1,0,0],[0,1,0]])
    o=cv2.warpAffine(h,A,(W,960),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);saida.append(o)
    P=(A@np.c_[L[:,:2],np.ones(33)].T).T;P[:,1]+=960*k
    meta.append({n:P[[i,j]].mean(0).round(1).tolist() for n,i,j in(('om',11,12),('qu',23,24),('co',13,13),('pu',15,16),('or',7,8),('jo',25,26))})
cv2.imwrite('base.png',np.clip(np.vstack(saida),0,255).astype(np.uint8));json.dump(meta,open('meta.json','w'));print(meta)
