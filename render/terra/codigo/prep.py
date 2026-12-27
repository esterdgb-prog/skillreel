"""quadros do original -> F.npy; e onde estao os tracos ja desenhados no video"""
import subprocess,numpy as np,cv2
r=subprocess.run(['ffmpeg','-v','error','-i','../vid4/v.bin','-an','-vf','scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,1920,1080,3);np.save('F.npy',F);print(F.shape)
o=[]
for n in range(85,405):
    f=F[n,::2,::2].astype(int);b,g,r=f[...,0],f[...,1],f[...,2];o.append((n,int(((g>225)&(r<70)&(b<70)).sum()),int(((g>150)&(r<90)&(b<90)).sum()),int(((r>212)&(g<22)&(b<24)).sum())))
p=None
for n,a,b,c in o:
    k=(a>300,b>600,c>500)
    if k!=p:print(n,'verde vivo',a,'verde',b,'vermelho',c)
    p=k
