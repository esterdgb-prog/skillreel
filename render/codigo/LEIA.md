# Reel "músculo pintado" — código da edição v1

Motor usado para gerar `render/reel-v1.mp4` (estilo: vermelho = errado → amarelo → verde = certo,
músculo pintado, traços nas articulações, setas, zoom, print do perfil virando como página no final).

## Pipeline
1. Brutos do iPhone (HDR HLG) → SDR 1080x1920:
   `zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.88:gamma=1.04`
2. `detect.py <clip.mp4> <out.npz>` — MediaPipe Pose (heavy, com máscara) + selfie_multiclass (pele/roupa).
3. `scenes.py` — lista de cortes (clipe, entrada, duração) e a animação de cada cena.
   `preview.py <Cena> t1 t2 ...` gera quadros de teste; `render_scene.py <i>` renderiza a cena i.
4. `sfx.py` — efeitos sintetizados (whoosh nos cortes, plim no verde, página no print).
5. Concatena + `loudnorm` (−16 LUFS, sem música — a música entra no Instagram).

`lib.py` aponta para a pasta de trabalho (`S`) com `raw/`, `sdr/`, `det/`, `models/`; ajuste se rodar em outra máquina.
Brutos (Drive): IMG_4822 (lateral), IMG_4828 (cena 4, peito — v2), 4824 (costas), 4827 (close braço), 4831 (3/4), 4832 (frente), 4833 (apontando), IMG_4849 (print).

## v2
- Cena 4 trocada para IMG_4828 (estufa o peito): peito vermelho → amarelo → verde + seta curva no ombro indo pra trás.
- Penúltima cena (frente, IMG_4832) sem pintura.
- Sem áudio (efeitos removidos; a música entra no Instagram).

## v3
- Cena 4: peito recentralizado. Em vista 3/4 o meio entre os ombros fica fora do esterno; o centro do peito agora é
  puxado em direção à boca ao longo do eixo dos ombros (`STERNUM_K`), e o peitoral do lado da câmera não estica até a manga.

## v4
- Cena 4: peito pintado como faixa inteira ("top faixa"). Laterais lidas do contorno real do tronco logo abaixo das
  axilas (linhas de 0,44–0,60 do tronco) e prolongadas para cima; altura de 0,10 a 0,42 do tronco abaixo da linha
  dos ombros, inclinada com os ombros; parâmetros suavizados no tempo. (O recorte pelo braço foi testado e descartado.)

## v5
- Cena 4: volta aos dois peitorais, agora desenhados à mão no quadro 54 (`pecs_key.py`, referência: gola, logo "L",
  listra estampada) e levados quadro a quadro por rastreamento do tecido (`track_pecs.py`: Lucas-Kanade com checagem
  ida-e-volta + uma homografia por peitoral com RANSAC). Saída em det/IMG_4828_pecs.npz, lida pela cena 4.
