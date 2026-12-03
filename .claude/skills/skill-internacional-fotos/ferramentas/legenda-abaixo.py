#!/usr/bin/env python3
"""legenda-abaixo.py — em tela cheia, a legenda NÃO some quando entra um lettering no peito (K.stack em top ~1150):
ela desce para y ≈ 1430 (abaixo do lettering, dentro da zona segura). Rode em <projeto>/motor depois do sem-rosto.py:

    python3 legenda-abaixo.py "não olha:ela olha" "continua sendo:mesmo morando" ...

Cada argumento é "frase onde o lettering entra:frase onde a cena acaba" (texto do transcript). Põe o queixo do rastreio
fixo em 1900 nessas janelas; o kit limita a legenda a safe.bottom − 90 = 1430. Pílulas/carimbos continuam empurrando a
legenda para cima sozinhos (K.occupy). No beats.js NÃO use K.hideMouth nessas janelas.
(Nasceu no reel "Dupla cidadania": a legenda escondida comia "A Receita", "sendo", "você ganha"... e a cliente reclamou.)
"""
import json
import sys

w = json.load(open("assets/transcript.json"))["words"]


def at(txt):
    toks = txt.lower().split()
    for i in range(len(w) - len(toks) + 1):
        if all(w[i + j]["text"].lower().strip(".,:;?!") == toks[j] for j in range(len(toks))):
            return w[i]["start"]
    sys.exit("frase não encontrada no transcript: " + txt)


jan = []
for arg in sys.argv[1:]:
    a, b = arg.split(":")
    jan.append((at(a) - 0.05, at(b)))
d = json.load(open("assets/face-track.json"))
n = 0
for r in d["rows"]:
    if any(a <= r[0] < b for a, b in jan):
        r[4] = 1900.0
        n += 1
d["_legendaAbaixo"] = [[round(a, 2), round(b, 2)] for a, b in jan]
json.dump(d, open("assets/face-track.json", "w"))
print(f"{n} quadros com a legenda abaixo do lettering: {d['_legendaAbaixo']}")
