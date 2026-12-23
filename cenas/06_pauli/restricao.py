"""Vídeo 09 (Pauli): transição para o princípio da exclusão. Pauli aceita as camadas 3D, mas falta fundamento;
é preciso limitar o número de elétrons por estado; sem o limite, todos cairiam no nível mais baixo (✗).
Fundo branco, sem texto. Só os 2/3 à direita (x > 640): o 1/3 esquerdo é da foto do Pauli. 29,3 s (narração; queda para n = 1 começa em 20 s).

Layout da p22 (Stoner): átomo 3D (neônio, cascas n = 1, 2; câmera elevada girando) ligado por pontilhados aos
níveis à direita, com os estados como células de dois lugares (1 célula no n = 1, 2×2 no n = 2).
Fases:
    1 (0–9,5)    Neônio girando; as cascas perdem o preenchimento e a borda fica tracejada; "?" dourado.
    2 (9,5–19)   Níveis e lugares surgem; cada elétron ocupa um lugar (pulso na célula); casca cheia volta a ser sólida.
    3 (19–29,3)  Contrafactual: os lugares somem e os 8 elétrons do n = 2 caem para o n = 1 (no nível e no átomo: a
                 casca externa encolhe até a interna e some). ✗ vermelho. Depois o estado real volta, e os lugares
                 pulsam (gancho para a exclusão).

Física: a queda para n = 1 é o estado de menor energia sem restrição (o que o texto chama de "o mesmo nível").
Posições dos elétrons na casca ilustrativas (pontos espalhados numa esfera), raios ∝ n, espaçamento dos níveis
qualitativo. Os lugares não dizem quantos números quânticos há (não adiantar a próxima seção).
Uso:
    .venv/bin/python cenas/06_pauli/restricao.py renders/06_pauli/pauli_25_restricao.mp4
    .venv/bin/python cenas/06_pauli/restricao.py previews/pv25 --frames 6,13.5,18.5,21.5
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from stoner import esfera
from zeeman_stark import errado


class Restricao:
    DUR = 29.3
    CX, CY = 1010.0, 570.0
    RN = {1: 145.0, 2: 290.0}
    PHI = math.radians(22); W_ROT = math.radians(14)
    XN0, XN1 = 1480.0, 1860.0
    YN = {1: 930.0, 2: 610.0}
    ANG = {1: -40.0, 2: 0.0}
    CW, CH, GAP, DX = 92.0, 62.0, 10.0, 20.0
    # fase 1
    T_DASH, D_DASH = 4.5, 1.6
    T_Q, Q_POS = 5.8, (1010.0, 205.0)
    # fase 2
    T_NIV, T_CEL, T_Q_SAI = 9.5, 10.6, 10.4
    T_E = [12.0, 12.5] + [13.2 + 0.5 * i for i in range(8)]
    # fase 3
    T_LIVRE, T_CAI, D_CAI = 19.2, 20.0, 1.8
    T_X, X_POS = 22.2, (1670.0, 420.0)
    T_VOLTA, D_VOLTA = 24.5, 1.4
    T_GANCHO = 26.4

    def __init__(self):
        self.pos = {1: esfera(2, 11), 2: esfera(8, 12)}
        self.solido = {1: self.T_E[1] + 0.5, 2: self.T_E[-1] + 0.5}      # casca cheia volta a ser sólida

    # ------------------------------------------------------------ tempo
    def queda(self, t):
        """0 -> 1 (cai para n = 1) -> 0 (volta)."""
        return smooth((t - self.T_CAI) / self.D_CAI) * (1 - smooth((t - self.T_VOLTA) / self.D_VOLTA))

    def lugares_a(self, t):
        """Opacidade das células/lugares: somem no contrafactual e voltam com o estado real."""
        k = smooth((t - self.T_CEL) / 0.6)
        k *= 1 - smooth((t - self.T_LIVRE) / 0.6) * (1 - smooth((t - self.T_VOLTA - 0.4) / 0.8))
        return k

    # ------------------------------------------------------------ geometria
    def tela(self, P, t):
        psi = self.W_ROT * t; phi = self.PHI
        c, s = math.cos(psi), math.sin(psi)
        x = P[:, 0] * c + P[:, 2] * s; z = -P[:, 0] * s + P[:, 2] * c; y = P[:, 1]
        return self.CX + x, self.CY - (y * math.cos(phi) - z * math.sin(phi)), y * math.sin(phi) + z * math.cos(phi)

    def celula(self, n, i):
        r, c = divmod(i, n)
        w = n * self.CW + (n - 1) * self.GAP
        x = (self.XN0 + self.XN1) / 2 - w / 2 + self.CW / 2 + c * (self.CW + self.GAP)
        y = self.YN[n] - 18 - self.CH / 2 - (n - 1 - r) * (self.CH + self.GAP)
        return x, y

    def lugar(self, k):
        """Lugar do k-ésimo elétron (0, 1 no n = 1; 2..9 no n = 2)."""
        n, i = (1, k) if k < 2 else (2, k - 2)
        cx, cy = self.celula(n, i // 2)
        return cx + (-1, 1)[i % 2] * self.DX, cy

    def no_chao(self, k):
        """Posição do elétron k quando todos estão no n = 1 (fileira apertada sobre o nível)."""
        x = (self.XN0 + self.XN1) / 2 + (k - 4.5) * 33.0
        return x, self.YN[1] - 18 - self.CH / 2

    # ------------------------------------------------------------ desenho
    def draw(self, cr, t):
        self.guias(cr, t)
        self.atomo(cr, t)
        self.niveis(cr, t)
        aq = smooth((t - self.T_Q) / 0.6) * (1 - smooth((t - self.T_Q_SAI) / 0.6))
        if aq > 0.01:
            if not hasattr(self, "q"): self.q = Equacao(T("?", it=False), 72, GOLD)
            self.q.draw(cr, *self.Q_POS, "c", aq, glow=0.8 + 1.5 * pulso(t, self.T_Q + 0.5, 0.2, 1.2))
        ax = smooth((t - self.T_X) / 0.4) * (1 - smooth((t - self.T_VOLTA) / 0.6))
        errado(cr, *self.X_POS, ax, 1.6, 1.0 + 1.5 * pulso(t, self.T_X + 0.3, 0.2, 1.0))

    def guias(self, cr, t):
        q = self.queda(t)
        for n in (1, 2):
            k = smooth((t - self.T_NIV - 0.3 * (n - 1)) / 1.2) * (1 - 0.75 * q * (n == 2))
            if k <= 0.01: continue
            a = math.radians(self.ANG[n]); R = self.RN[n]
            xa, ya = self.CX + R * math.cos(a), self.CY - R * math.sin(a)
            xb, yb = self.XN0 - 14, self.YN[n]
            dashed_line(cr, [(xa, ya), (xa + (xb - xa) * k, ya + (yb - ya) * k)], COR_NIVEL[n], 0.55 * min(k, 1), 1.6, (3, 7))
            cr.set_dash([])

    def atomo(self, cr, t):
        a0 = smooth(t / 1.2)
        q = self.queda(t)
        kd_base = smooth((t - self.T_DASH) / self.D_DASH)
        def corpo():
            for n in (2, 1):
                ks = smooth((t - self.solido[n]) / 0.6)
                kd = kd_base * (1 - ks)                      # tracejada até a casca encher
                kc = 1.0 if n == 1 else 1 - q
                R = self.RN[n] * (1 - 0.5 * q) if n == 2 else self.RN[n]
                col, amax = COR_NIVEL[n], (0.20, 0.16)[n - 1]
                g = pulso(t, self.solido[n] + 0.3, 0.2, 1.3) + (pulso(t, self.T_GANCHO, 0.25, 1.0) if n else 0)
                ka = kc * (1 - kd)
                if ka > 0.01:
                    gr = cairo.RadialGradient(self.CX, self.CY, 0, self.CX, self.CY, R)
                    gr.add_color_stop_rgba(0.0, *col, 0.0); gr.add_color_stop_rgba(0.72, *col, 0.25 * amax * ka)
                    gr.add_color_stop_rgba(0.96, *col, 0.75 * amax * ka * (1 + 0.8 * g)); gr.add_color_stop_rgba(1.0, *col, 0.0)
                    cr.set_source(gr); cr.arc(self.CX, self.CY, R, 0, 2 * math.pi); cr.fill()
                    traco_brilho(cr, lambda R=R: cr.arc(self.CX, self.CY, R - 2, 0, 2 * math.pi), col,
                                 (0.30 + 0.45 * g) * ka, 1.6 + 1.4 * g, 0.6 + 2.2 * g)
                if kd > 0.01:
                    cr.save(); cr.set_dash([7, 9])
                    traco_brilho(cr, lambda R=R: cr.arc(self.CX, self.CY, R - 2, 0, 2 * math.pi), col, 0.6 * kd * kc, 2.0, 0.0)
                    cr.restore()
            els = []
            for n in (1, 2):
                R = self.RN[n] * (1 - 0.5 * q) if n == 2 else self.RN[n]
                X, Y, D = self.tela(R * self.pos[n], t)
                for i in range(len(X)): els.append((D[i], X[i], Y[i]))
            els.sort()
            for d, x, y in els:
                if d < 0: electron(cr, x, y, 0.75, 1.2)
            ion(cr, self.CX, self.CY, R_ION * 1.2)
            for d, x, y in els:
                if d >= 0: electron(cr, x, y, 1.0, 1.2)
        fade_group(cr, a0, corpo)

    def niveis(self, cr, t):
        q = self.queda(t)
        kl = self.lugares_a(t)
        for n in (1, 2):
            kk = smooth((t - self.T_NIV - 0.3 * (n - 1)) / 1.2)
            if kk <= 0.01: continue
            col = COR_NIVEL[n]
            g = pulso(t, self.solido[n] + 0.3, 0.2, 1.3) + pulso(t, self.T_GANCHO, 0.25, 1.0)
            nivel(cr, self.XN0, self.XN1, self.YN[n], col, 0.95 * (1 - 0.6 * q * (n == 2)), 5.0, 1.0 + 2.0 * g, frac=kk)
            for i in range(n * n):
                kc = kl * smooth((t - self.T_CEL - 0.15 * i) / 0.5)
                if kc <= 0.01: continue
                x, y = self.celula(n, i)
                s = 0.7 + 0.3 * kc; w, h = self.CW * s, self.CH * s
                b = lambda x=x, y=y, w=w, h=h, s=s: rrect(cr, x - w / 2, y - h / 2, w, h, 10 * s)
                gi = max(pulso(t, self.T_E[2 * i + (0 if n == 1 else 2)] + 0.2, 0.15, 0.7),
                         pulso(t, self.T_E[2 * i + (1 if n == 1 else 3)] + 0.2, 0.15, 0.7)) + g
                b(); cr.set_source_rgba(*col, (0.08 + 0.10 * gi) * kc); cr.fill_preserve()
                cr.set_source_rgba(*col, (0.35 + 0.4 * gi) * kc); cr.set_line_width(1.6 + 1.2 * gi); cr.stroke()
                if gi > 0.01: halo_traco(cr, b, col, gi * kc, 3.0)
                for j, sg in enumerate((-1, 1)):
                    k = (2 * i + j) if n == 1 else 2 + 2 * i + j
                    ke = smooth((t - self.T_E[k]) / 0.4)
                    av = 0.55 * kc * (1 - ke)
                    if av > 0.01:
                        cr.new_sub_path(); cr.arc(x + sg * self.DX, y, R_E * 1.1, 0, 2 * math.pi)
                        cr.set_source_rgba(*NAVY, av); cr.set_line_width(1.8); cr.stroke()
        # elétrons no diagrama: chegam ao seu lugar; no contrafactual, todos descem para a fileira do n = 1
        for k in range(10):
            ke = smooth((t - self.T_E[k]) / 0.4)
            if ke <= 0.01: continue
            x0, y0 = self.lugar(k); x1, y1 = self.no_chao(k)
            qk = smooth(min(max((q * 1.25 - 0.025 * (k if k >= 2 else 0)), 0), 1))
            x = x0 + (x1 - x0) * qk
            y = y0 + (y1 - y0) * qk - 40 * 4 * qk * (1 - qk) * (k >= 2) * 0
            age = t - self.T_E[k]
            brilho(cr, x, y, 34, COR_NIVEL[1 if k < 2 else 2], 0.55 * pulso(age, 0.15, 0.15, 0.6))
            electron(cr, x, y, ke, 1.3 * (0.6 + 0.4 * ke))


if __name__ == "__main__":
    out = sys.argv[1]
    stills = [float(s) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 and sys.argv[2] == "--frames" else None
    render(Restricao(), out, stills)
