"""confere.py novo antigo saida.jpg n: folha com a máscara + quadros/duração/áudio + diferença entre o novo e o antigo por quadro (só textos devem mudar)"""
import os,sys,subprocess,numpy as np,cv2
a,b,o,k=*sys.argv[1:4],int(sys.argv[4])
P=lambda f:subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,nb_read_packets,duration,color_space','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()
print(a.split('/')[-2:],P(a),'antes',P(b))
R=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-an','-vf','scale=108:192:flags=area,format=bgr24','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,192,108,3).astype(np.int16)
A,B=R(a),R(b);n=min(len(A),len(B));d=np.abs(A[:n]-B[:n]);print('  quadros',len(A),len(B),'dif fora da zona de textos (y>600 px, média máx)',d[:,60:].mean((1,2,3)).max().round(2),'quadro',int(d[:,60:].mean((1,2,3)).argmax()),'| pretos',int((A.mean((1,2,3))<4).sum()))
I=np.linspace(4,len(A)-4,k).astype(int);e='+'.join(f'eq(n,{i})' for i in I)
subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-i',os.path.join(os.path.dirname(os.path.abspath(__file__)),'zona.png'),'-filter_complex',f"[0:v]select='{e}',setpts=N/30/TB[a];[a][1:v]overlay,scale=216:-2,tile={k}x1",'-fps_mode','vfr','-frames:v','1',o])
