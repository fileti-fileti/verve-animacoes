"""Vídeo 09 (Pauli), seção "Elétrons em órbitas elípticas": além de Balmer, e as linhas duplas de Michelson.
Sem texto no vídeo. Estilo com brilho (o mesmo da 19b).

Modos:
    complexo  p01. em cima, o H: as linhas que Bohr prevê caem sobre as observadas (✓). Embaixo, um átomo de muitos
                   elétrons (neônio, sem nome): espectro denso e a faixa prevista fica vazia (✗).
    lupa      p02. a faixa de Balmer; um detalhe circular amplia a Hα de forma contínua (~2700×) e a linha se separa
                   em duas (perfil real: componentes de estrutura fina + alargamento Doppler a 300 K).
    dubleto   p03. abre no último quadro da p02: o detalhe desce e vira a janela observada. Esquerda (Bohr): uma seta,
                   um pico. Direita: o n = 2 se abre em dois subníveis (qualitativo) e duas setas dão os dois picos.

Física (ver docs/ROTEIROS.md):
    Estrutura fina (Sommerfeld 1916 = Dirac por j): ΔE(n, k) = −α²R/n⁴ (n/k − 3/4), k = j + 1/2, α²R = 5,84 cm⁻¹.
        n = 2: k = 1 −0,456, k = 2 −0,091 cm⁻¹;  n = 3: −0,162, −0,054, −0,018 cm⁻¹.
    Hα (σ0 = 15 233 cm⁻¹): (3,2)->(2,1) +0,402, (3,3)->(2,2) +0,073, (3,1)->(2,2) −0,071 cm⁻¹ -> dois grupos
        a ~0,33 cm⁻¹ = 0,014 nm. Doppler a 300 K: FWHM 0,19 cm⁻¹ (separação parcialmente resolvida, como a de Michelson).
    Intensidades relativas 0,65 / 1 / 0,15: ilustrativas (só a ordem é garantida: a componente de λ maior é a forte).
Uso:
    .venv/bin/python cenas/06_pauli/estrutura_fina.py lupa renders/06_pauli/pauli_02_lupa.mp4
    .venv/bin/python cenas/06_pauli/estrutura_fina.py lupa previews/pf_lupa --frames 8,14
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group, lam_px
from bohr_espectro import LAM_OBS, lam_bohr, CINZA_UV
from zeeman_stark import certo, errado, janela

# ------------------------------------------------------------------ física
R_H, ALFA = 109677.58, 7.2973525693e-3
AR = R_H * ALFA ** 2                                            # 5,84 cm⁻¹


def dE(n, k): return -AR / n ** 4 * (n / k - 0.75)             # cm⁻¹, relativo ao nível de Bohr


TRANS = [((3, 2), (2, 1), 0.65), ((3, 3), (2, 2), 1.0), ((3, 1), (2, 2), 0.15)]     # (sup, inf, intensidade)
SIG = [dE(*u) - dE(*l) for u, l, _ in TRANS]                   # +0,402, +0,073, −0,071 cm⁻¹
W_I = [w for *_, w in TRANS]
FWHM_D = 15233.0 * 7.16e-7 * math.sqrt(300 / 1.008)           # 0,19 cm⁻¹
S_D = FWHM_D / 2.3548
SIG_C = 0.5 * (max(SIG) + min(SIG))                            # centro da janela
HA = wl_rgb(656.3)

# neônio: linhas visíveis mais fortes (nm, ar; NIST)
NEON = [533.08, 534.11, 540.06, 576.44, 582.02, 585.25, 588.19, 594.48, 597.55, 603.00, 607.43, 609.62, 614.31,
        616.36, 621.73, 626.65, 630.48, 633.44, 638.30, 640.22, 650.65, 653.29, 659.90, 667.83, 671.70, 692.95, 703.24]


def perfil_px(x, M, w_inst=0.0):
    """Perfil (máx = 1) na tela: x em px a partir do centro, M px/cm⁻¹ (λ cresce para a direita: σ para a esquerda)."""
    s = np.sqrt((M * S_D) ** 2 + w_inst ** 2)
    y = sum(w * np.exp(-0.5 * ((x + M * (sg - SIG_C)) / s) ** 2) for sg, w in zip(SIG, W_I))
    return y / y.max() if y.max() > 0 else y


def linha_v(cr, x, y0, y1, col, a, lw=5.0, glow=1.0):
    if a > 0.01: traco_brilho(cr, lambda: (cr.move_to(x, y0), cr.line_to(x, y1)), col, a, lw, glow)


def faixa(cr, xl, y0, y1, a, l0=380, l1=700):
    if a <= 0.01: return
    for lam in range(l0, l1):
        cr.rectangle(xl(lam), y0, xl(lam + 1) - xl(lam) + 0.6, y1 - y0)
        cr.set_source_rgba(*wl_rgb(lam + 0.5), 0.07 * a); cr.fill()


def contorno(cr, x0, y0, x1, y1, a):
    if a <= 0.01: return
    rrect(cr, x0, y0, x1 - x0, y1 - y0, 10)
    cr.set_source_rgba(*NAVY, 0.16 * a); cr.set_line_width(1.6); cr.stroke()


# ------------------------------------------------------------------ p01. H x átomo complexo
class Complexo:
    """Dois blocos empilhados: átomo à esquerda; à direita, faixa observada (em cima) e faixa prevista por Bohr
    (embaixo), ligadas por guias. H: as previstas nascem uma a uma (o átomo pulsa) e casam com as observadas (✓).
    Átomo de 10 elétrons (2 + 8, anéis à Bohr 1913): espectro denso; o átomo pulsa, mas a faixa prevista fica vazia (✗)."""
    DUR = 21.0
    X0, X1, L0, L1 = 480.0, 1740.0, 370.0, 705.0
    XA, XOK = 250.0, 1835.0
    H_OBS, H_PRE, NE_OBS, NE_PRE = (190, 280), (310, 400), (680, 770), (800, 890)
    T_H, T_HOBS, T_OK = 0.0, 1.0, 9.0
    T_NE, T_NEOBS, T_NO = 10.4, 11.4, 15.6
    T_TENTA = (13.8, 14.6)

    def __init__(self):
        self.t_pre = {n: 3.0 + 1.0 * (n - 3) for n in (3, 4, 5, 6)}
        self.t_pre.update({n: 7.0 + 0.15 * (n - 7) for n in range(7, 15)})

    def xl(self, lam): return self.X0 + (lam - self.L0) * (self.X1 - self.X0) / (self.L1 - self.L0)

    def bloco(self, cr, a, obs, pre):
        for y0, y1 in (obs, pre):
            faixa(cr, self.xl, y0, y1, a); contorno(cr, self.X0, y0, self.X1, y1, a)

    def atomo_h(self, cr, t, a):
        cx, cy = self.XA, (self.H_OBS[0] + self.H_PRE[1]) / 2
        def f():
            orbita_estacionaria(cr, cx, cy, 58, COR_NIVEL[1], 0.95, 3.5)
            ion(cr, cx, cy, 13)
            th = 0.9 + 2 * math.pi * t / 3.2
            electron(cr, cx + 58 * math.cos(th), cy - 58 * math.sin(th), 1.0, 0.85)
        fade_group(cr, a, f)
        for n in (3, 4, 5, 6):
            p = pulso(t, self.t_pre[n] - 0.1, 0.12, 0.7)
            if p > 0.01: brilho(cr, cx, cy, 60 + 30 * p, self.cor(n), 0.9 * p)

    def atomo_ne(self, cr, t, a):
        cx, cy = self.XA, (self.NE_OBS[0] + self.NE_PRE[1]) / 2
        def f():
            orbita_estacionaria(cr, cx, cy, 30, COR_NIVEL[1], 0.95, 3.0)
            orbita_estacionaria(cr, cx, cy, 72, COR_NIVEL[2], 0.95, 3.0)
            ion(cr, cx, cy, 15)
            for r, N, T, f0 in ((30, 2, 2.2, 0.3), (72, 8, 5.0, 0.0)):
                for i in range(N):
                    th = f0 + 2 * math.pi * (i / N + t / T)
                    electron(cr, cx + r * math.cos(th), cy - r * math.sin(th), 1.0, 0.72)
        fade_group(cr, a, f)
        for tt in self.T_TENTA:
            p = pulso(t, tt, 0.12, 0.7)
            if p > 0.01: brilho(cr, cx, cy, 80 + 30 * p, TEAL, 0.7 * p)

    def cor(self, n): return CINZA_UV if n >= 7 else wl_rgb(LAM_OBS[n])

    def draw(self, cr, t):
        kH = smooth((t - self.T_H) / 1.2); kN = smooth((t - self.T_NE) / 1.2)
        cr.set_source_rgba(*NAVY, 0.15 * kN); cr.rectangle(self.X0, 538, self.X1 - self.X0, 2); cr.fill()
        # ----- hidrogênio
        self.bloco(cr, kH, self.H_OBS, self.H_PRE)
        ymo = (self.H_OBS[0] + self.H_OBS[1]) / 2; ymp = (self.H_PRE[0] + self.H_PRE[1]) / 2
        for i, n in enumerate(range(3, 15)):
            a = smooth((t - (self.T_HOBS + 0.1 * i)) / 0.4); uv = n >= 7; x = self.xl(LAM_OBS[n])
            p = pulso(t, self.t_pre[n] + 0.6, 0.12, 0.9)
            if uv: linha_v(cr, x, self.H_OBS[0], self.H_OBS[1], CINZA_UV, 0.9 * a, 2.5, 0.0)
            else:
                linha_v(cr, x, self.H_OBS[0], self.H_OBS[1], self.cor(n), a, 5.0, 1.0 + 2.0 * p)
                if p > 0.01: brilho(cr, x, ymo, 46, self.cor(n), 0.8 * p)
        for n in range(3, 15):
            tc = self.t_pre[n] + 0.2; k = smooth((t - tc) / 0.35)
            if k <= 0: continue
            uv = n >= 7; x = self.xl(lam_bohr(n)); h = (self.H_PRE[1] - self.H_PRE[0]) / 2 * k
            linha_v(cr, x, ymp - h, ymp + h, self.cor(n), 0.9 if uv else 1.0, 2.5 if uv else 5.0, 0.0 if uv else 1.0)
            ag = t - tc
            if not uv and 0 <= ag < 0.6:
                brilho(cr, x, ymp, 30 + 40 * smooth(ag / 0.6), self.cor(n), 1.4 * (1 - smooth(ag / 0.6)))
                flash(cr, x, ymp, ag, self.cor(n), 46, 0.5)
            g = smooth((t - tc - 0.3) / 0.3)
            dashed_line(cr, [(x, self.H_OBS[1] + 6), (x, self.H_PRE[0] - 6)], self.cor(n), 0.6 * g, 2.0, (3, 7))
        self.atomo_h(cr, t, kH)
        o = smooth((t - self.T_OK) / 0.5)
        certo(cr, self.XOK, (self.H_OBS[0] + self.H_PRE[1]) / 2, o, 1.25, 1.0 + 1.5 * pulso(t, self.T_OK + 0.4, 0.1, 1.0))
        # ----- átomo de muitos elétrons
        self.bloco(cr, kN, self.NE_OBS, self.NE_PRE)
        for i, lam in enumerate(NEON):
            a = smooth((t - (self.T_NEOBS + 1.6 * (lam - NEON[0]) / (NEON[-1] - NEON[0]))) / 0.35)
            linha_v(cr, self.xl(lam), self.NE_OBS[0], self.NE_OBS[1], wl_rgb(lam), 0.95 * a, 4.0, 0.8)
        self.atomo_ne(cr, t, kN)
        o = smooth((t - self.T_NO) / 0.5)
        errado(cr, self.XOK, (self.NE_OBS[0] + self.NE_PRE[1]) / 2, o, 1.15, 1.0 + 1.5 * pulso(t, self.T_NO + 0.4, 0.1, 1.0))


# ------------------------------------------------------------------ p02. a lupa
class Lupa:
    """Faixa de Balmer (370–705 nm) embaixo; um círculo pequeno marca a Hα e se liga por tangentes a um detalhe grande
    em cima. Dentro do detalhe, o zoom é contínuo (M cresce exponencialmente): com M baixo, uma linha só; com M alto,
    o perfil real de Hα mostra os dois picos. Escala final: 560 px/cm⁻¹ ≈ 13 000 px/nm (≈ 2700× a faixa)."""
    DUR = 20.0
    X0, X1, L0, L1, Y0, Y1 = 160.0, 1760.0, 370.0, 705.0, 760.0, 870.0
    RL = 34.0                                     # círculo pequeno
    CI, RI = (900.0, 350.0), 250.0               # detalhe
    M_F, M_0 = 560.0, 0.56                        # px/cm⁻¹ final e inicial (zoom de 1000×)
    W_INST = 4.0                                  # largura mínima na tela (px, sigma)
    T_FX, T_LIN, T_L, T_LIG, T_ZI, T_ZF, T_PIC = 0.0, 1.0, 3.6, 4.6, 7.2, 13.2, 13.8
    SEM_DETALHE = False                           # a p03 redesenha o detalhe por conta própria

    def xl(self, lam): return self.X0 + (lam - self.L0) * (self.X1 - self.X0) / (self.L1 - self.L0)

    def tangentes(self, cr, a):
        (x1, y1), r1 = (self.xl(LAM_OBS[3]), (self.Y0 + self.Y1) / 2), self.RL
        (x2, y2), r2 = self.CI, self.RI
        d = math.hypot(x2 - x1, y2 - y1); base = math.atan2(y2 - y1, x2 - x1); g = math.acos((r1 - r2) / d)
        for s in (1, -1):
            th = base + s * g
            p1 = (x1 + r1 * math.cos(th), y1 + r1 * math.sin(th)); p2 = (x2 + r2 * math.cos(th), y2 + r2 * math.sin(th))
            cr.move_to(*p1); cr.line_to(*p2)
        cr.set_source_rgba(*NAVY, 0.22 * a); cr.set_line_width(1.6); cr.stroke()

    def detalhe(self, cr, t, a):
        cx, cy = self.CI; R = self.RI * (0.35 + 0.65 * a)
        if a <= 0.01: return
        cr.save()
        cr.arc(cx + 4, cy + 5, R, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22 * a); cr.fill()
        cr.arc(cx, cy, R, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill_preserve()
        cr.set_source_rgba(*HA, 0.07 * a); cr.fill_preserve(); cr.clip()
        z = smooth((t - self.T_ZI) / (self.T_ZF - self.T_ZI))
        M = self.M_0 * (self.M_F / self.M_0) ** z
        xs = np.linspace(-R, R, 500); ys = perfil_px(xs, M, self.W_INST)
        yb, Hp = cy + 120, 230.0
        pts = [(cx + x, yb - Hp * y) for x, y in zip(xs, ys)]
        # preenchimento suave + contorno luminoso
        cr.move_to(cx - R, yb)
        for p in pts: cr.line_to(*p)
        cr.line_to(cx + R, yb); cr.close_path()
        cr.set_source_rgba(*HA, 0.16 * a * smooth((M - 30) / 120)); cr.fill()
        def tr():
            cr.move_to(*pts[0])
            for p in pts[1:]: cr.line_to(*p)
        gp = max(pulso(t, self.T_PIC, 0.12, 1.2), pulso(t, self.T_PIC + 1.4, 0.12, 1.2))
        traco_brilho(cr, tr, HA, a, 4.5, 1.0 + 1.5 * gp)
        if gp > 0.01:
            for xp in self.picos(M): brilho(cr, cx + xp, yb - Hp, 46, HA, 0.9 * gp)
        dashed_line(cr, [(cx - R, yb), (cx + R, yb)], NAVY, 0.25 * a, 1.6, (3, 7))
        cr.restore()
        cr.arc(cx, cy, R, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.9 * a); cr.set_line_width(4.0); cr.stroke()

    def picos(self, M):
        xs = np.linspace(-self.RI, self.RI, 2000); y = perfil_px(xs, M, self.W_INST)
        i = [j for j in range(1, len(y) - 1) if y[j] > y[j - 1] and y[j] >= y[j + 1] and y[j] > 0.3]
        return [xs[j] for j in i]

    def draw(self, cr, t):
        kb = smooth((t - self.T_FX) / 0.9)
        faixa(cr, self.xl, self.Y0, self.Y1, kb); contorno(cr, self.X0, self.Y0, self.X1, self.Y1, kb)
        ym = (self.Y0 + self.Y1) / 2
        for i, n in enumerate(range(3, 15)):
            a = smooth((t - (self.T_LIN + 0.1 * i)) / 0.4); x = self.xl(LAM_OBS[n])
            if n >= 7: linha_v(cr, x, self.Y0, self.Y1, CINZA_UV, 0.9 * a, 2.5, 0.0)
            else:
                g = pulso(t, self.T_L + 0.3, 0.15, 1.0) if n == 3 else 0.0
                linha_v(cr, x, self.Y0, self.Y1, wl_rgb(LAM_OBS[n]), a, 5.0, 1.0 + 2.0 * g)
        kl = smooth((t - self.T_L) / 0.7); xh = self.xl(LAM_OBS[3])
        if kl > 0.01:
            cr.arc(xh, ym, self.RL * (0.6 + 0.4 * kl), 0, 2 * math.pi)
            cr.set_source_rgba(*NAVY, 0.9 * kl); cr.set_line_width(3.0); cr.stroke()
        kt = smooth((t - self.T_LIG) / 0.8)
        if kt > 0.01: self.tangentes(cr, kt)
        if not self.SEM_DETALHE: self.detalhe(cr, t, smooth((t - self.T_LIG - 0.3) / 1.0))


# ------------------------------------------------------------------ p03. a linha dupla: duas frequências
class Dubleto:
    """Abre no último quadro da p02. A faixa some e o detalhe circular desce e vira a janela observada (direita),
    com o mesmo perfil. Esquerda (Bohr): n = 3 e n = 2, uma seta, um pico. Direita: os mesmos níveis; o n = 2 se
    abre em dois subníveis (qualitativo, simétrico) e duas setas descem, alinhadas em x com os dois picos.
    A seta mais longa (mais energia, λ menor) cai no pico da esquerda, o mais fraco."""
    DUR = 22.0
    XL, XR, HWL = 560.0, 1360.0, 250.0
    Y3, Y2, DY2 = 170.0, 560.0, 30.0
    YW, WW, HWW = 850.0, 560.0, 190.0
    HP1, YB1 = 140.0, 78.0                        # altura dos picos e base (a partir do centro da janela)
    T_SAI, T_MV, D_MV = 1.0, 1.6, 2.4
    T_WL, T_LL, T_AL = 4.4, 4.6, 6.2
    T_LR, T_SPL, D_SPL = 7.8, 9.2, 1.6
    T_A = (11.2, 12.8)                            # seta para o subnível de cima (pico direito), depois o de baixo
    T_FIM = 14.6

    def __init__(self):
        self.L = Lupa(); self.L.SEM_DETALHE = True
        self.M = self.L.M_F
        pk = sorted(self.L.picos(self.M))            # [esquerda, direita] em relação ao centro do perfil
        self.pk = pk
        self.cx_f = self.XR - 0.5 * (pk[0] + pk[1])  # centro do perfil na janela: picos simétricos sob os níveis
        self.xa = [self.cx_f + pk[1], self.cx_f + pk[0]]          # seta 0 -> pico direito; seta 1 -> esquerdo
        self.ysub = [self.Y2 - self.DY2, self.Y2 + self.DY2]
        self.s_px = math.sqrt((self.M * S_D) ** 2 + self.L.W_INST ** 2)

    def perfil(self, cr, cx, yb, Hp, xmin, xmax, a, glow, unico=False):
        if a <= 0.01: return
        xs = np.linspace(xmin, xmax, 500)
        ys = np.exp(-0.5 * (xs / self.s_px) ** 2) if unico else perfil_px(xs, self.M, self.L.W_INST)
        pts = [(cx + x, yb - Hp * y) for x, y in zip(xs, ys)]
        cr.move_to(cx + xmin, yb)
        for p in pts: cr.line_to(*p)
        cr.line_to(cx + xmax, yb); cr.close_path()
        cr.set_source_rgba(*HA, 0.16 * a); cr.fill()
        def tr():
            cr.move_to(*pts[0])
            for p in pts[1:]: cr.line_to(*p)
        traco_brilho(cr, tr, HA, a, 4.5, glow)
        dashed_line(cr, [(cx + xmin, yb), (cx + xmax, yb)], NAVY, 0.25 * a, 1.6, (3, 7))

    def janela_dir(self, cr, t):
        u = smooth((t - self.T_MV) / self.D_MV); uc = smooth((u - 0.35) / 0.65)
        (x0, y0), R0 = self.L.CI, self.L.RI
        cx, cy = x0 + (self.XR - x0) * u, y0 + (self.YW - y0) * u
        R = R0 + (205.0 - R0) * u
        if uc < 0.99:                                 # o círculo do detalhe (sai)
            a = 1 - uc
            cr.arc(cx + 4, cy + 5, R, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22 * a); cr.fill()
            cr.arc(cx, cy, R, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, a); cr.fill_preserve()
            cr.set_source_rgba(*HA, 0.07 * a); cr.fill()
        janela(cr, cx, cy, self.WW, self.HWW, HA, uc)
        # o perfil: mesmo M; centro, base e altura interpolados; recortado pelo círculo (sai) e pela janela (entra)
        pc = x0 + (self.cx_f - x0) * u
        yb = (y0 + 120) + (self.YW + self.YB1 - y0 - 120) * u
        Hp = 230 + (self.HP1 - 230) * u
        g = [pulso(t, self.T_A[i] + 0.55, 0.12, 1.0) for i in (0, 1)]
        gf = pulso(t, self.T_FIM, 0.12, 1.2)
        gl = 1.0 + 1.5 * max(g + [gf])
        for a, forma in ((1 - uc, lambda: cr.arc(cx, cy, R, 0, 2 * math.pi)),
                         (uc, lambda: rrect(cr, cx - self.WW / 2, cy - self.HWW / 2, self.WW, self.HWW, 12))):
            if a <= 0.01: continue
            cr.save(); forma(); cr.clip()
            fade_group(cr, a, lambda: self.perfil(cr, pc, yb, Hp, -400 - (pc - cx), 400 - (pc - cx), 1.0, gl))
            cr.restore()
        if uc < 0.99:
            cr.arc(cx, cy, R, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.9 * (1 - uc)); cr.set_line_width(4.0); cr.stroke()
        if t > self.T_MV + self.D_MV:
            for i, xp in enumerate(self.xa):
                h = max(g[i], gf)
                if h > 0.01: brilho(cr, xp, yb - Hp * (1.0 if i == 0 else self.alt_esq()), 44, HA, 0.9 * h)

    def alt_esq(self):
        y = perfil_px(np.array([self.pk[0]]), self.M, self.L.W_INST)
        return float(y[0])

    def seta(self, cr, t, x, ya, yb, t0):
        k = smooth((t - t0) / 0.55)
        if k <= 0: return
        yt = ya + (yb - ya) * k
        seta_brilho(cr, x, ya + 6, x, yt - 6, HA, 1.0, 5.0, 20, 1.0 + 1.5 * pulso(t, self.T_FIM, 0.12, 1.2))
        if k < 1: brilho(cr, x, yt, 30, HA, 1.0)
        ag = t - (t0 + 0.55)
        if 0 <= ag < 0.6: brilho(cr, x, yb, 26 + 30 * smooth(ag / 0.6), HA, 1 - smooth(ag / 0.6))

    def niveis(self, cr, x, t0, sub_k=0.0):
        nivel(cr, x - self.HWL, x + self.HWL, self.Y3, COR_NIVEL[3], 0.95, 5.0, 1.0, smooth((0 if t0 is None else t0)))
        for s in (-1, 1):
            nivel(cr, x - self.HWL, x + self.HWL, self.Y2 + s * self.DY2 * sub_k, COR_NIVEL[2], 0.95, 5.0 - 1.0 * sub_k,
                  1.0, smooth(0 if t0 is None else t0))

    def draw(self, cr, t):
        fade_group(cr, 1 - smooth((t - self.T_SAI) / 1.0), lambda: self.L.draw(cr, self.L.DUR))
        self.janela_dir(cr, t)
        # ----- esquerda: Bohr
        kw = smooth((t - self.T_WL) / 0.8)
        janela(cr, self.XL, self.YW, self.WW, self.HWW, HA, kw)
        fr = (t - self.T_LL) / 0.9
        self.niveis(cr, self.XL, fr)
        self.seta(cr, t, self.XL, self.Y3, self.Y2, self.T_AL)
        ka = smooth((t - self.T_AL - 0.55) / 0.4)
        gl = max(pulso(t, self.T_AL + 0.6, 0.12, 1.0), pulso(t, self.T_FIM, 0.12, 1.2))
        self.perfil(cr, self.XL, self.YW + self.YB1, self.HP1 * ka, -self.WW / 2 + 14, self.WW / 2 - 14, kw,
                    1.0 + 1.5 * gl, unico=True)
        if gl > 0.01: brilho(cr, self.XL, self.YW + self.YB1 - self.HP1, 44, HA, 0.9 * gl)
        # ----- direita: o que se observa
        ks = smooth((t - self.T_SPL) / self.D_SPL)
        self.niveis(cr, self.XR, (t - self.T_LR) / 0.9, ks)
        h = pulso(t, self.T_SPL - 0.2, 0.3, 0.8)
        halo_traco(cr, lambda: (cr.move_to(self.XR - self.HWL, self.Y2), cr.line_to(self.XR + self.HWL, self.Y2)), HA, h, 5.0)
        for i in (0, 1):
            self.seta(cr, t, self.xa[i], self.Y3, self.ysub[i], self.T_A[i])
            hh = pulso(t, self.T_A[i] + 0.55, 0.1, 1.2); y = self.ysub[i]
            halo_traco(cr, lambda y=y: (cr.move_to(self.XR - self.HWL, y), cr.line_to(self.XR + self.HWL, y)), HA, 0.7 * hh, 4.0)


MODOS = {"complexo": Complexo, "lupa": Lupa, "dubleto": Dubleto}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
