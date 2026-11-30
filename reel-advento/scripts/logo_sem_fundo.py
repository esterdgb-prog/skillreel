# Tira o retângulo cinza de trás da logo (chave por diferença do cinza de fundo) e salva PNG transparente.
# Uso: python3 scripts/logo_sem_fundo.py <pagina.jpg> <saida.png>
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]).astype(np.float32)
crop = im[3590 + 22:3590 + 172, 1250 + 28:1250 + 712]          # só o interior do retângulo cinza
bg = np.array([60, 58, 57], np.float32)                          # cinza do fundo (BGR)
d = np.sqrt(((crop - bg) ** 2).sum(2))
a = np.clip((d - 10) / 70, 0, 1)                                 # 10 = ruído do JPEG; 80 ≈ diferença do subtítulo
a = cv2.GaussianBlur(a, (0, 0), 0.6)
fg = bg + (crop - bg) / np.maximum(a, 1e-3)[..., None]           # desfaz a mistura com o cinza
fg = np.clip(fg, 0, 255)
ys, xs = np.where(a > 0.05)
y0, y1, x0, x1 = ys.min() - 4, ys.max() + 5, xs.min() - 4, xs.max() + 5
out = np.dstack([fg, a * 255])[y0:y1, x0:x1].astype(np.uint8)
cv2.imwrite(sys.argv[2], out)
print("logo", out.shape)
