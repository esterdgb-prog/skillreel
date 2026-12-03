# Reel Resultax Internacional · "Dupla cidadania não te livra da Receita Federal"

Feito em 03/12/2026. Narração wav de 61,0 s (24 kHz mono) → corte de 55,9 s → reel 1080×1920, −14,2 LUFS, pico −1,6 dBTP.
O `beats.js` está em `beats-dupla-cidadania.js`. **Novidade:** a cliente mandou um vídeo próprio (homem falando no sofá,
478×850, 18 s, link do Google Drive) para ser o **fundo do gancho**, e pediu "um letreiro legal" para ele.

## Vídeo da cliente no gancho (como fazer de novo)
- Baixe o Drive sem login: `curl -L "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
- **Sem o som original** (a fala dele era outra conversa): entra só a imagem, a narração continua por cima.
- Duas tomadas do mesmo vídeo como c01 e c02 da montagem (`assets/banco/px-gancho-c01.mp4`, `-c02.mp4`, 1080×1920,
  30 fps, `-g 30`):
  - **c01 (aberta, com o letreiro):** a cabeça ficava a ~450 px do topo e o letreiro não cabia. Cena descida 150 px,
    o topo preenchido com o próprio vídeo ampliado e desfocado, emenda suave com alfa em degradê (ffmpeg `geq`):
    `[0:v]scale=1080:1920,split[a][b];[a]scale=1404:2496,crop=1080:1920:162:0,boxblur=24:2[bg];`
    `[b]format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='if(lt(Y,160),255*Y/160,255)'[fg];[bg][fg]overlay=0:150`
  - **c02 (fechada, depois do glitch):** recorte 404×718 do centro → 1080×1920; o glitch vira um "jump cut" com punch-in.
- Sem `K.punch` na tomada aberta (subiria a cabeça para dentro do letreiro).

## Letreiro do gancho (`letreiro()` no beats)
Véu escuro no topo + etiqueta "ERRO QUE CUSTA CARO" com **dois passaportes desenhados** (dupla cidadania) + 3 linhas:
**DUPLA CIDADANIA** (dourado, 76 px) / **NÃO** TE LIVRA DA / **RECEITA FEDERAL**. Tudo entra em 0,7 s (legível desde o
1º quadro) e reage à fala: "DUPLA CIDADANIA" pulsa em "dupla", o **NÃO** fica vermelho em "livra", um sublinhado dourado
varre em "Receita Federal". Na tomada fechada: cronômetro dourado "30 SEGUNDOS" contando 30→27 na fala "próximos 30
segundos" (ao lado da cabeça, não em cima) e carimbo "CUSTA CARO". Cuidado: escala de entrada > 1,1 estoura a zona segura.

## Mapa (tempos no corte)
| tempo | fala | cena | peça | som |
|---|---|---|---|---|
| 0,0–4,8 | "Se você tem dupla cidadania… Receita Federal" | FULL · vídeo da cliente, aberto | letreiro | impacto · erro · ding |
| 4,8–10,9 | "presta atenção nos próximos 30 segundos… custam caro" | FULL · vídeo da cliente, fechado | pílula · cronômetro 30 s · carimbo | glitch-forte · pop1 · tictac · carimbo |
| 10,9–14,2 | "A Receita não olha qual passaporte você usa no aeroporto" | FULL · corredor de aeroporto (3593) | "não olha / o passaporte" | sopro-curto |
| 14,2–17,1 | "ela olha onde é a sua residência fiscal" | SPLIT · Olhão, Portugal (14088) | Passaporte ✕ / Residência fiscal ✓ | sopro-sobe · erro · check |
| 17,1–22,4 | "enquanto você não formalizar a sua saída… continua sendo residente" | FULL · Copacabana (53493) | pílula riscada · "continua / residente" | sopro-desce · alerta · ding |
| 22,4–27,1 | "mesmo morando em outro país… passaporte brasileiro" | SPLIT · lago de Como (67201) | ✓ ✓ + carimbo "CONTINUA RESIDENTE" | sopro-sobe · check · carimbo |
| 27,1–30,8 | "Na prática, isso significa que tudo o que você ganha lá fora" | FULL · notas de dinheiro (198750) | pílula · "tudo que / ganha lá fora" | sopro-desce · moeda |
| 30,8–33,6 | "pode continuar entrando na conta do Leão" | FULL · leão (114145) | flash · "na conta / do Leão" | sopro-curto · impacto |
| 33,6–36,0 | "Salário, aluguel, investimento" | TELA CHEIA de gráficos | 3 cards com ícone | sopro-sobe · pop1-2-3 |
| 36,0–44,5 | "E o pior… CPF apresenta pendências… imóvel, herança, conta" | SPLIT · homem cansado (346879) → contrato (198898) | flash · cartão CPF + PENDÊNCIAS · 3 cards com foto | sopro-sobe · impacto · alerta · pop1-2-3 |
| 44,5–47,6 | "A outra cidadania te dá direitos no outro país" | FULL · Cristo Rei, Lisboa (187863) | pílula · "direitos / no outro país" | sopro-desce |
| 47,6–51,2 | "Quem resolve a sua situação com o Brasil é a saída fiscal" | SPLIT · aperto de mão (358512) | ~~Não é a outra cidadania~~ · SAÍDA FISCAL · "Resolve no Brasil" | sopro-sobe · erro · check |
| 51,2–55,9 | "Se você se viu nesse vídeo, o link da Bio…" | FULL · celular na mão (47743) | logo · pílula "Nossa equipe analisa o seu caso" · LINK NA BIO | sopro-desce · brilho · click |

Fotos dos cards: 4521073 (imóvel), 2261495 (herança), 256319 (conta). Corte: "isso" de "Na prática, isso significa"
era comido → `ajustes.json {"force": [[29.40, 30.90]]}`. Whisper: "Bill" → Bio, "leão" → Leão.

## v2 — "comeu o 'A Receita' na legenda"
A cliente aprovou o resto ("não mude mais nada") e apontou palavras faltando na legenda logo depois do gancho. Causa: em
tela cheia com lettering no peito o beats escondia a legenda (`K.hideMouth`) a cena inteira, e o `toFull` da troca
FULL→FULL (10,9 s) escondia mais 0,5 s. A conferência palavra a palavra (`ferramentas/conferir-legenda.js`) achou
também "sendo", "o que você ganha lá", "na conta do Leão", "dá direitos no outro país" e o "Se você se" do CTA.
Correção sem mexer no visual: legenda desceu para y ≈ 1430 sob o lettering, troca FULL→FULL sem esconder, CTA abre o
layout 0,22 s antes. Ficam sem legenda, de propósito (padrão aprovado): o gancho (o
letreiro faz o papel), os trechos em SPLIT e a tela cheia de gráficos (as palavras estão nos cards).

## v3 — "quando colocar palavras em destaque em maiúsculo, não precisa da legenda junto. Fica muita informação escrita"
A legenda sob o lettering (v2) foi recusada. Regra final: a legenda aparece normalmente e **some só enquanto o lettering
em maiúsculas está na tela** (do 1º item do `K.stack` até o fim da cena). Assim "A Receita" aparece antes de
"NÃO OLHA / O PASSAPORTE", e nada é escrito duas vezes.
