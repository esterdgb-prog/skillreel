# Glúteo no cabo (lista de 11 passos)

Original: vertical 720x1280, 34,9 s, câmera fixa, com texto e música já gravados no arquivo.
Pedido: não mexer em texto, gancho nem CTA. Música e duração originais mantidas.

Ordem: `prep.py` (quadros) → `det.py 0..3` (corpo) → `render.py texto` → `render.py parte 0..3` → `montar.sh` → `checar.py`.
Conferir quadros: `render.py prova saida.jpg 100 300 829` ou `render.py lupa saida.jpg x y w h 329 338`.

- **Texto parado, fundo com zoom:** o texto é recortado do próprio vídeo (mediana de cada passo) e volta por cima, no mesmo lugar e tamanho.
  A parede atrás dele é reconstruída com os outros passos, já que a câmera não se move.
- **Troca dos passos (quadros):** 131, 219, 296, 399, 517, 582, 663, 771, 870, 1000.
- **Passo 4:** perna de apoio vermelha antes e verde ao cruzar (troca nos quadros 326 a 329). Escolha do cliente.
- **Passos 10 e 11:** zoom menor (1,13), porque o texto tem duas linhas e a frase da parede encostava nele.
- Vermelho = errado (passo 9), verde = certo (passos 4, 8, 10 e 11). Amarelo só em setas, círculos e linha.
