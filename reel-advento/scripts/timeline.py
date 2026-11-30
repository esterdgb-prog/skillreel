# Mapa único de tempos (segundos). Todos os scripts leem daqui.
BPM = 100
BEAT = 60 / BPM          # 0.6 s
DUR = 57.6               # 96 tempos

# Narração: (início no vídeo novo, início no original, fim no original, texto)
VOICE = [  # início de cada trecho recuado até a subida real da fala (revisado: nenhuma sílaba comida)
    (0.39, 2.29, 3.10, 'Advento.'),
    (1.55, 3.33, 4.95, 'Uma palavra que vem do latim'),
    (3.34, 5.25, 6.20, 'adventus.'),
    (4.73, 7.47, 9.25, 'Significa: chegada.'),
    (7.00, 11.97, 13.42, 'Na tradição cristã,'),
    (8.72, 13.75, 15.66, 'é o tempo que prepara o Natal.'),
    (11.83, 20.86, 21.65, 'No direito,'),
    (12.90, 22.04, 23.70, 'guarda o mesmo sentido:'),
    (14.77, 24.16, 26.45, 'a chegada de uma nova norma.'),
    (17.75, 30.12, 35.18, 'No primeiro dia de janeiro, começa a valer a Reforma Tributária do Consumo.'),
    (23.61, 39.14, 41.46, 'Por isso, durante o mês de dezembro,'),
    (26.05, 41.63, 43.40, 'iniciaremos uma campanha:'),
    (28.05, 44.10, 46.50, 'o Advento da Reforma Tributária.'),
    (31.39, 50.09, 53.35, 'Vamos abrir 30 portas durante o mês inteiro,'),
    (34.72, 53.91, 54.97, 'uma por dia.'),
    (36.06, 57.83, 60.60, 'Cada uma abordará um tema específico.'),
    (39.13, 61.59, 64.75, 'Será uma contagem regressiva até janeiro.'),
    (43.55, 70.35, 72.12, 'É um assunto de todos.'),
    (45.46, 73.01, 73.85, 'Amanhã'),
    (46.42, 73.99, 76.35, 'será aberta a primeira porta.'),
    # removido: "Ficou com dúvida? Comente aqui embaixo." (80.74–83.10)
    (51.27, 84.13, 85.46, 'Resultax.'),
    (52.70, 85.56, 88.70, 'Transformando confiança em resultados.'),
]

# Efeitos sonoros: (tempo, tipo, ganho_dB, extra)
SFX = [
    (0.00, "swell", -22, 1.2),
    (1.55, "whoosh_s", -24, 0),
    (3.30, "whoosh_s", -24, 0),
    (4.75, "latch", -16, 0),
    (5.00, "doorswing", -20, 1.4),
    (6.60, "riser_end", -20, 1.6),
    (6.60, "boom", -16, 0),
    (6.60, "shimmer", -20, 1.4),
    (6.90, "ignite", -18, 0),
    (8.75, "ignite", -19, 0),
    (11.40, "zoomwhoosh", -18, 0),
    (11.45, "bell", -15, 1.0),
    (14.85, "bell", -18, 0.7),
    (17.40, "riser_end", -24, 0.8),
    (17.40, "flashwhoosh", -18, 0),
    (20.95, "boom", -17, 0),
    (23.40, "whip", -17, 0),
    (28.15, "boom", -20, 0),
    (28.15, "shimmer", -22, 1.0),
    (31.20, "zoomwhoosh", -18, 0),
    (33.30, "latch", -19, 0),
    (33.50, "doorswing", -22, 1.2),
    (36.00, "riser_end", -21, 1.2),
    (36.00, "flashwhoosh", -18, 0),
    (36.60, "swish", -24, 0),
    (37.20, "swish", -24, 0),
    (37.80, "swish", -24, 0),
    (38.40, "swish", -24, 0),
    (39.00, "flashwhoosh", -19, 0),
    (40.80, "boom", -22, 0),
    (41.60, "chime", -14, 0),     # "janeiro": badalada do relógio
    (43.20, "flashwhoosh", -18, 0),
    (45.70, "whoosh_s", -24, 0),
    (47.30, "latch", -17, 0),
    (47.50, "doorswing", -20, 1.6),
    (49.20, "riser_end", -18, 2.2),
    (49.20, "boom", -14, 0),
    (49.20, "shimmer", -18, 1.8),
    (49.40, "sparkle_sweep", -20, 1.8),
    (51.30, "boom", -18, 0),
    (51.30, "logo_chime", -16, 0),
]
# Tique-taque do relógio (no tempo da música) entre 39.0 e 43.2
for i in range(7):
    SFX.append((39.0 + i * BEAT, "tick" if i % 2 == 0 else "tock", -21, 0))
