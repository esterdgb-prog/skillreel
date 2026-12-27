import subprocess,numpy as np
r=subprocess.Popen(['ffmpeg','-v','error','-i','v.mp4','-an','-vf','scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24).stdout
F=np.lib.format.open_memmap('F.npy','w+',np.uint8,(704,1920,1080,3));n=0
while True:
    b=r.read(1920*1080*3)
    if len(b)<1920*1080*3:break
    F[n]=np.frombuffer(b,np.uint8).reshape(1920,1080,3);n+=1
print(n)
