s=open('c07.py').read()
i=s.index("('[x] PUXAR<br>");j=s.index("def desenha",i)
s=s[:i]+"('[x] PUXAR NO<br>PEITO E BRAÇO<br>FLEXIONANDO',47,60,217,S2+3,999),('[v] COTOVELADA<br>PRA TRÁS<br>ATIVANDO<br>A DORSAL',54,60,1003,S2+9,999)]\n"+'''from scipy.ndimage import gaussian_filter1d as gf
LE=np.concatenate([np.load(f'k07/d{q}.npz')['L'] for q in('e0','e1')])[...,:2].astype(np.float32);LE=gf(LE,3,axis=0)
MAO0=LE[:,16,1].max();AMP=MAO0-LE[:,16,1].min()
def dorsal(z,n,op):
    """brilho verde na dorsal, só sobre a camiseta branca"""
    L=LE[n-67];a,b=L[12],L[24];c=a+(b-a)*.40;v=(b-a)/np.hypot(*(b-a));Y,X=np.mgrid[957:1920,0:1080].astype(np.float32);dx,dy=X-c[0],Y-c[1]-18
    u,w=dx*v[0]+dy*v[1],-dx*v[1]+dy*v[0];g=np.exp(-((u/150)**2+(w/78)**2)**1.6)
    f=z[957:];mx,mn=f.max(2),f.min(2);m=cv2.GaussianBlur((np.clip((mx-135)/40,0,1)*np.clip((.26-(mx-mn)/(mx+1))/.08,0,1)).astype(np.float32),(0,0),1.5)*g*op
    cor=np.float32([70,190,25]);t=(f@np.float32([.114,.587,.299])/205)[...,None];o=z.copy();q=m[...,None];o[957:]=f*(1-q)+np.clip(cor*np.clip(t,0,1.15),0,255)*q;return o
'''+s[j:]
a="    r=67 if n<198 else 198;";assert a in s
s=s.replace(a,"    p=float(np.clip((MAO0-LE[n-67][16][1])/AMP,0,1));z=dorsal(z,n,.88*float(sv((p-.25)/.5)))\n"+a)
open('c07.py','w').write(s)
