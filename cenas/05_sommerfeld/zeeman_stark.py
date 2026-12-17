"""Efeitos Zeeman e Stark: onde o modelo de Bohr–Sommerfeld acerta e onde falha (cenas 22 e 23 + figura).
Rótulos DENTRO do vídeo, em Avenir cinza #6c6c6c (estilo.tipo).

Modos:
    zeeman        22. Zeeman normal (Cd 643,8 nm: 3 componentes, previsto = observado) x anômalo (Na D1/D2:
                      previsto 3 + 3, observado 4 + 6). Níveis se abrem com B; setas de transição alinhadas
                      com as linhas da faixa (comprimento da seta = energia do fóton).
    zeeman_stark  23. o infográfico refinado, QUALITATIVO: Zeeman (ímã) x Stark (placas); em cada um, uma linha genérica
                      que se abre como previsto (✓) e outra que não (✗). Sem números nem elementos.
                      O último quadro é a figura estática (ver `figura` abaixo).
    figura        PNG 3840×2160 do último quadro da 23:  ... zeeman_stark.py figura renders/05_sommerfeld/x.png

Física (calculada; ver docs/ROTEIROS.md):
    Zeeman: deslocamento ΔE = (g_u m_u − g_l m_l) μ_B B; intensidades = 3j² com observação transversal
            (π peso 1, σ peso 1/2). Cd ¹D₂→¹P₁ (g = 1): 0, ±1 (1:2:1). Na D1 ²P½→²S½: ±2/3, ±4/3 (1:1:1:1).
            Na D2 ²P3/2→²S½: ±1/3, ±1, ±5/3 (4:3:1). Previsão do modelo (sem spin): tripleto normal 0, ±1.
    Stark:  H, n = 3 -> 2 (Hα) linear: ΔE = (3/2) e a0 F × k, k ∈ {0, ±1, ±2, ±3, ±4, ±5, ±6, ±8}: 15 componentes
            (diagonalização de z nas camadas n = 2 e 3 + dipolos; sem estrutura fina). Epstein/Schwarzschild 1916.
Escala: desdobramentos AMPLIADOS (reais: ~0,02 nm no Zeeman a 1 T; ~0,1–2 nm no Stark do H, 30–100 kV/cm).
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "04_bohr"))
import numpy as np
import cairo
from estilo import *
from bohr import pulso
from bohr_quant import fase, TAM2
from sommerfeld import rotulo

VERMELHO = hexc("#d8433b")
LAM_CD, LAM_D2, LAM_D1, LAM_HA, LAM_HE = 643.8, 589.0, 589.6, 656.3, 447.1

# (posição em unidades de μB·B ou de (3/2)e a0 F, intensidade relativa)
CD = [(-1, .25), (0, .5), (1, .25)]
NORMAL = CD
NA_D1 = [(-4 / 3, .25), (-2 / 3, .25), (2 / 3, .25), (4 / 3, .25)]
NA_D2 = [(-5 / 3, 1 / 16), (-1, 3 / 16), (-1 / 3, .25), (1 / 3, .25), (1, 3 / 16), (5 / 3, 1 / 16)]
H_ALFA = [(-8, .0043), (-6, .0179), (-5, .0008), (-4, .051), (-3, .1222), (-2, .0726), (-1, .1027), (0, .2572),
          (1, .1027), (2, .0726), (3, .1222), (4, .051), (5, .0008), (6, .0179), (8, .0043)]


# ------------------------------------------------------------------ elementos
def janela(cr, xc, yc, w, h, col, a=1.0):
    """Janela ampliada do espectro em torno de uma linha: faixa clara com um leve tom da cor da linha."""
    if a <= 0.01: return
    rrect(cr, xc - w / 2, yc - h / 2, w, h, 12)
    cr.set_source_rgba(*col, 0.07 * a); cr.fill_preserve()
    cr.set_source_rgba(*NAVY, 0.16 * a); cr.set_line_width(1.6); cr.stroke()


def linhas(cr, xc, yc, H, padrao, sx, kB, col, a=1.0, glow=1.0):
    """Componentes de uma linha: posição x = xc − sx·pos·kB (energia maior à esquerda: λ menor), altura ∝ √I."""
    if a <= 0.01: return
    Im = max(i for _, i in padrao)
    for pos, I in padrao:
        h = H * (1 - kB) + H * math.sqrt(I / Im) * kB             # sem campo: uma linha cheia; com campo: ∝ √I
        x = xc - sx * pos * kB
        traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, yc + H / 2), cr.line_to(x, yc + H / 2 - h)), col, a,
                     4.5, glow)


def certo(cr, x, y, a=1.0, s=1.0, glow=1.0):
    """Marca de acerto (✓) desenhada, em teal."""
    if a <= 0.01: return
    traco_brilho(cr, lambda: (cr.move_to(x - 18 * s, y), cr.line_to(x - 4 * s, y + 15 * s),
                              cr.line_to(x + 22 * s, y - 18 * s)), TEAL, a, 7.0 * s, glow)


def errado(cr, x, y, a=1.0, s=1.0, glow=1.0):
    """Marca de falha (✗) desenhada, em vermelho."""
    if a <= 0.01: return
    d = 17 * s
    traco_brilho(cr, lambda: (cr.move_to(x - d, y - d), cr.line_to(x + d, y + d)), VERMELHO, a, 7.0 * s, glow)
    traco_brilho(cr, lambda: (cr.move_to(x + d, y - d), cr.line_to(x - d, y + d)), VERMELHO, a, 7.0 * s, glow)


def divisor(cr, a, y0=150, y1=1010):
    cr.set_source_rgba(*NAVY, 0.15 * a); cr.rectangle(959, y0, 2, y1 - y0); cr.fill()


def subniveis(J, g):
    """valores g·m de um nível J (de cima para baixo)."""
    ms = [J - i for i in range(int(round(2 * J)) + 1)]
    return [(m, g * m) for m in ms]


def nivel_zeeman(cr, x0, x1, y0, J, g, s, kB, a=1.0, frac=1.0):
    """Nível que se abre em 2J + 1 subníveis: y = y0 − s·g·m·kB (energia para cima)."""
    for m, gm in subniveis(J, g):
        nivel(cr, x0, x1, y0 - s * gm * kB, NAVY, 0.9 * a, 4.0, 0.8, frac)


# ------------------------------------------------------------------ 22. Zeeman normal x anômalo
class Zeeman:
    DUR = 16.0
    T_B, D_B = 3.6, 2.0                      # campo liga (rampa)
    T_CD, T_NA = 6.2, 9.2                    # setas de transição
    T_OK, T_NO = 8.2, 11.6                   # veredito
    # painel esquerdo (Cd)
    XC_CD, CD_U, CD_L, CD_X = 560.0, 262.0, 592.0, (380.0, 740.0)
    # painel direito (Na)
    XC_D2, XC_D1 = 1330.0, 1700.0
    NA_P3, NA_P1, NA_S = 232.0, 350.0, 600.0
    X_P3, X_P1, X_S = (1200.0, 1460.0), (1590.0, 1810.0), (1200.0, 1810.0)
    S = 26.0                                  # px por unidade de g·m·μB·B (níveis)
    SX_CD, SX_NA = 90.0, 60.0                 # px por unidade na faixa (= posição x das setas)
    Y_PREV, Y_OBS, HJ, HL = 772.0, 900.0, 100.0, 74.0
    Y_B = 425.0                               # rótulo do campo, no meio do divisor (comum aos dois painéis)

    def __init__(self):
        self.tL = rotulo("Zeeman normal"); self.tR = rotulo("Zeeman anômalo")
        self.sL = rotulo("cádmio · 643,8 nm", 36); self.sR = rotulo("sódio · linhas D", 36)
        self.b0 = Equacao(T("B = 0"), TAM2)
        self.b1 = Equacao(Seq(T("B"), Esp(0.30), T("≠", it=False), Esp(0.30), T("0")), TAM2)   # "≠" não é operador no tipo
        self.prev = rotulo("previsto", 38); self.obs = rotulo("observado", 38)
        self.d2 = Equacao(Idx("D", sub="2"), 38); self.d1 = Equacao(Idx("D", sub="1"), 38)
        # transições: (x da seta, y de cima, y de baixo, instante, cor)
        self.cd = [(mu, gm) for mu, gm in subniveis(2, 1)]
        tr_cd = []
        for mu, gu in subniveis(2, 1.0):
            for ml, gl in subniveis(1, 1.0):
                if abs(mu - ml) > 1: continue
                tr_cd.append((gu - gl, mu, ml, gu, gl))
        tr_cd.sort(key=lambda r: (-r[0], -r[1]))
        self.tr_cd = []
        grupos = {}
        for p, mu, ml, gu, gl in tr_cd:
            i = grupos.get(p, 0); grupos[p] = i + 1
            self.tr_cd.append((self.XC_CD - self.SX_CD * p + (i - 1) * 20, gu, gl, p))
        self.tr_na = []
        for yU, J, g, xc in ((self.NA_P3, 1.5, 4 / 3, self.XC_D2), (self.NA_P1, 0.5, 2 / 3, self.XC_D1)):
            for mu, gu in subniveis(J, g):
                for ml, gl in subniveis(0.5, 2.0):
                    if abs(mu - ml) > 1: continue
                    p = gu - gl
                    self.tr_na.append((xc - self.SX_NA * p, yU, gu, gl, p))
        self.tr_na.sort(key=lambda r: r[0])

    def kB(self, t): return smooth((t - self.T_B) / self.D_B)

    def textos(self, cr, t):
        for l, x, y, t0 in ((self.tL, 480, 70, 0.2), (self.tR, 1440, 70, 0.4), (self.sL, 480, 124, 0.5),
                            (self.sR, 1440, 124, 0.7)):
            f = fase(t, t0, 0.6); l.draw(cr, x, y + f["dy"], "c", f["a"])
        x = smooth((t - (self.T_B - 0.4)) / 0.6)
        f = fase(t, 0.6, 0.6)
        self.b0.draw(cr, 960, self.Y_B + f["dy"], "c", f["a"] * (1 - x))
        self.b1.draw(cr, 960, self.Y_B, "c", x, glow=1.5 * pulso(t, self.T_B, 0.2, 1.2))
        for l, y in ((self.prev, self.Y_PREV), (self.obs, self.Y_OBS)):
            f = fase(t, 1.8, 0.6)
            l.draw(cr, self.XC_CD - 175, y + f["dy"], "r", f["a"])
            l.draw(cr, self.XC_D2 - 155, y + f["dy"], "r", f["a"])
        f = fase(t, 2.0, 0.6)
        self.d2.draw(cr, self.XC_D2, self.Y_OBS + 88 + f["dy"], "c", f["a"])
        self.d1.draw(cr, self.XC_D1, self.Y_OBS + 88 + f["dy"], "c", f["a"])

    def draw(self, cr, t):
        kB = self.kB(t)
        divisor(cr, smooth(t / 0.8), 60, self.Y_B - 60)
        divisor(cr, smooth(t / 0.8), self.Y_B + 60, 1010)
        self.textos(cr, t)
        # níveis
        fr = smooth((t - 0.5) / 1.0)
        nivel_zeeman(cr, *self.CD_X, self.CD_U, 2, 1.0, self.S, kB, 1.0, fr)
        nivel_zeeman(cr, *self.CD_X, self.CD_L, 1, 1.0, self.S, kB, 1.0, fr)
        nivel_zeeman(cr, *self.X_P3, self.NA_P3, 1.5, 4 / 3, self.S, kB, 1.0, fr)
        nivel_zeeman(cr, *self.X_P1, self.NA_P1, 0.5, 2 / 3, self.S, kB, 1.0, fr)
        nivel_zeeman(cr, *self.X_S, self.NA_S, 0.5, 2.0, self.S, kB, 1.0, fr)
        cCD, cNA = wl_rgb(LAM_CD), wl_rgb(589.3)
        # setas sem campo (uma por linha), somem quando o campo liga
        a0 = smooth((t - 1.2) / 0.5) * (1 - smooth((t - self.T_B) / 0.5))
        k0 = smooth((t - 1.2) / 0.9)
        for x, y0, y1, c in ((self.XC_CD, self.CD_U, self.CD_L, cCD), (self.XC_D2, self.NA_P3, self.NA_S, cNA),
                             (self.XC_D1, self.NA_P1, self.NA_S, cNA)):
            if a0 > 0.01: seta_brilho(cr, x, y0 + 7, x, y0 + 7 + (y1 - y0 - 14) * k0, c, a0, 4.0, 16, 1.0)
        # setas com campo
        for i, (x, gu, gl, p) in enumerate(self.tr_cd):
            k = smooth((t - self.T_CD - 0.12 * i) / 0.6)
            if k <= 0: continue
            ya, yb = self.CD_U - self.S * gu + 7, self.CD_L - self.S * gl - 7
            seta_brilho(cr, x, ya, x, ya + (yb - ya) * k, cCD, 1.0, 3.5, 14, 1.0)
        for i, (x, yU, gu, gl, p) in enumerate(self.tr_na):
            k = smooth((t - self.T_NA - 0.12 * i) / 0.6)
            if k <= 0: continue
            ya, yb = yU - self.S * gu + 7, self.NA_S - self.S * gl - 7
            seta_brilho(cr, x, ya, x, ya + (yb - ya) * k, cNA, 1.0, 3.5, 14, 1.0)
        # faixas: previsto (tripleto normal) e observado
        aj = smooth((t - 1.6) / 0.6)
        okp = pulso(t, self.T_OK, 0.2, 1.2); nop = pulso(t, self.T_NO, 0.2, 1.2)
        for y, pad_cd, pad_d2, pad_d1 in ((self.Y_PREV, NORMAL, NORMAL, NORMAL), (self.Y_OBS, CD, NA_D2, NA_D1)):
            janela(cr, self.XC_CD, y, 300, self.HJ, cCD, aj)
            janela(cr, self.XC_D2, y, 260, self.HJ, cNA, aj)
            janela(cr, self.XC_D1, y, 220, self.HJ, cNA, aj)
            al = smooth((t - 2.0) / 0.5)
            linhas(cr, self.XC_CD, y, self.HL, pad_cd, self.SX_CD, kB, cCD, al, 1.0 + 1.5 * okp)
            linhas(cr, self.XC_D2, y, self.HL, pad_d2, self.SX_NA, kB, cNA, al, 1.0 + 1.5 * nop)
            linhas(cr, self.XC_D1, y, self.HL, pad_d1, self.SX_NA, kB, cNA, al, 1.0 + 1.5 * nop)
        # vereditos
        k = smooth((t - self.T_OK) / 0.5); certo(cr, self.XC_CD + 200, (self.Y_PREV + self.Y_OBS) / 2, k, 1.0 + 0.2 * okp)
        k = smooth((t - self.T_NO) / 0.5); errado(cr, 1870, (self.Y_PREV + self.Y_OBS) / 2, k, 0.9 + 0.2 * nop)


# ------------------------------------------------------------------ 23. Zeeman x Stark (infográfico refinado)
def campo_linhas(cr, x0, x1, ys, yc, bojo, k, a=1.0, col=NAVY):
    """Linhas de campo da esquerda para a direita (frac k), com bojo para fora do centro (0 = retas) e seta no meio."""
    if a <= 0.01 or k <= 0: return
    for y in ys:
        b = bojo * (y - yc)
        u = np.linspace(0, k, 60)
        xs = x0 + (x1 - x0) * u; yy = y + b * 4 * u * (1 - u)
        cr.move_to(xs[0], yy[0])
        for X, Y in zip(xs[1:], yy[1:]): cr.line_to(X, Y)
        cr.set_source_rgba(*col, 0.5 * a); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
        if k > 0.55:                                       # ponta de seta no meio do caminho
            xm, ym = x0 + (x1 - x0) * 0.5, y + b
            ah = smooth((k - 0.55) / 0.2)
            cr.move_to(xm + 9, ym); cr.line_to(xm - 7, ym - 7); cr.line_to(xm - 7, ym + 7); cr.close_path()
            cr.set_source_rgba(*col, 0.6 * a * ah); cr.fill()


def fonte_luz(cr, x, y, t, a=1.0, seed=3):
    """Gás que emite: alguns átomos agitados com um brilho suave por baixo."""
    if a <= 0.01: return
    brilho(cr, x, y, 70, GOLD, 0.55 * a)
    rng = np.random.default_rng(seed)
    for i in range(9):
        r0, f0 = 30 * math.sqrt(rng.random()), 2 * math.pi * rng.random()
        ph = rng.uniform(0, 6.28)
        xx = x + r0 * math.cos(f0) + 3 * math.sin(2.3 * t + ph); yy = y + r0 * math.sin(f0) + 3 * math.cos(1.9 * t + ph)
        particle(cr, xx, yy, rng.uniform(7, 10), BLUES[int(rng.integers(1, 4))], 0.95 * a, 1.4)


class ZeemanStark:
    """Versão qualitativa (sem números nem elementos): em cada coluna, o campo liga e duas linhas genéricas se abrem.
    A linha A se abre como o modelo prevê (✓); a linha B se abre de outro jeito (✗). Padrões ilustrativos."""
    DUR = 12.0
    T_ESP, T_CAMPO, T_B, D_B = 1.4, 3.0, 3.3, 2.0
    T_V = (6.0, 6.6, 7.2, 7.8)                       # ✓ Zeeman, ✗ Zeeman, ✓ Stark, ✗ Stark
    Y_PREV, Y_OBS, Y_V = 610.0, 745.0, 872.0
    X_LAB, X_FX, W_FX, HJ, HL = 255.0, 580.0, 600.0, 96.0, 70.0
    DX = 150.0                                       # linhas A e B a ±DX do centro da faixa
    COR_A, COR_B = wl_rgb(650), wl_rgb(465)
    # padrões (deslocamento em px, intensidade): [coluna][linha] -> (previsto, observado)
    TRIP = [(-40, .25), (0, .5), (40, .25)]
    PAD = [[(TRIP, TRIP),
            (TRIP, [(-75, .1), (-45, .2), (-15, .25), (15, .25), (45, .2), (75, .1)])],
           [([(-66, .08), (-44, .14), (-22, .2), (0, .26), (22, .2), (44, .14), (66, .08)],) * 2,
            ([(-50, .15), (-25, .25), (0, .2), (25, .25), (50, .15)], [(-70, .12), (-12, .3), (22, .22), (80, .12)])]]

    def __init__(self):
        r = rotulo
        self.h = [r("efeito Zeeman"), r("efeito Stark")]
        self.s = [r("campo magnético", 36), r("campo elétrico", 36)]
        self.prev, self.obs = r("previsto", 38), r("observado", 38)
        self.N, self.Sl = Equacao(T("N", it=False), 46), Equacao(T("S", it=False), 46)
        self.mais, self.menos = Equacao(T("+", it=False), 50), Equacao(T("−", it=False), 50)

    def kB(self, t): return smooth((t - self.T_B) / self.D_B)

    def aparelho(self, cr, t, col, xc):
        a = smooth((t - 0.6) / 0.8); kf = smooth((t - self.T_CAMPO) / 1.4)
        y0, h, yc = 215.0, 200.0, 315.0
        ys = [245, 280, 315, 350, 385]
        if col == 0:                                   # ímã: polos N e S
            for x, l in ((xc - 225, self.N), (xc + 225, self.Sl)):
                cr.push_group()
                rrect(cr, x - 42, y0, 84, h, 16); cr.set_source_rgba(*SLAB, 1); cr.fill_preserve()
                cr.set_source_rgba(*NAVY, 1); cr.set_line_width(4); cr.stroke()
                cr.pop_group_to_source(); cr.paint_with_alpha(a)
                l.draw(cr, x, yc, "c", a)
            campo_linhas(cr, xc - 183, xc + 183, ys, yc, 0.35, kf, 1.0)
        else:                                          # capacitor: placas + e −
            for x, l in ((xc - 210, self.mais), (xc + 210, self.menos)):
                cr.push_group(); metal_slab(cr, x - 16, y0, 32, h); cr.pop_group_to_source(); cr.paint_with_alpha(a)
                l.draw(cr, x, y0 - 34, "c", a)
            campo_linhas(cr, xc - 194, xc + 194, ys, yc, 0.0, kf, 1.0)
        fonte_luz(cr, xc, yc, t, smooth((t - 0.9) / 0.8), seed=3 + col)

    def draw(self, cr, t):
        kB = self.kB(t)
        divisor(cr, smooth(t / 0.8), 60, 1000)
        for c, xc in enumerate((480.0, 1440.0)):
            X0 = xc - 480
            f = fase(t, 0.2 + 0.2 * c, 0.6); self.h[c].draw(cr, xc, 70 + f["dy"], "c", f["a"])
            f = fase(t, 0.4 + 0.2 * c, 0.6); self.s[c].draw(cr, xc, 124 + f["dy"], "c", f["a"])
            self.aparelho(cr, t, c, xc)
            xf = X0 + self.X_FX
            for i, (l, y) in enumerate(((self.prev, self.Y_PREV), (self.obs, self.Y_OBS))):
                t0 = self.T_ESP + 0.25 * i
                f = fase(t, t0, 0.6); l.draw(cr, X0 + self.X_LAB, y + f["dy"], "r", f["a"])
                aj = smooth((t - t0) / 0.6)
                if aj > 0.01:
                    rrect(cr, xf - self.W_FX / 2, y - self.HJ / 2, self.W_FX, self.HJ, 12)
                    cr.set_source_rgba(*BOX_TINT, aj); cr.fill_preserve()
                    cr.set_source_rgba(*NAVY, 0.16 * aj); cr.set_line_width(1.6); cr.stroke()
                al = smooth((t - t0 - 0.3) / 0.5)
                for j, (cor, sx) in enumerate(((self.COR_A, -1), (self.COR_B, 1))):
                    tv = self.T_V[2 * c + j]; g = 1.0 + 1.5 * pulso(t, tv + 0.2, 0.2, 1.2)
                    linhas(cr, xf + sx * self.DX, y, self.HL, self.PAD[c][j][i], 1.0, kB, cor, al, g)
            # vereditos sob cada linha
            for j, sx in enumerate((-1, 1)):
                tv = self.T_V[2 * c + j]; k = smooth((t - tv) / 0.5); p = pulso(t, tv + 0.2, 0.2, 1.0)
                (certo if j == 0 else errado)(cr, xf + sx * self.DX, self.Y_V, k, 0.95 + 0.2 * p)


class Figura(ZeemanStark):
    """Último quadro da 23, em 2× (3840×2160)."""
    def draw(self, cr, t):
        cr.scale(2, 2); super().draw(cr, self.DUR - 0.01)


MODOS = {"zeeman": Zeeman, "zeeman_stark": ZeemanStark}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    if modo == "figura":
        base = out[:-4] if out.endswith(".png") else out
        render(Figura(), base, [0.0], size=(3840, 2160))
        os.replace(f"{base}_0000.png", base + ".png")
        sys.exit()
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
