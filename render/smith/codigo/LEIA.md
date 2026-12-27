# Agachamento no Smith: 6 ajustes

Original: 1080x1920, 23,5 s, já com cortes e com trava, camiseta, braços, abdômen e faixa do chão pintados. Sem som.
Ordem: `prep.py` → `det.py 0..3` → `textos.js` → `render.py parte 0..3` → `montar.sh`. `teste.py` gerou as imagens de aprovação.

- Textos numerados ❌ → ✅ no topo, com leve escurecimento atrás; o do abdômen fica embaixo (a câmera chega no rosto).
- Pintura nova: tênis + canela na cena vista de cima (`TENIS=0` pinta só a canela); no agachamento final, só a pele da perna (bermuda e tênis sem cor, pedido do cliente). Sem zoom.
- Quadro 180 do original vem com cor errada: copiar o 179 por cima depois do `prep.py`.
- `PAUSA`: segura o "certo" mais rápido. Total: 760 quadros, 25,3 s.
