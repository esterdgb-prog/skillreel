#!/usr/bin/env python3
"""Foto + áudio → vídeo com a boca sincronizada à fala (CPU, ONNX).
Wav2Lip-GAN (boca, 96 px) → GFPGAN 1.4 (devolve a nitidez da boca/barba) → colado só na região da boca/queixo,
com micro-movimento de câmera (respiração/balanço) para a foto não parecer parada.
uso: labial.py foto.png audio.wav saida.mp4 [--ini 0 --fim 6.4 --fps 30]"""
import sys, subprocess, numpy as np, cv2, librosa, onnxruntime as ort
from mediapipe.tasks.python import vision, BaseOptions
import mediapipe as mp

a = sys.argv[1:]
FOTO, AUD, OUT = a[0], a[1], a[2]
opt = lambda k, d: float(a[a.index(k) + 1]) if k in a else d
INI, FIM, FPS = opt("--ini", 0.0), opt("--fim", 0.0), int(opt("--fps", 30))
MOV = opt("--mov", 1.0)
P = ["CPUExecutionProvider"]
w2l = ort.InferenceSession("modelos/wav2lip_gan_96.onnx", providers=P)
gfp = ort.InferenceSession("modelos/gfpgan_1.4.onnx", providers=P)

# ---------- áudio → mel (hparams do Wav2Lip) ----------
wav, _ = librosa.load(AUD, sr=16000, offset=INI, duration=(FIM - INI) if FIM else None)
pre = np.append(wav[0], wav[1:] - 0.97 * wav[:-1])
D = librosa.stft(y=pre, n_fft=800, hop_length=200, win_length=800)
mel = np.dot(librosa.filters.mel(sr=16000, n_fft=800, n_mels=80, fmin=55, fmax=7600), np.abs(D))
S = 20 * np.log10(np.maximum(1e-5, mel)) - 20
mel = np.clip(8 * ((S + 100) / 100) - 4, -4, 4)
dur = len(wav) / 16000
N = int(np.ceil(dur * FPS))
chunks = []
for i in range(N):
    s = int(80 * (i / FPS))
    chunks.append(mel[:, s:s + 16] if s + 16 <= mel.shape[1] else mel[:, -16:])

# ---------- rosto: marcos do mediapipe ----------
img = cv2.imread(FOTO, cv2.IMREAD_COLOR)
H, W = img.shape[:2]
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="../reel-resultax-2-ilustrado/motor/.modelos/face_landmarker.task"), num_faces=1))
r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)))
L = np.array([[p.x * W, p.y * H] for p in r.face_landmarks[0]], np.float32)
x1, x2 = L[:, 0].min(), L[:, 0].max()
y2 = L[152, 1] + 0.06 * (x2 - x1)
y1 = min(L[105, 1], L[334, 1]) - 0.05 * (x2 - x1)
bx = [int(x1), int(y1), int(x2), int(y2)]
print("caixa do rosto", bx, "· quadros", N, f"· {dur:.2f} s")
X1, Y1, X2, Y2 = bx
face = img[Y1:Y2, X1:X2]
f96 = cv2.resize(face, (96, 96), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
msk = f96.copy(); msk[48:] = 0
tgt = np.concatenate([msk, f96], 2).transpose(2, 0, 1)[None]
# máscara da colagem do Wav2Lip: metade de baixo da caixa, bordas suaves
bw, bh = X2 - X1, Y2 - Y1
m1 = np.zeros((bh, bw), np.float32)
cv2.ellipse(m1, (bw // 2, int(bh * 0.74)), (int(bw * 0.36), int(bh * 0.24)), 0, 0, 360, 1, -1)
m1 = cv2.GaussianBlur(m1, (0, 0), bw * 0.05)[..., None]
# GFPGAN: alinhamento pelos 5 pontos (olhos, nariz, cantos da boca) no molde FFHQ 512
five = np.array([L[[33, 133]].mean(0), L[[362, 263]].mean(0), L[1], L[61], L[291]], np.float32)
tpl = np.array([[0.37691676, 0.46864664], [0.62285697, 0.46912813], [0.50123859, 0.61331904], [0.39308822, 0.72541100], [0.61150205, 0.72490465]], np.float32) * 512
M, _ = cv2.estimateAffinePartial2D(five, tpl, method=cv2.LMEDS)
Mi = cv2.invertAffineTransform(M)
m2 = np.zeros((512, 512), np.float32)
cv2.ellipse(m2, (256, 380), (150, 118), 0, 0, 360, 1, -1)
m2 = cv2.GaussianBlur(m2, (0, 0), 18)
m2w = cv2.warpAffine(m2, Mi, (W, H))[..., None]

def restaura(frame):
    c = cv2.warpAffine(frame, M, (512, 512), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    x = ((c[:, :, ::-1].astype(np.float32) / 255 - 0.5) / 0.5).transpose(2, 0, 1)[None]
    y = gfp.run(None, {"input": x})[0][0]
    y = ((np.clip(y, -1, 1) + 1) / 2).transpose(1, 2, 0)[:, :, ::-1] * 255
    yb = cv2.warpAffine(y.astype(np.float32), Mi, (W, H), flags=cv2.INTER_LINEAR)
    return frame.astype(np.float32) * (1 - m2w) + yb * m2w

# ---------- vídeo ----------
OW, OH = W - (W % 2), H - (H % 2)
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                       "-ss", str(INI), "-t", f"{dur:.3f}", "-i", AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16",
                       "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], stdin=subprocess.PIPE)
B = 16
cx, cy = (X1 + X2) / 2, (Y1 + Y2) / 2
for b0 in range(0, N, B):
    idx = range(b0, min(N, b0 + B))
    src = np.stack([chunks[i] for i in idx])[:, None].astype(np.float32)
    out = w2l.run(None, {"source": src, "target": np.repeat(tgt, len(idx), 0).astype(np.float32)})[0]
    for k, i in enumerate(idx):
        o = (out[k].transpose(1, 2, 0) * 255).clip(0, 255)
        o = cv2.resize(o, (bw, bh), interpolation=cv2.INTER_CUBIC)
        fr = img.astype(np.float32).copy()
        fr[Y1:Y2, X1:X2] = fr[Y1:Y2, X1:X2] * (1 - m1) + o * m1
        fr = restaura(fr.clip(0, 255).astype(np.uint8))
        # micro-movimento: respiração + leve balanço da cabeça/câmera (zoom base 1.04 esconde as bordas)
        t = i / FPS
        ang = MOV * (0.7 * np.sin(2 * np.pi * t / 3.1) + 0.3 * np.sin(2 * np.pi * t / 1.7))
        sc = 1.04 + MOV * 0.012 * np.sin(2 * np.pi * t / 4.3)
        R = cv2.getRotationMatrix2D((cx, cy), ang, sc)
        R[0, 2] += MOV * 6 * np.sin(2 * np.pi * t / 3.7); R[1, 2] += MOV * 4 * np.sin(2 * np.pi * t / 2.9)
        fr = cv2.warpAffine(fr.clip(0, 255).astype(np.uint8), R, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        ff.stdin.write(np.ascontiguousarray(fr[:OH, :OW]).tobytes())
    print(f"  {min(N, b0 + B)}/{N}", flush=True)
ff.stdin.close(); ff.wait()
print("pronto:", OUT)
