"""Som: voz nivelada por trecho + corte do gancho + efeitos nos textos grandes -> -14 LUFS. uso: som.py <video> <saida.wav>"""
import sys, os, re, subprocess, numpy as np
src, out = sys.argv[1:3]; SR = 48000; CUT = .6; FIM = 956/30 - CUT
SONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../.claude/skills/skill-internacional-fotos/sons/')
def le(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def lufs(x):
    e = subprocess.run(['ffmpeg','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+)',e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
a = le(src); i = lambda t: int(t*SR)
# trechos (no tempo do original) e alvo de cada um; a emenda cai nas pausas
TR = [(0,1.97,-15),(1.97,3.3,-17),(3.3,6.86,-15),(6.86,13.72,-15),(13.72,20.4,-15),(20.4,23.56,-15),(23.56,27.0,-15),(27.0,31.95,-15)]
g = np.ones(len(a))
for s,e,alvo in TR:
    l,_ = lufs(a[i(s):i(e)]); g[i(s):i(e)] = 10**((alvo-l)/20); print(f'{s:5.2f}-{e:5.2f}  {l:6.1f} LUFS  ganho {alvo-l:+.1f} dB')
k = np.hanning(i(.04)); g = np.convolve(np.pad(g,len(k)//2,'edge'),k/k.sum(),'valid')[:len(a)]
a *= g[:,None]
o = np.zeros((i(FIM),2),np.float32)
boc = a[:i(3.25)].copy(); f = np.ones(len(boc)); f[i(2.45):i(2.9)] = np.linspace(1,0,i(2.9)-i(2.45))**1.5; f[i(2.9):] = 0
o[:len(boc)] += boc*f[:,None]                       # o som do bocejo some por baixo do corte
r = a[i(3.42):i(956/30)]; p = i(3.42-CUT); r = r[:len(o)-p]; o[p:p+len(r)] += r
q = subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1.5','-f','f32le','-'],input=o.tobytes(),capture_output=True,check=True).stdout
o = np.frombuffer(q,np.float32).reshape(-1,2)[:len(o)].copy()
FX = [(3.6,'pop1',.22),(4.2,'pop2',.24),(5.5,'pop1',.2),(5.94,'sopro-curto',.34),(6.36,'sopro-curto',.36),(10.2,'sopro-sobe',.26),(10.9,'sopro-desce',.26),
      (15.84,'brilho',.16),(22.86,'impacto',.5),(24.7,'pop3',.22),(25.0,'pop2',.22),(26.02,'check',.24),(27.94,'pop1',.2),(28.42,'pop2',.22),(28.52,'pop3',.22),(28.88,'ding',.2),(29.5,'pop2',.26)]
for t,n,v in FX:
    x = le(SONS+n+'.wav')*v; p = i(t-CUT); x = x[:len(o)-p]; o[p:p+len(x)] += x
o[-i(.03):] *= np.linspace(1,0,i(.03))[:,None]
for _ in range(4):
    l,_p = lufs(o); o = o*10**((-14-l)/20)
    q = subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=0:latency=1,aresample=48000','-f','f32le','-'],input=o.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    o = np.frombuffer(q,np.float32).reshape(-1,2)[:i(FIM)].copy()
print('final',lufs(o)); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s24le',out],input=o.tobytes(),check=True)
