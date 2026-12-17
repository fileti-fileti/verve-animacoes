"""Modelo de Bohr e o espectro do hidrogênio (cenas 17 a 19). Estilo com brilho; equações e rótulos DENTRO do vídeo
(mesma exceção à regra 2 do bloco quantitativo), tipografados com estilo.tipo em cinza #6c6c6c.

Modos:
    atomo_h     17. apresentação do átomo de H: núcleo + elétron em órbita; rótulos "núcleo" e "elétron" somem
    formula     18. cadeia: Ei − Ef = hf -> hc/λ -> 1/λ = (Ei − Ef)/hc -> 1/λ = R(1/nf² − 1/ni²), R = me⁴/8ε0²h³c
    series_rotulos 20b. a 20 sem a faixa de espectro, com Eₙ à esquerda, n à direita e os nomes das séries
    series      20. as séries de Lyman a Humphrey (níveis em escala log de |E|) + faixa de espectro UV/visível/IV
    balmer_orbitas 19c. a 19b com setor de órbitas concêntricas (r = a0 n²) no lugar das barras de nível
    balmer_n1   19b. a 19 com o nível n = 1 no quadro (escala real): Balmer termina no 2º nível
    balmer      19. diagrama n = 2..∞ + espectro (observado em cima, teoria embaixo); 3, 4, 5, 6 -> 2 e a série UV

Uso (da raiz do repo):
    .venv/bin/python cenas/04_bohr/bohr_espectro.py balmer renders/04_bohr/bohr_19_balmer.mp4
    .venv/bin/python cenas/04_bohr/bohr_espectro.py balmer previews/be_balmer --frames 8,15
"""
import sys, math
import numpy as np
import cairo
from estilo import *
from bohr import (fade_group, eletron_em, pulso, lam_px, Eletron, halo_orbita, fx_antecipa, fx_estouro, fx_chegada,
                  foton_sai)
from bohr_quant import fase, EPS0, TAM, TAM2
from estilo.tipo import Esp

R_INF = 1.0973731568e7                       # m^-1 (Bohr: me⁴/8ε0²h³c, núcleo infinitamente pesado)


def lam_bohr(ni, nf=2): return 1e9 / (R_INF * (1 / nf ** 2 - 1 / ni ** 2))     # nm (vácuo)


# Balmer observado (nm, no ar; NIST). Hα..Hδ visíveis; de Hε (397 nm) em diante, ultravioleta próximo.
LAM_OBS = {3: 656.28, 4: 486.13, 5: 434.05, 6: 410.17, 7: 397.01, 8: 388.91, 9: 383.54, 10: 379.79,
           11: 377.06, 12: 375.02, 13: 373.44, 14: 372.19, 15: 371.20, 16: 370.39}
CINZA_UV = hexc("#a9b3bc")


# ------------------------------------------------------------------ cadeia de equações (genérica)
class Cadeia:
    """Equação atual centrada em (XC, YC); as anteriores sobem DY por passo e esmaecem (1 -> 0,3 -> 0,12 -> some).
    VOOS[i]: [(i_origem, idA, idB, atraso, duração, mesmo)]; FADE_IN: {i} entram por fade; FIXOS[i]: ids que entram
    por fade junto com o voo; LIMPA: a partir daí só fica a última."""
    def __init__(self, E, T_IN, VOOS, FADE_IN, FIXOS, XC, YC, DY, LIMPA):
        self.E, self.T_IN, self.VOOS, self.FADE_IN, self.FIXOS = E, T_IN, VOOS, FADE_IN, FIXOS
        self.XC, self.YC, self.DY, self.LIMPA = XC, YC, DY, LIMPA

    def k(self, i, t): return sum(smooth((t - self.T_IN[j]) / 0.6) for j in range(i + 1, len(self.E)))

    def pos(self, i, t): return (self.XC, self.YC - self.DY * self.k(i, t), "c")

    def alfa(self, i, t):
        a = float(np.interp(self.k(i, t), [0, 1, 2, 3], [1.0, 0.3, 0.12, 0.0]))
        if i < len(self.E) - 1: a *= 1 - smooth((t - self.LIMPA) / 0.6)
        return a

    def draw(self, cr, t, extra=None):
        """extra: {i: termos} (brilhos sincronizados com o desenho)."""
        extra = extra or {}
        for i, eq in enumerate(self.E):
            if t < self.T_IN[i]: break
            p, a = self.pos(i, t), self.alfa(i, t)
            if a <= 0.005: continue
            ter = dict(extra.get(i, {}))
            if i in self.FADE_IN:
                o = fase(t, self.T_IN[i], 0.6)
                eq.draw(cr, p[0], p[1] + o["dy"], "c", a * o["a"], termos=ter)
                continue
            pous = set()
            for src, idA, idB, dt, d, mesmo in self.VOOS[i]:
                t0 = self.T_IN[i] + dt
                if t >= t0 + d: pous |= {idB} if isinstance(idB, str) else set(idB)
                elif t >= t0:
                    voar(cr, self.E[src], idA, self.pos(src, t), eq, idB, p, smooth((t - t0) / d), 1.0,
                         glow=0.6, mesmo=mesmo)
            for idf in self.FIXOS.get(i, ()):
                pous.add(idf); ter[idf] = {**fase(t, self.T_IN[i] + 0.4, 0.6), **ter.get(idf, {})}
            eq.draw(cr, *p, a=a, so=pous, termos=ter)


def troca(cr, t, eqA, eqB, pos, t0, muda, d=0.8, termos=None):
    """Mesma posição: eqA vira eqB em t0; os ids em `muda` se transformam, os outros só se ajeitam."""
    if t < t0: eqA.draw(cr, *pos, termos=termos); return
    if t >= t0 + d: eqB.draw(cr, *pos, termos=termos); return
    k = smooth((t - t0) / d)
    for id in eqB.ids():
        voar(cr, eqA, id, pos, eqB, id, pos, k, 1.0, glow=0.6 if id in muda else 0.0, mesmo=id not in muda)


def rotulo(s, tam=TAM2): return Equacao(T(s, it=False), tam)


# ------------------------------------------------------------------ 17. o átomo de hidrogênio
class AtomoH:
    """Núcleo (um próton) e um elétron numa órbita estacionária (n = 1, navy). Os rótulos entram com um pulso
    no elemento e somem; o elétron leva o rótulo junto (sempre em pé, do lado de fora da órbita)."""
    DUR = 10.0
    CX, CY, R, T_ORB = 960.0, 540.0, 230.0, 8.0
    T_NUC, T_EL, SAI = 2.4, 3.4, 7.0

    def __init__(self):
        self.lN, self.lE = rotulo("núcleo"), rotulo("elétron")

    def draw(self, cr, t):
        cx, cy, R = self.CX, self.CY, self.R
        orbita_estacionaria(cr, cx, cy, R, COR_NIVEL[1], 0.95, 4.0, frac=smooth((t - 0.4) / 1.2))
        fade_group(cr, smooth(t / 0.8), lambda: ion(cr, cx, cy))
        brilho(cr, cx, cy, 34 + 30 * pulso(t, self.T_NUC, 0.15, 0.8), ION_E, 1.4 * pulso(t, self.T_NUC, 0.15, 0.8))
        w = 2 * math.pi / self.T_ORB; th = math.radians(60) + w * t
        x, y = cx + R * math.cos(th), cy - R * math.sin(th)
        pe = pulso(t, self.T_EL, 0.15, 0.8)
        brilho(cr, x, y, 22 + 24 * pe, COR_NIVEL[1], 1.2 * pe)
        eletron_em(cr, cx, cy, R, th, w, smooth((t - 1.4) / 0.5), 1.0, t - 1.4)
        sai = 1 - smooth((t - self.SAI) / 0.8)
        o = fase(t, self.T_NUC + 0.1, 0.5)
        self.lN.draw(cr, cx, cy + 78 + o["dy"], "c", o["a"] * sai)
        o = fase(t, self.T_EL + 0.1, 0.5)
        ux, uy = math.cos(th), -math.sin(th)
        hw, hh = self.lE.w / 2, 0.36 * TAM2
        self.lE.draw(cr, x + ux * (hw + 26), y + uy * (hh + 26) + o["dy"], "c", o["a"] * sai)


# ------------------------------------------------------------------ 18. a fórmula do espectro
class Formula:
    """Átomo da 15 (n = 1..4, 24 px por a0); emissão 3 -> 2 (656 nm) abre a cena. A cadeia transforma ΔE = hf na
    fórmula de Rydberg: as energias saem de En = −(me⁴/8ε0²h²)/n² (lembrete embaixo). Ef vira 1/nf² e Ei vira
    −1/ni² (os termos trocam de lado: En é negativa). Fim: 1/λ = R(1/nf² − 1/ni²) e R ≈ 1,097×10⁷ m⁻¹."""
    DUR = 14.5
    CX, CY, A0, R_NUC, T1 = 420.0, 560.0, 24.0, 10.0, 1.2
    T_A, PRE, J = 1.2, 0.6, 0.3
    XC, YC, DY = 1420.0, 540.0, 210.0
    T_IN = [1.8, 3.4, 4.9, 6.9, 8.9]
    T_LEMB, LIMPA = 6.1, 10.2

    def __init__(self):
        Sq = Seq
        Ei = lambda: Idx("E", sub="i", id="Ei")
        Ef = lambda: Idx("E", sub="f", id="Ef")
        dif = lambda: (Ei(), T(" − ", id="m1"), Ef())
        cte_R = lambda: Frac(Sq("m", Idx("e", sup="4")), Sq("8", Idx("ε", sub="0", sup="2"), Idx("h", sup="3"), "c"))
        par = lambda: Par(Sq(Frac("1", Idx("n", sub="f", sup="2"), id="tf"), T(" − ", id="mm"),
                             Frac("1", Idx("n", sub="i", sup="2"), id="ti")), id="par")
        inv = lambda: Frac("1", T("λ", id="lam"), id="inv")
        E = [Equacao(Sq(*dif(), T(" = ", id="eq"), T("h", id="h"), T("f", id="f")), TAM),                      # 0
             Equacao(Sq(*dif(), T(" = ", id="eq"), T("h", id="h"),
                        Frac(T("c", id="c"), T("λ", id="lam"), id="bar1")), TAM),                               # 1
             Equacao(Sq(inv(), T(" = ", id="eq"), Frac(Sq(*dif()), Sq(T("h", id="h"), T("c", id="c")), id="fr")),
                     TAM),                                                                                     # 2
             Equacao(Sq(inv(), T(" = ", id="eq"), Sq(cte_R(), id="cte"), par()), TAM),                         # 3
             Equacao(Sq(inv(), T(" = ", id="eq"), T("R", id="cte"), par()), 100)]                              # 4
        V = {1: [(0, "Ei", "Ei", 0, 1.0, True), (0, "m1", "m1", 0, 1.0, True), (0, "Ef", "Ef", 0, 1.0, True),
                 (0, "eq", "eq", 0, 1.0, True), (0, "h", "h", 0.05, 1.0, True), (0, "f", ("c", "lam", "bar1"), 0.15, 1.1, False)],
             2: [(1, "lam", "lam", 0.0, 1.1, True), (1, "bar1", "inv", 0.05, 1.1, False), (1, "eq", "eq", 0, 1.0, True),
                 (1, "Ei", "Ei", 0.1, 1.1, True), (1, "m1", "m1", 0.1, 1.1, True), (1, "Ef", "Ef", 0.1, 1.1, True),
                 (1, "h", "h", 0.2, 1.1, True), (1, "c", "c", 0.25, 1.1, True)],
             3: [(2, ("inv", "lam"), ("inv", "lam"), 0, 1.0, True), (2, "eq", "eq", 0, 1.0, True),
                 (2, ("fr", "h", "c"), "cte", 0.1, 1.3, False), (2, "Ef", "tf", 0.25, 1.3, False),
                 (2, "m1", "mm", 0.25, 1.2, True), (2, "Ei", "ti", 0.3, 1.3, False)],
             4: [(3, ("inv", "lam"), ("inv", "lam"), 0, 1.1, True), (3, "eq", "eq", 0, 1.1, True),
                 (3, "cte", "cte", 0.1, 1.2, False), (3, "par", "par", 0.15, 1.1, True), (3, "tf", "tf", 0.15, 1.1, True),
                 (3, "mm", "mm", 0.15, 1.1, True), (3, "ti", "ti", 0.15, 1.1, True)]}
        self.cad = Cadeia(E, self.T_IN, V, {0}, {2: ("fr",), 3: ("par",)}, self.XC, self.YC, self.DY, self.LIMPA)
        self.lemb = Equacao(Sq(Idx("E", sub="n"), " = ", T("−"),
                               Frac(Sq("m", Idx("e", sup="4")), Sq("8", Idx("ε", sub="0", sup="2"), Idx("h", sup="2"))),
                               Frac("1", Idx("n", sup="2"))), TAM2)
        self.valR = Equacao(Sq(T("R"), " = ", cte_R(), " ≈ ", T("1,097", it=False), " × ",
                               Idx(T("10", it=False), sup="7"), T(" "), Idx(T("m", it=False), sup="−1")), TAM2)
        r = {n: self.A0 * n * n for n in (1, 2, 3, 4)}
        w = {n: 2 * math.pi / (self.T1 * n ** 3) for n in (1, 2, 3, 4)}
        self.thA = math.radians(150)
        A, Jj = self.T_A, self.J
        self.el = Eletron(self.CX, self.CY, r, w, [(3, self.thA, A, 0.0, A - 0.06, 0.4, 0.12),
                                                   (2, self.thA, A + Jj, A + Jj, 999, 0.25, 0.1)])
        self.r, self.col = r, wl_rgb(656.3)
        ti = self.T_IN
        # pulsos: (n da órbita, instante) — Ei/Ef na 1ª linha; ni/nf quando chegam na 4ª
        self.p_i = [ti[0] + 0.7, ti[3] + 1.6]
        self.p_f = [ti[0] + 1.1, ti[3] + 1.5]

    def atomo(self, cr, t):
        cx, cy, A, J, col = self.CX, self.CY, self.T_A, self.J, self.col
        for n in (1, 2, 3, 4): orbita_estacionaria(cr, cx, cy, self.r[n], COR_NIVEL[n], 0.95, 4.0)
        hal = [(3, col, pulso(t, A, self.PRE, 0.6)), (2, col, pulso(t, A + J, 0.1, 1.2))]
        hal += [(3, COR_NIVEL[3], 0.9 * pulso(t, tp, 0.15, 1.0)) for tp in self.p_i]
        hal += [(2, COR_NIVEL[2], 0.9 * pulso(t, tp, 0.15, 1.0)) for tp in self.p_f]
        for n, c, h in hal: halo_orbita(cr, cx, cy, self.r[n], c, h)
        ion(cr, cx, cy, self.R_NUC)
        pA = np.array(self.el.xy(3, self.thA)); pA2 = np.array(self.el.xy(2, self.thA))
        dA = np.array([math.cos(self.thA), -math.sin(self.thA)])
        for n, th, a, s, age in self.el.estados(t):
            if n == 3: fx_antecipa(cr, self.el.xy(3, th), t, A, col, self.PRE)
        fx_estouro(cr, pA, t, A, col, self.thA)
        foton_sai(cr, pA, dA, t, A, col, lam_px(656.3), 330)
        fx_chegada(cr, pA2, t, A + J, col)
        self.el.draw(cr, t)

    def draw(self, cr, t):
        self.atomo(cr, t)
        ti = self.T_IN
        gi = max(pulso(t, tp, 0.15, 0.9) for tp in self.p_i); gf = max(pulso(t, tp, 0.15, 0.9) for tp in self.p_f)
        gR = pulso(t, ti[4] + 1.4, 0.12, 1.0)
        extra = {0: {"Ei": dict(glow=1.5 * gi), "Ef": dict(glow=1.5 * gf)},
                 3: {"ti": dict(glow=1.5 * gi), "tf": dict(glow=1.5 * gf)},
                 4: self.cad.E[4].grupo(self.cad.E[4].ids(), glow=1.5 * gR)}
        self.cad.draw(cr, t, extra)
        # lembrete: En da cena 15, embaixo, enquanto as energias viram 1/n²
        o = fase(t, self.T_LEMB, 0.6)
        a = o["a"] * (1 - smooth((t - self.LIMPA) / 0.6))
        gl = pulso(t, ti[3] + 0.5, 0.15, 1.0)
        self.lemb.draw(cr, self.XC, 830 + o["dy"], "c", a, glow=1.5 * gl)
        o = fase(t, self.LIMPA + 0.5, 0.6)
        self.valR.draw(cr, self.XC, self.YC + 215 + o["dy"], "c", o["a"])


# ------------------------------------------------------------------ 19. a série de Balmer
class Balmer:
    """Esquerda: níveis n = 2..∞ a 230 px/eV (E = 0 em y = 140; n = 1 fica fora do quadro, em y ≈ 3270).
    Direita: espectro em λ linear (360–700 nm, 3,5 px/nm) em duas faixas: em cima, as observadas (Balmer);
    embaixo, as que a fórmula de Bohr prevê; equação embaixo à direita. Visíveis em wl_rgb(λ) com brilho; ultravioleta (n = 7..12) em cinza claro.
    Para n = 3..6: a equação recebe ni, a seta desce de n a 2, o fóton voa até a faixa de baixo, a linha nasce e uma
    guia a liga à observada, que pulsa (concordância). Depois as linhas UV n = 7..12 caem em sequência."""
    DUR = 24.0
    XL0, XL1, YE0, S = 110.0, 560.0, 140.0, 230.0
    XA = {3: 220.0, 4: 300.0, 5: 380.0, 6: 460.0}
    X0, L0, PXNM = 720.0, 360.0, 3.5
    YO0, YO1, YT0, YT1 = 200.0, 320.0, 380.0, 500.0      # observado em cima; teoria embaixo (o fóton chega por baixo)
    XE, YEQ, YRES = 1280.0, 780.0, 915.0
    V_FOT, AR = 950.0, 0.5
    T_OBS, T_EQ, T_NF, T_UV, T_FIM = 2.0, 3.4, 4.6, 18.4, 20.8
    XR = None                 # x do resultado "λ = ..." (None = XE, embaixo da equação)
    TOPO = False              # True: o fóton pousa no topo da faixa prevista e a linha cresce para baixo
    N1 = False                # True: desenha o nível n = 1

    def __init__(self):
        Sq = Seq
        def eq(nf, ni):
            d = lambda n, s: Idx("n", sub=s, sup="2") if n is None else Idx(T(str(n)), sup="2")
            return Equacao(Sq(Frac("1", T("λ", id="lam"), id="inv"), T(" = ", id="eq"), T("R", id="R"),
                              Par(Sq(Frac("1", d(nf, "f"), id="tf"), T(" − ", id="mm"), Frac("1", d(ni, "i"), id="ti")),
                                  id="par")), TAM)
        self.eG, self.e2 = eq(None, None), eq(2, None)
        self.eN = {n: eq(2, n) for n in (3, 4, 5, 6)}
        self.res = {n: Equacao(Sq(T("λ"), " = ", T(f"{lam_bohr(n):.0f} nm", it=False)), TAM2) for n in (3, 4, 5, 6)}
        self.T_n = {n: 6.0 + 3.0 * (n - 3) for n in (3, 4, 5, 6)}
        self.col = {n: wl_rgb(LAM_OBS[n]) for n in (3, 4, 5, 6)}
        self.cheg = {}
        for n in (3, 4, 5, 6):
            p0, p1 = self.saida(n), self.alvo(n)
            self.cheg[n] = self.T_n[n] + 1.0 + np.linalg.norm(p1 - p0) / self.V_FOT
        self.t_uv = {n: self.T_UV + 0.5 + 0.15 * (n - 7) for n in range(7, 13)}

    def yE(self, n): return self.YE0 + self.S * 13.6 / n ** 2

    def xl(self, lam): return self.X0 + (lam - self.L0) * self.PXNM

    def alvo(self, n):
        return np.array([self.xl(lam_bohr(n)), self.YT0 if self.TOPO else (self.YT0 + self.YT1) / 2])

    def saida(self, n): return np.array([self.XA[n] + 24, (self.yE(n) + self.yE(2)) / 2])

    # ----- linhas do espectro
    def linha(self, cr, x, y0, y1, col, a, uv, glow=1.0):
        if a <= 0.01: return
        if uv:
            traco_brilho(cr, lambda: (cr.move_to(x, y0), cr.line_to(x, y1)), CINZA_UV, 0.9 * a, 2.5, 0.0)
        else:
            traco_brilho(cr, lambda: (cr.move_to(x, y0), cr.line_to(x, y1)), col, a, 5.0, glow)

    def faixa(self, cr, y0, y1, a):
        if a <= 0.01: return
        for lam in range(380, 700):
            cr.rectangle(self.xl(lam), y0, self.PXNM + 0.6, y1 - y0)
            cr.set_source_rgba(*wl_rgb(lam + 0.5), 0.07 * a); cr.fill()

    def espectro(self, cr, t):
        kb = smooth((t - (self.T_OBS - 0.2)) / 0.8)
        self.faixa(cr, self.YT0, self.YT1, kb); self.faixa(cr, self.YO0, self.YO1, kb)
        for i, n in enumerate(range(3, 13)):                 # observadas
            a = smooth((t - (self.T_OBS + 0.1 * i)) / 0.4)
            x = self.xl(LAM_OBS[n]); uv = n >= 7; col = None if uv else self.col[n]
            tp = self.cheg[n] + 0.5 if n <= 6 else self.t_uv[n] + 0.3
            p = pulso(t, tp, 0.12, 0.9)
            self.linha(cr, x, self.YO0, self.YO1, col, a, uv, 1.0 + 2.0 * p)
            if p > 0.01 and not uv: brilho(cr, x, (self.YO0 + self.YO1) / 2, 50, col, 0.8 * p)
        for n in range(3, 13):                                # previstas por Bohr
            x = self.xl(lam_bohr(n)); uv = n >= 7
            tc = self.cheg[n] if n <= 6 else self.t_uv[n]
            k = smooth((t - tc) / 0.35)
            if k <= 0: continue
            col = CINZA_UV if uv else self.col[n]
            if self.TOPO: ym, ya, yb = self.YT0, self.YT0, self.YT0 + (self.YT1 - self.YT0) * k
            else:
                ym, h = (self.YT0 + self.YT1) / 2, (self.YT1 - self.YT0) / 2 * k; ya, yb = ym - h, ym + h
            self.linha(cr, x, ya, yb, col, 1.0, uv, 1.0 + 1.5 * pulso(t, tc + 0.35, 0.1, 0.8))
            if not uv:
                ag = t - tc
                if 0 <= ag < 0.6:
                    brilho(cr, x, ym, 30 + 40 * smooth(ag / 0.6), col, 1.4 * (1 - smooth(ag / 0.6)))
                    flash(cr, x, ym, ag, col, 46, 0.5)
            g = smooth((t - tc - 0.3) / 0.3)                  # guia teoria -> observação
            g0, g1 = (self.YO1, self.YT0) if self.YO0 < self.YT0 else (self.YT1, self.YO0)
            dashed_line(cr, [(x, g0 + 8), (x, g1 - 8)], CINZA_UV if uv else col, 0.6 * g, 2.0, (3, 7))

    # ----- diagrama de níveis
    def diagrama(self, cr, t):
        dashed_line(cr, [(self.XL0 - 20, self.YE0), (self.XL1 + 20, self.YE0)], NAVY, 0.45 * smooth((t - 0.6) / 0.6), 2)
        hal = []
        for n in (3, 4, 5, 6):
            T0 = self.T_n[n] + 0.5
            hal += [(n, self.col[n], pulso(t, T0, 0.4, 0.5)), (2, self.col[n], pulso(t, T0 + self.AR, 0.1, 1.2))]
        for n in (2, 3, 4, 5, 6):
            c = COR_NIVEL[min(n, 5)]
            nivel(cr, self.XL0, self.XL1, self.yE(n), c, 0.95, 5.0 if n < 6 else 4.0, 1.0,
                  smooth((t - (0.2 + 0.2 * (n - 2))) / 0.8))
        if self.N1: nivel(cr, self.XL0, self.XL1, self.yE(1), COR_NIVEL[1], 0.95, 5.0, 1.0, smooth(t / 0.8))
        kf = smooth((t - 1.4) / 0.8)
        for n in range(7, 17): nivel(cr, self.XL0, self.XL1, self.yE(n), COR_NIVEL[5], 0.9, 2.5, 0.4, kf)
        for n, c, h in hal:
            y = self.yE(n); halo_traco(cr, lambda y=y: (cr.move_to(self.XL0, y), cr.line_to(self.XL1, y)), c, h, 5.0)
        for n in (3, 4, 5, 6):
            T0, col = self.T_n[n] + 0.5, self.col[n]
            k = smooth((t - T0) / self.AR)
            if k <= 0: continue
            x, ya, yb = self.XA[n], self.yE(n) + 8, self.yE(2) - 8; yt = ya + (yb - ya) * k
            seta_brilho(cr, x, ya, x, yt, col, 1.0, 6.0, 24, 1.0)
            if k < 1: brilho(cr, x, yt, 34, col, 1.0)
            ag = t - (T0 + self.AR)
            if 0 <= ag < 0.6: brilho(cr, x, yb, 26 + 30 * smooth(ag / 0.6), col, 1 - smooth(ag / 0.6))

    def fotons(self, cr, t):
        for n in (3, 4, 5, 6):
            te = self.T_n[n] + 1.0
            if not (te <= t < self.cheg[n]): continue
            p0 = self.saida(n); p1 = self.alvo(n)
            dist = np.linalg.norm(p1 - p0); d = (p1 - p0) / dist; u = self.V_FOT * (t - te)
            a = smooth(u / 60) * smooth((dist - u) / 40)
            packet(cr, p0 + u * d, d, lam_px(LAM_OBS[n]), a, self.col[n], L=110, A=13, lw=4.0, glow=1.0)

    # ----- equações
    def equacoes(self, cr, t):
        pos = (self.XE, self.YEQ, "c")
        if t < self.T_EQ: return
        gF = pulso(t, self.T_FIM, 0.12, 1.2)
        ter = self.eG.grupo(self.eG.ids(), glow=1.5 * gF)
        if t < self.T_NF + 0.8:
            o = fase(t, self.T_EQ, 0.6)
            if t < self.T_NF: self.eG.draw(cr, pos[0], pos[1] + o["dy"], "c", o["a"])
            else: troca(cr, t, self.eG, self.e2, pos, self.T_NF, {"tf"})
            return
        ns = [n for n in (3, 4, 5, 6) if t >= self.T_n[n]]
        if not ns: self.e2.draw(cr, *pos); return
        n = ns[-1]
        if t >= self.T_UV:                                   # volta ao ni geral para a série inteira
            troca(cr, t, self.eN[6], self.e2, pos, self.T_UV, {"ti"}, termos=ter); return
        ant = self.e2 if n == 3 else self.eN[n - 1]
        gi = pulso(t, self.T_n[n] + 0.9, 0.15, 0.8)
        troca(cr, t, ant, self.eN[n], pos, self.T_n[n], {"ti"}, termos={"ti": dict(glow=1.5 * gi)})

    def resultado(self, cr, t):
        for n in (3, 4, 5, 6):
            o = fase(t, self.cheg[n] + 0.3, 0.5)
            fim = self.T_n[n + 1] if n < 6 else self.T_UV
            a = o["a"] * (1 - smooth((t - fim) / 0.4))
            self.res[n].draw(cr, self.XR or self.XE, self.YRES + o["dy"], "c", a)

    def draw(self, cr, t):
        self.espectro(cr, t)
        self.diagrama(cr, t)
        self.fotons(cr, t)
        self.equacoes(cr, t)
        self.resultado(cr, t)


class BalmerN1(Balmer):
    """A 19 com o nível n = 1 no quadro (energias em escala real, 63 px/eV, como na 15): as setas terminam no
    SEGUNDO nível e o vão até n = 1 fica visível. Faixas no meio (prevista em cima, o fóton pousa no topo
    dela sem cruzar a observada); equação embaixo, com o λ calculado à direita."""
    YE0, S = 130.0, 63.0                                 # n = 1 em y = 987, n = 2 em y = 344
    YT0, YT1, YO0, YO1 = 400.0, 520.0, 580.0, 700.0
    XE, YEQ, XR, YRES = 1230.0, 870.0, 1740.0, 870.0
    TOPO, N1 = True, True


class BalmerOrbitas(Balmer):
    """A 19b com o átomo no lugar do diagrama de níveis: setor das órbitas concêntricas n = 1..6 (r = a0 n², escala
    real, 17 px por a0; núcleo na borda esquerda). Cada transição de Balmer é uma seta radial da órbita n até a
    órbita 2, em leque (como nas figuras de séries); o fóton sai do meio da seta para a faixa prevista.
    n ≥ 7 (r ≥ 833 px) não cabe: as linhas UV só aparecem no espectro."""
    NX, NY, A0, R_NUC, ABRE = 60.0, 540.0, 17.0, 8.0, math.radians(50)
    ANG = {3: math.radians(48), 4: math.radians(32), 5: math.radians(17), 6: math.radians(3)}
    YT0, YT1, YO0, YO1 = 560.0, 680.0, 740.0, 860.0
    XE, YEQ, XR, YRES = 1230.0, 210.0, 1740.0, 210.0
    TOPO = True

    def r(self, n): return self.A0 * n * n

    def ponto(self, n, r=None):
        r = self.r(n) if r is None else r; th = self.ANG[n]
        return self.NX + r * math.cos(th), self.NY - r * math.sin(th)

    def saida(self, n): return np.array(self.ponto(n, (self.r(n) + self.r(2)) / 2))

    def arco(self, n, k=1.0):
        a = self.ABRE * k
        return lambda: (cr_atual.new_sub_path(), cr_atual.arc(self.NX, self.NY, self.r(n), -a, a))

    def diagrama(self, cr, t):
        global cr_atual
        cr_atual = cr
        hal = []
        for n in (3, 4, 5, 6):
            T0 = self.T_n[n] + 0.5
            hal += [(n, self.col[n], pulso(t, T0, 0.4, 0.5)), (2, self.col[n], pulso(t, T0 + self.AR, 0.1, 1.2))]
        for n in range(1, 7):
            k = smooth((t - (0.2 + 0.2 * (n - 1))) / 0.8)
            if k > 0: traco_brilho(cr, self.arco(n, k), COR_NIVEL[min(n, 5)], 0.95, 5.0 if n < 6 else 4.0, 1.0)
        for n, c, h in hal: halo_traco(cr, self.arco(n), c, h, 5.0)
        fade_group(cr, smooth(t / 0.8), lambda: ion(cr, self.NX, self.NY, self.R_NUC))
        for n in (3, 4, 5, 6):
            T0, col = self.T_n[n] + 0.5, self.col[n]
            k = smooth((t - T0) / self.AR)
            if k <= 0: continue
            ra, rb = self.r(n) - 8, self.r(2) + 8; rt = ra + (rb - ra) * k
            (xa, ya), (xt, yt), (xb, yb) = self.ponto(n, ra), self.ponto(n, rt), self.ponto(n, rb)
            seta_brilho(cr, xa, ya, xt, yt, col, 1.0, 6.0, 24, 1.0)
            if k < 1: brilho(cr, xt, yt, 34, col, 1.0)
            else:
                x2, y2 = self.ponto(n, self.r(2))
                ag = t - (T0 + self.AR)
                if 0 <= ag < 0.6: brilho(cr, x2, y2, 26 + 30 * smooth(ag / 0.6), col, 1 - smooth(ag / 0.6))
            ag = t - T0
            if 0 <= ag < 0.6: brilho(cr, *self.ponto(n), 30, col, 1.2 * (1 - smooth(ag / 0.6)))


# ------------------------------------------------------------------ 20. as séries do hidrogênio
class Series:
    """Diagrama de níveis n = 1..8 em escala LOGARÍTMICA de |E| (y ∝ log n; linear, n = 4..8 caberiam em ~40 px).
    Uma coluna por série; o feixe de setas de cada série (ni = nf+1..8 -> nf) desce ao mesmo tempo, o nível de
    chegada pulsa e as linhas acendem na faixa de espectro (λ logarítmico, 85 nm – 13 µm; arco-íris só no visível).
    Ordem do roteiro: Balmer (recapitulação), Paschen (explicada), Lyman, Brackett, Pfund, Humphrey (previstas).
    Fim: Balmer (visível), Lyman (UV) e as do infravermelho pulsam em sequência."""
    DUR = 22.0
    X0, X1, Y1, Y8 = 140.0, 1800.0, 800.0, 110.0            # n = 1 em y = 800, n = 8 em y = 110
    YS0, YS1, L_MIN, L_MAX = 895.0, 995.0, 85.0, 13000.0
    SERIES = [(2, 2.4), (3, 4.6), (1, 6.8), (4, 9.0), (5, 11.0), (6, 13.0)]       # (nf, início), ordem do roteiro
    COL = {1: hexc("#55657d"), 3: hexc("#a3323f"), 4: hexc("#c2603a"), 5: hexc("#d9a62e"), 6: hexc("#8b6b4f")}
    XC = {1: 250.0, 2: 540.0, 3: 830.0, 4: 1110.0, 5: 1380.0, 6: 1640.0}           # centro da coluna de cada série
    DX, AR = 17.0, 0.7
    T_VIS, T_UV, T_IR = 15.4, 16.6, 17.8

    def y(self, n): return self.Y1 - (self.Y1 - self.Y8) * math.log(n) / math.log(8)

    def xs(self, lam): return self.X0 + (self.X1 - self.X0) * math.log(lam / self.L_MIN) / math.log(self.L_MAX / self.L_MIN)

    def lam(self, ni, nf): return 1e9 / (R_INF * (1 / nf ** 2 - 1 / ni ** 2))

    def cor(self, ni, nf):
        if nf != 2: return self.COL[nf]
        l = self.lam(ni, nf); return wl_rgb(l) if l >= 400 else CINZA_UV

    def x_seta(self, ni, nf):
        m = 8 - nf; return self.XC[nf] + self.DX * ((ni - nf - 1) - (m - 1) / 2)

    def destaque(self, nf, t):
        tp = self.T_VIS if nf == 2 else self.T_UV if nf == 1 else self.T_IR
        return pulso(t, tp, 0.15, 1.0)

    def draw(self, cr, t):
        # faixa do espectro
        ka = smooth((t - 1.0) / 1.0)
        if ka > 0:
            cr.rectangle(self.X0, self.YS0, self.X1 - self.X0, self.YS1 - self.YS0)
            cr.set_source_rgba(*BOX_TINT, ka); cr.fill()
            for l in range(380, 700, 2):
                x0, x1 = self.xs(l), self.xs(l + 2)
                cr.rectangle(x0, self.YS0, x1 - x0 + 0.6, self.YS1 - self.YS0)
                cr.set_source_rgba(*wl_rgb(l + 1), (0.10 + 0.12 * self.destaque(2, t)) * ka); cr.fill()
        # níveis
        for n in range(1, 9):
            nivel(cr, self.X0, self.X1, self.y(n), COR_NIVEL[min(n, 5)], 0.95, 5.0 if n <= 4 else 4.0, 1.0,
                  smooth((t - (0.2 + 0.15 * (n - 1))) / 0.9))
        for nf, T0 in self.SERIES:
            c = self.COL.get(nf, wl_rgb(560))
            if nf == 2: c = wl_rgb(486)
            h = pulso(t, T0 + self.AR, 0.1, 1.2)
            yy = self.y(nf)
            halo_traco(cr, lambda yy=yy: (cr.move_to(self.X0, yy), cr.line_to(self.X1, yy)), c, h, 5.0)
        # feixes de setas e linhas do espectro
        for nf, T0 in self.SERIES:
            k = smooth((t - T0) / self.AR)
            if k <= 0: continue
            g = 1.0 + 2.0 * self.destaque(nf, t)
            for ni in range(nf + 1, 9):
                col = self.cor(ni, nf); x = self.x_seta(ni, nf)
                ya, yb = self.y(ni) + 6, self.y(nf) - 6; yt = ya + (yb - ya) * k
                seta_brilho(cr, x, ya, x, yt, col, 1.0, 4.0, 16, g)
                if k < 1: brilho(cr, x, yt, 22, col, 0.9)
                xl = self.xs(self.lam(ni, nf))
                kl = smooth((t - T0 - self.AR) / 0.3)
                traco_brilho(cr, lambda xl=xl: (cr.move_to(xl, self.YS0 + 6), cr.line_to(xl, self.YS1 - 6)),
                             col, kl, 3.0, g)
                ag = t - T0 - self.AR
                if 0 <= ag < 0.6: brilho(cr, xl, (self.YS0 + self.YS1) / 2, 34, col, 1.0 * (1 - smooth(ag / 0.6)))


class SeriesRotulos(Series):
    """A 20 sem a faixa de espectro, como as figuras clássicas: Eₙ à esquerda, n à direita e o nome de cada série
    (Avenir, em português) embaixo do feixe. Níveis em escala log de |E| (y ∝ log n), agora com a altura toda."""
    X0, X1, Y1, Y8 = 300.0, 1620.0, 960.0, 120.0
    XC = {1: 400.0, 2: 610.0, 3: 830.0, 4: 1050.0, 5: 1250.0, 6: 1480.0}
    NOMES = {1: "Lyman", 2: "Balmer", 3: "Paschen", 4: "Brackett", 5: "Pfund", 6: "Humphrey"}
    TL, TS = 36, 34

    def __init__(self):
        self.lE = {n: Equacao(T("−" + f"{13.6 / n ** 2:.2f}".replace(".", ",") .replace("13,60", "13,6") + "\u2009eV",
                                it=False), self.TL) for n in range(1, 9)}
        self.lN = {n: Equacao(Seq(T("n"), " = ", T(str(n))), self.TL) for n in range(1, 9)}
        pal = lambda w: T(w, it=False)                    # o tipógrafo ignora " ": espaço entre palavras com Esp
        self.lS = {nf: Equacao(Seq(pal("série"), Esp(0.26), pal("de"), Esp(0.26), pal(nome)), self.TS)
                   for nf, nome in self.NOMES.items()}

    def draw(self, cr, t):
        for n in range(1, 9):
            k = smooth((t - (0.2 + 0.15 * (n - 1))) / 0.9)
            nivel(cr, self.X0, self.X1, self.y(n), COR_NIVEL[min(n, 5)], 0.95, 5.0 if n <= 4 else 4.0, 1.0, k)
            o = fase(t, 0.6 + 0.15 * (n - 1), 0.6)
            self.lE[n].draw(cr, self.X0 - 28, self.y(n) + o["dy"], "r", o["a"])
            self.lN[n].draw(cr, self.X1 + 28, self.y(n) + o["dy"], "l", o["a"])
        for nf, T0 in self.SERIES:
            c = self.COL.get(nf, wl_rgb(486))
            yy = self.y(nf)
            halo_traco(cr, lambda yy=yy: (cr.move_to(self.X0, yy), cr.line_to(self.X1, yy)), c,
                       pulso(t, T0 + self.AR, 0.1, 1.2), 5.0)
        for nf, T0 in self.SERIES:
            k = smooth((t - T0) / self.AR)
            if k <= 0: continue
            d = self.destaque(nf, t); g = 1.0 + 2.0 * d
            for ni in range(nf + 1, 9):
                col = self.cor(ni, nf); x = self.x_seta(ni, nf)
                ya, yb = self.y(ni) + 6, self.y(nf) - 6; yt = ya + (yb - ya) * k
                seta_brilho(cr, x, ya, x, yt, col, 1.0, 4.0, 16, g)
                if k < 1: brilho(cr, x, yt, 22, col, 0.9)
            o = fase(t, T0 + self.AR, 0.5)
            gap = (self.y(nf - 1) - self.y(nf)) if nf > 1 else 99.0
            xc = min(self.XC[nf], self.X1 - 14 - self.lS[nf].w / 2)       # não invade os rótulos de n
            self.lS[nf].draw(cr, xc, self.y(nf) + min(42.0, gap / 2) + o["dy"], "c", o["a"], glow=1.5 * d)


MODOS = {"series": Series, "series_rotulos": SeriesRotulos, "atomo_h": AtomoH, "formula": Formula, "balmer": Balmer, "balmer_n1": BalmerN1,
         "balmer_orbitas": BalmerOrbitas}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
