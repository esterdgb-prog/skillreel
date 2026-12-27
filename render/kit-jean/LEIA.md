# Kit dos reels do Jean

Um motor só para os vídeos da fila. Cada vídeo tem um `cNN.py` (cenas, textos, setas, pausas).

1. `base.py prep <dir> <video> [filtro]`: quadros em `F.npy` (o filtro converte HDR em SDR).
2. `base.py det <dir> <nome> x0 y0 lado n0 n1 p`: segmentação (pele/roupa) e articulações.
3. `split.py textos <cfg>` e `split.py prova <cfg> saida.jpg q q q` (quadros de saída).
4. `montar.sh <cfg> <dir>`: 4 partes em paralelo e junção em `<dir>/final.mp4`.
5. Vídeos com fala: `corta.py <bruto> <saida> ini-fim ini-fim ...` antes do passo 1.

c03 bíceps (c03j = com as articulações amarelas; `SUAVE` é a opacidade) · c06 leg press · c07 remada unilateral · c09 tríceps francês (`INV=1` troca certo/errado) · c10 tríceps corda · c02 sumô com halter · c04 e c05 Jean com a aluna (com fala) · c08 supino inclinado

- `mancha.py <dir>` acha quadros-chave com mancha de cor (um a cada 4 s em alguns brutos); `limpar.py <dir> q q` corrige. Rodar antes de renderizar.
- `falado.py`: pintura da legging azul por cor (sem segmentação) e linha do tronco. `voz.sh <dir>` gera `voz.wav` em −14 LUFS, que o `montar.sh` junta sozinho.
- `TAPA=tx,ty` no `base.py det` esconde uma região, para as articulações não pularem para a outra pessoa em cena.
- Em `split.py`: `fora=[(i,j,raio)]` tira braços e mãos da pintura das pernas; `GRAD` escurece o topo atrás do texto.

## Zona segura do Instagram (regra fixa, imagem do cliente)
Em 1080x1920, todo texto fica em **x 50-1027, y 211-1550**; de **y 1118 para baixo, x até 919** (botões da direita). Desenhos podem passar, texto não.
- `python3 medir.py cNN ...`: mede a caixa de cada texto e avisa FORA.
- `ZONA=1 python3 split.py prova cNN x.jpg q q`: prova com a máscara vermelha (`zona.png`) por cima.
- `python3 zona.py 'pasta/*.png'`: mede textos desenhados quadro a quadro (bocejo, remada baixa).
Título de cima: tamanho 84, y 221 a 228 (termina perto de y 370); conferir se não cobre o rosto.

O motor virou skill: `.claude/skills/skill-lista` (use o de lá; aqui ficam as configurações de cada vídeo).
