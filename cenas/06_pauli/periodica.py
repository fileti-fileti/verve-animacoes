"""Vídeo 09 (Pauli): a exclusão dá a base teórica da tabela de Mendeleiev, do H ao U. Símbolos em estilo.tipo
(cinza). Fundo branco, quadro inteiro. 13,5 s.

Layout: tabela periódica de 18 colunas (7 períodos) + duas faixas f embaixo; só os elementos até o U (Z = 92).
La e Ac na coluna 3; Ce–Lu e Th–U nas faixas f. Cor de cada célula = bloco que enche: s, p, d, f = COR_NIVEL[1..4].
Fases:
    A (0–1,2)    Molde cinza: a tabela inteira entra apagada (o arranjo empírico, ainda sem explicação).
    B (1,2–8,5)  Varredura Z = 1 -> 92, acelerando: cada célula acende na cor do bloco; H pulsa, U fica com halo dourado.
    C (8,5–11)   Blocos s, p, d, f em sequência: halo no bloco + cota sem texto com a largura 2, 6, 10, 14 = 2(2ℓ + 1).
    D (11–13,5)  Onda dourada desce pelas colunas (as famílias de Mendeleiev); quadro parado no fim.

Física / ressalvas: a cor marca o subnível que enche (posição do bloco), não a configuração exata de cada elemento
(exceções como Cr, Cu, La, Ce, Th ficam no bloco da posição). A exclusão dá a capacidade (2, 6, 10, 14); a ordem de
preenchimento (4s antes de 3d etc.) veio da espectroscopia. Elementos ainda não descobertos em 1925 (Tc, Pm, At, Fr…)
aparecem para a tabela ficar inteira.
Uso:
    .venv/bin/python cenas/06_pauli/periodica.py renders/06_pauli/pauli_29_periodica.mp4
    .venv/bin/python cenas/06_pauli/periodica.py previews/pv29 --frames 4,8.4,10.6,13
"""
import sys, os, math
import cairo
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "04_bohr"))
from estilo import *
from bohr import pulso

TABELA = [
    "H . . . . . . . . . . . . . . . . He",
    "Li Be . . . . . . . . . . B C N O F Ne",
    "Na Mg . . . . . . . . . . Al Si P S Cl Ar",
    "K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr",
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe",
    "Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn",
    "Fr Ra Ac",
]
FAIXA_F = ["Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu", "Th Pa U"]
ORDEM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
         "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu "
         "Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U").split()
assert len(ORDEM) == 92
BLOCOS = ("s", "p", "d", "f")
COR_B = {b: COR_NIVEL[i + 1] for i, b in enumerate(BLOCOS)}
A_FUNDO = {"s": 0.20, "p": 0.22, "d": 0.24, "f": 0.38}     # o tom claro do f precisa de mais opacidade
A_BORDA = {"s": 0.75, "p": 0.80, "d": 0.85, "f": 1.00}


class Periodica:
    DUR = 13.5
    CEL, GAP = 78.0, 8.0
    T_A = 1.2                                    # fim do molde
    T_B0, D_B = 1.2, 7.3                         # varredura
    T_C = {"s": 8.6, "p": 9.2, "d": 9.8, "f": 10.4}
    T_D, D_ROW = 11.0, 0.16

    def __init__(self):
        P = self.CEL + self.GAP
        self.X0 = (W - 18 * P + self.GAP) / 2
        self.Y0 = (H - (9.45 * P - self.GAP)) / 2 + 18
        self.pos, self.bloco, self.lin = {}, {}, {}
        for r, linha in enumerate(TABELA):
            for c, s in enumerate(linha.split()):
                if s == ".": continue
                self.pos[s] = (self.X0 + c * P + self.CEL / 2, self.Y0 + r * P + self.CEL / 2)
                self.bloco[s] = "s" if c < 2 or s == "He" else ("d" if c < 12 else "p")
                self.lin[s] = r
        for r, linha in enumerate(FAIXA_F):
            for c, s in enumerate(linha.split()):
                self.pos[s] = (self.X0 + (c + 3) * P + self.CEL / 2, self.Y0 + (7.45 + r) * P + self.CEL / 2)
                self.bloco[s] = "f"; self.lin[s] = 7 + r
        assert set(self.pos) == set(ORDEM)
        # varredura acelerando: t(Z) côncavo
        self.tz = {s: self.T_B0 + self.D_B * (i / 91) ** 0.6 for i, s in enumerate(ORDEM)}
        self.sym = {s: Equacao(T(s, it=False), 30) for s in ORDEM}
        # cotas: (x0, x1, y) por bloco
        h = self.CEL / 2
        def col_x(c): return self.X0 + c * P
        yc = self.Y0 - 30
        self.cota = {"s": (col_x(0), col_x(2) - self.GAP, yc), "d": (col_x(2), col_x(12) - self.GAP, yc),
                     "p": (col_x(12), col_x(18) - self.GAP, yc),
                     "f": (col_x(3), col_x(17) - self.GAP, self.Y0 + (9.45 * P - self.GAP) + 30)}

    def celula(self, cr, s):
        x, y = self.pos[s]; h = self.CEL / 2
        rrect(cr, x - h, y - h, self.CEL, self.CEL, 10)

    def draw(self, cr, t):
        a0 = smooth(t / self.T_A)
        for s in ORDEM:
            b = self.bloco[s]; col = COR_B[b]
            x, y = self.pos[s]
            k = smooth((t - self.tz[s] + 0.1) / 0.35)          # aceso
            bc = lambda s=s: self.celula(cr, s)
            # molde
            bc(); cr.set_source_rgba(*BOX_TINT, a0); cr.fill()
            if k > 0.01:
                bc(); cr.set_source_rgba(*col, A_FUNDO[b] * k); cr.fill()
            # fase D: onda dourada pelas colunas
            go = pulso(t, self.T_D + self.D_ROW * self.lin[s], 0.2, 1.1)
            if go > 0.01:
                bc(); cr.set_source_rgba(*GOLD, 0.14 * go); cr.fill()
            bc(); cr.set_source_rgba(*NAVY, 0.22 * a0 * (1 - k)); cr.set_line_width(1.6); cr.stroke()
            if k > 0.01:
                bc(); cr.set_source_rgba(*col, A_BORDA[b] * k); cr.set_line_width(2.2); cr.stroke()
            # pulso de chegada (H mais forte) e destaque do bloco (fase C)
            g = pulso(t, self.tz[s], 0.12, 1.4 if s == "H" else 0.7) * (1.0 if s == "H" else 0.8)
            g = max(g, 0.9 * pulso(t, self.T_C[b] + 0.25, 0.25, 0.9))
            if g > 0.01: halo_traco(cr, bc, col, g, 3.5)
            if go > 0.01:
                halo_traco(cr, bc, GOLD, go, 3.0)
                bc(); cr.set_source_rgba(*GOLD, go); cr.set_line_width(2.4); cr.stroke()
            if s == "U":                                      # fim da varredura: halo dourado até a fase D
                ku = smooth((t - self.tz[s]) / 0.4) * (1 - smooth((t - self.T_D) / 0.8))
                if ku > 0.01:
                    halo_traco(cr, bc, GOLD, ku, 4.0)
                    bc(); cr.set_source_rgba(*GOLD, ku); cr.set_line_width(2.8); cr.stroke()
            self.sym[s].draw(cr, x, y, a=a0 * (0.45 + 0.55 * k))
        # cotas dos blocos
        for b in BLOCOS:
            kc = smooth((t - self.T_C[b]) / 0.5)
            if kc <= 0.01: continue
            x0, x1, yc = self.cota[b]; x0 += 6; x1 -= 6; xm = (x0 + x1) / 2; hw = (x1 - x0) / 2 * kc
            cr.set_source_rgba(*COR_B[b], kc); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.move_to(xm - hw, yc); cr.line_to(xm + hw, yc)
            for xx in (xm - hw, xm + hw): cr.move_to(xx, yc - 9); cr.line_to(xx, yc + 9)
            cr.stroke()


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Periodica(), out, stills)
