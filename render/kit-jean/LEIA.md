# Kit dos reels do Jean

Um motor só para os vídeos da fila. Cada vídeo tem um `cNN.py` (cenas, textos, setas, pausas).

1. `base.py prep <dir> <video> [filtro]`: quadros em `F.npy` (o filtro converte HDR em SDR).
2. `base.py det <dir> <nome> x0 y0 lado n0 n1 p`: segmentação (pele/roupa) e articulações.
3. `split.py textos <cfg>` e `split.py prova <cfg> saida.jpg q q q` (quadros de saída).
4. `montar.sh <cfg> <dir>`: 4 partes em paralelo e junção em `<dir>/final.mp4`.
5. Vídeos com fala: `corta.py <bruto> <saida> ini-fim ini-fim ...` antes do passo 1.

c03 bíceps · c06 leg press · c07 remada unilateral · c09 tríceps francês (`INV=1` troca certo/errado) · c10 tríceps corda
