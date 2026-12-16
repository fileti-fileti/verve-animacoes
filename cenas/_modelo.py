"""Modelo de cena — copie para cenas/NN_tema/<nome>.py e edite.

Uso (da raiz do repo, venv ativo):
    python cenas/NN_tema/<nome>.py renders/NN_tema/<nome>.mp4              # render completo
    python cenas/NN_tema/<nome>.py previews/<nome> --frames 2.0,5.5        # quadros de prévia
"""
import sys
import numpy as np
from estilo import *


class Cena:
    DUR = 12.0                     # duração (s)

    def __init__(self):
        # pré-calcule aqui eventos, posições aleatórias (use np.random.default_rng(seed) fixo)
        self.rng = np.random.default_rng(1)

    def draw(self, cr, t):
        # fundo branco já é pintado pelo render(); desenhe só os elementos
        metal_slab(cr, 560, 760, 800, 200)
        x = -100 + 760 * t
        packet(cr, (x, 540), (1, 0), LAM_PX["blue"], smooth((x + 100) / 200), BLU)
        electron(cr, 960, 780)


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Cena(), out, stills)
