"""setas, círculos, linhas (cv2) e textos (PNG do Chromium)"""
import cv2,numpy as np,subprocess,json,os
PT=(13,11,11);AM=(10,214,255);BR=(255,255,255)
I=lambda p:np.round(np.asarray(p)*16).astype(np.int32);nv=lambda:np.zeros((1920,1080),np.uint8);sv=lambda t:(lambda x:x*x*(3-2*x))(np.clip(t,0,1))
def comp(z,cam,op):
    if op<=0:return z
    for m,cor in cam:
        y,x=np.nonzero(m[::4,::4].any(1))[0],np.nonzero(m[::4,::4].any(0))[0]
        if len(y):a,b,c,d=max(0,y[0]*4-4),y[-1]*4+8,max(0,x[0]*4-4),x[-1]*4+8;q=m[a:b,c:d,None].astype(np.float32)/255*op;z[a:b,c:d]=z[a:b,c:d]*(1-q)+np.array(cor,np.float32)*q
    return z
def trilha(m,p,w,dash=None):
    if dash is None:cv2.polylines(m,[I(p)],False,255,w,cv2.LINE_AA,4);return
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];a=0.
    while a<s[-1]:t=np.linspace(a,min(a+dash[0],s[-1]),8);cv2.polylines(m,[I(np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])])],False,255,w,cv2.LINE_AA,4);a+=sum(dash)
def seta(z,pts,prog,op,e=1.):
    if prog<=.12 or op<=0:return z
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];t=np.linspace(0,s[-1]*prog,60);p=np.c_[np.interp(t,s,pts[:,0]),np.interp(t,s,pts[:,1])];v=p[-1]-p[-6];v/=np.hypot(*v)+1e-6;q=np.array([-v[1],v[0]]);k=e*min(1,prog/.35)
    tri=np.array([p[-1]+q*38*k,p[-1]+v*50*k,p[-1]-q*38*k]);o=[]
    for w,j,cor in((31,17,PT),(18,4,AM)):m=nv();trilha(m,p,max(1,int(w*e)));cv2.fillPoly(m,[I(tri)],255,cv2.LINE_AA,4);cv2.polylines(m,[I(tri)],True,255,j,cv2.LINE_AA,4);o.append((m,cor))
    return comp(z,o,op)
def bez(a,c,b,n=80):t=np.linspace(0,1,n)[:,None];a,c,b=[np.asarray(v,np.float32) for v in(a,c,b)];return (1-t)**2*a+2*t*(1-t)*c+t*t*b
def circulo(z,c,r,op,cor=AM):
    o=[]
    for w,k in((24,PT),(13,cor)):m=nv();cv2.circle(m,tuple(I(c).tolist()),int(r*16),255,w,cv2.LINE_AA,4);o.append((m,k))
    return comp(z,o,op)
def linha(z,a,b,op,cor,w=13,dash=None):
    o=[];p=np.linspace(a,b,60)
    for ww,c in((w+11,PT),(w,cor)):m=nv();trilha(m,p,ww,dash);o.append((m,c))
    return comp(z,o,op)
JS=r"""const{chromium}=require('playwright');const T=JSON.parse(process.argv[2]),D=process.argv[3];(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:420}});
const X='<svg viewBox="0 0 76 76"><circle cx="38" cy="38" r="36" fill="#d40d12"/><path d="M25 25l26 26M51 25l-26 26" stroke="#fff" stroke-width="10" stroke-linecap="round"/></svg>',C='<svg viewBox="0 0 76 76"><circle cx="38" cy="38" r="36" fill="#16c42b"/><path d="M22 40l11 11 22-25" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg>';
await p.goto('file://'+process.cwd()+'/vazio.html');
for(let i=0;i<T.length;i++){const t=T[i];await p.setContent(`<base href="file://${process.cwd()}/"><style>@font-face{font-family:Anton;src:url(fontes/Anton.ttf)}*{margin:0}body{background:transparent;padding:14px}.c{text-align:center}div{font:${t.s}px/1.14 Anton;color:#fff;-webkit-text-stroke:${Math.round(t.s*.15)}px #0b0b0d;paint-order:stroke fill;filter:drop-shadow(0 5px 0 rgba(0,0,0,.5));white-space:nowrap}small{font-size:46px;display:block}b{font-weight:400;font-size:.55em;display:block}svg{width:.98em;height:.98em;vertical-align:-.17em;margin-right:.14em;-webkit-text-stroke:0}</style><body class="${t.c?'c':''}"><div>${t.h.replace('[x]',X).replace('[v]',C)}</div>`);await p.evaluate(()=>document.fonts.load('80px Anton'));await p.waitForTimeout(60);await p.screenshot({path:`${D}/t${i}.png`,omitBackground:true})}await b.close()})()"""
def textos(D,T):
    open('vazio.html','w').write('<!doctype html>');open('tx.js','w').write(JS);subprocess.run(['node','tx.js',json.dumps(T),D],check=True)
def cola(z,png,x,y,k,alt=None):
    """k 0..1 = entrada com pulo"""
    if k<=0:return z
    e=1+2.9*(k-1)**3+1.9*(k-1)**2;v=png;h,w=v.shape[:2];ax,ay=(w/2 if x<=0 else 0),h/2 if alt else 90
    if k<1:v=cv2.warpAffine(v,np.float32([[e,0,ax*(1-e)],[0,e,ay*(1-e)]]),(w,h))
    x,y=int(x),int(y);v=v[:,max(0,-x):];w-=max(0,-x);x=max(0,x);h=min(h,1920-y);w=min(w,1080-x);q=v[:h,:w,3:]/255*min(1,k*2);z[y:y+h,x:x+w]=z[y:y+h,x:x+w]*(1-q)+v[:h,:w,:3]*q
    return z
