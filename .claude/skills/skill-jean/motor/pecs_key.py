"""Formas desenhadas à mão num quadro-chave (px do vídeo SDR 1080x1920), levadas quadro a quadro por track_pecs.py.
Exemplo aprovado: peitorais no quadro 54 do IMG_4828 (cena 4 da v5). Para outro vídeo: troque CLIP, KEY_FRAME e os pontos
(use grade de coordenadas sobre o quadro; referência: gola, logo, estampa, costuras)."""
import numpy as np
CLIP = "IMG_4828"
KEY_FRAME = 54
FAR = np.array([(470, 772), (400, 764), (330, 772), (276, 792), (256, 842), (252, 902), (262, 960),
                (300, 1004), (370, 1020), (440, 1018), (470, 1004), (478, 900)], float)
NEAR = np.array([(492, 770), (560, 754), (650, 747), (728, 762), (772, 802), (786, 870), (776, 934),
                 (738, 980), (660, 1012), (580, 1022), (510, 1015), (494, 900)], float)

SHAPES = {"far": FAR, "near": NEAR}
