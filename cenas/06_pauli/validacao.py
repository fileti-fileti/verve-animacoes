"""Vídeo 09 (Pauli): a validação de ℓ e m_ℓ pelos espectros. Rótulos no vídeo (estilo.tipo, cinza), fundo branco.

Modos:
    estrutura_fina  p12. diagrama de Grotrian (colunas ℓ = 0, 1, 2; linhas n = 3 e n = 2, subníveis de Sommerfeld
                         abaixo do nível de Bohr tracejado). Os 3 saltos permitidos (Δℓ = ±1) da Hα, um a um, cada um
                         acende a sua componente na janela; um salto proibido (Δℓ = 0) ganha ✗ e não dá linha; as
                         componentes se alargam (Doppler) no dubleto observado da p03 -> ✓.
    zeeman          p13. linha vermelha do Cd (ℓ = 2 -> ℓ = 1). B = 0: um salto, uma linha. B liga: ℓ = 2 abre em 5,
                         ℓ = 1 em 3 (mesmo espaçamento) e a linha vira tripla. Os 9 saltos permitidos (Δm = 0, ±1)
                         aparecem em 3 grupos; cada grupo tem a mesma energia e acende uma das 3 linhas -> ✓.

Física:
    p12: ΔE(n, k) = −α²R/n⁴ (n/k − 3/4), k = ℓ + 1 (Sommerfeld 1916). Hα: 3d→2p (I 1,0), 3p→2s (0,65), 3s→2p (0,15):
         σ − σ_Bohr = +0,073, +0,402, −0,071 cm⁻¹; Doppler a 300 K (FWHM 0,19 cm⁻¹) dá os 2 picos (mesmo perfil da p03).
         Subníveis: 300 px/cm⁻¹ (separação n = 3 -> 2 fora de escala). Janela: 640 px/cm⁻¹, λ cresce para a direita.
         No H real a estrutura fina vem de j (Dirac); a fórmula de Sommerfeld acerta os números por coincidência.
    p13: Cd 643,8 nm, ¹D₂ -> ¹P₁, g = 1 nos dois: ΔE = μB·B·(m_sup − m_inf) -> 9 saltos, 3 energias (Zeeman normal,
         intensidades 1 : 2 : 1). Desdobramento ampliado (real ~0,02 nm a 1 T).
Uso:
    .venv/bin/python cenas/06_pauli/validacao.py estrutura_fina renders/06_pauli/pauli_12_estrutura_fina.mp4
    .venv/bin/python cenas/06_pauli/validacao.py zeeman renders/06_pauli/pauli_13_zeeman.mp4
    .venv/bin/python cenas/06_pauli/validacao.py estrutura_fina previews/pv12 --frames 12,21
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import janela, linhas, certo, errado, CD
from estrutura_fina import dE, TRANS, SIG, W_I, S_D, SIG_C, HA
from elipses import eq_igual
from campos import vet

C3, C2 = COR_NIVEL[3], COR_NIVEL[2]


def seta_cresce(cr, p0, p1, k, col, a=1.0, lw=4.6, head=20, glow=1.0, dash=False):
    """Seta que cresce de p0 até p1 (k = 0..1)."""
    if k <= 0.01 or a <= 0.01: return
    x1, y1 = p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k
    if dash:
        L = math.hypot(x1 - p0[0], y1 - p0[1]); ux, uy = (x1 - p0[0]) / L, (y1 - p0[1]) / L
        cr.save(); cr.set_dash([10, 9])
        traco_brilho(cr, lambda: (cr.move_to(*p0), cr.line_to(x1 - ux * head * 0.7, y1 - uy * head * 0.7)), col, a, lw, glow)
        cr.restore()
        seta_brilho(cr, x1 - ux * head * 1.2, y1 - uy * head * 1.2, x1, y1, col, a, lw, head, glow)
    else:
        seta_brilho(cr, p0[0], p0[1], x1, y1, col, a, lw, head, glow)


def bastao(cr, x, yb, h, col, a=1.0, glow=1.0):
    if a > 0.01 and h > 0.5:
        traco_brilho(cr, lambda: (cr.move_to(x, yb), cr.line_to(x, yb - h)), col, a, 5.0, glow)


# ------------------------------------------------------------------ p12. saltos e estrutura fina
class EstruturaFina:
    DUR = 30.0
    XCOL = {0: 330.0, 1: 590.0, 2: 850.0}; HW = 85.0      # centro e meia largura das colunas ℓ
    YB = {3: 250.0, 2: 640.0}                             # nível de Bohr (tracejado)
    S = 300.0                                             # px por cm⁻¹ (subníveis)
    XW, YW, WW, HWJ = 1470.0, 540.0, 720.0, 400.0          # janela
    M, HP = 640.0, 250.0                                  # px por cm⁻¹ na janela; altura máxima
    T_REF, T_DESCE, D_DESCE, T_JAN = 0.3, 1.4, 1.6, 3.2
    T_A = (5.0, 8.0, 11.0)                                # saltos permitidos (ordem: 3d→2p, 3p→2s, 3s→2p)
    ORD = (1, 0, 2)                                       # índices em TRANS
    D_A = 0.7
    T_X, T_XM, T_XS = 13.6, 14.6, 16.4                    # salto proibido: cresce, ✗, some
    T_PERF, D_PERF, T_OK = 18.0, 2.0, 21.0

    def __init__(self):
        self.yb_j = self.YW + self.HWJ / 2 - 50
        r = lambda *p: eq_igual(*p, tam=44)
        self.lab_n = {n: r("n", str(n)) for n in (3, 2)}
        self.lab_l = {l: r("ℓ", str(l)) for l in (0, 1, 2)}
        self.E = Equacao(T("E"), 52)

    def y(self, n, l, k=1.0): return self.YB[n] - self.S * dE(n, l + 1) * k
    def xj(self, sig): return self.XW - self.M * (sig - SIG_C)

    def pontos(self, i, off=0.0):
        (nu, ku), (nl, kl), _ = TRANS[i]
        return (self.XCOL[ku - 1] + off, self.y(nu, ku - 1)), (self.XCOL[kl - 1] + off, self.y(nl, kl - 1))

    def draw(self, cr, t):
        kd = smooth((t - self.T_DESCE) / self.D_DESCE)
        ar = smooth((t - self.T_REF) / 0.8)
        # eixo E e rótulos n
        arrow(cr, 140, 880, 140, 170, CINZA_EQ, ar, 3.0, 14); self.E.draw(cr, 140, 132, "c", ar)
        for n in (3, 2):
            dashed_line(cr, [(self.XCOL[0] - self.HW - 20, self.YB[n]), (self.XCOL[2] + self.HW + 20, self.YB[n])], NAVY, 0.4 * ar, 1.6, (10, 9))
            self.lab_n[n].draw(cr, 215, self.YB[n] + 14, "r", ar)
        al = smooth((t - self.T_DESCE - 0.2) / 0.7)
        for l in (0, 1, 2): self.lab_l[l].draw(cr, self.XCOL[l], 170, "c", al)
        # subníveis: nascem no nível de Bohr e descem
        G = {}
        for j, i in enumerate(self.ORD):
            (nu, ku), (nl, kl), _ = TRANS[i]
            g = pulso(t, self.T_A[j] + self.D_A, 0.15, 1.0) + pulso(t, self.T_OK, 0.2, 1.4)
            G[(nu, ku)] = max(G.get((nu, ku), 0), g); G[(nl, kl)] = max(G.get((nl, kl), 0), g)
        for n, col in ((3, C3), (2, C2)):
            for l in range(n):
                y = self.y(n, l, kd); x = self.XCOL[l]
                nivel(cr, x - self.HW, x + self.HW, y, col, 0.95 * ar, 4.5, 1.0 + 1.5 * G.get((n, l + 1), 0))
        # janela
        aj = smooth((t - self.T_JAN) / 0.8)
        janela(cr, self.XW, self.YW, self.WW, self.HWJ, HA, aj)
        if aj > 0.01: dashed_line(cr, [(self.XW - self.WW / 2 + 20, self.yb_j), (self.XW + self.WW / 2 - 20, self.yb_j)], NAVY, 0.25 * aj, 1.6, (3, 7))
        kp = smooth((t - self.T_PERF) / self.D_PERF)
        gok = pulso(t, self.T_OK, 0.2, 1.4)
        # saltos permitidos e suas componentes
        for j, i in enumerate(self.ORD):
            off = (-14, 14, 0)[j]
            p0, p1 = self.pontos(i, off)
            k = smooth((t - self.T_A[j]) / self.D_A)
            a = 1.0 - 0.45 * smooth((t - self.T_A[j] - 2.0) / 0.8)
            seta_cresce(cr, p0, p1, k, HA, a, 4.6, 20, 1.0 + 2.0 * gok)
            flash(cr, *p1, t - self.T_A[j] - self.D_A, HA, 40, 0.5)
            ks = smooth((t - self.T_A[j] - self.D_A) / 0.5)
            gs = pulso(t, self.T_A[j] + self.D_A + 0.5, 0.15, 1.0)
            bastao(cr, self.xj(SIG[i]), self.yb_j, self.HP * W_I[i] * ks, HA, (1 - 0.6 * kp) * aj, 1.0 + 2.0 * gs)
        # salto proibido: 3p -> 2p (Δℓ = 0)
        kx = smooth((t - self.T_X) / self.D_A); ax = 1 - smooth((t - self.T_XS) / 0.8)
        p0, p1 = (self.XCOL[1] + 40, self.y(3, 1)), (self.XCOL[1] + 40, self.y(2, 1))
        seta_cresce(cr, p0, p1, kx, NAVY, 0.55 * ax, 3.5, 18, 0.5, dash=True)
        errado(cr, p0[0] + 48, 0.5 * (p0[1] + p1[1]), smooth((t - self.T_XM) / 0.4) * ax, 1.0, 1.0 + 1.5 * pulso(t, self.T_XM + 0.4, 0.15, 1.0))
        # perfil observado (alarga por Doppler)
        if kp > 0.01:
            xs = np.linspace(-self.WW / 2 + 30, self.WW / 2 - 30, 500)
            s = self.M * S_D * kp + 3.0 * (1 - kp)
            ys = sum(w * np.exp(-0.5 * ((xs - (self.xj(sg) - self.XW)) / s) ** 2) for sg, w in zip(SIG, W_I))
            ys = ys / ys.max()                               # perfil normalizado pelo pico (como na p03)
            pts = [(self.XW + x, self.yb_j - self.HP * y_) for x, y_ in zip(xs, ys)]
            cr.move_to(self.XW + xs[0], self.yb_j)
            for p in pts: cr.line_to(*p)
            cr.line_to(self.XW + xs[-1], self.yb_j); cr.close_path()
            cr.set_source_rgba(*HA, 0.16 * kp); cr.fill()
            def tr():
                cr.move_to(*pts[0])
                for p in pts[1:]: cr.line_to(*p)
            traco_brilho(cr, tr, HA, kp, 4.5, 1.0 + 1.5 * gok)
        certo(cr, self.XW + self.WW / 2 - 60, self.YW - self.HWJ / 2 + 60, smooth((t - self.T_OK) / 0.4), 1.2, 1.0 + 1.5 * gok)


# ------------------------------------------------------------------ p13. Zeeman normal pelos subníveis
class Zeeman:
    DUR = 26.0
    X0, X1 = 300.0, 960.0                                  # níveis
    YU, YL, D = 330.0, 760.0, 34.0                         # ℓ = 2 (em cima), ℓ = 1; px por μB·B
    XW, YW, WW, HWJ, HL, SX = 1470.0, 545.0, 640.0, 260.0, 170.0, 150.0
    GX = {1: 420.0, 0: 630.0, -1: 840.0}                   # centro de cada grupo Δm
    T_IN, T_JAN, T_A0, T_B, D_B = 0.3, 1.0, 2.2, 6.0, 2.0
    T_G = {1: 9.5, 0: 12.0, -1: 14.5}
    T_OK = 17.5

    def __init__(self):
        self.col = wl_rgb(643.8)
        self.lab = {2: eq_igual("ℓ", "2", tam=44), 1: eq_igual("ℓ", "1", tam=44)}
        self.ms = {m: Equacao(T(("−" if m < 0 else "") + str(abs(m)), it=False), 26) for m in range(-2, 3)}
        self.dm = {d: Equacao(Seq(T("Δ", it=False), T("m"), Esp(0.25), T("=", it=False), Esp(0.25),
                                  T({1: "+1", 0: "0", -1: "−1"}[d], it=False)), 34) for d in (1, 0, -1)}
        self.b0 = Equacao(Seq(T("B"), Esp(0.25), T("=", it=False), Esp(0.25), T("0")), 40)
        self.B = Equacao(T("B"), 52)

    def yu(self, m, k): return self.YU - self.D * m * k
    def yl(self, m, k): return self.YL - self.D * m * k

    def draw(self, cr, t):
        a0 = smooth((t - self.T_IN) / 0.8)
        kB = smooth((t - self.T_B) / self.D_B)
        gok = pulso(t, self.T_OK, 0.2, 1.4)
        # campo B: duas linhas verticais à esquerda, de baixo para cima
        for X in (70.0, 110.0):
            if kB <= 0: break
            cr.move_to(X, 880); cr.line_to(X, 880 - 680 * kB)
            cr.set_source_rgba(*NAVY, 0.45); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            if kB > 0.55:
                ah = smooth((kB - 0.55) / 0.2)
                cr.move_to(X, 531); cr.line_to(X - 7, 547); cr.line_to(X + 7, 547); cr.close_path()
                cr.set_source_rgba(*NAVY, 0.6 * ah); cr.fill()
        vet(cr, self.B, 90, 160, smooth((t - self.T_B - 1.0) / 0.7))
        # níveis: ℓ = 2 (5 subníveis) e ℓ = 1 (3)
        gg = {d: pulso(t, self.T_G[d] + 1.0, 0.15, 1.0) for d in self.T_G}
        for m in range(-2, 3):
            nivel(cr, self.X0, self.X1, self.yu(m, kB), C3, 0.95 * a0 * (1.0 if m == 0 else smooth(kB / 0.3)), 4.0, 1.0 + 1.5 * gok)
        for m in range(-1, 2):
            nivel(cr, self.X0, self.X1, self.yl(m, kB), C2, 0.95 * a0 * (1.0 if m == 0 else smooth(kB / 0.3)), 4.0, 1.0 + 1.5 * gok)
        self.lab[2].draw(cr, self.X0 - 30, self.YU + 14, "r", a0)
        self.lab[1].draw(cr, self.X0 - 30, self.YL + 14, "r", a0)
        km = smooth((t - self.T_B - self.D_B) / 0.6)
        for m in range(-2, 3): self.ms[m].draw(cr, self.X1 + 28, self.yu(m, 1) + 8, "c", km)
        for m in range(-1, 2): self.ms[m].draw(cr, self.X1 + 28, self.yl(m, 1) + 8, "c", km)
        self.b0.draw(cr, self.X1 + 40, 545, "l", a0 * (1 - smooth((t - self.T_B) / 0.6)))
        # B = 0: um salto
        k0 = smooth((t - self.T_A0) / 0.7) ; a_0 = 1 - smooth((t - self.T_B + 0.8) / 0.8)
        seta_cresce(cr, (self.GX[0], self.YU), (self.GX[0], self.YL), k0, self.col, a_0, 4.6, 20, 1.0)
        # janela e linhas
        aj = smooth((t - self.T_JAN) / 0.8)
        janela(cr, self.XW, self.YW, self.WW, self.HWJ, self.col, aj)
        kl = smooth((t - self.T_A0 - 0.7) / 0.5)
        gl = {d: gg[d] + gok for d in gg}
        yc = self.YW + 20
        if kB < 0.01:
            linhas(cr, self.XW, yc, self.HL, [(0, 1.0)], self.SX, 0.0, self.col, kl, 1.0 + 2.0 * pulso(t, self.T_A0 + 1.2, 0.15, 1.0))
        else:
            Im = 0.5
            for pos, I in CD:
                h = self.HL * (1 - kB) + self.HL * math.sqrt(I / Im) * kB
                x = self.XW - self.SX * pos * kB
                traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, yc + self.HL / 2), cr.line_to(x, yc + self.HL / 2 - h)),
                             self.col, 1.0, 4.5, 1.0 + 2.0 * gl[pos])
        # os 9 saltos, em 3 grupos (Δm = m_sup − m_inf)
        for d, tg in self.T_G.items():
            for j, ml in enumerate((-1, 0, 1)):
                mu = ml + d
                x = self.GX[d] + (j - 1) * 46
                k = smooth((t - tg - 0.25 * j) / 0.7)
                a = 1.0 - 0.35 * smooth((t - tg - 2.0) / 0.8)
                seta_cresce(cr, (x, self.yu(mu, 1) + 4), (x, self.yl(ml, 1) - 4), k, self.col, a, 4.0, 18, 1.0 + 2.0 * (gg[d] + gok))
            self.dm[d].draw(cr, self.GX[d], 880, "c", smooth((t - tg - 0.4) / 0.6))
        certo(cr, self.XW + self.WW / 2 - 55, self.YW - self.HWJ / 2 + 55, smooth((t - self.T_OK) / 0.4), 1.2, 1.0 + 1.5 * gok)


MODOS = {"estrutura_fina": EstruturaFina, "zeeman": Zeeman}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
