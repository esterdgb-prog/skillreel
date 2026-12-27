# Puxada frente: braços pintados de vermelho

Vídeo já editado (legendas, mão e setas queimadas) -> pintura por baixo dos gráficos, áudio original mantido.
Usa `lib.py` e `detect.py` de `.claude/skills/skill-jean/motor` (em `lib.py`, `Clip` lê `sdr/{name}.avi`).

1. `cuts.py`: separa as cenas nos cortes (`sdr/S0..S2.avi`)
2. `mkclean.py <k>`: apaga legendas só para a detecção (`sdr/C<k>.avi`); depois `detect.py` em cada C
3. `rend.py <q> 0` (q = 0..3, em paralelo): quadros pintados em `out/`

`ov.py` = máscara dos gráficos; `arm.py` = máscara dos braços; `farhand.py` e `forearm.py` = contornos feitos à mão.
