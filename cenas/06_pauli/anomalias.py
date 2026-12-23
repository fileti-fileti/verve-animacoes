"""Vídeo 09 (Pauli): as anomalias que derrubaram a comemoração. Rótulos mínimos (estilo.tipo, cinza), fundo branco.

Modos:
    halfa_menor     p14. abre no último quadro da p12 (Grotrian + dubleto da Hα ✓). O diagrama sai, a janela cresce
                         para o centro; o perfil previsto fica em fantasma, com cota navy tracejada entre os picos.
                         O perfil medido se forma: o pico azul escorrega para dentro e a cota dourada encolhe -> ✗.
    zeeman_anomalo  p15. átomo de H vira átomo de muitos elétrons; linhas D (dupla) em duas faixas: previsto (em cima)
                         e observado (embaixo), iguais sem campo. B liga: o modelo (ℓ = 1 -> 3 subníveis, ℓ = 0 -> 1)
                         prevê 3 + 3. Os subníveis reais (crossfade) dão 4 (D1) e 6 (D2) componentes -> ✗ na previsão.
    j_anomalias     p17. emenda na p15: rótulos j = 3/2, 1/2 (P) e 1/2 (S); os subníveis de cada grupo pulsam um a um
                         (2j + 1 = 4, 2, 2). A previsão 3 + 3 e o ✗ saem; a faixa prevista se refaz com o j (6 + 4),
                         guias ligam cada linha à observada -> ✓.

Física (semiquantitativa; o foco é a história do princípio de exclusão):
    p14: perfil da Hα = componentes de Sommerfeld/Dirac (as da p12) + Doppler a 300 K. "Medido": desvio de Lamb
         (2s½ sobe 0,0353 cm⁻¹ e 3s½ sobe 0,0105 cm⁻¹; a componente azul é metade 3p³⁄₂→2s½, metade 3d³⁄₂→2p½).
         Separação dos picos real: 0,333 -> 0,316 cm⁻¹ (−5%). EXAGERADO ×2,5 (LAMB_F) para ficar visível: −13%.
         Historicamente: Houston 1937, Williams 1938; Lamb e Retherford 1947. A fórmula de Sommerfeld = Dirac,
         então o desvio também é um problema para Dirac (resolvido pela QED); a cena só mostra "menor que o previsto".
    p15: Na D (3p -> 3s). Fatores de Landé: ²P³⁄₂ g = 4/3, ²P½ g = 2/3, ²S½ g = 2. Componentes em μB·B:
         D1 ±2/3, ±4/3; D2 ±1/3, ±1, ±5/3 (intensidades de zeeman_stark). Previsão (Zeeman normal, g = 1): 3 + 3.
         Escala: o desdobramento Zeeman está ampliado em relação à separação D1–D2 (17 cm⁻¹ contra ~0,5 cm⁻¹ a 1 T).
Uso:
    .venv/bin/python cenas/06_pauli/anomalias.py halfa_menor renders/06_pauli/pauli_14_halfa_menor.mp4
    .venv/bin/python cenas/06_pauli/anomalias.py zeeman_anomalo renders/06_pauli/pauli_15_zeeman_anomalo.mp4
    .venv/bin/python cenas/06_pauli/anomalias.py j_anomalias renders/06_pauli/pauli_17_j_anomalias.mp4
    .venv/bin/python cenas/06_pauli/anomalias.py halfa_menor previews/pv14 --frames 1,6,14
p17: j na notação moderna (3/2, 1/2); o j de Sommerfeld (1920) tinha outra convenção, e as posições das linhas
     com j vêm dos fatores de Landé (1921), que reproduzem o observado.
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from zeeman_stark import janela, certo, errado, NA_D1, NA_D2, CD
from estrutura_fina import SIG, W_I, S_D, SIG_C, HA
from validacao import EstruturaFina, seta_cresce
from elipses import eq_igual
from campos import vet

LAMB_2S, LAMB_3S, LAMB_F = 0.0353, 0.0105, 2.5          # cm⁻¹; fator de exagero


def comps(f):
    """Componentes (σ − σ_Bohr, peso) da Hα; f = 0 previsto, f = LAMB_F medido (exagerado)."""
    return [(SIG[0] - LAMB_2S * f, W_I[0] / 2), (SIG[0], W_I[0] / 2), (SIG[1], W_I[1]), (SIG[2] + LAMB_3S * f, W_I[2])]


_SG = np.linspace(-0.8, 1.1, 2400)


def perfil(f):
    y = sum(w * np.exp(-0.5 * ((_SG - c) / S_D) ** 2) for c, w in comps(f))
    return y / y.max()


def picos(f):
    y = perfil(f)
    i = [k for k in range(1, len(y) - 1) if y[k] > y[k - 1] and y[k] > y[k + 1] and y[k] > 0.2]
    return [(_SG[k], y[k]) for k in i]            # (σ, altura) do vermelho (σ menor) ao azul


def cota(cr, x0, x1, y, col, a=1.0, lw=3.5, dash=False, glow=0.0):
    """Cota dupla horizontal entre x0 e x1."""
    if a <= 0.01: return
    h = 14
    if dash:
        cr.save(); cr.set_dash([8, 7])
        traco_brilho(cr, lambda: (cr.move_to(x0 + h, y), cr.line_to(x1 - h, y)), col, a, lw, glow)
        cr.restore()
    else:
        traco_brilho(cr, lambda: (cr.move_to(x0 + h, y), cr.line_to(x1 - h, y)), col, a, lw, glow)
    for xa, s in ((x0, 1), (x1, -1)):
        cr.move_to(xa, y); cr.line_to(xa + s * h * 1.3, y - 7); cr.line_to(xa + s * h * 1.3, y + 7); cr.close_path()
        cr.set_source_rgba(*col, a); cr.fill()


# ------------------------------------------------------------------ p14. a divisão da Hα é menor que a prevista
class HalfaMenor:
    DUR = 20.0
    E = EstruturaFina
    G0 = (E.XW, E.YW, E.WW, E.HWJ, E.M, E.HP)              # janela da p12
    G1 = (960.0, 575.0, 1500.0, 580.0, 1400.0, 330.0)      # janela final
    T_SAI, D_SAI = 1.0, 1.6
    T_MOV, D_MOV = 2.0, 2.4
    T_PRE, T_MED, D_MED = 5.2, 7.5, 3.0
    T_X = 12.0

    def __init__(self):
        self.p12 = EstruturaFina()
        self.y_pre, self.y_med = perfil(0.0), perfil(LAMB_F)
        self.pk_pre, self.pk_med = picos(0.0), picos(LAMB_F)

    def geo(self, t):
        k = smooth((t - self.T_MOV) / self.D_MOV)
        return [a + (b - a) * k for a, b in zip(self.G0, self.G1)]

    def draw(self, cr, t):
        XW, YW, WW, HW, M, HP = self.geo(t)
        x0w, y0w = XW - WW / 2, YW - HW / 2
        yb = YW + HW / 2 - 50 - 20 * smooth((t - self.T_MOV) / self.D_MOV)
        xs = lambda sg: XW - M * (sg - SIG_C)
        # p12 (sem a janela): Grotrian e eixo saem
        a12 = 1 - smooth((t - self.T_SAI) / self.D_SAI)
        if a12 > 0.01:
            E = self.E
            cr.push_group(); self.p12.draw(cr, self.p12.DUR); cr.pop_group_to_source()
            cr.save()
            cr.rectangle(0, 0, W, H)
            cr.new_sub_path(); rrect(cr, E.XW - E.WW / 2 - 4, E.YW - E.HWJ / 2 - 4, E.WW + 8, E.HWJ + 8, 14)
            cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.clip()
            cr.paint_with_alpha(a12); cr.restore()
        # janela
        janela(cr, XW, YW, WW, HW, HA, 1.0)
        cr.save(); rrect(cr, x0w + 2, y0w + 2, WW - 4, HW - 4, 11); cr.clip()
        dashed_line(cr, [(x0w + 20, yb), (x0w + WW - 20, yb)], NAVY, 0.25, 1.6, (3, 7))
        # bastões da p12 (a 40%) saem
        ab = 0.4 * (1 - smooth((t - self.T_SAI) / 1.0))
        for sg, w in zip(SIG, W_I):
            if ab > 0.01:
                traco_brilho(cr, lambda x=xs(sg), h=HP * w: (cr.move_to(x, yb), cr.line_to(x, yb - h)), HA, ab, 5.0, 1.0)
        # perfis
        km = smooth((t - self.T_MED) / self.D_MED)
        kf = smooth((t - self.T_PRE) / 0.8)                 # o previsto vira fantasma
        gx = pulso(t, self.T_X, 0.2, 1.4)
        X = [xs(s) for s in _SG]

        def curva_p(y, col, a, lw, glow, fill):
            pts = [(x, yb - HP * v) for x, v in zip(X, y)]
            if fill > 0:
                cr.move_to(X[0], yb)
                for p in pts: cr.line_to(*p)
                cr.line_to(X[-1], yb); cr.close_path(); cr.set_source_rgba(*col, fill); cr.fill()
            def tr():
                cr.move_to(*pts[0])
                for p in pts[1:]: cr.line_to(*p)
            traco_brilho(cr, tr, col, a, lw, glow)

        # fantasma do previsto (só depois que o medido começa a se afastar)
        if km > 0.01: curva_p(self.y_pre, HA, 0.32 * smooth(km / 0.2), 2.4, 0.0, 0.0)
        y_now = perfil(LAMB_F * km)
        curva_p(y_now, HA, 1.0, 4.5, 1.0 + 1.5 * gx, 0.16)
        cr.restore()
        # guias e cota do previsto (navy tracejada), cota do medido (dourada)
        yc_pre = y0w + 62; yc_med = y0w + 112
        (sr, hr), (sb, hb) = self.pk_pre[0], self.pk_pre[-1]
        for sg, hh in ((sr, hr), (sb, hb)):
            dashed_line(cr, [(xs(sg), yb - HP * hh - 10), (xs(sg), yc_pre + 10)], NAVY, 0.5 * kf, 1.6, (3, 7))
        cota(cr, xs(sb), xs(sr), yc_pre, NAVY, 0.8 * kf, 3.0, dash=True)
        am = smooth((t - self.T_MED + 0.4) / 0.6)
        pk = picos(LAMB_F * km)
        (mr, _), (mb, _) = pk[0], pk[-1]
        gc = pulso(t, self.T_MED + self.D_MED + 0.3, 0.2, 1.2) + gx
        cota(cr, xs(mb), xs(mr), yc_med, GOLD, am, 4.0, glow=1.0 + 1.5 * gc)
        # ✓ da p12 sai; ✗ no fim
        E = self.E
        certo(cr, E.XW + E.WW / 2 - 60, E.YW - E.HWJ / 2 + 60, 1 - smooth((t - self.T_SAI) / 0.6), 1.2, 1.0)
        errado(cr, x0w + WW - 70, y0w + 80, smooth((t - self.T_X) / 0.4), 1.2, 1.0 + 1.5 * gx)


# ------------------------------------------------------------------ p15. Zeeman anômalo
class ZeemanAnomalo:
    DUR = 27.0
    XA, YA = 650.0, 135.0                                   # ícone do átomo
    XP = (330.0, 610.0); XQ = (670.0, 950.0); XS = (330.0, 950.0)   # P³⁄₂ (D2), P½ (D1), S
    YP, YQ, YS, D = 330.0, 450.0, 800.0, 30.0               # px por μB·B
    CX2, CX1, DX = 470.0, 810.0, 40.0                       # centro dos feixes de setas D2, D1
    XW, WW, HWJ, HL, SX = 1480.0, 680.0, 220.0, 150.0, 42.0
    YT, YO = 390.0, 700.0                                   # faixas: previsto, observado
    L2, L1 = XW - 170.0, XW + 170.0                         # linhas D2 (λ menor, à esquerda) e D1
    T_IN, T_MULTI, T_0, T_B, D_B = 0.3, 1.6, 3.2, 5.6, 2.0
    T_PRE2, T_PRE1 = 8.0, 9.4
    T_REAL, D_REAL = 12.0, 1.2
    T_OBS2, T_OBS1 = 13.6, 16.0
    T_X = 19.0

    def __init__(self):
        self.col = wl_rgb(589.3)
        self.B = Equacao(T("B"), 52)
        self.l1 = eq_igual("ℓ", "1", tam=44); self.l0 = eq_igual("ℓ", "0", tam=44)
        # observado: (Δ em μB·B, g·m sup, g·m inf, peso)
        d2 = [(4 / 3 * mu - 2 * ml, 4 / 3 * mu, 2 * ml) for mu in (1.5, .5, -.5, -1.5) for ml in (.5, -.5) if abs(mu - ml) <= 1]
        d1 = [(2 / 3 * mu - 2 * ml, 2 / 3 * mu, 2 * ml) for mu in (.5, -.5) for ml in (.5, -.5)]
        self.o2 = sorted(d2, reverse=True); self.o1 = sorted(d1, reverse=True)
        self.w2 = {round(p, 3): i for p, i in NA_D2}; self.w1 = {round(p, 3): i for p, i in NA_D1}

    # ícone: H -> átomo de muitos elétrons (2, 8, 1)
    def atomo(self, cr, t, a):
        km = smooth((t - self.T_MULTI) / 1.2)
        cx, cy = self.XA, self.YA
        def h():
            orbita_estacionaria(cr, cx, cy, 52, COR_NIVEL[1], 0.95, 3.0)
            ion(cr, cx, cy, 12)
            th = 0.9 + 2 * math.pi * t / 3.2
            electron(cr, cx + 52 * math.cos(th), cy - 52 * math.sin(th), 1.0, 0.75)
        def m():
            for r, c in ((22, 1), (44, 2), (68, 3)): orbita_estacionaria(cr, cx, cy, r, COR_NIVEL[c], 0.95, 2.6)
            ion(cr, cx, cy, 13)
            for r, N, T_, f0 in ((22, 2, 2.0, 0.3), (44, 8, 4.0, 0.0), (68, 1, 6.5, 2.2)):
                for i in range(N):
                    th = f0 + 2 * math.pi * (i / N + t / T_)
                    electron(cr, cx + r * math.cos(th), cy - r * math.sin(th), 1.0, 0.6)
        fade_group(cr, a * (1 - km), h); fade_group(cr, a * km, m)
        p = pulso(t, self.T_X, 0.2, 1.4)
        if p > 0.01: brilho(cr, cx, cy, 80 + 30 * p, VERMELHO_X, 0.5 * p)

    def draw(self, cr, t):
        a0 = smooth((t - self.T_IN) / 0.8)
        kB = smooth((t - self.T_B) / self.D_B)
        kr = smooth((t - self.T_REAL) / self.D_REAL)        # crossfade previsão -> real
        gx = pulso(t, self.T_X, 0.2, 1.4)
        self.atomo(cr, t, a0)
        # campo B
        for X in (70.0, 110.0):
            if kB <= 0: break
            cr.move_to(X, 900); cr.line_to(X, 900 - 680 * kB)
            cr.set_source_rgba(*NAVY, 0.45); cr.set_line_width(2.4); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.stroke()
            if kB > 0.55:
                ah = smooth((kB - 0.55) / 0.2)
                cr.move_to(X, 551); cr.line_to(X - 7, 567); cr.line_to(X + 7, 567); cr.close_path()
                cr.set_source_rgba(*NAVY, 0.6 * ah); cr.fill()
        vet(cr, self.B, 90, 190, smooth((t - self.T_B - 1.0) / 0.7))
        # níveis: previsão (g = 1, m = −1, 0, 1 nos P; S único) e real (Landé)
        ap = a0 * (1 - kr); ar = a0 * kr
        for (x0, x1), y0 in ((self.XP, self.YP), (self.XQ, self.YQ)):
            for m in (-1, 0, 1):
                nivel(cr, x0, x1, y0 - self.D * m * kB, NAVY, 0.95 * ap * (1.0 if m == 0 else smooth(kB / 0.3)), 4.0, 1.0)
        nivel(cr, *self.XS, self.YS, NAVY, 0.95 * ap, 4.0, 1.0)
        for gm in (2, 2 / 3, -2 / 3, -2): nivel(cr, *self.XP, self.YP - self.D * gm, NAVY, 0.95 * ar, 4.0, 1.0 + 1.0 * gx)
        for gm in (1 / 3, -1 / 3): nivel(cr, *self.XQ, self.YQ - self.D * gm, NAVY, 0.95 * ar, 4.0, 1.0 + 1.0 * gx)
        for gm in (1, -1): nivel(cr, *self.XS, self.YS - self.D * gm, NAVY, 0.95 * ar, 4.0, 1.0 + 1.0 * gx)
        self.l1.draw(cr, self.XP[0] - 30, 0.5 * (self.YP + self.YQ) + 14, "r", a0)
        self.l0.draw(cr, self.XS[0] - 30, self.YS + 14, "r", a0)
        # B = 0: uma seta por linha
        a_0 = 1 - smooth((t - self.T_B + 0.6) / 0.8)
        for cx, yu, tt in ((self.CX2, self.YP, self.T_0), (self.CX1, self.YQ, self.T_0 + 0.6)):
            seta_cresce(cr, (cx, yu + 4), (cx, self.YS - 4), smooth((t - tt) / 0.7), self.col, a_0, 4.6, 20, 1.0)
        # previsão: 3 + 3 setas
        a_p = (1 - 0.4 * smooth((t - self.T_PRE1 - 2.0) / 0.8)) * (1 - kr)
        for cx, yu, tp in ((self.CX2, self.YP, self.T_PRE2), (self.CX1, self.YQ, self.T_PRE1)):
            for j, m in enumerate((1, 0, -1)):
                x = cx + (j - 1) * self.DX
                seta_cresce(cr, (x, yu - self.D * m + 4), (x, self.YS - 4), smooth((t - tp - 0.25 * j) / 0.7),
                            self.col, a_p, 4.0, 18, 1.0)
        # observado: 6 + 4 setas
        go = {}
        for lst, cx, yu, xq, to, key in ((self.o2, self.CX2, self.YP, self.XP, self.T_OBS2, 2), (self.o1, self.CX1, self.YQ, self.XQ, self.T_OBS1, 1)):
            n = len(lst); dx = 36.0
            for j, (dl, gu, gl) in enumerate(lst):
                x = cx + (j - (n - 1) / 2) * dx
                tj = to + 0.3 * j
                a = 1.0 - 0.45 * smooth((t - to - 0.3 * n - 1.5) / 0.8)
                seta_cresce(cr, (x, yu - self.D * gu + 4), (x, self.YS - self.D * gl - 4), smooth((t - tj) / 0.6),
                            self.col, a, 3.6, 16, 1.0 + 1.5 * gx)
                go[(key, round(dl, 3))] = tj + 0.6
        # faixas
        for yc in (self.YT, self.YO): janela(cr, self.XW, yc, self.WW, self.HWJ, self.col, a0)
        ybt, ybo = self.YT + self.HL / 2, self.YO + self.HL / 2
        # previsto: B = 0 uma linha cada; com B, tripleto normal
        k0 = smooth((t - self.T_0 - 0.7) / 0.5)
        for lx, tt in ((self.L2, self.T_0), (self.L1, self.T_0 + 0.6)):
            kl = smooth((t - tt - 0.7) / 0.5)
            for pos, I in CD:
                h = self.HL * (1 - kB) + self.HL * math.sqrt(I / 0.5) * kB
                x = lx - self.SX * pos * kB
                traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, ybt), cr.line_to(x, ybt - h)), self.col, kl, 4.5, 1.0)
            # observado sem campo: igual, ligado por guia; some quando B liga
            ao = kl * (1 - smooth((t - self.T_B) / 0.8))
            traco_brilho(cr, lambda: (cr.move_to(lx, ybo), cr.line_to(lx, ybo - self.HL)), self.col, ao, 4.5, 1.0)
            dashed_line(cr, [(lx, self.YT + self.HWJ / 2 + 6), (lx, self.YO - self.HWJ / 2 - 6)], self.col, 0.6 * ao, 2.0, (3, 7))
        # observado com campo: cada componente acende quando a sua seta chega
        for key, lx, pad in ((2, self.L2, NA_D2), (1, self.L1, NA_D1)):
            Im = max(i for _, i in pad)
            for pos, I in pad:
                tj = go[(key, round(pos, 3))]
                kc = smooth((t - tj) / 0.4)
                if kc <= 0.01: continue
                x = lx - self.SX * pos; h = self.HL * math.sqrt(I / Im) * kc
                g = pulso(t, tj + 0.3, 0.15, 1.0) + gx
                traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, ybo), cr.line_to(x, ybo - h)), self.col, 1.0, 4.5, 1.0 + 2.0 * g)
        errado(cr, self.XW + self.WW / 2 - 55, self.YT - self.HWJ / 2 + 50, smooth((t - self.T_X) / 0.4), 1.15, 1.0 + 1.5 * gx)


# ------------------------------------------------------------------ p17. o j conta os subníveis (emenda na p15)
class JAnomalias:
    DUR = 24.0
    Z = ZeemanAnomalo
    T_J = (1.5, 4.4, 6.4)                                   # rótulos: P³⁄₂, P½, S
    T_SAI, T_NOVA2, T_NOVA1, T_GUIA, T_OK = 9.0, 10.0, 11.8, 13.5, 14.8

    def __init__(self):
        self.p15 = ZeemanAnomalo()
        Z = self.Z
        jl = lambda num: eq_igual("j", Frac(T(num, it=False), T("2", it=False)), tam=44)
        self.rot = [jl("3"), jl("1"), jl("1")]
        self.pos_rot = [(470.0, 204.0), (810.0, 380.0), (640.0, 892.0)]
        # subníveis de cada grupo (y), de cima para baixo
        self.grupos = [(Z.XP, [Z.YP - Z.D * g for g in (2, 2 / 3, -2 / 3, -2)]),
                       (Z.XQ, [Z.YQ - Z.D * g for g in (1 / 3, -1 / 3)]),
                       (Z.XS, [Z.YS - Z.D * g for g in (1, -1)])]

    def draw(self, cr, t):
        Z, p = self.Z, self.p15
        # p15 parada no fim (o átomo continua girando), sem a faixa prevista
        x0b, y0b = Z.XW - Z.WW / 2 - 6, Z.YT - Z.HWJ / 2 - 6
        cr.push_group(); p.draw(cr, Z.DUR + t); cr.pop_group_to_source()
        cr.save(); cr.rectangle(0, 0, W, H)
        cr.new_sub_path(); cr.rectangle(x0b, y0b, Z.WW + 12, Z.HWJ + 12)
        cr.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cr.clip(); cr.paint(); cr.restore()
        col = p.col
        gok = pulso(t, self.T_OK, 0.2, 1.4)
        # rótulos j e contagem dos subníveis (pulso dourado um a um)
        for k, (tj, eq, (xr, yr), ((xa, xb), ys)) in enumerate(zip(self.T_J, self.rot, self.pos_rot, self.grupos)):
            a = smooth((t - tj) / 0.6)
            eq.draw(cr, xr, yr, "c", a, glow=pulso(t, tj + 0.3, 0.2, 1.0))
            for i, y in enumerate(ys):
                g = pulso(t, tj + 0.7 + 0.4 * i, 0.15, 0.9) + 0.6 * gok
                if g > 0.01: halo_traco(cr, lambda y=y: (cr.move_to(xa, y), cr.line_to(xb, y)), GOLD, g, 4.0)
        # faixa prevista
        janela(cr, Z.XW, Z.YT, Z.WW, Z.HWJ, col, 1.0)
        ybt, ybo = Z.YT + Z.HL / 2, Z.YO + Z.HL / 2
        a_old = 1 - smooth((t - self.T_SAI) / 0.8)
        for lx in (Z.L2, Z.L1):                              # 3 + 3 (Zeeman normal), como no fim da p15
            for pos, I in CD:
                x, h = lx - Z.SX * pos, Z.HL * math.sqrt(I / 0.5)
                traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, ybt), cr.line_to(x, ybt - h)), col, a_old, 4.5, 1.0)
        for lx, pad, tn in ((Z.L2, NA_D2, self.T_NOVA2), (Z.L1, NA_D1, self.T_NOVA1)):   # previsão com j
            Im = max(i for _, i in pad)
            for j, (pos, I) in enumerate(sorted(pad, reverse=True)):
                tj = tn + 0.28 * j
                kc = smooth((t - tj) / 0.45)
                if kc <= 0.01: continue
                x, h = lx - Z.SX * pos, Z.HL * math.sqrt(I / Im) * kc
                g = pulso(t, tj + 0.35, 0.15, 1.0) + gok
                traco_brilho(cr, lambda x=x, h=h: (cr.move_to(x, ybt), cr.line_to(x, ybt - h)), col, 1.0, 4.5, 1.0 + 2.0 * g)
                ag = 0.55 * smooth((t - self.T_GUIA - 0.08 * j) / 0.6)
                if ag > 0.01:
                    dashed_line(cr, [(x, Z.YT + Z.HWJ / 2 + 6), (x, Z.YO - Z.HWJ / 2 - 6)], col, ag, 2.0, (3, 7))
                if gok > 0.01:                               # a componente observada acende junto
                    ho = Z.HL * math.sqrt(I / Im)
                    halo_traco(cr, lambda x=x, ho=ho: (cr.move_to(x, ybo), cr.line_to(x, ybo - ho)), col, gok, 4.5)
        xm, ym = Z.XW + Z.WW / 2 - 55, Z.YT - Z.HWJ / 2 + 50
        errado(cr, xm, ym, 1 - smooth((t - self.T_SAI) / 0.6), 1.15, 1.0)
        certo(cr, xm, ym, smooth((t - self.T_OK) / 0.4), 1.15, 1.0 + 1.5 * gok)


VERMELHO_X = hexc("#d8433b")
MODOS = {"halfa_menor": HalfaMenor, "zeeman_anomalo": ZeemanAnomalo, "j_anomalias": JAnomalias}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
