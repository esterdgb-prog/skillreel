import subprocess,numpy as np,cv2
r=subprocess.run(['ffmpeg','-v','error','-i','../vid3/v.bin','-an','-vf','scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int:sws_dither=none,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout
F=np.frombuffer(r,np.uint8).reshape(-1,1280,720,3);np.save('F.npy',F);print(F.shape)
w=(F[:,255:390,60:660].min(3)>215);d=[int((w[i]!=w[i-1]).sum()) for i in range(1,len(F))];top=[i+1 for i in np.argsort(d)[::-1][:12]];print('trocas',sorted((i,round(i/30,2),d[i-1]) for i in top))
a=cv2.cvtColor(F[0,450:900,0:250],cv2.COLOR_BGR2GRAY).astype(np.float32)
print('deriva',[(i,tuple(round(x,1) for x in cv2.phaseCorrelate(a,cv2.cvtColor(F[i,450:900,0:250],cv2.COLOR_BGR2GRAY).astype(np.float32))[0])) for i in range(0,len(F),150)])
print('fim',[round(float(F[i].mean()),1) for i in (-20,-10,-5,-3,-2,-1)])
