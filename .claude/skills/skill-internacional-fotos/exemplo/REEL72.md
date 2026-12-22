# Reel 72 · Resultax Internacional · "Saiu do Brasil em 2026?" (prazo da saída fiscal)

Feito em 21/12/2026 só com o áudio (65,6 s, wav 24 kHz mono) → corte de 63,1 s (só pausas; tomada única). 16 cenas +
2 fotos, nenhuma repetida dos Reels 61 e 65. **Aprovado na v1.** O `beats.js` está em `beats-reel72.js`.

## Roteiro (texto do corte, já corrigido)
Saiu do Brasil em 2026? Então você tem até o fim de fevereiro de 2027 para fazer a comunicação de saída definitiva. Ela é
a primeira etapa da saída fiscal, o aviso oficial à Receita Federal de que você deixou o país. Quem faz a comunicação
dentro do prazo pode ser considerado não residente desde a data em que saiu do Brasil. Assim, a renda que você recebe no
exterior deixa de ser tributada no Brasil. Ou seja, a sua renda fica fora da tributação brasileira. Quem não faz continuará
sendo considerado residente fiscal no Brasil. Com isso, a renda recebida lá fora precisa ser declarada no Brasil, além do
país onde você mora. Depois da comunicação, vem a segunda etapa, a declaração de saída definitiva, entregue no prazo do
Imposto de Renda de 2027. Fevereiro está próximo. Organize a sua saída fiscal agora. A Resultax Internacional cuida de
todas as etapas para você. Clique no link da Bio e saiba mais.

## Mapa
| corte | câmera · cena (id do Pixabay, --de, --pos) | peça | som |
|---|---|---|---|
| 0,00 | FULL · mulher com mala no aeroporto, pôr do sol (335962, 0, .5) | título "SAIU DO BRASIL EM 2026? / NÃO PERCA O PRAZO / DA SAÍDA FISCAL" (até 5,8 s) | — |
| 2,30 | FULL · asa do avião sobre as nuvens (32975, 2, .62) | lettering "até o fim de / fevereiro de 2027" | glitch-forte · ding |
| 5,97 | SPLIT · homem de gravata no notebook (215751, 1, .36; quadro a 3%) | calendário FEV 2027 · "1ª etapa da saída fiscal" · fonte | sopro-sobe · check |
| 12,10 | FULL · litoral de Maceió de drone (336149, .5, .5) | lettering "aviso oficial / à Receita Federal" | sopro-desce |
| 14,85 | FULL · asa sobre a baía (205873, 1, .4) | pílula "Saída definitiva do país" | sopro-curto |
| 17,15 | FULL · homem de casaco (140828, 3, .34) → **TELA CHEIA** em "pode ser" | pílula · linha do tempo Data da saída → Não residente | sopro-curto · check · sopro-sobe · tick |
| 23,85 | FULL · Torre Eiffel e o Sena (215421, 1, .28) | pílula "Renda recebida no exterior" · lettering | sopro-desce · moeda |
| 28,78 | SPLIT · contando dólares (50622, 1, .5) | Sua renda × Tributação riscada · carimbo "FORA DA TRIBUTAÇÃO" | sopro-sobe · carimbo |
| 32,82 | FULL · casal preocupado com contas (377143, .3, .5) | pílula riscada · lettering "continua / residente fiscal / no Brasil" | sopro-desce · erro · impacto |
| 37,60 | SPLIT · consulta com documentos (80314, 1, .34; quadro a 34%) | "Precisa ser declarada" · cards com foto | sopro-sobe · pop1 |
| 41,65 | SPLIT · Tower Bridge (27031, 3, .5) | card "No país onde mora" · pílula "A mesma renda, nos dois países" | sopro-curto · pop3 |
| 43,50 | FULL · Porto (190849, .5, .45) → **TELA CHEIA** em "a declaração" | "segunda / etapa" · etapas 1 e 2 com os prazos | sopro-desce · pop2 · sopro-sobe · check · ding |
| 52,42 | FULL · ampulheta na praia (66522, 1, .55) | pílula "Fevereiro está próximo" | sopro-desce · tictac |
| 53,95 | FULL · aperto de mão no escritório (211204, 4, .36) | flash · "organize / sua saída fiscal / agora" | sopro-curto · impacto |
| 56,60 | SPLIT · consultores de terno (268230, 1, .4; quadro a 10%) | logo · Comunicação ✓ · Declaração ✓ | sopro-sobe · brilho · check |
| 60,90 | FULL · celular na mão (142641, 1, .5) | logo com degradê · "LINK NA BIO" | sopro-desce · click |

Fotos dos cards: 942048 (Cristo Redentor), 2393098 (Londres ao entardecer).

## Fatos na tela
Comunicação até o último dia de fevereiro do ano seguinte (gov.br, *Comunicar saída definitiva do país*); Declaração no
mesmo prazo da declaração anual do IR (gov.br/mre, *Orientações para brasileiros no exterior*).

## Lições
- **O corte pelo som comeu consoantes surdas** ("de" em "Federal **de** que", o "s" de "seja", "fiscal", "país" e "mais").
  A conferência por texto só acusou o "de". Depois do `3-corte.py`, meça a energia de cada trecho REMOVIDO: acima de
  −38 dB é fala → `force` em `corte/ajustes.json`. No fim só pode ter saído silêncio (≤ −41 dB aqui).
- **Rosto cortado no SPLIT:** o quadro de baixo mostra só ~46% da altura do clipe. `toSplit(t, "50% 10%")` (no
  `beats-reel72.js`) sobe o enquadramento por cena.
- **Foto em pé no `K.grid`** corta a cabeça: `cards[0].querySelector("img").style.objectPosition = "50% 0%"`.
- **HTTP 429 no Pixabay** depois de ~7 vídeos seguidos: o servidor pede ~105 s. Espere 130 s e continue; não insista antes.
- Num laço `while read`, chame o `pixabay.py` com `</dev/null` (o ffmpeg come a lista do laço).
- Não use dois apertos de mão em cenas vizinhas; pílula riscada diz o que faltou ("Comunicação no prazo"), sem "não".
- **Texto que pisca:** no kit, a 2ª linha de um `K.stack`, as palavras de um `K.section` e as da legenda apareciam prontas,
  sumiam e reentravam na palavra. O bloco **SEM PISCA** no fim do `beats-reel72.js` esconde cada elemento até a vez dele:
  copie-o sempre, como última coisa do `beats.js`.
