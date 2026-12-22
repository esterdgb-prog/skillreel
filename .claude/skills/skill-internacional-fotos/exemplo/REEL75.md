# Reel 75 · Resultax Internacional · "Recebi o Green Card" (Green Card × residência fiscal)

Feito em 22/12/2026 só com o áudio (47,7 s) → corte de 44,9 s (só silêncio; tomada única). 12 cenas + 2 fotos, nenhuma
repetida dos Reels 61, 65 e 72. O `beats.js` está em `beats-reel75.js`.

## Roteiro (texto do corte)
Recebi o Green Card. Deixei de ser residente fiscal no Brasil? Não automaticamente. O Green Card é o documento que permite
a sua permanência nos Estados Unidos. Para deixar de ser residente fiscal no Brasil, de forma regular, é preciso fazer a
saída fiscal, a comunicação e a declaração de saída definitiva. Sem ela, você pode continuar sendo considerado residente
fiscal no Brasil. Com isso, a renda que você recebe nos Estados Unidos pode ter que ser declarada também aqui. O Green Card
resolve a sua situação imigratória nos Estados Unidos. A saída fiscal resolve a sua situação fiscal no Brasil. A Resultax
Internacional cuida de todas as etapas da sua saída fiscal. Clique no link da Bio e saiba mais.

## Mapa
| corte | câmera · cena (id do Pixabay, --de, --pos) | peça |
|---|---|---|
| 0,00 | FULL · Estátua da Liberdade de perto (149070, 5, .5) | título "GREEN CARD NÃO ENCERRA / SUA RESIDÊNCIA FISCAL / NO BRASIL" |
| 1,85 | FULL · homem pensando na janela (273932, 2, .68) | glitch · pílula "Dúvida comum" |
| 4,24 | FULL · executiva séria no carro (311040, 2, .72) | "não / automaticamente" |
| 6,08 | SPLIT · Golden Gate (117789, 1, .2) | cartão dourado · "permite a sua permanência" · nos Estados Unidos ✓ |
| 10,30 | FULL · Copacabana (53493, 2, .6) | "deixar de ser / residente fiscal / no Brasil" |
| 13,34 | FULL · mulher no escritório (370571, .3, .45) → **TELA CHEIA** em "a comunicação" | "São duas etapas" com os prazos |
| 20,03 | FULL · homem preocupado no computador (215189, 1, .6) | saída fiscal riscada · "pode continuar / residente fiscal / no Brasil" |
| 24,58 | SPLIT · Ponte de Manhattan (231178, 1, .5) | card "Recebida nos EUA" |
| 27,50 | SPLIT · Ipanema (78287, 1, .5) | card "Declarada no Brasil" · pílula |
| 30,20 | FULL · rio de Chicago (175694, 1, .5) → **TELA CHEIA** em "A saída fiscal" | "a situação / imigratória / nos Estados Unidos" · "São coisas diferentes" |
| 38,47 | SPLIT · consultor com documentos (87593, 2, .45; quadro a 20%) | logo · Comunicação ✓ · Declaração ✓ |
| 42,53 | FULL · homem de terno no celular (214734, 1, .35) | logo · "LINK NA BIO" |

Fotos dos cards: 2568782 (bandeira dos EUA na praia), 2690912 (bandeira do Brasil).

## Lições
- **IA no Pixabay:** a API traz `isAiGenerated`; o `pixabay.py buscar` marca `⚠ GERADO POR IA`. Leia esse aviso no `.txt`
  da busca **antes** de escolher pela miniatura (uma Estátua da Liberdade linda, 352716, era IA e foi trocada).
- **Limite do Pixabay (429) vale também para as miniaturas:** 20 buscas com `--folha` ao mesmo tempo gastam a cota. Busque
  poucas de cada vez e reaproveite as folhas de reels anteriores. O `pixabay.py` agora espera o tempo que o site pede.
- **Adiante enquanto espera:** `preparar.sh --video <fundo liso com a voz>` deixa montar e revisar as peças antes das cenas;
  depois é só reencodar `motor/assets/clean.mp4` (−g 30) com a câmera de verdade.
- Olhe o **fim** de cada clipe, não só o começo: pessoa que sai do quadro, livro em inglês que aparece, mão borrada.
- Pílula não repete a legenda que está na tela naquele segundo: diga outra coisa ("Dúvida comum", "Do jeito certo").
- **Cena atrasada:** o `montar-camera.py` cortava por tempo e cada trecho arredondava um quadro para cima; no fim do reel a
  troca de cena vinha 0,17 s depois da peça e a cena antiga piscava. Agora corta por quadro exato. A `telaGrafica` termina
  0,03 s **depois** do corte (`C[n] + 0.03`), para nunca mostrar a cena que ficou embaixo dela.
