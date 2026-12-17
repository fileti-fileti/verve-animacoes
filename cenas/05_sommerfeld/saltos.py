"""24. Saltos espontâneos e imprevisíveis: três átomos de H idênticos, preparados igualmente, decaem em instantes e
para níveis diferentes. Estilo com brilho, sem texto.

Física:
    - Os três giram em sincronia em n = 1 e absorvem, no mesmo instante, fótons idênticos (Lyman γ, 1 -> 4, UV).
    - Depois, cada um decai por emissão espontânea: espera sorteada de uma exponencial (média por nível) e destino
      sorteado com as razões de ramificação reais do H (A_ki médios sobre l, s⁻¹):
          4 -> 1: 1,278e7   4 -> 2: 8,419e6   4 -> 3: 8,986e6   (42 / 28 / 30 %)
          3 -> 1: 5,575e7   3 -> 2: 4,410e7                     (56 / 44 %)
          2 -> 1: 4,699e8
      Vidas médias reais 33, 10 e 2,1 ns (n = 4, 3, 2); na tela, 2,6 / 1,4 / 0,65 s (∝ τ^0,5, comprimido).
    - Duas rodadas com a mesma preparação e resultados diferentes. Sequência sorteada com semente fixa (34205),
      escolhida para que, em cada rodada, os três sigam caminhos diferentes (busca descrita no JOURNAL).
Escalas não reais: r = 65·n px (real ∝ n²); λ do pacote limitado a 14–70 px (UV e IV fora da faixa desenhável).
Cores dos fótons: visível em wl_rgb(λ); UV (Lyman) #55657d; IV (Paschen) #a3323f (as mesmas da cena 20b).

Uso (da raiz do repo):
    .venv/bin/python cenas/05_sommerfeld/saltos.py renders/05_sommerfeld/bs_24_saltos.mp4
    .venv/bin/python cenas/05_sommerfeld/saltos.py previews/bs24 --frames 3,9
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "04_bohr"))
import numpy as np
from estilo import *
from bohr import (Eletron, pulso, halo_orbita, fx_antecipa, fx_estouro, fx_implosao, fx_chegada, foton_sai,
                  foton_chega)

R_INF = 1.0973731568e7
LYMAN, PASCHEN = hexc("#55657d"), hexc("#a3323f")


def lam_nm(ni, nf): return 1e9 / (R_INF * (1 / nf ** 2 - 1 / ni ** 2))


def cor_foton(ni, nf):
    if nf == 1: return LYMAN
    if nf == 3: return PASCHEN
    return wl_rgb(lam_nm(ni, nf))


def lam_desenho(ni, nf): return min(max(46.0 * lam_nm(ni, nf) / 700.0, 14.0), 70.0)


class Saltos:
    CX, CY = (320.0, 960.0, 1600.0), 545.0
    RN = {n: 65.0 * n for n in range(1, 5)}
    T1 = 1.3                                      # período em n = 1 (s); T ∝ r^1,5 (Kepler na escala do desenho)
    J = 0.3                                       # some -> reaparece
    T_ABS = (2.0, 12.0)
    # cascatas sorteadas (espera, de, para) por rodada e por átomo — semente 34205
    CASC = [[[(0.82, 4, 1)], [(6.32, 4, 2), (2.21, 2, 1)], [(1.78, 4, 3), (1.69, 3, 1)]],
            [[(2.22, 4, 1)], [(0.93, 4, 3), (3.29, 3, 1)], [(4.57, 4, 2), (2.14, 2, 1)]]]
    TH0 = math.radians(200)
    DUR = 22.0

    def __init__(self):
        self.w = {n: 2 * math.pi / (self.T1 * n ** 1.5) for n in self.RN}
        self.at = []
        for i, cx in enumerate(self.CX):
            segs, ev = [], []                     # ev: (t, tipo, de, para, ângulo)
            th, tr, n, t0 = self.TH0, 0.0, 1, 0.5
            def ang(t): return th + self.w[n] * (t - tr)
            for r, Ta in enumerate(self.T_ABS):
                a = ang(Ta)
                segs.append((n, th, tr, t0, Ta - 0.06, 0.4 if not segs else 0.25, 0.12))
                ev.append((Ta, "abs", 1, 4, a))
                th, tr, n, t0 = a, Ta + self.J, 4, Ta + self.J
                t = t0
                for wait, ni, nf in self.CASC[r][i]:
                    t += wait; a = ang(t)
                    segs.append((n, th, tr, t0, t - 0.06, 0.25, 0.12))
                    ev.append((t, "em", ni, nf, a))
                    th, tr, n, t0 = a, t + self.J, nf, t + self.J
            segs.append((n, th, tr, t0, 999, 0.25, 0.1))
            self.at.append((Eletron(cx, self.CY, self.RN, self.w, segs), ev))

    def draw(self, cr, t):
        a0 = smooth(t / 0.8)
        for x in (640, 1280):
            cr.set_source_rgba(*NAVY, 0.15 * a0); cr.rectangle(x - 1, 170, 2, 750); cr.fill()
        for i, cx in enumerate(self.CX):
            el, ev = self.at[i]
            c = (cx, self.CY)
            for n, r in self.RN.items():
                orbita_estacionaria(cr, cx, self.CY, r, COR_NIVEL[n], 0.95, 4.0, 1.0, smooth((t - 0.1 * n) / 1.0))
            for T, tipo, ni, nf, a in ev:          # halos de partida e chegada
                col = cor_foton(max(ni, nf), min(ni, nf))
                if tipo == "abs":
                    halo_orbita(cr, cx, self.CY, self.RN[ni], col, pulso(t, T, 0.5, 0.5))
                else:
                    halo_orbita(cr, cx, self.CY, self.RN[ni], col, pulso(t, T, 0.6, 0.6))
                halo_orbita(cr, cx, self.CY, self.RN[nf], col, pulso(t, T + self.J, 0.1, 1.2))
            ion(cr, cx, self.CY)
            for T, tipo, ni, nf, a in ev:
                d = np.array([math.cos(a), -math.sin(a)])
                p0 = np.array(c) + self.RN[ni] * d; p1 = np.array(c) + self.RN[nf] * d
                col = cor_foton(max(ni, nf), min(ni, nf)); lam = lam_desenho(max(ni, nf), min(ni, nf))
                if tipo == "abs":                  # fóton chega de fora, na direção radial, e implode no elétron
                    foton_chega(cr, p0, -d, t, T, col, lam, 260)
                    fx_implosao(cr, p0, t, T, col, a)
                else:
                    for n, th, al, s, age in el.estados(t):
                        if n == ni and T - 0.7 < t < T: fx_antecipa(cr, el.xy(n, th), t, T, col)
                    fx_estouro(cr, p0, t, T, col, a)
                    foton_sai(cr, p0, d, t, T, col, lam, max(150.0, 360.0 - self.RN[ni]))
                fx_chegada(cr, p1, t, T + self.J, col)
            el.draw(cr, t)


if __name__ == "__main__":
    out = sys.argv[1]
    st = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Saltos(), out, st)
