"""Gera rallies_amostra_500.json a partir do rallies.json da DeepMind.

Uso: python gerar_amostra_rallies.py CAMINHO/rallies.json
A amostra é determinística (numpy.random.default_rng(0), 500 índices sem
reposição, mantidos na ordem original do arquivo).
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

N_AMOSTRA, SEMENTE = 500, 0


def main():
    origem = Path(sys.argv[1])
    estados = json.loads(origem.read_text())
    idx = np.sort(np.random.default_rng(SEMENTE).choice(len(estados), N_AMOSTRA, replace=False))
    amostra = [estados[i] for i in idx]
    destino = Path(__file__).resolve().parent / "rallies_amostra_500.json"
    destino.write_text(json.dumps(amostra, indent=1) + "\n")
    print(f"{len(estados)} estados lidos; {len(amostra)} gravados em {destino.name}")
    print("sha256 origem :", hashlib.sha256(origem.read_bytes()).hexdigest())
    print("sha256 amostra:", hashlib.sha256(destino.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
