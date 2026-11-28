#!/usr/bin/env python3
"""conferir-som.py — confere pelo SOM se o corte comeu pedaço de palavra (a transcrição não pega: ela "ouve" a palavra
inteira mesmo faltando uma letra). Rode na pasta do projeto depois do 3-corte.py:

    python3 conferir-som.py [bruto/audio.mp3]        (padrão: o primeiro bruto/*.mp3, senão bruto/bruto.mp4)

Para cada trecho do corte (corte/edl.json) compara, no original e no corte, os quadros de 20 ms com chiado de
"s/x/z/ch" (energia 4–10 kHz). Se o corte tem MENOS chiados que o original no mesmo trecho, um "s" sumiu
(Reel 65: "fiscal" virou "fical" porque o corte tirou 0,1 s dentro de "saída fiscal não"). Também confere o FIM: a
última palavra precisa terminar antes do fim do corte (Reel 65: "gente" virou "gen" — o corte parou 0,3 s cedo).

Achou? Proteja o intervalo da fonte em corte/ajustes.json → "force": [[ini, fim]] e rode o 3-corte.py de novo.
"""
import glob
import json
import subprocess
import sys

import numpy as np

SR = 48000


def ler(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def chiados(x, a, b, piso=-45):
    n = 0
    f = np.fft.rfftfreq(1024, 1 / SR); hi_m = (f > 4000) & (f < 10000); lo_m = (f > 100) & (f < 3000)
    t = a
    while t + 0.0213 < b:
        s = x[int(t * SR):int(t * SR) + 1024]
        if len(s) < 1024:
            break
        F = np.abs(np.fft.rfft(s * np.hanning(1024)))
        e = 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9)
        if e > piso and F[hi_m].sum() / (F[lo_m].sum() + 1e-9) > 8:
            n += 1
        t += 0.02
    return n


def main():
    fonte = sys.argv[1] if len(sys.argv) > 1 else (sorted(glob.glob("bruto/*.mp3")) or ["bruto/bruto.mp4"])[0]
    src, cut = ler(fonte), ler("corte/corte.wav")
    edl = json.load(open("corte/edl.json"))
    problemas = 0
    for g in edl:
        s0, d, o0 = g["src"], g["dur"], g["out"]
        a, b = chiados(src, s0, s0 + d), chiados(cut, o0, o0 + d)
        if b + 1 < a:
            problemas += 1
            print(f"⛔ trecho fonte {s0:6.2f}–{s0 + d:6.2f} (corte {o0:6.2f}): {a} chiados na fonte, {b} no corte → "
                  f"um 's' pode ter sumido perto da emenda; proteja ±0,3 s da borda com \"force\"")
    # pedaços REMOVIDOS entre trechos: se têm chiado de "s", o corte levou parte de uma palavra (pausa não chia)
    for g1, g2 in zip(edl, edl[1:]):
        a0, b0 = g1["src"] + g1["dur"], g2["src"]
        if 0 < b0 - a0 < 0.6:
            n = chiados(src, a0 + 0.01, b0, piso=-30)   # miolo do pedaço removido; respiração e cauda de "s" são mais baixas que o "s" da fala
            if n >= 2:
                problemas += 1
                print(f"⛔ o corte removeu fonte {a0:6.2f}–{b0:6.2f} (corte {g2['out']:6.2f}) e ali há {n} quadros de chiado "
                      f"→ provável 's' comido; \"force\": [[{a0 - 0.2:.2f}, {b0 + 0.2:.2f}]]")
    # fim: energia nos últimos 120 ms do corte (voz ainda soando = palavra cortada)
    fim = cut[-int(0.12 * SR):]
    e = 20 * np.log10(np.sqrt(np.mean(fim ** 2)) + 1e-9)
    if e > -40:
        problemas += 1
        print(f"⛔ o corte termina com voz soando ({e:.0f} dB nos últimos 120 ms): a última palavra foi cortada; "
              f"proteja até o fim do arquivo com \"force\": [[<início da última palavra>, <fim do áudio>]]")
    print("som do corte OK (nenhum chiado sumido, fim inteiro)" if not problemas else f"{problemas} problema(s)")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main()
