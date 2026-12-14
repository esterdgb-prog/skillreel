#!/usr/bin/env python3
"""Limpa a legenda queimada na foto (texto amarelo) e aumenta a resolução com Real-ESRGAN x4 (ONNX, CPU).
uso: preparar-foto.py foto.png saida.png [largura_final=1080]"""
import sys, numpy as np, cv2, onnxruntime as ort

src, out = sys.argv[1], sys.argv[2]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 1080
img = cv2.imread(src, cv2.IMREAD_COLOR)
h, w = img.shape[:2]
# legenda amarela (ex.: "fiscal"): pixels amarelos saturados + contorno escuro em volta
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, (18, 120, 150), (40, 255, 255))
n, lab, st, _ = cv2.connectedComponentsWithStats(mask)
keep = np.zeros_like(mask)
for i in range(1, n):
    x, y, ww, hh, a = st[i]
    if a >= 6 and hh < h * 0.12:  # letras pequenas (não pega objetos amarelos grandes)
        keep[lab == i] = 255
keep = cv2.dilate(keep, np.ones((5, 5), np.uint8), iterations=2)
print("pixels de legenda removidos:", int((keep > 0).sum()))
img = cv2.inpaint(img, keep, 5, cv2.INPAINT_TELEA)
cv2.imwrite(out.replace(".png", "-limpa.png"), img)
# Real-ESRGAN x4
s = ort.InferenceSession("modelos/real_esrgan_x4.onnx", providers=["CPUExecutionProvider"])
x = img[:, :, ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255.0
y = s.run(None, {"input": x})[0][0]
y = (np.clip(y, 0, 1).transpose(1, 2, 0)[:, :, ::-1] * 255).round().astype(np.uint8)
H = round(y.shape[0] * W / y.shape[1])
y = cv2.resize(y, (W, H), interpolation=cv2.INTER_AREA)
cv2.imwrite(out, y)
print("foto pronta:", out, y.shape[1], "x", y.shape[0])
