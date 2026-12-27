"""corta.py <bruto> <dir>/c.mov ini-fim ini-fim ...: junta os trechos falados (30 fps, com áudio)"""
import sys,subprocess
v,out=sys.argv[1:3];segs=[tuple(map(float,x.split('-'))) for x in sys.argv[3:]]
f=''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-.02:.3f}:d=0.02,aresample=48000[a{i}];" for i,(a,b) in enumerate(segs))
f+=''.join(f"[v{i}][a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=1[v][a]"
subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-crf','8','-preset','ultrafast','-c:a','pcm_s16le',out],check=True)
t=0
for a,b in segs:print(a,b,'quadro',round(t*30),'->',round((t+b-a)*30));t+=b-a
