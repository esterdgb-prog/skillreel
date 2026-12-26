import subprocess,numpy as np
def au(p):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a,b=au('../vid3/v.bin'),au('final.mp4');print('amostras',len(a),len(b))
for t in(2,17,31):
    x=a[t*16000:t*16000+16000];y=b[t*16000-1600:t*16000+17600];c=np.correlate(y,x,'valid');j=int(np.argmax(c));print('t',t,'desvio ms',(j-1600)/16,'corr',round(float(c[j]/np.linalg.norm(x)/np.linalg.norm(y[j:j+16000])),4))
r=subprocess.run(['ffmpeg','-v','error','-i','final.mp4','-an','-vf','scale=270:480','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
V=np.frombuffer(r,np.uint8).reshape(-1,480,270).astype(int);d=np.abs(np.diff(V,axis=0)).mean((1,2));print('quadros',len(V));print('maiores saltos',[(int(i)+1,round(float(d[i]),1)) for i in np.argsort(d)[::-1][:16]])
