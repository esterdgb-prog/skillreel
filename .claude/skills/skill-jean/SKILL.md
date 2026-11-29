---
name: skill-jean
description: Edita vídeo de DEMONSTRAÇÃO DE EXERCÍCIO do treinador Jean Oliveira (ou no mesmo estilo) no padrão aprovado "músculo pintado" — vários ângulos curtos do exercício em que a parte do corpo é PINTADA e muda de cor junto com o movimento (vermelho = errado → amarelo → verde = certo), com traços presos às articulações (linha do corpo, ângulo do braço), setas amarelas animadas, punch-in/zoom, cortes secos e, na última cena, o PRINT DO PERFIL do Instagram entrando como página virando. Entrega 9:16 1080x1920 SEM ÁUDIO (a música entra no Instagram). É o motor que fez o reel aprovado do crucifixo no cabo (v5, nov/2026). Use SEMPRE que pedirem "skill jean", "vídeo do Jean", "pinta o músculo", "músculo pintado", "certo e errado com cor", "vermelho e verde no músculo", "setas e traços no exercício", ou mandarem brutos de academia (vários .MOV de ângulos do exercício) + um reel de referência nesse estilo — mesmo sem citar a skill. NÃO é para vídeo com a pessoa falando para a câmera (isso é a skill `reel`) nem para os reels da Resultax (`skill-internacional`, `skill-internacional-fotos`).
---

# skill-jean · exercício com músculo pintado, setas e traços

O padrão é o **reel do crucifixo no cabo** do Jean (v5 aprovada, 16,3 s, 7 cenas). Referência: `exemplo/referencia-aprovada-540p.mp4`
e `exemplo/quadros-aprovados.jpg`. O cliente mandou um reel do Instagram como modelo ("igual a esse, só muda o homem")
e os brutos no Google Drive. Tudo o que ele pediu nas rodadas já está aqui — **não espere ele lembrar**:

| pedido do cliente | como esta skill já entrega |
|---|---|
| "igual ao vídeo de referência, só muda o homem" | mesma ordem de cenas, mesmos ângulos, mesma lógica de cor (vermelho → amarelo → verde) e de setas; mapeie cada bruto para uma cena da referência antes de começar |
| ombro coberto pela manga não aparece | na cena de "estufar o peito / ombros pra trás" **pinte o PEITO**, não o ombro (testado: ombro por cima da manga vira mancha e pega a barba) |
| "a pintura do peito ficou pra direita" / "termina o movimento no lugar errado" (v2, v3) | em close de lado (3/4) **não use os pontos do corpo** para o peito: desenhe os peitorais **à mão** no quadro final (`pecs_key.py`) e leve-os **quadro a quadro** rastreando o tecido (`track_pecs.py`) |
| "faixa no peito" (v4) — "ficou pior ainda" | **não** pinte o peito como faixa/retângulo: são **dois peitorais** equilibrados, divisão entre o meio da gola e o logo, lado perto da câmera termina antes da manga |
| penúltima cena (de frente, o exercício completo) | **sem pintura** — só o vídeo |
| "tire os efeitos sonoros" | entregar **sem áudio** (`montar.sh` já exporta `-an`); ele põe a música no Instagram |
| print do perfil na última cena (ele apontando pra baixo) | `marca/print-perfil.jpg` entra **virando como página da esquerda pra direita**, rápido (0,32 s), **dentro da zona segura**, logo abaixo do queixo (não cobre rosto nem a mão que aponta) |
| vermelho sumia em cima da camiseta vermelha | vermelho puxado pro rosado (`RED` em `lib.py`) + **contorno claro sutil** na borda da pintura (`paint(..., rim=True)`) |

Se o cliente trocar a camiseta (ex.: branca), teste se o contorno ainda é preciso; com fundo claro ele pode sair.

## Fluxo

1. **Ler a referência** quadro a quadro (contact sheet a 3 fps): anote cada cena — ângulo, parte pintada, quando muda de cor, setas, traços, zoom.
   Instagram não baixa daqui (rede bloqueada + login): peça o .mp4 ao cliente.
2. **Baixar os brutos** do Drive (pasta pública): liste com `gdown` (`download_folder(..., skip_download=True)`) e baixe cada
   arquivo por `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t` (o host `docs.googleusercontent.com`
   que o gdown usa é bloqueado; o `drive.usercontent` passa). Confira md5 — o cliente às vezes reenvia um arquivo que já mandou.
3. **Preparar** (copie `motor/` e `marca/` para a pasta do projeto; nunca edite o motor da skill):
   `JEAN_WORK=<trabalho> bash motor/preparar.sh <pasta-dos-brutos>` → `sdr/` (iPhone HDR HLG convertido com tonemap hable,
   cor natural) e `det/` (MediaPipe Pose heavy + máscara + selfie_multiclass). Esperado: 98–100 % dos quadros com corpo.
4. **Mapear brutos → cenas** e achar os tempos de errado/certo (contact sheets com timestamp, 4–10 fps no trecho da virada).
5. **Editar `motor/scenes.py`**: uma classe por cena com `src`, `t_in`, `dur`, `T = (fim do vermelho, amarelo, verde)`;
   `SCENES = [...]` na ordem. Teste cada cena com `python3 motor/preview.py <Cena> 0.2 0.8 1.2 ...` (gera `test/pv_<Cena>.jpg`)
   e **olhe os quadros** antes de renderizar. `viz.py <clip> t1 t2 ...` mostra esqueleto + máscaras para depurar.
6. **Peito em 3/4** (ou qualquer músculo sob roupa em close): grade de coordenadas sobre o quadro final → pontos em `pecs_key.py`
   → `python3 motor/track_pecs.py` → a cena lê `det/<CLIP>_pecs.npz`. Prova de que grudou: o logo/estampa fica no mesmo lugar dentro
   da pintura em todos os quadros; salto máximo entre quadros de poucos px.
7. **Montar**: `JEAN_WORK=<trabalho> bash motor/montar.sh render/reel-vN.mp4` (≈3 min, 4 cenas em paralelo; mexeu numa cena só? rode
   `render_scene.py <i>` e refaça só o concat). Contact sheet do arquivo final e quadros em resolução cheia antes de entregar.
8. Entregar com `SendUserFile`, resumir em tabela o que tem em cada cena, e commitar vídeo + `scenes.py` do projeto.

## Receitas por tipo de cena (todas em `scenes.py`, versão aprovada)

| cena (referência) | bruto aprovado | pintura | traços / setas / câmera |
|---|---|---|---|
| 1 lateral, corpo inteiro: em pé → inclinado | IMG_4822 0–2,4 s | perna da frente: cápsula quadril→joelho→tornozelo ∩ pele (não pinta short nem tênis) | linha cabeça→tornozelo de trás (vertical → diagonal); seta curva sobre a cabeça pra frente; zoom 1,10→1,18 |
| 2 costas: ombros sobem → descem | IMG_4824 1,55–3,35 s | dois blocos de ombro (pescoço→ombro→20 % do braço), máscara erodida 7 px (não vaza na parede) | setas pra baixo sobre cada ombro, balançando |
| 3 close do braço: reto → cotovelo dobrado | IMG_4827 0–2,2 s | braço inteiro a partir da borda do tronco; máscara pelo **modelo de cor** do clipe (`colorref.py`) | linha ombro→cotovelo→punho tirada da silhueta (percorrida da mão para o ombro) |
| 4 close 3/4: curvado → peito estufado | IMG_4828 0–2,3 s | **dois peitorais desenhados à mão + rastreados** | seta curva no ombro do fundo indo pra trás |
| 5 3/4 corpo inteiro: cotovelos dobrados → estendidos | IMG_4831 0,95–3,55 s | braços e pernas (pele), nada acima da linha dos ombros | linhas nos dois braços |
| 6 frente, exercício completo | IMG_4832 0–2,6 s | **nenhuma** | zoom leve |
| 7 apontando pra baixo | IMG_4833 0,25–2,65 s | nenhuma | print do perfil virando (dobradiça à esquerda, 88°→0°, perspectiva, sombra), x0=70, y0=790, 860 px de largura |

## Armadilhas já resolvidas (não redescobrir)

- **HDR do iPhone**: sem tonemap a cor fica lavada/estourada. Use exatamente o filtro de `preparar.sh` (hable + sat 0,88 + gamma 1,04).
- **selfie_multiclass rotula a camiseta vermelha como FUNDO** em vários quadros: nunca use a classe como corte duro. `person_mask` só
  usa a classe para matar pixels **incertos** da máscara do Pose (os confiantes ficam). E não use a classe "pele" para excluir braços do
  peito — a camiseta às vezes vira "pele".
- **Close sem rosto** (braço): o Pose erra os pontos e a máscara vaza no aparelho. Use o modelo de cor (`ColorRefine`, treinado em
  quadros bons do próprio clipe) e tire a geometria da silhueta; quadros em que o Pose falhou pegam a máscara do quadro bom mais próximo.
- **Peito em 3/4**: meio dos ombros ≠ esterno; puxar pro queixo também errou; faixa foi recusada. Só desenho manual + rastreamento resolveu.
- Recortar a faixa/peito pela posição do braço abre "mordidas" — não faça.
- `paint()` mantém o sombreado do tecido (dobras aparecem sob a cor); vermelho puro some em camiseta vermelha.
- Saída sempre 1080x1920 30 fps, tags bt709, `-movflags +faststart`, **sem áudio**.

## Arquivos

```
SKILL.md                         este arquivo
motor/preparar.sh                brutos -> sdr/ + det/ (baixa os modelos do MediaPipe se faltarem)
motor/montar.sh                  renderiza SCENES e junta sem áudio
motor/lib.py                     clipe, landmarks suavizados, máscara refinada, paint(), câmera, setas, linhas
motor/scenes.py                  as 7 cenas da v5 aprovada (copie e ajuste por projeto)
motor/colorref.py                modelo de cor por clipe (limpa vazamento da máscara)
motor/pecs_key.py                formas desenhadas à mão no quadro-chave (CLIP, KEY_FRAME, SHAPES)
motor/track_pecs.py              leva as formas quadro a quadro (Lucas-Kanade ida-e-volta + homografia RANSAC por forma)
motor/detect.py                  Pose + máscara + multiclass por clipe -> det/<clip>.npz
motor/render_scene.py            renderiza uma cena -> segs/seg_<i>.mp4
motor/preview.py · motor/viz.py  quadros de teste / depuração de esqueleto e máscaras
marca/print-perfil.jpg           print do perfil @jeanoliveiratreinador (última cena)
exemplo/referencia-aprovada-540p.mp4 · exemplo/quadros-aprovados.jpg
```

Pasta de trabalho (`JEAN_WORK`, padrão `./jean-trabalho`): `sdr/ det/ models/ segs/ test/`. Brutos não vão para o repositório.
