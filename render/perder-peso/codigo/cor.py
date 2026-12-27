"""cor.py prova <jpg> | render : leva a cor da abertura (0-132) para a da segunda parte com uma tabela 3D por âncoras (Lab)"""
import sys,subprocess,numpy as np,cv2
from scipy.interpolate import RBFInterpolator
CORTE=133
T=[((0,0,0),(0,0,0)),((4,2,-2),(4,4,0)),((10,3,2),(11,6,3)),((21,4,6),(27,7,7)),((29,3,2),(38,7,6)),((38,2,-3),(49,7,4)),((46,3,4),(59,8,8)),((44,3,6),(56,8,9)),((56,1,-2),(68,7,5)),((70,1,0),(80,6,5)),((85,0,0),(91,4,3)),((100,0,0),(100,0,0)),((96,0,0),(97,1,1)),
((62,36,36),(65,35,30)),((40,32,32),(45,33,28)),((76,20,21),(79,25,25)),((62,23,23),(67,28,27)),((83,15,20),(86,19,21)),((25,12,12),(31,16,14)),((48,18,16),(55,24,21)),((59,30,31),(64,31,28)),
((38,61,26),(37,62,36)),((22,42,14),(22,43,25)),((15,36,12),(15,36,21)),((43,66,28),(41,65,38)),((22,30,11),(26,34,17)),((30,45,30),(33,47,34)),((28,30,18),(33,35,24)),
((75,8,72),(76,8,72)),((92,-18,88),(92,-18,88)),((60,8,60),(61,8,60)),((55,-22,35),(61,-17,34)),((35,5,-35),(40,8,-28)),((45,-15,-15),(51,-9,-9))]
S=np.float32([a for a,_ in T]);D=np.float32([np.subtract(b,a) for a,b in T])
f=RBFInterpolator(S,D,kernel='thin_plate_spline',smoothing=3,degree=1)
N=33;g=np.linspace(0,1,N,dtype=np.float32);B,G,R=np.meshgrid(g,g,g,indexing='ij')
lab=cv2.cvtColor(np.stack([B,G,R],-1).reshape(1,-1,3),cv2.COLOR_BGR2LAB)[0]
def tabela(extra):
    d=np.clip(f(lab),-22,22).astype(np.float32);y=lab+d
    if extra:y[:,0]+=extra*np.exp(-((lab[:,0]-34)/20)**2)*np.clip(lab[:,0]/12,0,1)*np.clip(1-np.hypot(lab[:,1],lab[:,2])/70,0,1)
    return np.clip(cv2.cvtColor(y[None].astype(np.float32),cv2.COLOR_LAB2BGR)[0],0,1).reshape(N,N,N,3)
L1,L2=tabela(0),tabela(5)      # a cena do espelho está contra a luz: um pouco mais de brilho
def aplica(q,L):
    q=q.astype(np.float32)*((N-1)/255);i=np.minimum(q.astype(np.int32),N-2);w=q-i;o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                k=(w[...,0] if a else 1-w[...,0])*(w[...,1] if b else 1-w[...,1])*(w[...,2] if c else 1-w[...,2]);o=o+k[...,None]*L[i[...,0]+a,i[...,1]+b,i[...,2]+c]
    return o*255
cor=lambda q,n:aplica(q,L2 if n>=87 else L1)
if __name__=='__main__' and sys.argv[1]=='prova':
    F=np.load('P.npy',mmap_mode='r');w=lambda n:cv2.resize(cor(F[n],n).clip(0,255).astype(np.uint8),(300,533),interpolation=cv2.INTER_AREA);v=lambda n:cv2.resize(F[n],(300,533),interpolation=cv2.INTER_AREA)
    I=(20,50,80,110,131);cv2.imwrite(sys.argv[2],np.vstack([np.hstack([v(n) for n in I]+[v(150),v(770)]),np.hstack([w(n) for n in I]+[v(260),v(700)])]))
elif __name__=='__main__':
    K='scale=1080:1920:in_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=bgr24';r=subprocess.Popen(['ffmpeg','-v','error','-i','v.bin','-an','-vf',K,'-frames:v',str(CORTE),'-f','rawvideo','-'],stdout=subprocess.PIPE).stdout
    o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr48le','-s','1080x1920','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int:sws_dither=ed,format=yuv420p','-c:v','ffv1','ab.mkv'],stdin=subprocess.PIPE)
    from concurrent.futures import ThreadPoolExecutor
    cv2.setNumThreads(1)
    def limpo(Q):   # quadro 120: mancha de cor do arquivo
        Y=[cv2.cvtColor(q,cv2.COLOR_BGR2YCrCb).astype(np.float32) for q in Q];Y[1][...,1:]+=cv2.GaussianBlur((Y[0][...,1:]+Y[2][...,1:])/2-Y[1][...,1:],(0,0),2.5);return cv2.cvtColor(Y[1].clip(0,255).round().astype(np.uint8),cv2.COLOR_YCrCb2BGR)
    def um(t):n,b=t;return (cor(np.frombuffer(b,np.uint8).reshape(1920,1080,3),n)*257).clip(0,65535).astype(np.uint16).tobytes()
    with ThreadPoolExecutor(4) as X:
        for a in range(-1,CORTE,8):
            v=[(n,r.read(1080*1920*3)) for n in range(max(a,0),min(a+8,CORTE))]
            v=[(n,limpo([np.frombuffer(v[i+k][1],np.uint8).reshape(1920,1080,3) for k in(-1,0,1)]).tobytes()) if n==120 else (n,b) for i,(n,b) in enumerate(v)]
            for b in X.map(um,v):o.stdin.write(b)
    o.stdin.close();print('ok',o.wait())
