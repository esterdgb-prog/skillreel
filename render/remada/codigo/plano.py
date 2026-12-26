"""linha do tempo + pontos do corpo suavizados + zoom -> plano.json (um item por quadro de saída)"""
import numpy as np,json
from scipy.signal import savgol_filter,medfilt
SEG=[(0,80,36,27),(80,182,119,30)]           # início, fim, quadro do ponto máximo, quadros de pausa
CROP=[[(0,921),(921,1920)],[(17,939),(939,1920)]]
sm=lambda x:x*x*(3-2*x)
def suave(v):
    o=np.empty_like(v)
    for j in range(v.shape[1]): o[:,j]=savgol_filter(medfilt(np.pad(v[:,j],4,'edge'),5)[4:-4],9,2)
    return o
out=[]
for s,(a,b,pk,hold) in enumerate(SEG):
    met=[]
    for k in(0,1):
        L=np.load(f'd{s}{k}.npz')['L']; J={n:suave(L[:,ix,:2].mean(1)) for n,ix in dict(om=[11,12],qu=[23,24],omb=[11],cot=[13],pun=[15],mao=[17,19],joe=[25],pu=[15,16]).items()}
        w=J['pu'][:,0].copy(); w[:6]=min(w[5],w[:12].min()) if s==0 and k==1 else w[:6]; J['p']=np.clip((w-np.percentile(w,3))/(np.percentile(w,97)-np.percentile(w,3)),0,1); met.append(J)
    seq=list(range(a,pk+1))+[pk]*hold+[x for x in range(pk+1,b) if x!=120]; t0=pk-a
    for i,n in enumerate(seq):
        u=i-t0; z=1+.05*(sm(np.clip(u/10,0,1))-sm(np.clip((u-hold)/12,0,1)))
        it=dict(n=n,s=s,i=i,m=[])
        for k in(0,1):
            J=met[k];H=CROP[s][k][1]-CROP[s][k][0];sc=960/H if k==0 else 1.
            A=np.array([[sc,0,1080*(1-sc)],[0,sc,0]])
            f=lambda q:A[:,:2]@q+A[:,2]
            c=(f(J['om'][pk-a])+f(J['qu'][pk-a]))/2; B=np.c_[z*A[:,:2],z*A[:,2]+c*(1-z)]
            g=lambda q:(B[:,:2]@q+B[:,2]+[0,960*k]).round(2).tolist()
            r=n-a; it['m'].append(dict(A=B.tolist(),p=float(J['p'][r]),t0=g(J['pu'][:6].mean(0) if not(s==0 and k==1) else J['pu'][5]),**{q:g(J[q][r]) for q in('om','qu','pu')},raw={q:J[q][r].tolist() for q in('omb','cot','pun','mao','joe','qu')}))
        out.append(it)
json.dump(out,open('plano.json','w'));print(len(out),'quadros',round(len(out)/30,2),'s')
