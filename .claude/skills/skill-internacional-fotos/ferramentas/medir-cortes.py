#!/usr/bin/env python3
"""medir-cortes.py — depois do 3-corte.py, mede o som de cada trecho REMOVIDO da narração. O motor de corte pode comer
consoantes surdas ("s", "de") que a conferência por texto não acusa (Reel 72).

    python3 medir-cortes.py corte        (na pasta do projeto; lê corte/audio16k.wav e corte/edl.json)

Trecho com mais de −38 dB = provável fala: proteja com {"force": [[ini, fim]]} em corte/ajustes.json (tempos da
fonte) e corte de novo, até sair "só silêncio removido".
"""
import json
import sys
import wave

import numpy as np

P, LIMITE = (sys.argv[1] if len(sys.argv) > 1 else "corte"), -38
w = wave.open(f"{P}/audio16k.wav")
x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
sr, fim, ruins = w.getframerate(), 0.0, 0
for c in json.load(open(f"{P}/edl.json")) + [{"src": len(x) / sr, "dur": 0}]:
    if c["src"] - fim > 0.02:
        q = [(t, 20 * np.log10(np.sqrt((x[int(t * sr):int((t + 0.03) * sr)] ** 2).mean()) + 1e-6)) for t in np.arange(fim, c["src"] - 0.01, 0.03)]
        fala = [t for t, d in q if d > LIMITE]
        ruins += bool(fala)
        print(f"{fim:6.2f}–{c['src']:6.2f}  máx {max(d for _, d in q):6.1f} dB" + (f"  ← FALA em {fala[0]:.2f}–{fala[-1] + 0.03:.2f}: proteja com force" if fala else ""))
    fim = c["src"] + c["dur"]
print("só silêncio removido" if not ruins else f"{ruins} trecho(s) com fala cortada")
sys.exit(1 if ruins else 0)
