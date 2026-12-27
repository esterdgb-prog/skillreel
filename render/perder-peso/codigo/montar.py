"""junta a abertura corrigida (ab.mkv) com a segunda parte original, limpando a mancha de cor dos quadros-chave (a cada 120)"""
import subprocess,numpy as np,cv2
W,H=1080,1920;T=W*H*3//2;C=133
r=subprocess.Popen(['ffmpeg','-v','error','-i','v.bin','-an','-vf','format=yuv420p','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24).stdout
o=subprocess.Popen(['ffmpeg','-v','error','-y','-i','ab.mkv','-f','rawvideo','-pix_fmt','yuv420p','-s','1080x1920','-r','30','-i','-','-i','s2.wav','-filter_complex','[0:v]setpts=PTS-STARTPTS,fps=30[a];[a][1:v]concat=n=2:v=1[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','fast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart','final.mp4'],stdin=subprocess.PIPE,bufsize=1<<24)
uv=lambda b:b[W*H:].reshape(2,H//2,W//2).astype(np.float32)
ant=at=None;n=-1
def sai(k,p,b,q):
    if k<C or b is None:return
    if k%120==0 and p is not None and q is not None:
        b=b.copy();u=uv(b);d=(uv(p)+uv(q))/2-u;b[W*H:]=np.clip(u+np.stack([cv2.GaussianBlur(x,(0,0),1.5) for x in d]),0,255).round().astype(np.uint8).ravel()
    o.stdin.write(b.tobytes())
while True:
    b=r.read(T);q=np.frombuffer(b,np.uint8) if len(b)==T else None;sai(n,ant,at,q)
    if q is None:break
    ant,at,n=at,q,n+1
o.stdin.close();print('ultimo quadro',n,'saida',o.wait())
