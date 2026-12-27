"""mancha_mp4.py <video.mp4>: quadros do arquivo pronto com mancha de cor; [] = limpo"""
import sys,subprocess,numpy as np,cv2
p=sys.argv[1];w,h=270,480
b=subprocess.run(['ffmpeg','-v','error','-threads','1','-i',p,'-vf',f'scale={w}:{h}:flags=neighbor','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,h,w,3);v=[]
for f in F:
    q=f.astype(np.float32);c=(q[...,0]+q[...,2])/2-q[...,1];v.append(np.abs(c-cv2.blur(c,(5,5))).mean())
v=np.array(v);m=np.array([np.median(v[max(0,i-4):i+5]) for i in range(len(v))]);r=v/m;print(p.split('/')[-2:],len(v),[(int(i),round(float(r[i]),2)) for i in np.nonzero(r>1.12)[0]])
