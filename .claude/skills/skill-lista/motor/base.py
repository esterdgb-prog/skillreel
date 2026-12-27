"""Primeiras etapas de cada vídeo. <dir> é a pasta do vídeo dentro da pasta de trabalho.
  base.py prep  <dir> <video>                                 quadros 1080x1920 em <dir>/F.npy (HDR do iPhone vira cor normal sozinho)
  base.py det   <dir> <nome> <x0> <y0> <lado> <n0> <n1> [p]   pele/roupa e, com p, articulações -> <dir>/d<nome>.npz  (TAPA=tx,ty esconde o canto de cima à direita)
  base.py folha <dir> <saida.jpg> <n0> <n1> <passo>           folha de quadros numerados
  base.py grade <dir> <saida.jpg> <x0> <y0> <x1> <y1> n n n   recorte com coordenadas, para marcar pontos à mão
  base.py ver   <dir> <saida.jpg> <nome> [nome ...]           confere a detecção (pele em verde + ossos)"""
import os,sys,subprocess,numpy as np,cv2
modo,D=sys.argv[1:3];A=sys.argv[3:]
HDR="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.88:gamma=1.04,"
abre=lambda:np.load(D+'/F.npy',mmap_mode='r')
def salva(o,r,c):r+=[r[0]*0]*(-len(r)%c);cv2.imwrite(o,np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)]))
if modo=='prep':
    os.makedirs(D,exist_ok=True);P=lambda *a:subprocess.run(['ffprobe','-v','error','-select_streams','v:0',*a,'-of','csv=p=0',A[0]],capture_output=True,text=True).stdout.strip().strip(',')
    n=int(P('-count_frames','-show_entries','stream=nb_read_frames'));hdr=P('-show_entries','stream=color_transfer') in('arib-std-b67','smpte2084')
    vf=(HDR if hdr else '')+'scale=1080:1920:in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=bgr24'
    r=subprocess.Popen(['ffmpeg','-v','error','-i',A[0],'-an','-vf',vf,'-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24).stdout;F=np.lib.format.open_memmap(D+'/F.npy','w+',np.uint8,(n,1920,1080,3));i=0
    while i<n:
        b=r.read(1920*1080*3)
        if len(b)<1920*1080*3:break
        F[i]=np.frombuffer(b,np.uint8).reshape(1920,1080,3);i+=1
    print(D,'quadros',n,'lidos',i,'fps',P('-show_entries','stream=r_frame_rate'),'HDR convertido' if hdr else 'SDR')
elif modo=='det':
    import mediapipe as mp
    from mediapipe.tasks import python as T
    from mediapipe.tasks.python import vision as V
    k=A[0];x0,y0,s,a,b=map(int,A[1:6]);F=abre();vid=V.RunningMode.VIDEO
    seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path='models/selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
    pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path='models/pose_landmarker_heavy.task'),running_mode=vid)) if len(A)>6 else None
    C,L=[],[]
    for i,n in enumerate(range(a,b)):
        c=np.zeros((s,s,3),np.uint8);q=F[n,y0:y0+s,x0:x0+s].copy()
        if os.environ.get('TAPA'):tx,ty=map(int,os.environ['TAPA'].split(','));q[:ty,tx:]=60
        c[:q.shape[0],:q.shape[1]]=q;im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
        m=seg.segment(im).confidence_masks;C.append([(cv2.resize(m[j].numpy_view().squeeze(),(s//2,s//2))*255).astype(np.uint8) for j in(2,4,5)])
        if pose:p=pose.detect_for_video(im,i*33).pose_landmarks;L.append([[v.x*s+x0,v.y*s+y0,v.visibility] for v in p[0]] if p else np.full((33,3),np.nan))
    np.savez(f'{D}/d{k}.npz',C=np.array(C,np.uint8),L=np.array(L),b=(x0,y0,s,a,b));print(D,k,len(C),'falhas',int(np.isnan(np.array(L)[:,0,0]).sum()) if L else '-',flush=True)
elif modo=='folha':
    F=abre();r=[]
    for n in range(int(A[1]),min(int(A[2]),len(F)),int(A[3])):q=cv2.resize(F[n],(270,480),interpolation=cv2.INTER_AREA);cv2.putText(q,str(n),(6,30),0,1,(0,0,0),5);cv2.putText(q,str(n),(6,30),0,1,(0,255,255),2);r.append(q)
    salva(A[0],r,9)
elif modo=='grade':
    F=abre();x0,y0,x1,y1=map(int,A[1:5]);r=[];e=420/(x1-x0);ps=25 if x1-x0<300 else 50 if x1-x0<600 else 100
    for n in map(int,A[5:]):
        q=cv2.resize(np.ascontiguousarray(F[n,y0:y1,x0:x1]),None,fx=e,fy=e)
        for v in range(-(-x0//ps)*ps,x1,ps):p=int((v-x0)*e);cv2.line(q,(p,0),(p,9999),(255,255,0),1);cv2.putText(q,str(v),(p+1,12),0,.42,(0,255,255),1)
        for v in range(-(-y0//ps)*ps,y1,ps):p=int((v-y0)*e);cv2.line(q,(0,p),(9999,p),(255,255,0),1);cv2.putText(q,str(v),(1,p-2),0,.42,(0,255,255),1)
        cv2.putText(q,'n%d'%n,(310,40),0,.9,(0,0,255),2);r.append(q)
    salva(A[0],r,6)
elif modo=='ver':
    OS=[(11,13),(13,15),(15,19),(12,14),(14,16),(16,20),(23,25),(25,27),(24,26),(26,28),(11,23),(12,24)];F=abre();r=[]
    for k in A[1:]:
        z=np.load(f'{D}/d{k}.npz');x0,y0,s,a,b=z['b']
        for i in np.linspace(0,b-a-1,8).astype(int):
            v=F[a+i,y0:y0+s,x0:x0+s].copy();c=cv2.resize(z['C'][i,0],(int(s),int(s)))[:v.shape[0],:v.shape[1]];v[...,1]=np.maximum(v[...,1],c)
            if z['L'].ndim==3 and not np.isnan(z['L'][i,0,0]):
                for p,q in OS:cv2.line(v,*[tuple(int(t) for t in z['L'][i,j,:2]-[x0,y0]) for j in(p,q)],(0,0,255) if p%2 else (255,120,0),9)
            r.append(cv2.resize(v,(280,280)))
    salva(A[0],r,8)
else:sys.exit(__doc__)
