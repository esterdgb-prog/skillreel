---
name: skill-lista
description: Edita vídeo de exercício do treinador Jean Oliveira (ou no mesmo estilo) no formato LISTA DE CORREÇÕES — textos grandes numerados com errado ❌ e certo ✅, parte do corpo pintada de vermelho e verde, articulações amarelas suaves, linhas de coluna/quadril/tronco, setas amarelas, pausas curtas para ler e "EXECUÇÃO PERFEITA ✅" no final, tudo dentro da zona segura do Instagram e sem zoom. Serve para vídeo que já vem cortado ou de tela dividida (errado em cima, certo embaixo), para passo a passo e para o Jean corrigindo aluna com a voz dele. É o motor que fez os reels aprovados de dez/2026 (supino, tríceps francês, leg press, bíceps, terra, Smith, sumô, remadas, aluna). Use SEMPRE que pedirem "skill lista", "vídeo em lista", "certo e errado com texto", "coloca os textos nos ajustes", "passo a passo do exercício", "3 erros e 3 acertos", "tela dividida certo e errado", "linhas de articulação", ou mandarem links de vídeos de exercício já cortados para acrescentar textos, cor, linhas e setas — mesmo sem citar a skill. NÃO é para montar do zero vários brutos de ângulos com o print do perfil no fim e sem textos (isso é a `skill-jean`), nem para a pessoa falando para a câmera (`reel`), nem para a Resultax (`skill-internacional`, `skill-internacional-fotos`).
---

# skill-lista · lista de correções com ❌ e ✅

Visual aprovado: `exemplos/quadros-aprovados.jpg` (olhe antes de começar). Vídeos completos em `render/` do repositório.
O vídeo do cliente quase sempre **já vem cortado, com transições e às vezes com ícones e pintura dele**. O trabalho é acrescentar o que
explica a correção, sem mexer no que ele fez.

## Regras fixas (tudo isto já foi pedido pelo cliente; não espere ele lembrar)

| assunto | regra |
|---|---|
| zona segura | em 1080x1920 todo texto fica em **x 50-1027, y 211-1550**; de **y 1118 para baixo, x até 919**. Desenho pode passar, texto não. `medir.py` tem que dizer `ok` em todos |
| gancho e CTA | são dele. Não crie, não altere, e deixe o começo e o fim livres para isso |
| texto que já está no vídeo | não mexer |
| zoom | nenhum ("esse zoom indo e voltando não ficou bom") |
| áudio | demonstração sai **sem áudio** (ele põe a música no Instagram). Com voz do Jean ou música dele: mantém; voz em −14 LUFS |
| final | **EXECUÇÃO PERFEITA ✅**, nunca "execução certa". Nos vídeos com a **aluna**, nenhum texto no final |
| cor | vermelho = errado, verde = certo; se há os dois na mesma perna, vermelho **antes** do movimento e verde **durante**. Amarelo só em seta e articulação, nunca pintando o corpo |
| força da cor | suave: `FORCA=.47` ("ficou muito forte o tom"). `.86` é a versão antiga |
| o que pintar | só a parte que está sendo corrigida e só pele: **sem camiseta, bermuda ou tênis**, a não ser que ele peça ou que o vídeo já venha assim. Exceção aprovada: peito do supino e dorsal da remada (brilho por cima da camiseta) |
| rosto e pescoço | **nunca** podem ter cor, nem em um quadro. É o erro que ele mais nota |
| articulações | pontos amarelos leves ligados por linha (`articulacoes`): ombro-cotovelo-mão, quadril-joelho-tornozelo |
| tela dividida com vários ajustes | **todos os itens escritos do primeiro ao último quadro** (`lista`), ❌ em cima e ✅ embaixo; os desenhos entram um por vez, na ordem da lista |
| linha que dobra (coluna, quadril) | já nasce do tamanho inteiro, **da coluna até o glúteo**, e dobra junto com o corpo; nunca começa curta e cresce. Interpolar ângulo e comprimento (`corda` em `exemplos/legpress.py`), com a ponta sempre dentro do corpo |
| seta sobrando | se um círculo ou linha já mostra o ponto, não ponha seta junto |

Vocabulário já corrigido por ele: "pés na linha da barra" (não "um pouco à frente"), "barra longe do corpo / próxima à perna",
"coluna arqueada / ereta", "cotovelos para trás / para baixo" (Smith), "peito estufado e coluna levemente curvada" e "cotovelo pra frente" (supino),
"puxar no peito e braço flexionando / cotovelada pra trás ativando a dorsal" (remada unilateral).

## Como trabalhar com ele

- **Edite direto, sem pedir aprovação**; ele volta com ajustes. Só mande **print antes** quando ele pedir ou quando for um desenho novo, que ele nunca viu.
- **Qual lado é o certo** vem do vídeo (ícones, cores) ou dele. Se nada indicar, diga qual você assumiu: no tríceps francês foi entregue invertido.
- Texto que você inventou (em geral o do ❌, quando ele só passa o do ✅) deve ser **listado na entrega** para o Jean conferir.
- Vários links de uma vez: faça todos, em paralelo, e entregue em sequência só os vídeos, com `FINAL-NN-nome.mp4`; ajuste vira `-ajustado`, `-ajustado-2`, com o mesmo número.
- Ele fala português e não é técnico: resposta curta, em tabela, sem termos de código. Você mede volume, mas não ouve: diga isso quando houver voz.
- **Legenda do Instagram** (quando ele pedir): primeira linha sempre `Siga @jeanoliveiratreinador`, só o S maiúsculo; **sem hashtags**; última linha é um convite para clicar no **link da bio**. No meio, gancho curto e os mesmos pontos do vídeo. Modelos: `render/legendas-instagram.txt`.
- O repositório é **público**: não grave links do Drive nem brutos nele.

## Fluxo

`W` = pasta de trabalho fora do repositório. Nunca edite o motor dentro da skill. Todos os comandos rodam **dentro de W**.

1. **Baixar** (pasta pública do Drive): `curl -sL -o bruto.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"` e conferir com `ffprobe`.
2. **Montar a pasta**: `bash .claude/skills/skill-lista/motor/preparar.sh W` (copia motor e exemplos, baixa os modelos).
3. **Quadros**: `python3 base.py prep supino bruto.mp4` (converte HDR do iPhone sozinho). Com fala: antes, `corta.py bruto.mp4 dir/c.mov 0.3-6.4 8.7-14.6 ...`, `prep` no `c.mov` e `bash voz.sh dir`.
4. **Olhar o vídeo inteiro**: `python3 base.py folha dir f.jpg 0 500 8`. Anote cenas, quadros de corte, o errado e o certo, e o ponto máximo de cada movimento.
5. **Manchas**: `python3 mancha.py dir` → `python3 limpar.py dir n n` (alguns arquivos têm um quadro com mancha roxa a cada 4 s). Olhe antes: nem todo aviso é mancha. Um aviso perto de corte costuma ser falso.
6. **Detectar**, uma vez por cena/metade: `python3 base.py det dir a x0 y0 lado n0 n1 p` (quadrado que contém a pessoa) → `python3 base.py ver dir v.jpg a b`.
7. **Configurar**: copie `modelo.py` ou o exemplo mais parecido (tabela abaixo) para `<nome>.py`.
8. **Textos**: `python3 split.py textos <nome>` → `python3 medir.py <nome>`.
9. **Provas**: `python3 split.py prova <nome> p.jpg 0 20 40 ...` (quadros de **saída**); `ZONA=1` põe a máscara por cima; `split_g.py` faz em tamanho real. Olhe o rosto, a borda da pintura, a virada errado→certo e a divisa da tela dividida.
10. **Render**: `bash montar.sh <nome> dir` → `dir/final.mp4` (4 partes em paralelo, 30 s a 2 min; um vídeo por vez). Rode em segundo plano se for longo.
11. **Conferir o arquivo pronto**: `mancha_mp4.py`, `confere.py novo antigo folha.jpg 12` (o "dif" mostra se mudou algo além do pedido) e uma folha com um quadro a cada 3 **só do rosto**, em toda cena em que o braço passa perto dele.
12. Salvar em `render/<nome>/reel-<nome>-vN.mp4` e a configuração em `render/kit-jean/`, commit, push e `SendUserFile`.

## Configuração (`<nome>.py`)

`from pecas import *` traz tudo. Quadro `n` = original; quadro `i` = saída.

| variável | o que é |
|---|---|
| `DIR` `FORCA` `GRAD` | pasta · força da cor · escurece o topo atrás do título (.5 a .7 quando o fundo tem muita coisa escrita) |
| `SEQ` | `sequencia(ini, fim, {quadro: pausa}, passo)`. Pausas de 12 a 38 quadros no ponto máximo; **bruto em 60 fps usa passo=2** |
| `CENAS` | lista de cenas; cada item: `det`, `em=(a,b)`, `y=(topo,base)` da metade, `cor` x/v, `ref` (brilho da pele, 150 escuro a 185 claro), `ossos=[(i,j,raio,raio)]` |
| `TX` | `titulo(num,nome,texto,entra,sai,marca)` e `lista(marca,itens,x,y)`. Entrada `-7` = já escrito no primeiro quadro. Tela dividida: tupla solta `(html,tam,x,y,i,f,1)` com `[x]`/`[v]` |
| `desenha(z,i,n,h)` | setas (`seta` + `bez`), `articulacoes`, `faixa(curva(...))`, `tronco`, `distancia`, `circulo`; `metade` impede de passar para a outra tela |

Opções da pintura: `zona(X,Y,n)` e `corta(X,Y,L)` limitam onde pinta · `propria=f(imagem)` usa máscara por cor (legging azul em `falado.py`, camiseta branca no supino) ·
`cara=64` recorta o rosto pelas articulações · `claro=((11,13,1),(12,14,-1))` para braço estourado pela luz da janela · `fora=[(i,j,raio)]` tira braço da pintura da perna · `satmax`, `fecha`, `nucleo` para fundo cor de pele.

| exemplo | copie quando o vídeo tiver |
|---|---|
| `modelo.py` (em motor/) | uma tela, errado → certo no mesmo ângulo |
| `supino.py` | vários ajustes numerados, coluna reta → curva, camiseta pintada, **braço passando na frente do rosto** |
| `triceps_frances.py` | tela dividida com a lista fixa de 3 e 3, linha do tronco, distância até a polia |
| `legpress.py` + `legpress_base.py` | quadril em C, joelhos vistos de cima, pontos marcados à mão, bruto em 60 fps |
| `biceps.py` + `biceps_base.py`, `triceps_corda.py` | tela dividida simples, um texto por metade, articulações |
| `remada_unilateral.py` | duas cenas divididas, dorsal acendendo |
| `sumo.py` | passo a passo com setas nos pés |
| `aluna_tronco.py`, `aluna_agachamentos.py` | Jean com a aluna, com voz, legging pintada por cor |

Os exemplos são referência: os números valem só para aqueles vídeos (`supino.py` lê `k08/da.npz` ao abrir).

## Armadilhas já resolvidas

- **Braço na frente do rosto**: a detecção junta os dois e as articulações pulam. Não insista: marque a borda do braço à mão com `base.py grade` (um quadro a cada 6 a 8) e use `so_a_direita(alturas, {quadro:(x,...)}, topo, base)`. Vale também para a alça da camiseta contra o pescoço.
- **Depois de mexer na máscara, olhe o corpo inteiro**: uma correção no braço já pintou o joelho e a barba de verde.
- **Articulação encoberta** (quadril no leg press, pessoa vista de cima): `marcado({quadro:[(x,y)...]})`. Com duas pessoas em cena, `TAPA=tx,ty` no `det`.
- **Texto embaixo**: o cotovelo passa por cima do lado direito e o limite ali é x 919; a lista verde costuma caber melhor à esquerda.
- **Título encostando no cabelo**: diminua ou suba até y 221; o padrão é tamanho 84 em y 228.
- **Vermelho em camiseta vermelha some**: linha com borda branca (`faixa`).
- Faixa preta no topo e divisa torta da tela dividida vêm do arquivo dele; não faça zoom para esconder sem avisar.
- `F.npy` ocupa ~6 MB por quadro (500 quadros = 3 GB): apague o do vídeo já entregue antes de abrir outro.

## Arquivos

```
motor/preparar.sh   monta a pasta de trabalho          motor/split.py      textos, prova e render (split_g.py = prova em tamanho real)
motor/base.py       prep, det, folha, grade, ver       motor/montar.sh     render em 4 partes + junção + voz.wav, se houver
motor/pecas.py      textos, tempo e desenhos prontos   motor/medir.py      textos na zona segura (zona.png = máscara do cliente)
motor/desenho.py    seta, linha, círculo, texto        motor/confere.py    novo x antigo · mancha.py, limpar.py, mancha_mp4.py: manchas
motor/modelo.py     configuração para copiar           motor/corta.py, voz.sh, falado.py: vídeos com fala e aluna
exemplos/           configurações aprovadas e quadros-aprovados.jpg
```
