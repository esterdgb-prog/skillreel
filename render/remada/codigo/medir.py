import subprocess,numpy as np,cv2
r=subprocess.Popen(['ffmpeg','-v','error','-i','../vid2/v.bin','-an','-vf','scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int:sws_dither=none,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
n=0;F=[]
while 1:
    b=r.stdout.read(1080*1920*3)
    if len(b)<1080*1920*3:break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3);F.append(f)
F=np.stack(F);np.save('F.npy',F);last=None
for n,f in enumerate(F):
    m=f.astype(np.int32).sum(2).mean(1);top=int(np.argmax(m>20));d=np.abs(np.diff(f[850:1000].astype(int),axis=0)).sum(2).mean(1);sp=int(np.argmax(d)+851);bot=1920-int(np.argmax(m[::-1]>20))
    k=(top,sp,bot)
    if k!=last:print(n,k,int(m.mean()));last=k
print(len(F))
