"""Overlays já queimados no vídeo (legenda branca, verde, luva): alpha e versão limpa só para segmentar."""
import numpy as np, cv2
ZONES={0:[(330,600),(960,1140)],1:[(1040,1220)],2:[(900,1180)]}
def text_alpha(fr,k):
    mn=cv2.GaussianBlur(fr,(0,0),0.6).min(2).astype(np.float32)
    core=(mn>232).astype(np.uint8); z=np.zeros_like(core)
    for a,b in ZONES[k]: z[a:b]=1
    core*=z
    n,l,st,_=cv2.connectedComponentsWithStats(core,connectivity=8)
    good=np.isin(l,[i for i in range(1,n) if st[i,4]>60 and (k==0 or (st[i,3]<110 and st[i,2]<260))])
    near=cv2.dilate(good.astype(np.uint8),np.ones((7,7),np.uint8))
    return np.clip((fr.min(2).astype(np.float32)-150)/85,0,1)*near
def green_alpha(fr):
    b,g,r=[fr[...,i].astype(np.float32) for i in range(3)]
    return np.clip((g-np.maximum(b,r)-25)/60,0,1)
def alpha(fr,k):
    a=text_alpha(fr,k)
    if k==0: a=np.maximum(np.maximum(a,strike_alpha(fr)),glove_alpha(fr))
    return np.maximum(a,green_alpha(fr)) if k==2 else a
def strike_alpha(fr):
    b,g,r=[fr[...,i].astype(np.float32) for i in range(3)]
    m=((r>190)&(np.maximum(b,g)<75)).astype(np.uint8); m[:1010]=0; m[1090:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,15),np.uint8))
    return cv2.GaussianBlur(cv2.dilate(m,np.ones((5,3),np.uint8)).astype(np.float32),(0,0),.8)
def clean(fr,k):
    m=cv2.dilate((alpha(fr,k)>0.2).astype(np.uint8),np.ones((13,13),np.uint8))
    s=cv2.inpaint(cv2.resize(fr,(540,960),interpolation=cv2.INTER_AREA),cv2.resize(m,(540,960),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA)
    up=cv2.resize(s,(1080,1920),interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None]
    return (fr*(1-a)+up*a).astype(np.uint8)

def glove_alpha(fr):
    """luva cinza com contorno branco: maior componente claro e sem saturação na parte de baixo"""
    h=cv2.cvtColor(cv2.GaussianBlur(fr,(0,0),1),cv2.COLOR_BGR2HSV)
    m=((h[...,1]<38)&(h[...,2]>125)).astype(np.uint8); m[:1020]=0; m[1420:]=0; m[:,900:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(m)
    if n<2 or st[1:,4].max()<12000: return np.zeros(m.shape,np.float32)
    g=cv2.morphologyEx((l==1+st[1:,4].argmax()).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    cs,_=cv2.findContours(g,cv2.RETR_EXTERNAL,2); cv2.drawContours(g,cs,-1,1,-1)
    g|=(cv2.dilate(g,np.ones((41,41),np.uint8))&((h[...,1]<60)&(h[...,2]>105)).astype(np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8))
    return cv2.GaussianBlur(cv2.dilate(g,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1)
