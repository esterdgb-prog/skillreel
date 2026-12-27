# Reel do bocejo (v2: textos na zona segura)
O vídeo já editado do cliente (Drive) + textos grandes nos trechos sem legenda, som nivelado e efeitos.
1. `node textos.js <png>`: desenha os textos de `textos.html` (tempos no relógio do vídeo ORIGINAL)
2. `python3 montar.py <video> <png> mascara-cena7.npz mudo.mp4`: cola os textos, tira a faixa preta, corta 0,6 s do gancho e os 2 quadros pretos do fim
3. `python3 som.py <video> som.wav`: voz nivelada por trecho, efeitos, -14 LUFS
4. `ffmpeg -i mudo.mp4 -i som.wav -c:v copy -c:a aac -b:a 256k -shortest reel.mp4`

A transcrição do vídeo inteiro pula a primeira fala ("Você boceja muito durante o treino?"): transcreva os 2 primeiros segundos à parte.
