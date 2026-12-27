"""prep.py/det numa coisa so.  base.py prep <dir> <video> [filtro]  |  base.py det <dir> <k> <x0> <y0> <s> <n0> <n1> [pose]"""
import os,sys,subprocess,numpy as np,cv2
D=sys.argv[2]
if sys.argv[1]=='prep':
    vf=(sys.argv[4]+',' if len(sys.argv)>4 else '')+'scale=in_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=bgr24';n=int(subprocess.run(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames','-of','csv=p=0',sys.argv[3]],capture_output=True,text=True).stdout.strip().strip(','))
    r=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[3],'-an','-vf',vf,'-fps_mode','passthrough','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=1<<24).stdout;F=np.lib.format.open_memmap(D+'/F.npy','w+',np.uint8,(n,1920,1080,3));i=0
    while True:
        b=r.read(1920*1080*3)
        if len(b)<1920*1080*3 or i>=n:break
        F[i]=np.frombuffer(b,np.uint8).reshape(1920,1080,3);i+=1
    print(D,n,i)
else:
    import mediapipe as mp
    from mediapipe.tasks import python as T
    from mediapipe.tasks.python import vision as V
    k=sys.argv[3];x0,y0,s,a,b=map(int,sys.argv[4:9]);F=np.load(D+'/F.npy',mmap_mode='r');M='../w/models/';vid=V.RunningMode.VIDEO
    seg=V.ImageSegmenter.create_from_options(V.ImageSegmenterOptions(base_options=T.BaseOptions(model_asset_path=M+'selfie_multiclass_256x256.tflite'),output_confidence_masks=True))
    pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=T.BaseOptions(model_asset_path=M+'pose_landmarker_heavy.task'),running_mode=vid)) if len(sys.argv)>9 else None
    C,L=[],[]
    for i,n in enumerate(range(a,b)):
        c=np.zeros((s,s,3),np.uint8);q=F[n,y0:y0+s,x0:x0+s].copy()
        if os.environ.get('TAPA'):tx,ty=map(int,os.environ['TAPA'].split(','));q[:ty,tx:]=60
        c[:q.shape[0],:q.shape[1]]=q;im=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(c,cv2.COLOR_BGR2RGB))
        m=seg.segment(im).confidence_masks;C.append([(cv2.resize(m[j].numpy_view().squeeze(),(s//2,s//2))*255).astype(np.uint8) for j in(2,4,5)])
        if pose:p=pose.detect_for_video(im,i*33).pose_landmarks;L.append([[v.x*s+x0,v.y*s+y0,v.visibility] for v in p[0]] if p else np.full((33,3),np.nan))
    np.savez(f'{D}/d{k}.npz',C=np.array(C,np.uint8),L=np.array(L),b=(x0,y0,s,a,b));print(D,k,len(C),'falhas',int(np.isnan(np.array(L)[:,0,0]).sum()) if L else '-',flush=True)
