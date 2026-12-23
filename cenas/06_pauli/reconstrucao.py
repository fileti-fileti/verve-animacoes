"""Vídeo 09 (Pauli): o princípio da exclusão desfaz o colapso da p25 (14,3 s). Sem texto. Fundo branco.
Layout da p25 (2/3 à direita, x > 640; o 1/3 esquerdo é da foto do Pauli): neônio 3D + níveis com lugares.

Fases:
    1 (0–2,1)    Abre no contrafactual da p25: os 10 elétrons amontoados no n = 1 (casca n = 2 sumida), ✗ que esmaece.
    2 (2,2–3,4)  A exclusão "liga": os lugares aparecem (1 célula no n = 1, 2×2 no n = 2); a célula do n = 1 pulsa
                 em dourado (só dois lugares) e os dois primeiros elétrons sentam nela.
    3 (3,6–9,1)  Os 8 excedentes sobem um a um para os lugares do n = 2 (no diagrama e no átomo: cada elétron volta
                 ao raio da casca n = 2, que cresce de novo).
    4 (9,3–14,3) Casca n = 2 cheia: pulso nas cascas e nos níveis; ✓ teal; quadro parado.

Física: mesma do p25 (posições na casca ilustrativas, raios ∝ n, níveis qualitativos). Neônio em vez de sódio: o n = 3
não cabe no layout de 2/3 (raio de 435 px invadiria o terço da foto).
Uso:
    .venv/bin/python cenas/06_pauli/reconstrucao.py renders/06_pauli/pauli_28_reconstrucao.mp4
    .venv/bin/python cenas/06_pauli/reconstrucao.py previews/pv28 --frames 0.5,3,6.5,11
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import cairo
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import certo, errado
from restricao import Restricao


class Reconstrucao(Restricao):
    DUR = 14.3
    T_DASH = T_Q = T_Q_SAI = T_GANCHO = 1e9
    T_NIV = -10.0
    T_X, T_VOLTA = -10.0, 1.5
    T_CEL, T_N1 = 2.2, 2.8
    T_SENTA = 2.9                                        # os dois do n = 1 vão para os seus lugares
    T_SOBE, DT_SOBE, D_SOBE = 3.6, 0.65, 0.9
    T_CHEIO, T_OK = 9.3, 9.9
    OK_POS = (1670.0, 330.0)

    def __init__(self):
        super().__init__()
        self.T_E = [-10.0] * 10
        self.solido = {1: -10.0, 2: self.T_CHEIO}

    # ------------------------------------------------------------ tempo
    def qk(self, t, k):
        """1 = no chão (n = 1 amontoado), 0 = no seu lugar."""
        if k < 2: return 1 - smooth((t - self.T_SENTA) / 0.6)
        return 1 - smooth((t - self.T_SOBE - self.DT_SOBE * (k - 2)) / self.D_SOBE)

    def queda(self, t):
        return sum(self.qk(t, k) for k in range(2, 10)) / 8

    def lugares_a(self, t):
        return smooth((t - self.T_CEL) / 0.6)

    def chao(self, k, t):
        """Posição no chão; quando os lugares aparecem, os excedentes abrem espaço dos dois lados da célula do n = 1."""
        x, y = self.no_chao(k)
        if k < 2: return x, y
        xc = (self.XN0 + self.XN1) / 2
        xa = xc - 80 - 30 * (k - 2) if k < 6 else xc + 80 + 30 * (k - 6)
        u = smooth((t - self.T_CEL) / 0.7)
        return x + (xa - x) * u, y

    # ------------------------------------------------------------ desenho
    def draw(self, cr, t):
        super().draw(cr, t)
        kc = smooth((t - self.T_OK) / 0.5)
        certo(cr, *self.OK_POS, a=kc, s=1.6, glow=1.0 + 1.5 * pulso(t, self.T_OK + 0.3, 0.2, 1.0))

    def atomo(self, cr, t):
        q = self.queda(t)
        def corpo():
            for n in (2, 1):
                kc = 1.0 if n == 1 else 1 - q
                R = self.RN[n]                                   # a casca n = 2 reaparece no raio certo
                col, amax = COR_NIVEL[n], (0.20, 0.16)[n - 1]
                g = pulso(t, self.solido[n] + 0.3, 0.2, 1.3)
                if kc > 0.01:
                    gr = cairo.RadialGradient(self.CX, self.CY, 0, self.CX, self.CY, R)
                    gr.add_color_stop_rgba(0.0, *col, 0.0); gr.add_color_stop_rgba(0.72, *col, 0.25 * amax * kc)
                    gr.add_color_stop_rgba(0.96, *col, 0.75 * amax * kc * (1 + 0.8 * g)); gr.add_color_stop_rgba(1.0, *col, 0.0)
                    cr.set_source(gr); cr.arc(self.CX, self.CY, R, 0, 2 * math.pi); cr.fill()
                    traco_brilho(cr, lambda R=R: cr.arc(self.CX, self.CY, R - 2, 0, 2 * math.pi), col,
                                 (0.30 + 0.45 * g) * kc, 1.6 + 1.4 * g, 0.6 + 2.2 * g)
            els = []
            X, Y, D = self.tela(self.RN[1] * self.pos[1], t)
            for i in range(len(X)): els.append((D[i], X[i], Y[i], 0.0))
            for i in range(8):
                qi = self.qk(t, i + 2)
                P = self.pos[2][i:i + 1] * self.RN[2] * (1 - 0.5 * qi)
                X, Y, D = self.tela(P, t)
                gi = pulso(t, self.T_SOBE + self.DT_SOBE * i + self.D_SOBE, 0.12, 0.6)
                els.append((D[0], X[0], Y[0], gi))
            els.sort()
            for d, x, y, gi in els:
                if d < 0: brilho(cr, x, y, 36, COR_NIVEL[2], 0.5 * gi); electron(cr, x, y, 0.75, 1.2)
            ion(cr, self.CX, self.CY, R_ION * 1.2)
            for d, x, y, gi in els:
                if d >= 0: brilho(cr, x, y, 36, COR_NIVEL[2], 0.5 * gi); electron(cr, x, y, 1.0, 1.2)
        fade_group(cr, 1.0, corpo)

    def niveis(self, cr, t):
        q = self.queda(t)
        kl = self.lugares_a(t)
        for n in (1, 2):
            col = COR_NIVEL[n]
            g = pulso(t, self.solido[n] + 0.3, 0.2, 1.3)
            nivel(cr, self.XN0, self.XN1, self.YN[n], col, 0.95 * (1 - 0.6 * q * (n == 2)), 5.0, 1.0 + 2.0 * g)
            for i in range(n * n):
                kc = kl * smooth((t - self.T_CEL - 0.15 * i) / 0.5)
                if kc <= 0.01: continue
                x, y = self.celula(n, i)
                s = 0.7 + 0.3 * kc; w, h = self.CW * s, self.CH * s
                b = lambda x=x, y=y, w=w, h=h, s=s: rrect(cr, x - w / 2, y - h / 2, w, h, 10 * s)
                ks = [(2 * i + j) if n == 1 else 2 + 2 * i + j for j in (0, 1)]
                tc = [self.T_SENTA + 0.6 if k < 2 else self.T_SOBE + self.DT_SOBE * (k - 2) + self.D_SOBE for k in ks]
                gi = max(pulso(t, tc[0], 0.15, 0.7), pulso(t, tc[1], 0.15, 0.7)) + g
                b(); cr.set_source_rgba(*col, (0.08 + 0.10 * gi) * kc); cr.fill_preserve()
                cr.set_source_rgba(*col, (0.35 + 0.4 * gi) * kc); cr.set_line_width(1.6 + 1.2 * gi); cr.stroke()
                if gi > 0.01: halo_traco(cr, b, col, gi * kc, 3.0)
                if n == 1:
                    gn = pulso(t, self.T_N1, 0.2, 1.2)
                    if gn > 0.01: halo_traco(cr, b, GOLD, gn * kc, 5.0)
                for j, sg in enumerate((-1, 1)):
                    ke = 1 - self.qk(t, ks[j])
                    av = 0.55 * kc * (1 - ke)
                    if av > 0.01:
                        cr.new_sub_path(); cr.arc(x + sg * self.DX, y, R_E * 1.1, 0, 2 * math.pi)
                        cr.set_source_rgba(*NAVY, av); cr.set_line_width(1.8); cr.stroke()
        # elétrons no diagrama: do chão (todos no n = 1) para o seu lugar, em arco
        for k in range(10):
            qk = self.qk(t, k)
            x0, y0 = self.lugar(k); x1, y1 = self.chao(k, t)
            u = 1 - qk
            x = x1 + (x0 - x1) * u
            y = y1 + (y0 - y1) * u - (60 * 4 * u * (1 - u) if k >= 2 else 0)
            tc = self.T_SENTA + 0.6 if k < 2 else self.T_SOBE + self.DT_SOBE * (k - 2) + self.D_SOBE
            gm = pulso(t, tc - 0.45, 0.2, 0.5) * (k >= 2)            # brilho dourado enquanto sobe
            brilho(cr, x, y, 34, GOLD, 0.45 * gm)
            brilho(cr, x, y, 34, COR_NIVEL[1 if k < 2 else 2], 0.55 * pulso(t, tc, 0.15, 0.6))
            electron(cr, x, y, 1.0, 1.3)


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Reconstrucao(), out, stills)
