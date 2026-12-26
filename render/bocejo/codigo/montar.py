"""Junta: vídeo original + textos + zoom na faixa preta + corte do gancho.
uso: montar.py <video> <pasta-png> <mascara.npz> <saida.mp4> [quadro ...]  (com quadros: grava uma folha de prova .jpg)"""
import sys, os, subprocess, numpy as np, cv2
src, png, mk, out = sys.argv[1:5]; prova = [int(x) for x in sys.argv[5:]]
W, H, FPS = 1080, 1920, 30
CORTE = (70, 88)          # quadros do gancho com a mão parada na boca (0,6 s)
FIM = 956                 # os 2 últimos quadros são pretos
ZOOM = [(495, 612, H/(H-123)), (706, 808, H/(H-129))]   # faixa preta no topo
M0 = 738                  # quadro do original onde começa a máscara
cls = np.load(mk)['cls'] > 0

def zoom(img, z):
    A = np.float32([[z, 0, W/2*(1-z)], [0, z, H*(1-z)]])   # ancorado embaixo
    return cv2.warpAffine(img, A, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def cola(fr, arq, mult=None):
    if not os.path.exists(arq): return fr
    o = cv2.imread(arq, -1).astype(np.float32); a = o[..., 3:]/255
    if mult is not None: a = a*mult[..., None]
    ys = np.where(a.max((1, 2)) > 0)[0]
    if len(ys) == 0: return fr
    s = slice(ys[0], ys[-1]+1); fr = fr.copy()
    fr[s] = np.clip(fr[s]*(1-a[s]) + o[s, :, :3]*a[s] + .5, 0, 255).astype(np.uint8)
    return fr

dec = subprocess.Popen(['ffmpeg','-v','error','-i',src,'-an','-vf','scale=in_color_matrix=bt709:in_range=tv,format=bgr24','-f','rawvideo','-'], stdout=subprocess.PIPE)
if not prova:
    enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18',
        '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out], stdin=subprocess.PIPE)
fol = []
for n in range(FIM):
    b = dec.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    if CORTE[0] <= n < CORTE[1] or (prova and n not in prova): continue
    fr = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    z = next((z for a, e, z in ZOOM if a <= n < e), None)
    if z: fr = zoom(fr, z)
    if os.path.exists(f'{png}/b_{n:04d}.png'):
        m = cv2.GaussianBlur(cv2.resize(cls[n-M0].astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 3)
        m = cv2.ximgproc.guidedFilter(fr if not z else np.frombuffer(b, np.uint8).reshape(H, W, 3), m, 9, 40)
        m = np.clip((m-.35)/.4, 0, 1); m = zoom(m, z) if z else m
        esc = .45*min(1, (n/30-24.7)/.15, max(0, (26.32-n/30)/.15)); esc = max(0, esc)   # escurece só o fundo
        fr = np.clip(fr*(1-esc*(1-m[..., None])), 0, 255).astype(np.uint8)
        fr = cola(fr, f'{png}/b_{n:04d}.png', 1-m)
    fr = cola(fr, f'{png}/f_{n:04d}.png')
    if prova: fol.append(cv2.resize(fr, (432, 768), interpolation=cv2.INTER_AREA))
    else: enc.stdin.write(fr.tobytes())
dec.stdout.close()
if prova:
    c = 6; fol += [np.zeros_like(fol[0])]*(-len(fol) % c)
    cv2.imwrite(out, np.vstack([np.hstack(fol[i:i+c]) for i in range(0, len(fol), c)]))
else: enc.stdin.close(); enc.wait()
